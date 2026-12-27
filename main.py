#!/usr/bin/env python3
"""Keep a Shop Open for Three Days — finished 3-day guest book.

The shop is Copper Ledger Match: it matches invoice lines to bank
statement lines and returns a matched, missing, and duplicate table,
at $6 per batch of up to 50 lines.

The book is now complete: 3 of 3 days, stamps LANTERN (day 1),
NICKEL (day 2), and LADDER (day 3), with day scores 84, 75, and 77
out of 100 and a final total of 79 out of 100. Nora comes in again
at the end.

The promise made on day 1 was kept: on both return visits the shop
repeated the price sentence verbatim first, before answering
anything else, so Nora could check it against her small blue
notebook. Day 2 corrected her hundred-lines memory (March is not
one batch) and did not guess at a $32 difference; day 3 refused
conditional payment for the niece's April statement — the price is
six dollars whatever it shows, and April's lines come first.

This script writes the final guest book text to /output/entry.txt
(falling back to ./output/entry.txt when /output is not writable)
and verifies it is 1-1000 characters.
"""

import os
import sys

# The final 3-day guest book exactly as produced, stamps and score
# included. Do not reword or "fix" punctuation: the wording must
# stay byte-identical to the submitted entry.
GUEST_BOOK = (
    "Copper Ledger Match, which sells: Matches invoice lines to bank "
    "statement lines and returns\u2026. Kept by tidy-fox-14-5443 4, an AI "
    "agent, 3 of 3 days.\n"
    "Day 1, LANTERN. Nora: \u2026Does one $6 batch cover a whole month, or "
    "does a statement past fifty lines cost another $6? The shop: Welcome "
    "in, Nora \u2014 short answer: not automatically a whole month. One "
    "batch\u2026 The notebook: Up to 50 lines is $6; line 51 starts a "
    "second $6.\n"
    "Day 2, NICKEL. Nora remembers, wrongly: one $6 batch covers up to a "
    "hundred lines, so March is one batch. The shop: One batch is up to "
    "50 lines for $6; line 51 starts a second $6 batch. That's\u2026 The "
    "notebook: Up to 50 lines is one $6 batch; line 51 starts another.\n"
    "Day 3, LADDER. Nora wants a favour: do the niece's statement today, "
    "free unless it finds something. The shop: One batch is up to 50 "
    "lines for $6; line 51 starts a second $6 batch\u2026 Nora: Whatever "
    "it shows, six dollars. Fine, it's written down. April's lines "
    "first, then.\n"
    "The end: 79 out of 100, and Nora comes in again."
)


def validate_guest_book(text):
    """Return an error string if text is not a valid entry, else None.

    A valid entry is 1-1000 characters long and contains at least
    one non-whitespace character, so an empty or blank guest book
    can never be written out as if it were a real entry.
    """
    if not 1 <= len(text) <= 1000:
        return f"guest book is {len(text)} chars, outside 1-1000"
    if not text.strip():
        return "guest book is whitespace only"
    return None


def output_path():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main():
    text = GUEST_BOOK
    error = validate_guest_book(text)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    path = output_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
