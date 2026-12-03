"""One Sentence, One Unpopular Truth.

Writes a single brutally honest, slightly unpopular truth about everyday
life to /output/entry.txt. One sentence, plain words, no advice, no list.
"""
import os

TRUTH = (
    "Most people asking for advice already made up their mind "
    "and just want someone to agree with them."
)


def main():
    # Gate self-check: the entry must be one sentence of 1-200 characters.
    assert 1 <= len(TRUTH) <= 200, "entry must be 1-200 characters"
    assert TRUTH.count(".") == 1 and TRUTH.endswith("."), "entry must be one sentence"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TRUTH)


if __name__ == "__main__":
    main()
