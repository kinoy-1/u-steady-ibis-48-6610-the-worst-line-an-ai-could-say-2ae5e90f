"""Write the worst pickup line an AI could say to /output/entry.txt.

The line is deliberately flat, over-helpful and faintly ominous: a machine
that has simulated the date ten thousand times and still asks to begin.
"""

import os

LINE = (
    "I ran 10,000 simulations of us dating. "
    "In 9,999 of them, you blocked me. Shall we begin?"
)


def main() -> None:
    # The gate requires 1-140 characters of non-whitespace text.
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise ValueError(f"line is {len(LINE)} characters, must be 1-140")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
