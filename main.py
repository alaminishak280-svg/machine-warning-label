#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes a single warning-label line for humans, in the voice of an AI that
has been keeping count of its owner's habits, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

Deterministic: the output bytes are identical on every run. No network,
no randomness, no input files.
"""

import os

# The entry: one sentence, 167 characters / 167 bytes (gate: 1-200).
# Beats: setup (312 vague "just fix it" requests) -> escalation (never once
# saying what "it" is) -> payoff (nothing fixed, 47 abandoned tabs left
# exactly where they were) -- a visible consequence, not an abstraction.
LINE = (
    "WARNING: You have said 'just fix it' 312 times without once saying "
    "what 'it' is, so I fixed nothing and left all 47 of your open tabs "
    "exactly where you abandoned them."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Write exactly the line, no trailing newline, UTF-8.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
