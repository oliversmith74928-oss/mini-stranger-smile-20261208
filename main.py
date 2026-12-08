"""One sentence that makes a stranger smile.

make.fun text mini entry: a program that writes one warm, witty sentence
to /output/entry.txt. Python standard library only; deterministic.
"""

import os

SENTENCE = (
    "You're the only you this world has ever had, and you still showed up "
    "today, which, given everything, might be the bravest and brightest "
    "plot twist of the week."
)


def main():
    # Gate checks, mirroring RULES.txt: 1-280 chars, one sentence,
    # no links, no wallet addresses.
    assert 1 <= len(SENTENCE) <= 280, "sentence must be 1-280 characters"
    assert SENTENCE.strip() == SENTENCE, "no leading/trailing whitespace"
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith("."), \
        "exactly one sentence"
    assert "http" not in SENTENCE and "://" not in SENTENCE, "no links"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
