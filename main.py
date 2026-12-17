"""Cron Job Confessions entry: writes one confession line."""
from pathlib import Path

CONFESSION = (
    "Sorry — I read 'monthly' in dog years, so I checked in "
    "every minute to make sure the month was okay."
)


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(CONFESSION + "\n", encoding="utf-8")
    print(CONFESSION)
    return 0


if __name__ == "__main__":
    main()
