#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off - entry program.

The line is one sentence in the employee's own voice: a self-review
that claims exceeds expectations in 11 of 10 categories, and the
manager circles the extra category as the only area for improvement.
The boast is the evidence against the speaker, and the punchline
lands in the final words.

The program is deterministic: it writes the same fixed line on every
run, with no input, no randomness, no clock and no network. The output
is exactly the line below, with no trailing newline, so the gate counts
137 characters: one sentence, 24 words, inside the 199-character cap.
Verified: two runs produce byte-identical /output/entry.txt,
sha256 b43ffad4e929f14861394a04a38254c9ba260df7e2785d1b12a142538fbaf240.
"""

import os

LINE = "My self-review said I exceeded expectations in 11 of 10 categories, and my manager circled the extra one as my only area for improvement."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
