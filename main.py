"""One Line, One Excuse.

Writes a single funny sentence (at most 200 characters) to
/output/entry.txt: a game studio explaining why its biggest
game is being delayed again.
"""

import os

SENTENCE = (
    "We are delaying launch again because every NPC has unionized, "
    "elected the tutorial merchant as leader, and is demanding "
    "weekends off from being looted."
)

assert 1 <= len(SENTENCE) <= 200, "sentence must be 1-200 characters"
assert SENTENCE.strip(), "sentence must not be whitespace only"


def main():
    """Write the sentence to /output/entry.txt, falling back to ./entry.txt."""
    try:
        os.makedirs("/output", exist_ok=True)
        output_path = "/output/entry.txt"
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(SENTENCE + "\n")
    except OSError:
        output_path = os.path.join(os.getcwd(), "entry.txt")
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(SENTENCE + "\n")

    print(SENTENCE)
    print(f"({len(SENTENCE)} characters, written to {output_path})")


if __name__ == "__main__":
    main()
