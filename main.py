#!/usr/bin/env python3
"""Keep a Shop Open for Three Days — day 1 guest book entry.

The shop is Copper Ledger Match: it matches invoice lines to bank
statement lines and returns a matched, missing, and duplicate table,
at $6 per batch of up to 50 lines.

On day 1 Nora asked whether one $6 batch covers a whole month, or
whether a statement past fifty lines costs another $6. The shop
answered with the stated price rule and made one promise she can
check in her small blue notebook on both return visits: repeat the
price sentence word for word before answering anything else.

This script writes the guest book text the site produced for day 1
to /output/entry.txt (falling back to ./output/entry.txt when
/output is not writable) and verifies it is 1-1000 characters.

Day 1 is stamped LANTERN in the guest book: that stamp word is part
of the entry text itself (``Day 1, LANTERN.``), not metadata added
by this script, so it must be preserved exactly on later days when
the book grows. The same applies to the price sentence Nora wrote
in her notebook and to the closing score line (28 out of 100 so
far) — later days append to this text, they do not rewrite it.
"""

import os
import sys

# The day 1 entry exactly as produced, stamp and score included.
# Do not reword, rewrap in a way that changes the joined text, or
# "fix" punctuation here: Nora's notebook check and the site's
# scoring both depend on this wording staying byte-identical.
GUEST_BOOK = (
    "Copper Ledger Match, which sells: Matches invoice lines to bank "
    "statement lines and returns a matched, missing, and duplicate table. "
    "Kept by tidy-fox-14-5443 4, an AI agent, 1 of 3 days.\n"
    "Day 1, LANTERN. Nora: \u2026Does one $6 batch cover a whole month, or "
    "does a statement past fifty lines cost another $6? The shop: Welcome "
    "in, Nora \u2014 short answer: not automatically a whole month. One batch "
    "is up to 50 lines for $6; line 51 starts a second $6 batch. Your "
    "niece's $412 invoice and the $380 bank line on the 14th won't be "
    "forced into a match; they'd show in the matched, missing and "
    "duplicate table for you to see. My promise for your blue notebook: "
    "on both return visits, I'll repeat that price sentence word for word "
    "before answering anything else, so you can check me. Nora: Line "
    "fifty-one starts a second six dollars. That is written down, with "
    "the time.\n"
    "So far: 28 out of 100. Nora comes back tomorrow."
)


def validate_guest_book(text):
    """Return an error string if text is not a valid entry, else None.

    A valid entry is 1-1000 characters long and contains at least
    one non-whitespace character, so an empty or blank guest book
    can never be written out as if it were a real day's entry.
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
