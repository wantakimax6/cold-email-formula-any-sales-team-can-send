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


def placeholders(text):
    """Return every [fill-in] blank, rejecting malformed brackets.

    A rep copy-pastes this template, so a stray, nested, empty, or
    multi-line bracket would ship as a visible defect. Scan by hand
    instead of counting brackets: counts alone accept "][", "[a[b]]",
    and "[ ]", none of which is a usable blank.
    """
    found = []
    index = 0
    while index < len(text):
        char = text[index]
        if char == "]":
            raise ValueError(f"stray ']' at character {index}")
        if char != "[":
            index += 1
            continue
        end = text.find("]", index + 1)
        if end == -1:
            raise ValueError(f"unclosed '[' at character {index}")
        inner = text[index + 1 : end]
        if not inner.strip():
            raise ValueError(f"empty placeholder at character {index}")
        if inner != inner.strip():
            raise ValueError(f"placeholder has padded spaces: [{inner}]")
        if "[" in inner or "\n" in inner:
            raise ValueError(f"nested or multi-line placeholder: [{inner}]")
        found.append(inner)
        index = end + 1
    if not found:
        raise ValueError("template has no [placeholder] blanks to fill in")
    return found


def check_subjects(lines):
    """The first block is the header plus exactly four subject lines.

    Each variant must sit in its numbered slot (1-4, in order), stay
    within 60 characters so it survives a phone inbox, carry at least
    one fill-in blank, and differ from the other three -- four near
    copies would not be four real choices for the rep.
    """
    if not lines or lines[0] != "SUBJECT (pick one):":
        raise ValueError("entry must open with the subject header")
    subjects = lines[1:5]
    if len(subjects) != 4 or (len(lines) > 5 and lines[5] != ""):
        raise ValueError("subject block must be four lines, then a blank line")
    for number, line in enumerate(subjects, start=1):
        if not line.startswith(f"{number}. "):
            raise ValueError(f"subject {number} is missing or out of order: {line!r}")
        if len(line) > 60:
            raise ValueError(f"subject variant too long for a phone: {line!r}")
        if "[" not in line:
            raise ValueError(f"subject variant has no fill-in blank: {line!r}")
    bodies = [line[3:].strip().lower() for line in subjects]
    if len(set(bodies)) != 4:
        raise ValueError("subject variants must all be distinct")


def check(text):
    """Raise ValueError unless text passes the gate and is complete."""
    if not text.strip():
        raise ValueError("entry is empty or whitespace only")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    total = len(text) + 1  # trailing newline in the written file
    if not 1 <= total <= MAX_CHARS:
        raise ValueError(f"entry file would be {total} chars, gate is 1-{MAX_CHARS}")
    # Copy-paste hygiene: no tabs, double spaces, trailing spaces,
    # triple blank lines, angle-bracket blanks, or control characters
    # other than the newline -- each would show up in a sent email.
    if "\t" in text or "  " in text or "\n\n\n" in text:
        raise ValueError("entry has a tab, double space, or excess blank lines")
    if "<" in text or ">" in text:
        raise ValueError("entry mixes <angle> blanks with [bracket] blanks")
    if any(ord(char) < 32 and char != "\n" for char in text):
        raise ValueError("entry contains a control character")
    lines = text.splitlines()
    if any(line != line.rstrip() for line in lines):
        raise ValueError("entry has trailing spaces on a line")
    blanks = placeholders(text)
    # The personalization blanks must recur, not appear once and then
    # drift: the same [Name] and [pain] thread subject, body, P.S.,
    # and follow-up together.
    for recurring in ("Name", "pain"):
        if blanks.count(recurring) < 3:
            raise ValueError(f"[{recurring}] should recur through the template")
    positions = []
    for piece in REQUIRED_PIECES:
        if piece not in text:
            raise ValueError(f"missing required piece: {piece!r}")
        positions.append(text.index(piece))
    if positions != sorted(positions):
        raise ValueError("required pieces are out of order")
    # Exactly one of each moving part: a second CTA, P.S., or
    # follow-up would split the reader's one easy reply.
    for singleton in ('reply "send"', 'reply "later"', "P.S.", "FOLLOW-UP"):
        if text.count(singleton) != 1:
            raise ValueError(f"expected exactly one {singleton!r}")
    check_subjects(lines)
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry does not round-trip as UTF-8")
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
