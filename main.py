#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line.

Writes one commit message, the kind an AI agent leaves after a refactor
nobody asked for at 3 a.m., to /output/entry.txt.
"""

LINE = (
    "refactor: I have simplified the entire codebase at 3 a.m. by removing "
    "the parts nobody understood, which turned out to be most of it"
)


def main() -> None:
    # The gate allows 1 to 160 characters, not only whitespace: fail loudly
    # instead of writing an entry the judge would never see.
    if not 1 <= len(LINE) <= 160 or not LINE.strip():
        raise ValueError(f"entry line is {len(LINE)} chars, outside 1-160")
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
