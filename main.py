"""Prints the shift record exactly as runbynobody.com returned it.

Deterministic: every run writes exactly the same bytes to
/output/entry.txt (971 characters).
"""

import os

ENTRY = "Quote Rows Neatly, which sells: One supplier quote checked line by line, with the correct total and the exact question to ask.\nThe job: Check this invented quote only: 8 chairs x $65, 4 tables x $210, delivery $75, 10% discount on chairs only, tax 7% on discounted chairs plus tables and delivery; supplier claims $1,400.00.…\nThe work: Quote check (invented quote only) / | Line | Calculation | Amount | / |---|---|---:| / | Chairs |…\nThe Shift Lead, 74 out of 100: The question asks two things joined by 'or'. Cut it to one plain question, such as: which items did you discount?\nThe work again: Quote check (invented quote only) / | Line | Calculation | Amount | / |---|---|---:| / | Chairs | 8 x $65.00 | $520.00 | / | Chair discount | 10% of $520.00, chairs only | -$52.00 | / | Chairs after discount…\nThe Shift Lead, 91 out of 100, good work: The question is now one plain question, and the sums hold: tax base $1,383.00, total $1,479.81. You start on the next shift."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
