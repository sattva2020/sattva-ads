import { z } from "zod";
import { AbsoluteFill, Sequence, staticFile, useVideoConfig } from "remotion";
import { Video } from "@remotion/media";
import { EndCard } from "./EndCard";

export const FPS = 30;
export const END_CARD_SEC = 3;
// Meta recommended sizes (PRODUCTION-RULES §1)
export const SIZES = { "9x16": [1440, 2560], "4x5": [1440, 1800], "1x1": [1440, 1440] } as const;

export const adSchema = z.object({
  videoSrc: z.string().min(1), // file in public/ or https URL
  videoDurationSec: z.number().positive(),
  format: z.enum(["9x16", "4x5", "1x1"]),
  headline: z.string().min(1),
  brandLine: z.string(),
  cta: z.string().min(1),
  pointer: z.enum(["arrow", "finger"]),
  brandColor: z.string().regex(/^#[0-9a-fA-F]{6}$/),
  logoSrc: z.string().optional(), // file in public/ or URL; empty = no logo
  lang: z.string().min(2),
});
export type AdProps = z.infer<typeof adSchema>;

export const asset = (src: string) => (/^https?:\/\//.test(src) ? src : staticFile(src));

export const AdVideo: React.FC<AdProps> = (props) => {
  const { durationInFrames } = useVideoConfig();
  const videoFrames = durationInFrames - END_CARD_SEC * FPS;
  return (
    <AbsoluteFill style={{ backgroundColor: "#0e1014" }}>
      <Sequence durationInFrames={videoFrames}>
        <Video src={asset(props.videoSrc)} objectFit="cover" muted style={{ width: "100%", height: "100%" }} />
      </Sequence>
      <Sequence from={videoFrames}>
        <EndCard {...props} />
      </Sequence>
    </AbsoluteFill>
  );
};
