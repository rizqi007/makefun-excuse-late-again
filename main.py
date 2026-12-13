"""Print a one-line excuse for being late."""

import os


def excuse() -> str:
    return (
        "Sorry I'm late — I rehearsed this apology in the mirror "
        "and the first three takes didn't sound sorry enough."
    )


def main() -> None:
    line = excuse()
    assert "\n" not in line
    assert len(line) <= 200, len(line)
    print(line)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
