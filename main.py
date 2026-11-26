#!/usr/bin/env python3
"""One Line to Your Younger Self -- make.fun entry.

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt, the file the
sealed gate reads: UTF-8 text of 1 to 200 characters, not only
whitespace, one line, one sentence, in English.

Stdlib only; fully deterministic: the line is a fixed constant, so
every run writes byte-identical output.
"""

import os
import sys

# The line, written for this bounty: spoken straight to the younger
# self, no explanation, no second sentence. A small lived detail
# (saying sorry for laughing too loud), a turn (the room was always
# big enough), and a sting that is warm rather than sentimental.
LINE = (
    "Stop saying sorry for laughing too loud \u2014 the room was always "
    "big enough, and the people who matter never flinched."
)

MAX_CHARS = 200


def validate(line: str) -> None:
    """Enforce the gate: 1-200 chars, not only whitespace, one line."""
    if not line or not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    self_test = "--self-test" in argv
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    if self_test:
        with open(path, "rb") as fh:
            round_tripped = fh.read()
        assert round_tripped == data, "output is not byte-identical"
        # Re-validate exactly what was written, as the gate will see it.
        validate(round_tripped.decode("utf-8"))
        print(f"self-test ok: {len(LINE)} chars -> {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
