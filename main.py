"""The Mosquito That Found You at 3 A.M.: One Line.

Writes the mosquito's single line to /output/entry.txt (falling back to a
local output/ directory when /output is not writable, e.g. in development).
"""

import os

# The line names all three required details: the time (3:12 a.m.), the place
# in the room (behind the bedside lamp) and the bite spot (left earlobe).
LINE = "3:12 a.m., behind your bedside lamp, I bit your left earlobe — your snoring rang the dinner bell."
MAX_CHARS = 100


def validate(line: str) -> None:
    """Gate checks: 1-100 characters, exactly one line."""
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert "\n" not in line
    assert line == line.strip() and line.strip(), "no padding, not blank"


def write_entry(line: str) -> str:
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(line + "\n")
            return path
        except OSError:
            continue
    raise OSError("no writable output directory")


def main() -> None:
    validate(LINE)
    write_entry(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
