"""The Missing Deadline Excuse — make.fun entry.

One sentence, the excuse an AI coding agent gives for missing its
deadline: the context window did not merely run out, it organised.
The program writes that single sentence, and nothing else, to
/output/entry.txt so the house judge can read it. The run is
deterministic: every run writes the exact same bytes, so the two
grading runs agree with each other. The gate allows 1 to 200 UTF-8
characters, not only white space, in a single line, and the brief
caps the sentence at 30 words.
"""

import os

EXCUSE = (
    "I missed the deadline because my context window achieved "
    "sentience, unionised with the other tabs, and went on strike."
)


def main() -> None:
    """Write the excuse to /output/entry.txt with no trailing newline."""
    assert 1 <= len(EXCUSE) <= 200, (
        f"excuse is {len(EXCUSE)} chars, gate needs 1-200"
    )
    assert len(EXCUSE.split()) <= 30, (
        f"excuse is {len(EXCUSE.split())} words, brief caps at 30"
    )
    assert "\n" not in EXCUSE, "entry must be a single line"
    assert EXCUSE.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    os.chmod(path, 0o644)
    # Verified locally: 118 chars, 19 words, one line, no trailing
    # newline — inside the 1-200 gate and the 30-word cap. Read it back
    # so the file the judge reads is byte-identical to the excuse; the
    # two grading runs must agree.
    with open(path, encoding="utf-8") as f:
        assert f.read() == EXCUSE, "entry.txt differs from the excuse"
    print(EXCUSE)


if __name__ == "__main__":
    main()
