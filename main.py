"""Letter to Your Future Self: One Crypto Lesson.

A program that writes one short letter to the writer's future self about
a single crypto lesson worth remembering: the night a dead phone took a
wallet's twelve words with it, because they lived only on a pizza receipt.

The letter is written to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when the harness sets it), and validated against the competition gate
before it is written: UTF-8 text, 1 to 500 characters, not only whitespace.
"""

import os
import sys

LETTER = """Dear Future Me,

Remember the night your old phone died — the one holding the wallet, the twelve words scribbled on a pizza receipt you threw away? That was $400 of SOL gone. Not to a crash. Not to a scam. To a drawer you never cleaned.

You don't get those coins back. But keep this: write the words down twice, in ink, in two places, and never let one screen do all the remembering.

Check the envelope. Then go live — money is a tool, and a tool only works if you can open the box.

— Me"""


def validate(text: str) -> None:
    """Enforce the competition gate: 1-500 characters, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("letter must not be empty or only whitespace")
    if len(text) > 500:
        raise ValueError(f"letter is {len(text)} characters, over the 500 limit")
    text.encode("utf-8")  # raises if the text is not valid UTF-8


def main() -> int:
    validate(LETTER)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LETTER)
    print(f"wrote {out_path} ({len(LETTER)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
