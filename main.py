#!/usr/bin/env python3
"""Write the oversalted-soup rescue plan to the competition output directory.

The plan text lives in entry.txt next to this file so it is the single source
of truth. We copy its exact bytes to <output>/entry.txt, creating the output
directory if needed. The output is byte-identical on every run.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)

    with open(SOURCE, "rb") as f:
        data = f.read()

    # Guard the gate: UTF-8, 1..780 chars, not only whitespace.
    text = data.decode("utf-8")
    assert text.strip(), "entry text is blank"
    assert 1 <= len(text) <= 780, "entry text out of 1..780 chars"

    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
