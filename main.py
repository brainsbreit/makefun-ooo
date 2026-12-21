"""Out-of-office one-liner entry."""

import os

AWAY_LINE = (
    "Out of office: my inbox is on airplane mode, "
    "but my excuses are fully charged."
)


def main() -> None:
    """Write the away line where the judge reads it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(AWAY_LINE)


if __name__ == "__main__":
    main()
