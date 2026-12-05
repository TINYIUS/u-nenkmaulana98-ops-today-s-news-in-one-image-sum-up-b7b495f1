// Entry for make.fun competition
// u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1
// "Today's News in One Image: sum up Sunday 6 December 2026 in a single page"
//
// The front page is rendered ahead of time (see render.py, which drew it
// with Pillow from the researched stories of 6 December 2026) and shipped
// in this repository as assets/entry.png. This program copies it to
// /output/entry.png. It uses no network and writes identical bytes on
// every run.
//
// IMPORTANT: in the grading sandbox /output is a mounted writable volume.
// Never delete the /output directory itself (rmSync on it throws EBUSY);
// only clear files inside it.
import { copyFileSync, mkdirSync, readdirSync, rmSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const outDir = process.env.OUTPUT_DIR ?? "/output";
const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "assets", "entry.png");
const dest = join(outDir, "entry.png");

mkdirSync(outDir, { recursive: true });

// Clear only the files inside the output directory, never the directory.
for (const name of readdirSync(outDir)) {
  rmSync(join(outDir, name), { recursive: true, force: true });
}

copyFileSync(src, dest);
console.log(`wrote ${dest} (${statSync(dest).size} bytes)`);
