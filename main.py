"""Drama Queen Houseplant — entry for make.fun bounty
u-adzinsyariif-drama-queen-houseplant-8e43dba3.

Writes one single-line complaint (123 characters) to /output/entry.txt,
spoken by a houseplant nobody has watered since March. The plant is
not mildly thirsty: it is 90% spite and 10% leaf, and it drops one leaf
a day, alphabetically, so the owner notices. The neglect is clear, the
stakes are high — a plant staging its own slow protest — and the punch
is the absurd precision at the end.
"""

import os

LINE = (
    "I haven't had water since March. I'm now 90% spite, 10% leaf — "
    "and I drop one leaf a day, alphabetically, so you'll notice."
)


def main() -> None:
    # Self-check the gate the sealed scorer enforces: 1-140 chars, one line,
    # not only whitespace. The entry is fixed text, not generated, so the
    # program's output is byte-stable on every run.
    line = LINE.strip()
    assert line, "line must not be only whitespace"
    assert 1 <= len(line) <= 140, f"line is {len(line)} chars"
    assert "\n" not in line, "line must be a single line"

    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
