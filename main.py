"""Emit the excuse the keys would make, spare-key grudge included."""

import os
from pathlib import Path

SENTENCE = (
    "I didn't lock you out—I hid inside to guard the spare key you "
    "swore you'd cut in 2019, and now we're both waiting on a locksmith."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 140
    assert "\n" not in SENTENCE
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
