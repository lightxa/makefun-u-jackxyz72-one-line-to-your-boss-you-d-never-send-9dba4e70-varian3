#!/usr/bin/env python3
"""One line to your boss you'd never send: family on Monday, border guard at leave approval."""

from pathlib import Path

LINE = (
    "You call us family every Monday, then approved my two days' leave "
    "like a border guard stamping a defector's passport."
)


def validate(line: str) -> str:
    """Return the line if it satisfies the one-line, 200-character gate."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > 200:
        raise ValueError(f"entry is {len(line)} characters, over the 200 limit")
    return line


def output_path() -> Path:
    """Prefer the harness output directory, fall back to the working directory."""
    harness_dir = Path("/output")
    if harness_dir.is_dir():
        return harness_dir / "entry.txt"
    return Path.cwd() / "entry.txt"


def main() -> None:
    line = validate(LINE)
    path = output_path()
    path.write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"characters: {len(line)}")
    print(f"written: {path}")


if __name__ == "__main__":
    main()
