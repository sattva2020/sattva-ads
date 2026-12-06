#!/usr/bin/env python3
"""Build batch rows (language x format) for Meta ad creatives from an approved copy table.

Usage:
  python build_rows.py --copy copy.csv --video product.mp4 --product rollpro --template <hf-template>
                       --out <production>
                       [--formats 9:16,4:5,1:1] [--brand "RollPro · Northwind"] [--brand-color "#B8430F"]
                       [--pointer finger|arrow] [--logo assets/logo.png] [--endcard 3] [--video-duration S]
                       [--engine hyperframes|remotion]
  python build_rows.py --selftest

copy.csv columns: lang, headline, cta (required) · primary_text, url (optional, checked but not rendered).
Writes one HyperFrames project per format into --out (<out>/9x16, <out>/4x5, <out>/1x1): a copy of the
template with the video in assets/, index.html stamped with the canvas size and timings (HyperFrames variables
cannot change the canvas or the root duration) and rows.json. Then, per format:
  npx hyperframes check <out>/9x16 --json --safe-zone reels      (4x5, 1x1: --safe-zone standard)
  npx hyperframes render <out>/9x16 --batch <out>/9x16/rows.json -o "<out>/renders/9x16/{name}.mp4" --strict-variables
--engine remotion (template = assets/remotion-template): copies the template once to <out>/remotion (no
node_modules), the video into its public/, and writes ONE <out>/remotion/rows.json = [{name, props}] for every
language x format (size and length come from props via calculateMetadata; end card fixed at 3 s). Then:
  cd <out>/remotion && npm install && node render.mjs rows.json            (--still: last-frame PNGs)
Exit 1 on empty required fields; text-fit problems are printed as WARN. Python 3 stdlib (+ ffprobe for length).
"""
import argparse
import csv
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

FORMATS = {"9:16": (1440, 2560), "4:5": (1440, 1800), "1:1": (1440, 1440)}  # Meta recommended sizes
HEADLINE_MAX = 27          # Meta headline [META:MB-ads-guide-image-fb-feed]
CTA_MAX = 20               # fits the template button at every format (measured on the 1:1 canvas)
LONGER_THAN_EN = 0.30      # warn when a translation is > 30 % longer than English
RTL = {"ar", "he", "fa", "ur"}
REQUIRED = ("lang", "headline", "cta")


def fmt_slug(fmt):
    return fmt.replace(":", "x")


