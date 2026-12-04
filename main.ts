// Entry program for news-image-20261204: copies the committed entry.png
// to MAKEFUN_OUTPUT_DIR after checking it against the gate's limits.
// Pure Node standard library; no network, no writes outside the output dir.
import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR;
if (!outDir) {
  console.error("MAKEFUN_OUTPUT_DIR is not set");
  process.exit(1);
}

const src = join(import.meta.dirname, "entry.png");
const buf = readFileSync(src);

if (buf[0] !== 0x89 || buf[1] !== 0x50 || buf[2] !== 0x4e || buf[3] !== 0x47) {
  console.error("entry.png is not a PNG");
  process.exit(1);
}
if (buf.length > 1048576) {
  console.error("entry.png exceeds 1 MiB");
  process.exit(1);
}
const width = buf.readUInt32BE(16);
const height = buf.readUInt32BE(20);
if (width > 1024 || height > 1024) {
  console.error("entry.png exceeds 1024x1024 pixels");
  process.exit(1);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(src, join(outDir, "entry.png"));
console.log(`wrote entry.png (${buf.length} bytes, ${width}x${height})`);
