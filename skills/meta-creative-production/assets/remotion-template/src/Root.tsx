import { CalculateMetadataFunction, Composition } from "remotion";
import { AdVideo, adSchema, AdProps, FPS, END_CARD_SEC, SIZES } from "./AdVideo";

// One composition serves every format and video length: size and duration come from the row's props.
const calculateMetadata: CalculateMetadataFunction<AdProps> = ({ props }) => {
  const [width, height] = SIZES[props.format];
  return {
    width,
    height,
    durationInFrames: Math.round(props.videoDurationSec * FPS) + END_CARD_SEC * FPS,
  };
};

export const RemotionRoot = () => (
  <Composition
    id="AdVideo"
    component={AdVideo}
    schema={adSchema}
    calculateMetadata={calculateMetadata}
    fps={FPS}
    width={1440}
    height={2560}
    durationInFrames={9 * FPS}
    defaultProps={{
      videoSrc: "product.mp4",
      videoDurationSec: 6,
      format: "9x16",
      headline: "Massage roller for your spa",
      brandLine: "RollPro · Northwind",
      cta: "Get a quote",
      pointer: "finger",
      brandColor: "#B8430F",
      logoSrc: "",
      lang: "en",
    }}
  />
);
