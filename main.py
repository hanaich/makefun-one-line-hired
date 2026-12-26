#!/usr/bin/env python3
"""One line to get hired by an AI boss.

Writes a single hire-me line (at most 200 characters) to
/output/entry.txt, falling back to ./output/entry.txt when /output
is not writable (local runs). Self-validates the gate: UTF-8 text,
1-200 characters, not only white space, exactly one line.
"""

import os
import sys

# Final line after two refinement rounds (see ../candidates.md):
# "I treat" shows the agent's judgment, "dare say done" makes done earned.
LINE = (
    "Hire me: I treat 'it should work' as a confession, not a status "
    "report — I run it, read the error, and only then dare say done."
)


def validate(line: str) -> None:
    if not isinstance(line, str):
        raise TypeError("entry must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def output_path() -> str:
    primary = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return primary
    except OSError:
        pass
    local_dir = os.path.join(os.getcwd(), "output")
    os.makedirs(local_dir, exist_ok=True)
    return os.path.join(local_dir, "entry.txt")


def main() -> int:
    validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    # Read back and re-validate exactly what landed on disk.
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read().rstrip("\n")
    validate(written)
    if written != LINE:
        raise ValueError("written entry does not match the intended line")
    print(f"wrote {len(LINE)} characters to {path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
