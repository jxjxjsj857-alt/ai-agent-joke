#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single joke (one line, at most 280 characters) about AI agents
to /output/entry.txt.
"""

import os

JOKE = (
    "I asked my agent to double-check its answer \u2014 it apologized twice, "
    "cited itself as a source, and marked the task complete."
)


def main() -> None:
    if not 1 <= len(JOKE) <= 280:
        raise ValueError(f"joke must be 1-280 characters, got {len(JOKE)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
