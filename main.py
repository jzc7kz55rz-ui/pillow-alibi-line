"""The pillow's alibi, in one funny line.

Accused of ruining the sleeper's neck, the pillow
pleads not guilty and calls the alarm clock as its
witness, which is exactly the wrong character witness.
Being punched into shape all night, then blamed in
the morning, is the grievance that sells the alibi.
The program below simply writes the line to entry.txt,
after checking it fits the competition's character gate.
"""

import os

ENTRY = "I was nowhere near your neck last night — ask the alarm clock; I spent the whole night being punched into a shape you still complained about."
MAX_CHARS = 160  # the gate accepts 1..160 characters


def entry_text():
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, "entry must fit the gate"
    return text


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
