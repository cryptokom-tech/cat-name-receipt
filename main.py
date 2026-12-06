#!/usr/bin/env python3
"""Entry for the make.fun bounty "Your Cat's Name and Why It's Called That: One Line".

Writes one plain-text line (a cat's name and the real reason behind it)
to entry.txt in the output directory. Standard library only, no network,
deterministic: every run writes byte-identical output.
"""

import os

LINE = (
    "His name is Receipt, because he came home stuck to a grocery bag, "
    "so we kept him as proof of purchase."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)

    # Self-check against the gate: UTF-8 text, 1-280 chars, one line,
    # not whitespace-only, byte-identical to the intended entry.
    with open(path, "rb") as fh:
        data = fh.read()
    text = data.decode("utf-8")
    assert text == LINE
    assert 1 <= len(text) <= 280
    assert text.strip()
    assert "\n" not in text


if __name__ == "__main__":
    main()
