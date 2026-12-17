"""The Funniest 2030 Prediction in One Line.

Gate (from RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 160
characters, not only white space. The judge wants one funny, realistic
prediction about the world in 2030, wholesome enough for all ages: a slice
of ordinary life a reasonable person could imagine reading as a headline.
"""

import os
import sys

MAX_CHARS = 160


def build_prediction() -> str:
    """Assemble the forecast: the marvel, the fix, the part that never changes."""
    year = "In 2030,"
    marvel = "grandma's video call will auto-translate 12 languages"
    fix = "and remove the ceiling-fan view,"
    punchline = "yet still begin with \"Can you hear me?\""
    return " ".join([year, marvel, fix, punchline])


def validate(line: str) -> None:
    """Refuse to ship anything the sealed gate would reject."""
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate allows 1-{MAX_CHARS}")
    if "2030" not in line:
        raise ValueError("the prediction must be about 2030")


def main() -> int:
    line = build_prediction()
    validate(line)
    payload = line.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as handle:
        handle.write(payload)

    with open(out_path, "rb") as handle:
        written = handle.read()
    if written != payload:
        raise RuntimeError("read-back mismatch: entry.txt is not byte-for-byte")
    written.decode("utf-8")  # gate requires UTF-8 text

    print(line)
    print(f"chars={len(line)} words={len(line.split())} bytes={len(payload)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
