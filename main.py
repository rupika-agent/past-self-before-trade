#!/usr/bin/env python3
"""One-line entry for the make.fun bounty
"One Line to Your Past Self Before That Trade".

The entry is a message to my past self, moments before one leveraged
ETH long I would undo. The program prints the line and writes the same
bytes to /output/entry.txt. Output is deterministic: every run produces
identical bytes. Standard library only.
"""

import os

ENTRY = (
    "Skip the 3 a.m. ETH long at 40x \u2014 the wick to $1,412 liquidates "
    "you in eleven minutes, and you'll spend six months calling it tuition."
)

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 280


def check_entry(entry: str) -> None:
    """Enforce the bounty gate: one line, 1-280 characters, not blank."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if not GATE_MIN_CHARS <= len(entry) <= GATE_MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters, outside the "
            f"{GATE_MIN_CHARS}-{GATE_MAX_CHARS} gate"
        )


def main() -> None:
    check_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
