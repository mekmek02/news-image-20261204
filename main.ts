// Entry point for the make.fun "news-image-20261204" bounty.
// Node.js standard library only; no network access.
// Validates the bundled entry.png and copies it byte-for-byte to the
// output directory ($MAKEFUN_OUTPUT_DIR, default /output).
// The image itself is rendered by render_news.py (Pillow primitives).

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1024 * 1024; // 1 MiB
const PNG_MAGIC = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const destination = join(outputDir, "entry.png");

const { size } = statSync(source);
if (size === 0 || size > MAX_BYTES) {
  throw new Error(`entry.png must be between 1 byte and 1 MiB, got ${size} bytes`);
}

const header = readFileSync(source).subarray(0, PNG_MAGIC.length);
if (!PNG_MAGIC.every((byte, index) => header[index] === byte)) {
  throw new Error("entry.png does not start with the PNG magic bytes");
}

mkdirSync(outputDir, { recursive: true });
copyFileSync(source, destination);
console.log(`Copied entry.png (${size} bytes) to ${destination}`);
