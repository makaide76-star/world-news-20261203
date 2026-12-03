#!/usr/bin/env python3
"""Deliver the 3 December 2026 front page for news-image-20261203.

The picture itself was drawn at build time and ships in this repo as
assets/entry.png.  All this program does is place an exact copy of it
where the grader looks for the entry, then prove the copy is exact.
It only uses the Python standard library, so it runs as-is in the
grader's bare container, with no network and nothing to install.

Where the copy goes, first match wins:
  * $MAKEFUN_OUTPUT_DIR -- the directory the grader provides;
  * $ENTRY_OUTPUT_DIR  -- a fallback for local test runs;
  * the assets directory itself when neither variable is set.

After writing, the program hashes both files with SHA-256 and refuses
to exit quietly unless the two digests are identical, and it leaves
the delivered file world-readable (mode 0644) so the grader can read
it as a different user.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SHIPPED = os.path.join(HERE, "assets", "entry.png")
NAME = "entry.png"
READABLE = 0o644


def _digest(path):
    """SHA-256 hex digest of a file, read in 64 KiB blocks."""
    hasher = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            block = handle.read(65536)
            if not block:
                break
            hasher.update(block)
    return hasher.hexdigest()


def _output_folder():
    """First set output variable wins; otherwise stay beside the source."""
    for key in ("MAKEFUN_OUTPUT_DIR", "ENTRY_OUTPUT_DIR"):
        value = os.environ.get(key, "").strip()
        if value:
            return value
    return os.path.dirname(SHIPPED)


def place_entry():
    """Copy the shipped front page to its destination and check it."""
    folder = _output_folder()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, NAME)

    if os.path.abspath(target) != os.path.abspath(SHIPPED):
        shutil.copyfile(SHIPPED, target)

    source_hash = _digest(SHIPPED)
    target_hash = _digest(target)
    if source_hash != target_hash:
        raise SystemExit(
            "entry.png mismatch after copy: "
            f"source {source_hash} != output {target_hash}"
        )

    os.chmod(target, READABLE)
    return target, source_hash


def run():
    target, digest = place_entry()
    print(f"entry.png delivered to {target} (sha256 {digest})")
    return 0


if __name__ == "__main__":
    sys.exit(run())
