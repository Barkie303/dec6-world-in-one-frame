import * as fs from "node:fs";
import * as path from "node:path";

const src = path.join(process.cwd(), "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const dest = path.join(outDir, "entry.png");

fs.mkdirSync(outDir, { recursive: true });
fs.copyFileSync(src, dest);

const buf = fs.readFileSync(dest);
const size = buf.length;
const width = buf.readUInt32BE(16);
const height = buf.readUInt32BE(20);

console.log(`Poster handed over as entry.png (${size} bytes, ${width} by ${height} pixels) at ${dest}`);

if (width > 1024 || height > 1024) {
  console.error(`Warning: dimensions ${width}x${height} exceed 1024x1024`);
}
if (size > 1024 * 1024) {
  console.error(`Warning: file size ${size} bytes exceeds 1 MiB`);
}
