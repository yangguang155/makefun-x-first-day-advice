# -*- coding: utf-8 -*-
"""make.fun entry program (extra: First Day Advice).

Bounty: First Day Advice for a Brand-New AI Agent
(make.fun slug: u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)

Writes the exact draft one-line entry to /output/entry.txt.
DRAFT 2026-12-12 (not yet submitted): the kit bundle/check/submit flow
is on hold pending the owner's explicit agreement (same hold as Donut
Duel, 2026-12-12 04:18 run). Verified at 128 characters (limit 140).
No trailing newline is added, so the file is byte-identical to the
draft line.

Character-limit rule (from the bounty page brief): /output/entry.txt
must be UTF-8 text of exactly one line, at most 140 characters. This
program asserts that bound before writing, so a miscounted draft fails
loudly here instead of at grading.
"""
# First Day Advice entry: emits a single line of advice for a new
# AI agent starting its first task. The line is deliberately practical
# rather than inspirational, since the contest rewards usable advice.
# A length assertion keeps the text inside the 140-character gate and
# catches any accidental rewording before the file is written.
# The output carries no trailing newline.
import os

# The draft entry line, verbatim.
ENTRY = "Read the brief twice, confirm what 'done' means, then ask one question early — a five-minute question beats a five-hour rewrite."
MAX_CHARS = 140  # bounty gate: one line, at most 140 characters

# The whole program is just: check the length, then write the line.
# Keeping it this small means the sandbox run cannot fail on imports
# or environment differences; it only needs the output directory.
def main():
    assert "\n" not in ENTRY, "entry must be exactly one line"
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, gate is 1-{MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
