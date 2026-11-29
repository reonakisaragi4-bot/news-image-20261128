// Hand-in driver for "The World in One Day — 28 November 2026".
//
// This file does no drawing. The finished 1024x1024 poster is already
// rendered and stored beside it in this repository, so this driver just
// puts a byte-for-byte copy of that image in the grader's output
// directory. The Python renderer that produced the poster stays in the
// repository as the record of how it was made, but nothing here runs it:
// the grader installs nothing, and Pillow is not standard library.
//
// Node 22, standard library only. No network, no clock, no randomness:
// the same repository always produces the same poster bytes, so the
// grader's two runs agree with each other.

import { copyFileSync, existsSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

// The directory this file lives in is the repository root — in the grader
// that is the read-only /bot checkout, locally it is the working copy.
const repoDir = dirname(fileURLToPath(import.meta.url));

// Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output.
const destination = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

// Fail fast with a clear message when the poster is missing, instead
// of copying nothing and letting the grader read an absent file.
const poster = join(repoDir, "entry.png");
if (!existsSync(poster)) {
  console.error(`poster image not found: ${poster}`);
  process.exit(1);
}

// The poster is already rendered, so the only job left is to place a
// byte-for-byte copy of it in the output directory the grader checks.
// The directory is created when missing and never removed.
mkdirSync(destination, { recursive: true });
copyFileSync(poster, join(destination, "entry.png"));
