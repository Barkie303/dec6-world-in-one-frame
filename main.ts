import * as fs from "node:fs";
import * as path from "node:path";
import { fileURLToPath } from "node:url";

const hereDir = path.dirname(fileURLToPath(import.meta.url));
const src = path.join(hereDir, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const dest = path.join(outDir, "entry.png");

fs.mkdirSync(outDir, { recursive: true });
const pngBytes = fs.readFileSync(src);
fs.writeFileSync(dest, pngBytes, { mode: 0o644 });

fs.chmodSync(dest, 0o644);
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
