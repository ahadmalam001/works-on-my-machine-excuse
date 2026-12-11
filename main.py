#!/usr/bin/env python3
"""It works on my machine: the one-line excuse, explained.

Every developer has said it. Fewer admit why it is true: the
local machine is a museum of accidents — old passwords, odd
timezones, and users who have not yet clicked twice.
"""

import os
from pathlib import Path

# The excuse with its causes attached, inside the 200 cap.
EXCUSE_LINE = (
    "It works on my machine because my machine is the only one "
    "where the database password is still 'hunter2', the timezone "
    "is UTC+7, and nobody has clicked twice yet."
)


def output_path() -> Path:
    """The grader reads /output/entry.txt; MAKEFUN_OUTPUT_DIR
    redirects it for local runs."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    # If this file ever fails to write, it will be because
    # the output folder differs, proving the line's point.
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    # Works here. Shipping it anyway, as tradition demands.
    target.write_text(EXCUSE_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
