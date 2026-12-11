#!/usr/bin/env python3
"""make.fun competition: u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc
This script writes the entry line to /output/entry.txt for the make.fun bounty.
"""
import os
import sys

ENTRY_LINE = "When the first error hits, read to the last line before touching anything; the fix usually hides after the stack trace."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")
    # Guard: raise if ENTRY_LINE is not a single line within the real limit range
    if not (1 <= len(ENTRY_LINE) <= 120):
        raise ValueError(f"ENTRY_LINE must be 1-120 characters, got {len(ENTRY_LINE)}")
    # Verify it's a single line (no embedded newlines)
    if "\n" in ENTRY_LINE:
        raise ValueError("ENTRY_LINE must not contain embedded newlines")
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()