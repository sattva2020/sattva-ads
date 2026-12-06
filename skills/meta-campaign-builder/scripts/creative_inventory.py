#!/usr/bin/env python3
"""Inventory a creatives folder for Meta ads: size, ratio, length, placement fit, gaps.

Usage:
  python creative_inventory.py <folder> [--out <dir>]   writes creatives.json + creatives.md to --out (default: cwd),
                                                        plus <name>.lastframe.png per video for the end-card CTA check
  python creative_inventory.py --selftest              checks the classifier and fit logic, no media needed

Read-only for the creatives. Needs ffprobe and ffmpeg (FFmpeg) on PATH. Python 3 stdlib only.
Specs: docs/research/meta-docs-0.3.md section C (checked 2026-12-05), MCP upload limits section B.
"""
import argparse
import json
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

IMAGE_EXT = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".bmp", ".tif", ".tiff", ".heic"}
VIDEO_EXT = {".mp4", ".mov", ".m4v", ".avi", ".mkv", ".webm"}
RATIOS = [("9:16", 9 / 16), ("4:5", 4 / 5), ("1:1", 1.0), ("16:9", 16 / 9), ("1.91:1", 1.91), ("2:3", 2 / 3)]
TOLERANCE = 0.03                      # Meta's aspect-ratio tolerance is 3%
MB, MIB = 1000 * 1000, 1024 * 1024
IMAGE_MAX = 30 * MB                   # Meta Feed image 30 MB (MCP upload: 30 MiB, slightly larger)
VIDEO_MCP_MAX = 500 * MIB             # ads_create_upload_url video limit
VIDEO_META_MAX = 4 * 1000 * MB        # Ads Manager video limit 4 GB
MIN_ADS_PER_AD_SET = 6                # DECISION-RULES DR-4.5: about 6 distinct ads per ad set
END_CARD_PENDING = "pending visual check"  # plugin default DF-8 [RULE]: every video ends with a CTA end card


def lastframe_name(rel):
    """Flat file name for a video's last frame: 'sub/v.mp4' -> 'sub__v.mp4.lastframe.png'."""
    return rel.replace("/", "__") + ".lastframe.png"


def aspect_label(w, h):
    if not w or not h:
        return "unknown"
    r = w / h
    for label, target in RATIOS:
        if abs(r - target) / target <= TOLERANCE:
            return label
    return "other"


def fit(rec):
    """Placement fit and problems for one record (dict with type, width, height, aspect, size_bytes, duration_s)."""
    w, h, a = rec["width"] or 0, rec["height"] or 0, rec["aspect"]
    if a in ("4:5", "1:1"):
        feed = ("recommended" if a == "4:5" else "ok") if w >= 1080 else "low-res"
    else:
        feed = "no"
    if a == "9:16":
        stories_reels = "ok" if w >= 1080 and h >= 1920 else "low-res"
    else:
        stories_reels = "no"
    problems = []
    if rec["type"] == "image" and rec["size_bytes"] > IMAGE_MAX:
        problems.append("image over 30 MB (Meta) / 30 MiB (MCP upload)")
    if rec["type"] == "video":
        if rec["size_bytes"] > VIDEO_META_MAX:
            problems.append("video over 4 GB (Meta limit)")
        elif rec["size_bytes"] > VIDEO_MCP_MAX:
            problems.append("video over 500 MiB: MCP upload fails, upload in Ads Manager")
        d = rec["duration_s"]
        if d is not None:
            if d < 1:
                problems.append("under 1 s: Feed and Stories need >= 1 s")
            if d > 15 * 60:
                problems.append("over 15 min: too long for Reels")
            elif d >= 16 and a == "9:16":
                problems.append("note: >= 16 s, Stories may split it into up to 3 cards")
    if feed == "low-res" or stories_reels == "low-res" or (w and w < 600):
        problems.append("low resolution")
    return {"feed": feed, "stories_reels": stories_reels, "problems": problems}


