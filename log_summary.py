"""Count log levels in a text file."""

import argparse
from collections import Counter
from pathlib import Path


LEVELS = ("INFO", "WARNING", "ERROR")


def summarize_log(path: Path) -> tuple[Counter[str], int]:
    counts: Counter[str] = Counter()
    skipped = 0
    with path.open(encoding="utf-8") as log_file:
        for line in log_file:
            fields = line.split(maxsplit=1)
            if not fields:
                continue
            level = fields[0]
            if level in LEVELS:
                counts[level] += 1
            else:
                skipped += 1
    return counts, skipped


def main() -> None:
    parser = argparse.ArgumentParser(description="Count INFO, WARNING, and ERROR log lines.")
    parser.add_argument("log_file", type=Path, help="Path to a UTF-8 text log file")
    parser.add_argument("--level", type=str.upper, choices=LEVELS, help="Show only this log level")
    args = parser.parse_args()
    try:
        counts, skipped = summarize_log(args.log_file)
    except (OSError, UnicodeError) as error:
        parser.exit(1, f"Cannot read log file: {error}\n")
    if args.level is not None:
        print(f"{args.level}: {counts[args.level]}")
        return
    for level in LEVELS:
        print(f"{level}: {counts[level]}")
    print(f"SKIPPED: {skipped}")


if __name__ == "__main__":
    main()
