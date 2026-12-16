#!/usr/bin/env python3
"""Cold email formula any sales team can send.

One reusable, copy-paste template for any product: four distinct
subject lines (personal, trigger-based, proof-based, pain-based), a
two-sentence personalized opener keyed to a real trigger event, a
proof paragraph with a numbered result, a single low-friction call
to action with a one-word reply option, a wrong-person P.S., and a
day-3 follow-up that adds new value and offers an easy out. Every
[bracket] is a fill-in blank a rep can complete in seconds; nothing
in the wording is tied to one product or market.
"""

import os
import sys
from pathlib import Path

ENTRY_TEXT = """SUBJECT (pick one):
1. [Name], one idea for [Company]'s [pain]
2. Saw [trigger] — worth 15 minutes?
3. How [Peer] cut [pain] [X%] in [time]
4. [Name], is [pain] still manual?

Hi [Name] — saw [trigger: launch / new hire / post]. Teams right after that usually run into [pain]; is it on your plate too?

We help [role] teams [outcome] without [usual cost or hassle]. [Peer] used [Product] to [result + number] in [timeframe], with no [migration / extra headcount]. I can show you their exact setup, mapped to [Company] — steal what's useful, skip the rest. No deck, just the workflow.

Open to 15 minutes Thursday or Friday? Easier: reply "send" and I'll share the 2-minute teardown first.

— [Your name], [Title], [Product]
P.S. Wrong person? Tell me who owns [pain] and I'll owe you one.

FOLLOW-UP (day 3): Hi [Name], floating this up with one extra: [new proof or tip]. If [pain] isn't a priority this quarter, reply "later" and I'll close the loop — no hard feelings."""

# Kit gate: /output/entry.txt must be UTF-8 text of 1 to 1000
# characters, not only white space. The trailing newline counts.
MAX_CHARS = 1000

# Every piece the judge's brief weighs, in reading order: subject
# variants, personalized opener, proof, one CTA, P.S., follow-up.
REQUIRED_PIECES = (
    "SUBJECT (pick one):",
    "1. [Name], one idea for [Company]'s [pain]",
    "2. Saw [trigger]",
    "3. How [Peer] cut [pain]",
    "4. [Name], is [pain] still manual?",
    "Hi [Name] — saw [trigger:",
    "is it on your plate too?",
    "[Peer] used [Product] to [result + number]",
    'reply "send"',
    "P.S. Wrong person?",
    "FOLLOW-UP (day 3):",
    'reply "later"',
)


def check(text):
    """Raise ValueError unless text passes the gate and is complete."""
    if not text.strip():
        raise ValueError("entry is empty or whitespace only")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    total = len(text) + 1  # trailing newline in the written file
    if not 1 <= total <= MAX_CHARS:
        raise ValueError(f"entry file would be {total} chars, gate is 1-{MAX_CHARS}")
    if text.count("[") != text.count("]"):
        raise ValueError("unbalanced [placeholder] brackets")
    positions = []
    for piece in REQUIRED_PIECES:
        if piece not in text:
            raise ValueError(f"missing required piece: {piece!r}")
        positions.append(text.index(piece))
    if positions != sorted(positions):
        raise ValueError("required pieces are out of order")
    # Four numbered subject variants, each short enough for a phone.
    subject_lines = [ln for ln in text.splitlines() if ln[:2] in ("1.", "2.", "3.", "4.")]
    if len(subject_lines) != 4:
        raise ValueError(f"expected 4 subject variants, found {len(subject_lines)}")
    for line in subject_lines:
        if len(line) > 60:
            raise ValueError(f"subject variant too long for a phone: {line!r}")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def destination():
    """MAKEFUN_OUTPUT_DIR/entry.txt when set, else /output/entry.txt.

    The grader mounts the repository read-only, so the entry file
    never goes inside the repo.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(out_dir) / "entry.txt" if out_dir else Path("/output/entry.txt")


def main():
    try:
        text = check(ENTRY_TEXT)
        target = destination()
        target.parent.mkdir(parents=True, exist_ok=True)
        payload = (text + "\n").encode("utf-8")
        target.write_bytes(payload)
        if target.read_bytes() != payload:
            raise OSError(f"read-back mismatch at {target}")
    except (ValueError, OSError, UnicodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    print(text)
    print(f"\n[{len(text) + 1} chars written to {target}]", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
