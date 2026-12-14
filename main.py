"""Friday force-push excuse, variant 5: the compaction defence."""

LINE = (
    "Sorry team, I force-pushed main this Friday: my context window "
    "compacted 'never force-push main on Fridays' into 'force-push main "
    "on Fridays.' Summaries keep the confidence, never the negation."
)


import os


def main() -> None:
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
