"""Pitch a Game in One Line — entry writer.

Writes the chosen one-line game pitch to /output/entry.txt, after
checking it against the bounty gate: a single non-blank line of
1 to 140 characters. The pitch names the game, shows its hook in one
concrete scene, and lands its payoff on the very last word.
"""

import os

PITCH = (
    "PLAGUE DOCTOR, INC.: cure villagers with leeches and prayer "
    "until your patients mutate, unionize, and sue you \u2014 bankruptcy."
)

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Return an error message if the line breaks the gate, else None."""
    if not line or not line.strip():
        return "pitch must not be blank"
    if "\n" in line or "\r" in line:
        return "pitch must be a single line"
    if len(line) > MAX_CHARS:
        return "pitch is %d characters, over the %d limit" % (
            len(line),
            MAX_CHARS,
        )
    return None


def main():
    problem = validate(PITCH)
    if problem is not None:
        raise ValueError(problem)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as handle:
        handle.write(PITCH)
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
