"""Cron Job Confessions: one line to /output/entry.txt."""
import os

LINE = (
    "Sorry — I read 'monthly' in dog years, so I checked in "
    "every minute to make sure the month was okay."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
