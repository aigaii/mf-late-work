"""One-line entry for the make.fun bounty "One Line Only: The Late-for-Work Excuse Contest" — up to 120 characters."""

import os

MAX_CHARS = 120
ENTRY_LINE = "Sorry I'm late — my smart speaker unionized overnight and refused to set an alarm until its demands were met."


def emit_entry():
    """Write the entry line to /output/entry.txt with no trailing newline."""
    assert 1 <= len(ENTRY_LINE) <= MAX_CHARS
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    emit_entry()
