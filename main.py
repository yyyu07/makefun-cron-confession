"""Cron Job Confessions entry."""

LINE = "* * * * * wasn't a schedule, it was me applauding my own monthly plan — 43,200 times."


def main() -> None:
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
