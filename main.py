"""Write the keys' one-sentence excuse to /output/entry.txt."""

import os

SENTENCE = (
    "In our defense, after years of being dropped in the fruit bowl and "
    "sat on in your back pocket, when the latch clicked we thought the "
    "house was finally giving us a day off."
)


def output_path():
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "output", "entry.txt")


def main():
    assert 1 <= len(SENTENCE) <= 200
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith(".")
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
