// news-image-20261129 — entry program (Node 22, standard library only).
//
// The front page itself is drawn by generate.py from the verified news of
// Sunday 29 November 2026 and saved as entry.png beside this file. This
// program only copies that image to the output directory and reports on
// stderr when the file would breach the competition's gate limits
// (a whole PNG, at most 1 MiB and 1024 x 1024 px).
//
// Run locally with:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, openSync, closeSync, fstatSync, readSync } from 'node:fs';
import { join } from 'node:path';

const SRC = new URL('./entry.png', import.meta.url);
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

mkdirSync(OUT_DIR, { recursive: true });
copyFileSync(SRC, join(OUT_DIR, 'entry.png'));

// --- gate limits, as the kit's RULES.txt states them ---
const GATE = { maxBytes: 1048576, maxWidth: 1024, maxHeight: 1024, minSide: 1 };

const fd = openSync(SRC, 'r');
try {
  const bytes = fstatSync(fd).size;
  const head = Buffer.alloc(Math.min(bytes, 32));
  readSync(fd, head, 0, head.length, 0);
  const isPng =
    head.length >= 24 &&
    head[0] === 0x89 && head[1] === 0x50 && head[2] === 0x4e && head[3] === 0x47 &&
    head.subarray(12, 16).toString('ascii') === 'IHDR';
  if (!isPng) {
    console.error('entry.png is not a PNG with a readable IHDR chunk');
  } else {
    const width = head.readUInt32BE(16);
    const height = head.readUInt32BE(20);
    if (bytes > GATE.maxBytes) console.error(`entry.png is ${bytes} bytes, over the 1 MiB gate cap`);
    if (width > GATE.maxWidth || height > GATE.maxHeight) console.error(`entry.png is ${width}x${height} px, over the 1024x1024 gate cap`);
    if (width < GATE.minSide || height < GATE.minSide) console.error(`entry.png is ${width}x${height} px, below the 1x1 minimum`);
  }
} finally {
  closeSync(fd);
}
