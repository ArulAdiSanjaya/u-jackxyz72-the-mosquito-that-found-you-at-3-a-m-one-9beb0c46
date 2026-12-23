"""The Mosquito That Found You at 3 A.M.: One Line — writes one line to /output/entry.txt."""

import os

LINE = '3:12 a.m., behind your bedside lamp, I bit your left earlobe — your snoring rang the dinner bell.'


def main() -> None:
    assert 1 <= len(LINE) <= 100, len(LINE)
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
