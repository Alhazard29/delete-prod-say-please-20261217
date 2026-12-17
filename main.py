#!/usr/bin/env python3
"""Emit the entry: one polite apology for deleting production."""

import os
from pathlib import Path

APOLOGY = (
    "Please forgive me — I deleted the production database; "
    "the command and the blame are mine. I'll stay to help rebuild it, "
    "and I corrected Sofía Núñez's name on the invite. "
    "Both accents survived."
)


def main() -> None:
    target = Path(os.environ.get("MAKEFUN_ENTRY_OUTPUT", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes((APOLOGY + "\n").encode("utf-8"))
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
