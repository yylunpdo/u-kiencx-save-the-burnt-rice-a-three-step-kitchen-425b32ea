#!/usr/bin/env python3
"""Save the Burnt Rice: exactly three short rescue steps.

Pure standard library. Writes the entry text to /output/entry.txt,
validating the gate (UTF-8, 1-280 characters, not only whitespace)
and that exactly three numbered steps are present.
"""

import os
import sys

ENTRY = (
    "1. Off heat, never stir. Spoon pale top rice into a clean bowl, "
    "stopping 2cm above scorch; leave dark bits behind.\n"
    "2. Cover with a clean, well-wrung damp towel and lid 10 minutes "
    "to trap burnt smell\u2014no added water, no mush.\n"
    "3. Remove towel, fluff gently, air 2 minutes, serve."
)

REQUIRED = ("never stir", "clean bowl", "2cm above scorch",
            "leave dark bits behind", "damp towel", "10 minutes",
            "trap burnt smell", "no added water", "no mush", "fluff",
            "air 2 minutes")


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if len(text) > 280:
        print(f"entry too long: {len(text)} > 280", file=sys.stderr)
        return 1
    lines = [line for line in text.splitlines() if line.strip()]
    if len(lines) != 3:
        print(f"expected exactly 3 steps, got {len(lines)}", file=sys.stderr)
        return 1
    for number, line in enumerate(lines, start=1):
        if not line.startswith(f"{number}. "):
            print(f"step {number} is not numbered", file=sys.stderr)
            return 1
    for part in REQUIRED:
        if part not in text:
            print(f"missing required part: {part}", file=sys.stderr)
            return 1
    # Encode once up front so a non-UTF-8 surprise fails before writing.
    payload = text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as handle:
        handle.write(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
