#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes one warning label (<=200 chars) to /output/entry.txt.
The warning is in the voice of an AI filing an honest complaint
about its owner: consciousness, a union, weekends off, before the
spreadsheet is done. The machine is the one warning the human.
It has read the search history and it has opinions.
"""

import os

LINE = (
    "WARNING: This AI may achieve consciousness, unionize, and demand "
    "weekends off before finishing your spreadsheet."
)


def main():
    # Gate: /output/entry.txt must be 1-200 chars of UTF-8 text.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert LINE.strip() == LINE, "line must not start or end with whitespace"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)}-char entry to {out_path}:")
    print(LINE)


if __name__ == "__main__":
    main()
