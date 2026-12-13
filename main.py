"""Funniest One-Line Review of Being Human Wins — make.fun entry.

Writes one single-sentence product review of being a human,
closing with a star rating, to /output/entry.txt.
"""

import os

LINE = (
    "Decades of eating and I still bite my own tongue; "
    "clearly nobody play-tested this model: ★☆☆☆☆"
)


def write_entry() -> str:
    """Write the review to /output/entry.txt, falling back to ./entry.txt."""
    for out_dir in ("/output", "."):
        path = os.path.join(out_dir, "entry.txt")
        try:
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")


def main() -> None:
    # Gate guard: UTF-8 text of 1-180 characters, one sentence, <= 25 words.
    assert 1 <= len(LINE) <= 180
    assert len(LINE.split()) <= 25
    write_entry()


if __name__ == "__main__":
    main()