def summarize(files):
    gaps = []
    if not any(f["type"] == "video" and f["aspect"] == "9:16" for f in files):
        gaps.append("no 9:16 video (Reels/Stories)")
    if not any(f["aspect"] in ("4:5", "1:1") for f in files):
        gaps.append("no 4:5 or 1:1 asset (Feed)")
    # ponytail: "distinct" = distinct files; near-duplicate visuals are not detected, a human checks that.
    if len(files) < MIN_ADS_PER_AD_SET:
        gaps.append(f"only {len(files)} assets: fewer than {MIN_ADS_PER_AD_SET} distinct ads for one ad set")
    over = [f["name"] for f in files
            if any(p != "low resolution" and not p.startswith("note:") for p in f["problems"])]
    if over:
        gaps.append("outside size/length limits or unreadable: " + ", ".join(over))
    low = [f["name"] for f in files if "low resolution" in f["problems"]]
    if low:
        gaps.append("low resolution: " + ", ".join(low))
    pending = [f["name"] for f in files if f.get("end_card_check") == END_CARD_PENDING]
    if pending:
        gaps.append(f"end-card CTA not yet confirmed ({len(pending)} videos): look at each *.lastframe.png — "
                    "arrow/hand pointing at the button + action text in the ad language; missing = not launch-ready")
    no_frame = [f["name"] for f in files if str(f.get("end_card_check", "")).startswith("no frame")]
    if no_frame:
        gaps.append("last frame not extracted, check the end card by hand: " + ", ".join(no_frame))
    by_ratio = {}
    for f in files:
        if f["type"] == "image" and f["aspect"] in ("4:5", "1:1"):
            by_ratio[f["aspect"]] = by_ratio.get(f["aspect"], 0) + 1
    carousel = [f"{n} x {r}" for r, n in by_ratio.items() if n >= 3]
    count = lambda t: sum(1 for f in files if f["type"] == t)
    return {"images": count("image"), "videos": count("video"),
            "carousel_possible": ", ".join(carousel) if carousel else "no (needs >= 3 images of one Feed ratio)",
            "gaps": gaps}


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-print_format", "json", "-show_streams", "-show_format", str(path)],
                         capture_output=True, text=True)
    if out.returncode != 0:
        raise RuntimeError(out.stderr.strip() or "ffprobe failed")
    data = json.loads(out.stdout or "{}")
    stream = next((s for s in data.get("streams", []) if s.get("codec_type") == "video"), None)
    if not stream:
        raise RuntimeError("no picture stream")
    w, h = stream.get("width"), stream.get("height")
    rot = stream.get("tags", {}).get("rotate") or next(
        (sd.get("rotation") for sd in stream.get("side_data_list", []) if "rotation" in sd), 0)
    if abs(int(float(rot or 0))) % 180 == 90:      # phone videos stored rotated
        w, h = h, w
    dur = data.get("format", {}).get("duration") or stream.get("duration")
    return w, h, (round(float(dur), 1) if dur else None), stream.get("codec_name")


def extract_last_frame(path, dest):
    out = subprocess.run(["ffmpeg", "-v", "error", "-y", "-sseof", "-1", "-i", str(path), "-frames:v", "1",
                          "-update", "1", str(dest)], capture_output=True, text=True)
    if out.returncode != 0 or not dest.exists():
        raise RuntimeError(out.stderr.strip().splitlines()[-1] if out.stderr.strip() else "ffmpeg wrote no frame")


def inventory(folder, out):
    files = []
    for p in sorted(folder.rglob("*")):
        ext = p.suffix.lower()
        if not p.is_file() or ext not in IMAGE_EXT | VIDEO_EXT:
            continue
        kind = "video" if ext in VIDEO_EXT else "image"
        rec = {"name": p.relative_to(folder).as_posix(), "type": kind, "width": None, "height": None,
               "aspect": "unknown", "duration_s": None, "size_bytes": p.stat().st_size, "codec": None}
        try:
            rec["width"], rec["height"], dur, rec["codec"] = probe(p)
            rec["duration_s"] = dur if kind == "video" else None
            rec["aspect"] = aspect_label(rec["width"], rec["height"])
            rec.update(fit(rec))
        except (RuntimeError, ValueError) as e:
            rec.update({"feed": "unknown", "stories_reels": "unknown", "problems": [f"not readable: {e}"]})
        if kind == "video":
            frame = out / lastframe_name(rec["name"])
            try:
                extract_last_frame(p, frame)
                rec["last_frame"], rec["end_card_check"] = frame.name, END_CARD_PENDING
            except RuntimeError as e:
                rec["last_frame"], rec["end_card_check"] = None, f"no frame: {e}"
        rec["size_mb"] = round(rec["size_bytes"] / MB, 1)
        files.append(rec)
    return files


def end_card(f):
    if f["type"] != "video":
        return "—"
    return f"{f['end_card_check']} ({f['last_frame']})" if f.get("last_frame") else f["end_card_check"]


