import { AbsoluteFill, Easing, Img, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { loadFont } from "@remotion/google-fonts/Inter";
import { AdProps, asset } from "./AdVideo";

// latin-ext covers Polish (ą ć ę ł ń ó ś ź ż) and most EU languages. Arabic, Hebrew, Thai, CJK: load a
// matching font (Google Fonts or @remotion/fonts with a file in public/) and check the still.
const { fontFamily } = loadFont("normal", { weights: ["700", "900"], subsets: ["latin", "latin-ext"] });
const RTL = ["ar", "he", "fa", "ur"];
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

// Meta safe zone: top 14%, bottom 35%, 6% each side. All text and the pointer stay inside this box.
export const EndCard: React.FC<AdProps> = ({ headline, brandLine, cta, pointer, brandColor, logoSrc, lang }) => {
  const f = useCurrentFrame(); // frames since the card started
  const { fps, width, height } = useVideoConfig();
  const bw = width * 0.88, bh = height * 0.51; // safe box size
  const u = (w: number, h: number) => Math.min((bw * w) / 100, (bh * h) / 100); // like min(cqw, cqh)
  const s = (sec: number) => sec * fps;

  const cardIn = interpolate(f, [s(0.05), s(0.4)], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  const fly = interpolate(f, [s(0.45), s(1.15)], [0, 1], { ...clamp, easing: Easing.inOut(Easing.quad) });
  // two taps so the card keeps moving; the last frame is at rest
  const tap = (t: number) =>
    interpolate(f, [s(t), s(t + 0.12), s(t + 0.3)], [1, 0.86, 1], clamp);
  const press = (t: number) =>
    interpolate(f, [s(t + 0.06), s(t + 0.18), s(t + 0.43)], [1, 1.07, 1], clamp);
  const ptrScale = Math.min(tap(1.25), tap(2.15));
  const btnScale = Math.max(press(1.25), press(2.15));

  return (
    <AbsoluteFill lang={lang} dir={RTL.includes(lang.split("-")[0]) ? "rtl" : "ltr"} style={{ backgroundColor: "#0e1014", fontFamily }}>
      <div style={{ position: "absolute", left: "6%", right: "6%", top: "14%", bottom: "35%", display: "flex", alignItems: "center", justifyContent: "center", textAlign: "center" }}>
        <div style={{ width: "100%", display: "flex", flexDirection: "column", alignItems: "center", opacity: cardIn, transform: `translateY(${(1 - cardIn) * 40}px)` }}>
          {logoSrc ? <Img src={asset(logoSrc)} style={{ height: u(9, 9), width: "auto", marginBottom: u(3, 3) }} /> : null}
          {brandLine ? (
            <div style={{ color: "#ffb38a", fontWeight: 700, letterSpacing: "0.02em", fontSize: u(4.6, 6.2), marginBottom: u(2.5, 3) }}>{brandLine}</div>
          ) : null}
          <h1 style={{ margin: 0, color: "#fff", fontWeight: 900, lineHeight: 1.08, fontSize: u(8.2, 11), maxWidth: "100%", overflowWrap: "anywhere" }}>{headline}</h1>
          <div style={{ position: "relative", marginTop: u(6, 7) }}>
            <span style={{ display: "inline-block", background: brandColor, color: "#fff", fontWeight: 700, fontSize: u(5.8, 7.8), lineHeight: 1, padding: `${u(3.4, 4.4)}px ${u(7, 9)}px`, borderRadius: 999, whiteSpace: "nowrap", transform: `scale(${btnScale})` }}>
              {cta}
            </span>
            <div style={{ position: "absolute", left: "88%", top: "60%", width: u(13, 17), opacity: fly, transformOrigin: "10% 5%", transform: `translate(${(1 - fly) * 140}%, ${(1 - fly) * 160}%) scale(${ptrScale})` }}>
              <svg viewBox="0 0 100 120" style={{ display: "block", width: "100%", height: "auto" }} aria-hidden>
                {pointer === "arrow" ? (
                  <path d="M6 4 L6 96 L30 74 L46 112 L64 104 L48 68 L82 68 Z" fill="#fff" stroke="#111" strokeWidth={6} strokeLinejoin="round" />
                ) : (
                  <path d="M30 8 a9 9 0 0 1 18 0 v42 l4 -1 a8 8 0 0 1 15 4 l3 -1 a8 8 0 0 1 14 5 l2 0 a8 8 0 0 1 12 7 v26 c0 18 -12 30 -30 30 h-14 c-12 0 -20 -6 -27 -16 l-20 -28 a8 8 0 0 1 12 -11 l11 11 z" fill="#fff" stroke="#111" strokeWidth={5} strokeLinejoin="round" />
                )}
              </svg>
            </div>
          </div>
        </div>
      </div>
    </AbsoluteFill>
  );
};
