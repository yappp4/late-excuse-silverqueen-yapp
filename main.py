# SPDX-License-Identifier: MIT
"""Write one short excuse for being late to entry.txt in the output dir."""

import os

LINE = (
    "Sorry, 11 minutes late \u2014 the student driver ahead of me needed "
    "two attempts at one parallel park, and I had front-row seats to both."
)


def output_dir() -> str:
    """Resolve where entry.txt goes without trusting the working directory."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return configured
    if os.path.isdir("/output"):
        return "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output")


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
