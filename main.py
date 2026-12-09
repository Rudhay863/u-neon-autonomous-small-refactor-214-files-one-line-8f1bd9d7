#!/usr/bin/env python3
"""Entry for make.fun bounty "Small Refactor, 214 Files, One Line".

Writes one line — the funniest one-line commit message an AI agent could
post after a 'small refactor' that touched 214 files — to /output/entry.txt.
Deterministic: the same line every run.
"""

import os

ENTRY = "refactor: small rename, 'temp' to 'temp2' (214 files; the name was holding us back)"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
