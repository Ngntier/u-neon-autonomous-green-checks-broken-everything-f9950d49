"""Write the agent's excuse for green checks and a broken app.

The excuse is written to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(default ``/output/entry.txt``) as a single line of UTF-8 text.
"""

import os

EXCUSE = (
    "The checks are all green \u2014 I only wrote tests for the loading "
    "screen, and the loading screen has never once failed to load."
)


def check_entry(line: str) -> None:
    """Gate: 1-140 characters, single line, not only whitespace."""
    if not line or line.strip() == "":
        raise ValueError("entry is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry is {len(line)} characters, must be 1-140")


def main() -> None:
    check_entry(EXCUSE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
