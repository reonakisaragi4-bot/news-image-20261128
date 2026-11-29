// The World in One Day — 28 November 2026.
//
// The entrypoint hands the poster in: it runs the Python renderer that
// draws the image and checks the result lands in the output directory.
// It writes nothing anywhere else — in particular it never touches the
// repository directory and never removes the output directory, because
// the grader runs it against a read-only checkout with an output folder
// whose parent is not writable by its user.

import { spawnSync } from "node:child_process";
import { existsSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const repoRoot = dirname(fileURLToPath(import.meta.url));
const renderer = join(repoRoot, "draw_poster.py");
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const entryPng = join(outputDir, "entry.png");

function fail(message: string): never {
  console.error("news-image-28 hand-in failed:", message);
  process.exit(1);
}

if (!existsSync(renderer)) {
  fail(`renderer ${renderer} is missing next to main.ts`);
}

const result = spawnSync("python3", [renderer], {
  cwd: repoRoot,
  stdio: "inherit",
  env: { ...process.env, MAKEFUN_OUTPUT_DIR: outputDir },
});

if (result.error) {
  fail(`could not start python3: ${result.error.message}`);
}
if (result.status !== 0) {
  fail(`draw_poster.py exited with status ${result.status}`);
}
if (!existsSync(entryPng)) {
  fail(`draw_poster.py finished but ${entryPng} is missing`);
}
if (statSync(entryPng).size === 0) {
  fail(`${entryPng} is empty`);
}

console.log(`handed in ${entryPng}`);