def read_copy(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return [{k.strip(): (v or "").strip() for k, v in row.items() if k} for row in csv.DictReader(f)]


def check_copy(rows):
    """Return (errors, warnings) for the copy table."""
    errors, warnings = [], []
    if not rows:
        errors.append("copy table is empty")
    for i, r in enumerate(rows, start=2):  # line 1 is the header
        for k in REQUIRED:
            if not r.get(k):
                errors.append(f"line {i}: empty '{k}'")
    seen = set()
    for r in rows:
        if r.get("lang") in seen:
            errors.append(f"duplicate language '{r['lang']}'")
        seen.add(r.get("lang"))
    en = next((r for r in rows if r.get("lang", "").lower().startswith("en")), None)
    for r in rows:
        lang = r.get("lang", "?")
        if len(r.get("headline", "")) > HEADLINE_MAX:
            warnings.append(f"{lang}: headline {len(r['headline'])} chars > {HEADLINE_MAX} (Meta truncates)")
        if len(r.get("cta", "")) > CTA_MAX:
            warnings.append(f"{lang}: CTA {len(r['cta'])} chars > {CTA_MAX}, too long for the button")
        if en and r is not en:
            for k in ("headline", "cta", "primary_text"):
                base, own = len(en.get(k, "")), len(r.get(k, ""))
                if base and own > base * (1 + LONGER_THAN_EN):
                    warnings.append(f"{lang}: {k} {own} chars is {round(100 * (own / base - 1))}% longer than en ({base})")
        if r.get("primary_text") and not 50 <= len(r["primary_text"]) <= 150:
            warnings.append(f"{lang}: primary_text {len(r['primary_text'])} chars, Meta advises 50-150")
    if not en:
        warnings.append("no English row: length check vs English skipped")
    return errors, warnings


def make_rows(copy_rows, fmt, product, video_rel, brand, brand_color, pointer, logo):
    out = []
    for r in copy_rows:
        lang = r["lang"].lower()
        out.append({
            "name": f"{product}_{lang}_{fmt_slug(fmt)}",
            "video": video_rel, "headline": r["headline"], "brand": brand, "cta": r["cta"],
            "pointer": pointer, "brand_color": brand_color, "logo": logo,
            "lang": lang, "dir": "rtl" if lang.split("-")[0] in RTL else "ltr",
        })
    return out


def make_remotion_rows(copy_rows, formats, product, video_name, video_s, brand, brand_color, pointer, logo):
    """Remotion render.mjs rows: one {name, props} per language x format, props match src/AdVideo.tsx adSchema."""
    return [{"name": f"{product}_{r['lang'].lower()}_{fmt_slug(fmt)}",
             "props": {"videoSrc": video_name, "videoDurationSec": video_s, "format": fmt_slug(fmt),
                       "headline": r["headline"], "brandLine": brand, "cta": r["cta"], "pointer": pointer,
                       "brandColor": brand_color, "logoSrc": logo, "lang": r["lang"].lower()}}
            for fmt in formats for r in copy_rows]


def stamp(html, w, h, video_s, card_s):
    """Set canvas size and timings: root size/duration, video length, end card start/length."""
    total = round(video_s + card_s, 3)
    subs = [
        (r'(<div\s+id="root"[^>]*?data-duration=")[\d.]+', total),
        (r'(<div\s+id="root"[^>]*?data-width=")\d+', w),
        (r'(<div\s+id="root"[^>]*?data-height=")\d+', h),
        (r'(<video\s+id="product"[^>]*?data-duration=")[\d.]+', video_s),
        (r'(<div id="endcard"[^>]*?data-start=")[\d.]+', video_s),
        (r'(<div id="endcard"[^>]*?data-duration=")[\d.]+', card_s),
    ]
    for pat, val in subs:
        html, n = re.subn(pat, lambda m, v=val: m.group(1) + str(v), html, count=1, flags=re.S)
        if n != 1:
            raise ValueError(f"template marker not found: {pat}")
    return html


def probe_duration(video):
    exe = shutil.which("ffprobe")
    if not exe:
        sys.exit("ffprobe not found: install FFmpeg or pass --video-duration")
    out = subprocess.run([exe, "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)],
                         capture_output=True, text=True, check=True).stdout
    return round(float(out.strip()), 3)


def selftest():
    rows = [{"lang": "en", "headline": "Massage roller for your spa", "cta": "Get a quote", "primary_text": "x" * 60},
            {"lang": "pl", "headline": "Roller do masażu dla Twojego salonu SPA", "cta": "Zapytaj o ofertę teraz już", "primary_text": "y" * 90},
            {"lang": "ar", "headline": "x", "cta": "y"}]
    errors, warnings = check_copy(rows)
    assert not errors, errors
    joined = "\n".join(warnings)
    assert "pl: headline 39 chars > 27" in joined, joined
    assert "pl: CTA 26 chars > 20" in joined and "pl: cta 26 chars is 136% longer than en" in joined, joined
    assert "pl: primary_text 90 chars is 50% longer than en" in joined, joined
    assert not any(w.startswith("en:") for w in warnings), warnings
    errors, _ = check_copy([{"lang": "de", "headline": "", "cta": "Anfragen"}, {"lang": "de", "headline": "a", "cta": "b"}])
    assert errors == ["line 2: empty 'headline'", "duplicate language 'de'"], errors
    assert check_copy([])[0] == ["copy table is empty"]
    out = make_rows(rows, "9:16", "rollpro", "assets/p.mp4", "B", "#000000", "arrow", "")
    assert [r["name"] for r in out] == ["rollpro_en_9x16", "rollpro_pl_9x16", "rollpro_ar_9x16"]
    assert out[2]["dir"] == "rtl" and out[0]["dir"] == "ltr" and out[1]["pointer"] == "arrow"
    html = ('<div\n id="root" data-start="0" data-duration="9" data-width="1440" data-height="2560">'
            '<video\n id="product" class="clip" data-start="0" data-duration="6"></video>'
            '<div id="endcard" class="clip" data-start="6" data-duration="3">')
    s = stamp(html, 1440, 1440, 12.5, 3)
    assert 'data-duration="15.5" data-width="1440" data-height="1440"' in s, s
    assert 'data-start="0" data-duration="12.5"' in s and 'data-start="12.5" data-duration="3"' in s, s
    rr = make_remotion_rows(rows[:2], ["9:16", "1:1"], "rollpro", "p.mp4", 6.0, "B", "#000000", "finger", "")
    assert [r["name"] for r in rr] == ["rollpro_en_9x16", "rollpro_pl_9x16", "rollpro_en_1x1", "rollpro_pl_1x1"], rr
    assert set(rr[0]["props"]) == {"videoSrc", "videoDurationSec", "format", "headline", "brandLine", "cta",
                                   "pointer", "brandColor", "logoSrc", "lang"}, rr[0]
    assert rr[3]["props"]["format"] == "1x1" and rr[3]["props"]["cta"] == rows[1]["cta"], rr[3]
    try:
        stamp("<div>", 1, 1, 1, 1)
        raise AssertionError("missing markers must fail")
    except ValueError:
        pass
    print("selftest ok")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--copy"); ap.add_argument("--video"); ap.add_argument("--product"); ap.add_argument("--template"); ap.add_argument("--out")
    ap.add_argument("--formats", default="9:16,4:5,1:1")
    ap.add_argument("--brand", default=""); ap.add_argument("--brand-color", default="#B8430F")
    ap.add_argument("--pointer", choices=["finger", "arrow"], default="finger")
    ap.add_argument("--logo", default="", help="path inside the project, e.g. assets/logo.png")
    ap.add_argument("--endcard", type=float, default=3.0, help="end card seconds (>= 2.5)")
    ap.add_argument("--video-duration", type=float)
    ap.add_argument("--engine", choices=["hyperframes", "remotion"], default="hyperframes")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not all([a.copy, a.video, a.product, a.template, a.out]):
        ap.error("--copy, --video, --product, --template and --out are required")
    if a.engine == "remotion" and a.endcard != 3.0:
        ap.error("--engine remotion: the end card is fixed at 3 s (END_CARD_SEC in src/AdVideo.tsx)")
    if a.endcard < 2.5:
        ap.error("--endcard must be >= 2.5 s")
    formats = [f.strip() for f in a.formats.split(",") if f.strip()]
    bad = [f for f in formats if f not in FORMATS]
    if bad:
        ap.error(f"unknown format(s) {bad}; use {list(FORMATS)}")
    copy_rows = read_copy(a.copy)
    errors, warnings = check_copy(copy_rows)
    for w in warnings:
        print("WARN", w)
    if errors:
        for e in errors:
            print("ERROR", e)
        sys.exit(1)
    template, out, video = Path(a.template), Path(a.out), Path(a.video)
    video_s = a.video_duration or probe_duration(video)
    if a.engine == "remotion":
        proj = out / "remotion"
        shutil.copytree(template, proj, ignore=shutil.ignore_patterns("node_modules", "out", "rows.json", "README.txt"),
                        dirs_exist_ok=True)
        shutil.copy2(video, proj / "public" / video.name)
        rows = make_remotion_rows(copy_rows, formats, a.product.lower(), video.name, video_s, a.brand, a.brand_color, a.pointer, a.logo)
        (proj / "rows.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"remotion: {proj.as_posix()}, {len(rows)} rows ({len(copy_rows)} lang x {len(formats)} formats), "
              f"video {video_s} s + end card 3 s, {len(warnings)} warning(s)")
        print(f'  cd "{proj.as_posix()}" && npm install && node render.mjs rows.json && node render.mjs rows.json --still')
        return
    html = (template / "index.html").read_text(encoding="utf-8")
    skip = shutil.ignore_patterns(".hyperframes", "renders", "rows.json", "README.txt")
    for fmt in formats:
        w, h = FORMATS[fmt]
        proj = out / fmt_slug(fmt)
        shutil.copytree(template, proj, ignore=skip, dirs_exist_ok=True)
        shutil.copy2(video, proj / "assets" / video.name)
        (proj / "index.html").write_text(stamp(html, w, h, video_s, a.endcard), encoding="utf-8")
        rows = make_rows(copy_rows, fmt, a.product.lower(), f"assets/{video.name}", a.brand, a.brand_color, a.pointer, a.logo)
        (proj / "rows.json").write_text(json.dumps({"rows": rows}, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"{fmt}: {proj.as_posix()} {w}x{h}, {len(rows)} rows")
        rows_path, renders = (proj / "rows.json").as_posix(), (out / "renders" / fmt_slug(fmt)).as_posix()
        print(f'  npx hyperframes render "{proj.as_posix()}" --batch "{rows_path}" -o "{renders}/{{name}}.mp4" --strict-variables')
    print(f"video {video_s} s + end card {a.endcard} s = {round(video_s + a.endcard, 3)} s per render; "
          f"{len(copy_rows) * len(formats)} renders, {len(warnings)} warning(s)")


if __name__ == "__main__":
    main()
