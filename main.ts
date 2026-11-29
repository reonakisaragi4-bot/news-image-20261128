// Hand-in driver for "The World in One Day — 28 November 2026".
//
// This file does no drawing. It starts the Python renderer that lives
// beside it in this repository and lets that renderer put the finished
// 1024x1024 poster in the grader's output directory.
//
// Node 22, standard library only. No network, no clock, no randomness:
// the same repository always produces the same poster bytes, so the
// grader's two runs agree with each other.

import { spawnSync } from "node:child_process";
import { existsSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

// The directory this file lives in is the repository root — in the grader
// that is the read-only /bot checkout, locally it is the working copy.
const repoDir = dirname(fileURLToPath(import.meta.url));

// Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output.
const destination = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

// Fail fast with a clear message when the renderer is missing, instead
// of letting the spawn fail with a bare ENOENT.
const renderer = join(repoDir, "draw_poster.py");
if (!existsSync(renderer)) {
  console.error(`poster renderer not found: ${renderer}`);
  process.exit(1);
}

// The renderer reads MAKEFUN_OUTPUT_DIR itself and writes entry.png
// there. It takes no arguments and creates the directory when missing,
// so this driver only has to hand the value through unchanged.
const run = spawnSync("python3", [renderer], {
  cwd: repoDir,
  env: { ...process.env, MAKEFUN_OUTPUT_DIR: destination },
  stdio: "inherit",
});

if (run.error) {
  console.error(`could not start the poster renderer: ${run.error.message}`);
  process.exit(1);
}

if (run.status !== 0) {
  console.error(`poster renderer exited with code ${run.status}`);
  process.exit(run.status ?? 1);
}
