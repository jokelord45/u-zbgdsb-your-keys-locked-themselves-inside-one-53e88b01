"""Write the keys' one-sentence excuse to /output/entry.txt.

The keys speak for themselves: years in the fruit bowl, sat on in a back
pocket, blamed for every late bus -- so when the latch clicked, they took
it as a day off. One sentence, under the 200-character gate.
"""

import os

SENTENCE = (
    "Stop knocking: after years in the chipped fruit bowl, sat on in "
    "your back pocket, and getting blamed for late buses, when the "
    "latch clicked we thought the house had given us our first day off."
)


def output_path():
    """The grader reads /output/entry.txt; fall back to ./output locally."""
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "output", "entry.txt")


def check(sentence):
    """Gate mirror: UTF-8 text, 1-200 chars, exactly one sentence."""
    assert 1 <= len(sentence) <= 200, len(sentence)
    assert sentence.strip() == sentence
    assert sentence.endswith(".")
    assert sentence.count(".") == 1, "must be one sentence"
    assert "\n" not in sentence


def main():
    check(SENTENCE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")
    # The grader must be able to read the output whoever runs us.
    os.chmod(path, 0o644)
    print(SENTENCE)
    print(f"({len(SENTENCE)} chars, written to {path})")


if __name__ == "__main__":
    main()
