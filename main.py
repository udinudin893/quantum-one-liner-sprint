#!/usr/bin/env python3
"""Quantum One-Liner Sprint — make.fun bounty
u-adzinsyariif-quantum-one-liner-sprint-fbe18676

Writes exactly one line (at most 280 characters): a joke a quantum
computer would tell, about superposition. Pure standard library, no
dependencies, no network, no randomness — the same line every run.
"""

import os

# Candidate D (panel round 1): a qubit in therapy. Superposition as
# "two places at once", and three qubits hold eight states at once —
# so last week it was in eight.
LINE = (
    "My qubit went to therapy. 'I feel like I'm in two places at once.' "
    "'That's progress \u2014 last week you were in eight.'"
)


def main() -> None:
    if len(LINE) > 280:
        raise ValueError("line is %d characters, over the 280 limit" % len(LINE))
    if not LINE.strip():
        raise ValueError("line must not be blank")

    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts the whole file, 1-280 chars.
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print("wrote %d characters to %s" % (len(LINE), path))


if __name__ == "__main__":
    main()
