#!/usr/bin/env python3
"""Battery at 12 Percent: write the one-line excuse to the entry file.

Stdlib only. The line is validated against the gate (1-140 chars,
not only whitespace) before anything is written.
"""

import os
import sys

LINE = (
    "I had 12% left, then you turned on my flashlight "
    "to look for the phone I live in. I quit."
)


def output_candidates():
    """Yield output paths in priority order.

    An explicit MAKEFUN_OUTPUT_DIR wins (local testing), then the
    grader's /output/entry.txt, then ./entry.txt as a last resort.
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield os.path.join(env_dir, "entry.txt")
    yield "/output/entry.txt"
    yield os.path.join(os.getcwd(), "entry.txt")


def main():
    line = LINE.strip()
    # Gate: 1-140 characters, not only whitespace, and a single line.
    if not (1 <= len(line) <= 140) or not line.strip() or "\n" in line:
        print(f"entry line fails gate: {len(line)} chars", file=sys.stderr)
        return 1
    last_error = None
    for path in output_candidates():
        try:
            parent = os.path.dirname(path)
            if parent and path != "/output/entry.txt":
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(line + "\n")
            print(f"wrote {len(line)} chars to {path}")
            return 0
        except OSError as error:
            last_error = error
            continue
    print(f"could not write entry: {last_error}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
