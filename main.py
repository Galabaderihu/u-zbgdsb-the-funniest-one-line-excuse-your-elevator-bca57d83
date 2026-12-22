"""The elevator's excuse — a petty machine, a specific grudge.

Gary pressed 9 fourteen times and shut the doors on Priya, so
the elevator stopped at 8.5. The consequence has already
happened and cannot be taken back: his boss is running the
9 a.m. meeting through the doors, and Gary is taking the
minutes from inside the box he was in such a hurry to leave in.
"""

import os

EXCUSE = (
    "I stopped at 8.5 because Gary pressed 9 fourteen times and "
    "shut the doors on Priya; his boss now runs the 9 a.m. "
    "through my doors, and Gary takes the minutes."
)


def check(line: str) -> None:
    # The gate allows 1..160 characters on a single line.
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line
    # First person, this machine, this grudge.
    assert line.startswith("I stopped at 8.5")
    assert "fourteen times" in line
    # The punchline lands late: the meeting moved into the shaft.
    assert line.endswith("Gary takes the minutes.")


def main() -> None:
    check(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")
    print(EXCUSE)
    print(f"({len(EXCUSE)} of 160 characters)")


if __name__ == "__main__":
    main()
