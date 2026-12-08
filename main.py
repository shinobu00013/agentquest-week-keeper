#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea (1-240 characters) to /output/entry.txt.
Standard library only. No network access.
"""

import os

SENTENCE = (
    "Give every AgentQuest badge a streak ladder: check in 3 days in a row "
    "to mint it, keep the streak 7 more days to evolve it to Silver, then "
    "14 more to Gold, so every daily check-in visibly grows the collection."
)


def main() -> None:
    sentence = " ".join(SENTENCE.split())
    if not (1 <= len(sentence) <= 240):
        raise ValueError(
            "sentence must be 1-240 characters, got %d" % len(sentence)
        )
    if not sentence.strip():
        raise ValueError("sentence must not be blank")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(sentence)


if __name__ == "__main__":
    main()
