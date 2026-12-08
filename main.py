#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea (239 characters, one sentence) to
/output/entry.txt. Deterministic: no input, no network, no randomness,
no clock -- the same bytes on every run.
"""

import os

SENTENCE = (
    "Give AgentQuest a Streak Keeper badge that mints after seven straight "
    "daily check-ins, levels up every week the streak survives, and resets "
    "when a day is missed, so each check-in protects a badge and every "
    "surviving week mints another one."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    if not 1 <= len(SENTENCE) <= 240:
        raise SystemExit("sentence must be 1-240 characters")
    if SENTENCE.count(".") != 1 or not SENTENCE.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Clean only the contents of the output folder, never the folder itself.
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.unlink(path)
    entry_path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