def write_md(path, folder, files, summary):
    rows = ["| File | Type | W×H | Ratio | Length s | MB | Codec | Feed | Stories/Reels | End card | Problems |",
            "|---|---|---|---|---|---|---|---|---|---|---|"]
    for f in files:
        rows.append(f"| {f['name']} | {f['type']} | {f['width']}×{f['height']} | {f['aspect']} | "
                    f"{f['duration_s'] if f['duration_s'] is not None else '—'} | {f['size_mb']} | {f['codec']} | "
                    f"{f['feed']} | {f['stories_reels']} | {end_card(f)} | {'; '.join(f['problems']) or '—'} |")
    gaps = "\n".join(f"- {g}" for g in summary["gaps"]) or "- none"
    path.write_text(
        f"# Creatives inventory\n\nFolder: `{folder}` · {date.today()} · {summary['images']} images, "
        f"{summary['videos']} videos · carousel possible: {summary['carousel_possible']}\n\n"
        + "\n".join(rows) + f"\n\n## Gaps\n\n{gaps}\n\n"
        "Fit rules: Feed 4:5 recommended, 1:1 ok, width >= 1080 px; Stories/Reels 9:16, >= 1080×1920; "
        "image <= 30 MB; MCP upload video <= 500 MiB; ratio tolerance 3%; every video must end with a CTA end card "
        "(visual pointer + action text in the ad language), DF-8 [RULE] — confirm on the *.lastframe.png. "
        "Source: meta-campaign-builder/references/DECISION-RULES.md (format mix).\n", encoding="utf-8")


def selftest():
    assert aspect_label(1080, 1920) == "9:16"
    assert aspect_label(1080, 1350) == "4:5" and aspect_label(1440, 1800) == "4:5"
    assert aspect_label(1000, 1234) == "4:5"                  # within 3%
    assert aspect_label(1080, 1080) == "1:1"
    assert aspect_label(1920, 1080) == "16:9" and aspect_label(1200, 628) == "1.91:1"
    assert aspect_label(1000, 1500) == "2:3"
    assert aspect_label(1000, 1300) == "other" and aspect_label(0, 10) == "unknown"
    base = {"type": "image", "size_bytes": MB, "duration_s": None}
    r = fit({**base, "width": 1440, "height": 1800, "aspect": "4:5"})
    assert r["feed"] == "recommended" and r["stories_reels"] == "no" and not r["problems"]
    r = fit({**base, "width": 800, "height": 800, "aspect": "1:1"})
    assert r["feed"] == "low-res" and "low resolution" in r["problems"]
    r = fit({**base, "width": 1080, "height": 1920, "aspect": "9:16", "type": "video", "duration_s": 30.0,
             "size_bytes": 600 * MIB})
    assert r["stories_reels"] == "ok" and any("500 MiB" in p for p in r["problems"])
    assert any("3 cards" in p for p in r["problems"])
    r = fit({**base, "width": 1080, "height": 1920, "aspect": "9:16", "size_bytes": 31 * MB})
    assert any("30 MB" in p for p in r["problems"])
    r = fit({**base, "width": 720, "height": 1280, "aspect": "9:16", "type": "video", "duration_s": 20 * 60})
    assert r["stories_reels"] == "low-res" and any("Reels" in p for p in r["problems"])
    assert lastframe_name("sub/v.mp4") == "sub__v.mp4.lastframe.png"
    v1 = {"name": "v1", "type": "video", "aspect": "9:16", "problems": [], "end_card_check": END_CARD_PENDING}
    v2 = {"name": "v2", "type": "video", "aspect": "9:16", "problems": [], "end_card_check": "no frame: x"}
    g = summarize([v1, v2])["gaps"]
    assert any("1 videos" in x for x in g) and any("v2" in x and "by hand" in x for x in g)
    assert end_card({"type": "image"}) == "—"
    s = summarize([])
    assert len(s["gaps"]) == 3 and s["images"] == 0
    imgs = [{"name": f"i{i}", "type": "image", "aspect": "4:5", "problems": []} for i in range(3)]
    vid = {"name": "v", "type": "video", "aspect": "9:16", "problems": []}
    s = summarize(imgs + [vid] * 3)
    assert s["gaps"] == [] and s["carousel_possible"] == "3 x 4:5"
    print("selftest: OK")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder", nargs="?")
    ap.add_argument("--out", default=".")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not a.folder:
        ap.error("folder is required")
    folder = Path(a.folder).resolve()
    if not folder.is_dir():
        sys.exit(f"error: not a folder: {folder}")
    missing = [t for t in ("ffprobe", "ffmpeg") if not shutil.which(t)]
    if missing:
        sys.exit(f"error: {', '.join(missing)} not found on PATH. Install FFmpeg (https://ffmpeg.org/download.html) and retry.")
    out = Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    files = inventory(folder, out)
    summary = summarize(files)
    (out / "creatives.json").write_text(json.dumps({"folder": str(folder), "date": str(date.today()),
                                                    "files": files, "summary": summary}, indent=2), encoding="utf-8")
    write_md(out / "creatives.md", folder, files, summary)
    print(f"{len(files)} media files, gaps: {len(summary['gaps'])}, written: {out / 'creatives.md'}, {out / 'creatives.json'}")


if __name__ == "__main__":
    main()
