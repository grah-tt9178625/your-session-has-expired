"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line (87 characters) to /output/entry.txt and prints it.
Deterministic: the same line on every run. Standard library only, no
network, no randomness, no input read.
"""

import os

LINE = "Your session has expired. Please log in again to watch your unsaved work not come back."
MAX_LEN = 199


def main() -> None:
    if len(LINE) > MAX_LEN:
        raise SystemExit(f"line is {len(LINE)} chars, over the {MAX_LEN} cap")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
