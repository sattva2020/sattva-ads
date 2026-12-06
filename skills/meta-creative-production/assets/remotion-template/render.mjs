// Render every row of rows.json ([{name, props}]) with the AdVideo composition.
//   node render.mjs [rows.json] [--still] [--only name1,name2] [--crf 18]
// Video -> out/<name>.mp4 (H.264). --still -> out/<name>.png = last frame (end card) for static ads.
// Telemetry: Remotion sends a usage event only when a licenseKey is passed; this script passes one only if
// REMOTION_LICENSE_KEY is set (Company License holders). Without it nothing is sent.
import { bundle } from "@remotion/bundler";
import { renderMedia, renderStill, selectComposition } from "@remotion/renderer";
import { mkdirSync, readFileSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const root = path.dirname(fileURLToPath(import.meta.url));
const args = process.argv.slice(2);
const opt = (k) => (args.includes(k) ? args[args.indexOf(k) + 1] : undefined);
const rowsFile = args.find((a, i) => !a.startsWith("--") && !["--only", "--crf"].includes(args[i - 1])) ?? "rows.json";
const still = args.includes("--still");
const only = opt("--only")?.split(",");
const crf = opt("--crf") ? Number(opt("--crf")) : undefined;
const licenseKey = process.env.REMOTION_LICENSE_KEY || undefined;

const rows = JSON.parse(readFileSync(path.resolve(rowsFile), "utf8")).filter((r) => !only || only.includes(r.name));
if (!rows.length) throw new Error(`no rows to render in ${rowsFile}`);
mkdirSync(path.join(root, "out"), { recursive: true });

const serveUrl = await bundle({ entryPoint: path.join(root, "src/index.ts"), publicDir: path.join(root, "public") });
let failed = 0;
for (const { name, props } of rows) {
  const t0 = Date.now();
  try {
    const composition = await selectComposition({ serveUrl, id: "AdVideo", inputProps: props });
    const out = path.join(root, "out", `${name}.${still ? "png" : "mp4"}`);
    if (still) {
      await renderStill({ composition, serveUrl, inputProps: props, output: out, frame: composition.durationInFrames - 1, licenseKey });
    } else {
      await renderMedia({ composition, serveUrl, inputProps: props, codec: "h264", crf, outputLocation: out, licenseKey });
    }
    console.log(`ok ${name} ${composition.width}x${composition.height} ${composition.durationInFrames}f ${((Date.now() - t0) / 1000).toFixed(1)}s -> ${path.relative(root, out)}`);
  } catch (e) {
    failed++;
    console.error(`FAILED ${name}: ${e.message}`);
  }
}
console.log(`${rows.length - failed}/${rows.length} rendered`);
process.exit(failed ? 1 : 0);
