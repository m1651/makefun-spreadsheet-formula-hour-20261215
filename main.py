import os

TEXT = """One-cell live pivot (Google Sheets), paste in E1:
=QUERY(A2:C,"select A,sum(C) where A is not null group by A order by sum(C) desc label A 'Rep',sum(C) 'Total'",0)

Example A:C (Rep|Item|Amount):
Ana  | Pen  | 30
Ben  | Pen  | 20
Ana  | Desk | 50
Ben  | Desk | 10
Ana  | Pen  | 20
Spills into E:F, sorted:
Rep | Total
Ana | 100
Ben | 30

When to use it: whenever new rows land and you would rebuild/re-sort a pivot and re-check totals by hand — this self-updates, new reps included.

Error checklist:
- #REF!: something blocks the spill in E:F; clear cells right of and below E1.
- Totals too low: amounts stored as text ("$30") are not summed; make column C real numbers.
- Header counted: start at A2, not A1; trailing 0 = no header row in range.
- Blank-rep rows vanish (by design); stray notes in A2:C get included — keep it pure data.
- Parse error: some locales want semicolons between arguments — change only commas outside quotes.
"""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TEXT)


if __name__ == "__main__":
    main()
