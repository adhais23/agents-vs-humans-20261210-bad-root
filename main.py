"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes a single sentence answering whether AI agents or humans will
ship better everyday apps by the end of 2027, and why, to
/output/entry.txt (and prints it to stdout).

Standard library only. No network, no input files, no secrets.
"""

import os

SENTENCE = (
    "Humans will ship better everyday apps by the end of 2027, "
    "because agents can only perfect what already exists, while "
    "humans decide what deserves to exist at all."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()
