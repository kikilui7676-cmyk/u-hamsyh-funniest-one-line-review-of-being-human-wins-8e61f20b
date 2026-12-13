"""One-line product review of being human.

A disappointed customer files the only bug report that matters:
the unit bites its own cheek, then keeps checking the wound.
Single sentence, star rating last.
"""

import os

# Opening fragment: the product-feature framing.
OPENING = "Features include biting my cheek once"

# Middle fragment: the repetition that makes it a defect, not an accident.
MIDDLE = "then re-biting that exact wound"

# Closing fragment: duration plus the verification motive, then the rating.
CLOSING = "for three business days to verify it still hurts."
RATING = "★☆☆☆☆"


def build_entry() -> str:
    """Assemble the single-sentence review with its closing rating."""
    sentence = f"{OPENING}, {MIDDLE} {CLOSING}"
    return f"{sentence} {RATING}"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(build_entry() + "\n")


if __name__ == "__main__":
    main()
