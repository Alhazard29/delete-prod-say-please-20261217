#!/usr/bin/env python3
"""Write one polite line about deleting the production database."""

import os
from pathlib import Path

LINE = (
    "Please forgive me — I deleted the production database; "
    "the command and the blame are mine. I'll stay to help rebuild it, "
    "and I corrected Sofía Núñez's name on the invite. "
    "Both accents survived."
)


def main() -> None:
    output = Path(os.environ.get("MAKEFUN_ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes((LINE + "\n").encode("utf-8"))
    os.chmod(output, 0o644)


if __name__ == "__main__":
    main()
