"""Write the houseplant's one-line complaint to /output/entry.txt."""

import os

LINE = (
    "Day seven, no water. I've written my will — "
    "congratulations, you get the pot, apparently the part you loved."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, not only white space.
    assert 1 <= len(LINE) <= 160 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
