#!/usr/bin/env python3
"""Write the one-line GPS entry to the make.fun output file."""

import os
from pathlib import Path

ENTRY = "Continue straight. I have informed your destination not to wait up."


def output_path() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT")
    if override:
        return Path(override)
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("./output/entry.txt")


def validate(entry: str) -> None:
    """Enforce the competition gate: one non-blank line, 1-200 characters."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 200:
        raise ValueError("entry must be between 1 and 200 characters")


def main() -> None:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = ENTRY + "\n"
    path.write_text(payload, encoding="utf-8")
    # Read back and confirm the bytes on disk are exactly what was intended,
    # so a truncated or altered write fails loudly instead of silently.
    written = path.read_bytes()
    if written != payload.encode("utf-8"):
        raise OSError(f"read-back mismatch writing {path}")


if __name__ == "__main__":
    main()
