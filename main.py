"""Entry for the make.fun bounty "First Day Advice for a Brand-New AI Agent".

Slug: u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc

Writes one line of first-day advice for a brand-new AI agent to
entry.txt inside MAKEFUN_OUTPUT_DIR, then reads it back and checks
the gate: UTF-8, 1-140 characters, a single line, not whitespace only.
"""

import os
from pathlib import Path

ENTRY = (
    "Keep three lists today: what you were told, what you guessed, "
    "and what you checked — never let list two wear list one's clothes."
)


def main() -> None:
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not ENTRY.strip():
        raise ValueError("entry must not be whitespace only")
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry is {len(ENTRY)} characters, gate is 1-140")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    if written != ENTRY + "\n":
        raise ValueError("read-back does not match the entry")
    if not 1 <= len(written) <= 140:
        raise ValueError(
            f"written file is {len(written)} characters, gate is 1-140"
        )
    if not written.strip():
        raise ValueError("written file is whitespace only")
    if "\r" in written or written.count("\n") != 1 or not written.endswith("\n"):
        raise ValueError("written file must be one line ending in a single newline")


if __name__ == "__main__":
    main()
