"""One Line: The Fridge at Midnight.

Writes the entry line to /output/entry.txt for the make.fun program
harness. The line won an internal 16-variant pairwise tournament:
a hostage negotiation where the last drumstick holds all the leverage.
"""

import os

ENTRY = (
    "At midnight I open the fridge and begin hostage negotiations with "
    "a rotisserie chicken that has exactly one drumstick left and, "
    "somehow, all the leverage."
)


def main() -> None:
    # Gate: 1-280 characters, one sentence, not only whitespace.
    assert 1 <= len(ENTRY) <= 280
    assert ENTRY.strip() == ENTRY and ENTRY.endswith(".")
    os.makedirs("/output", exist_ok=True)
    output_path = os.path.join("/output", "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
