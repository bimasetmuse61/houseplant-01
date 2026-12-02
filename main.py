"""The Houseplant's Complaint, One Line.

Writes the single text message a thirsty houseplant sends its owner
after a week without water to /output/entry.txt.

One line, 16 words, well inside the 20-word cap and the 140-character
gate. Plain Python 3.13 standard library only, deterministic, no
network, no input, no randomness: the line is a fixed string.
"""

import os

# The plant's text. The twist: the owner has been watering the plastic
# plant instead. Deadpan accusation, plant's-eye view, strongest word
# ("dust") saved for the end.
LINE = "You watered the plastic plant again. I watched from three feet away, slowly turning to dust."

OUTPUT_PATH = "/output/entry.txt"
MAX_WORDS = 20
MAX_CHARS = 140


def validate(line: str) -> None:
    """Check the line against the competition's caps; raise if it breaks one."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, must be 1-{MAX_CHARS}")
    if len(line.split()) > MAX_WORDS:
        raise ValueError(f"line is {len(line.split())} words, max is {MAX_WORDS}")
    if line.strip() != line or "\n" in line:
        raise ValueError("line must be a single line with no surrounding whitespace")


def main() -> None:
    """Validate the line and write it to the output path."""
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
