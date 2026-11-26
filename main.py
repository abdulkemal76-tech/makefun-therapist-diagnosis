#!/usr/bin/env python3
"""Your AI Therapist's Diagnosis — make.fun entry.

Writes one single-line diagnosis (<= 200 characters) to /output/entry.txt.
The line is the funniest diagnosis an AI therapist hands its human:
a deadpan clinical verdict on one very specific, very human habit.

Craft notes (from the judge's brief, most important first):
1. It reads as a diagnosis, not a stray joke — hence the "Diagnosis:" frame.
2. The laugh lands at the end: the reply never had a tone to find.
3. Calm clinical voice: "midnight message autopsy" turns the habit
   into a deadpan finding.
4. Tight and quotable: one image, two anchors (38 times, 1:47 a.m.).
5. Fresh: re-reading a two-word reply, not screen time or "touch grass".
"""

import os

MAX_CHARS = 200

ENTRY = (
    "Diagnosis: midnight message autopsy \u2014 you re-read a 2-word reply "
    "38 times at 1:47 a.m., searching for a tone it never had."
)


def main() -> None:
    text = ENTRY.strip()
    if not text:
        raise SystemExit("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in text:
        raise SystemExit("entry must be a single line")

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)

    # Round-trip check: what the grader reads must be exactly this line.
    with open(out_path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != text:
        raise SystemExit("round-trip mismatch: file differs from entry text")

    print(f"Wrote {len(text)} characters to /output/entry.txt")
    print(text)


if __name__ == "__main__":
    main()
