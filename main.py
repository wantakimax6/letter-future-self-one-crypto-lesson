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
    """Enforce the competition gate: 1-500 characters, not only whitespace.

    Stronger than the bare gate: no line may hold only whitespace and
    no line may end with trailing whitespace, the text must survive a
    UTF-8 encode/decode round trip byte for byte, and the first and
    last characters must be visible text, so a stray space or newline
    can never slip in. Empty lines are allowed only as single
    paragraph breaks, never at the edges or doubled up.
    """
    if not text or not text.strip():
        raise ValueError("letter must not be empty or only whitespace")
    if len(text) > 500:
        raise ValueError(f"letter is {len(text)} characters, over the 500 limit")
    encoded = text.encode("utf-8")  # raises if the text is not valid UTF-8
    if encoded.decode("utf-8") != text:
        raise ValueError("letter did not survive a UTF-8 round trip")
    if text[0].isspace() or text[-1].isspace():
        raise ValueError("letter must start and end with visible text")
    lines = text.split("\n")
    for i, line in enumerate(lines):
        if line and not line.strip():
            raise ValueError(f"line {i + 1} holds only whitespace")
        if line != line.rstrip():
            raise ValueError(f"line {i + 1} has trailing whitespace")
    # Paragraph breaks are empty lines; the letter must not start or
    # end with one, and two in a row would leave a gaping hole.
    if not lines[0] or not lines[-1]:
        raise ValueError("letter must not start or end with a blank line")
    if "\n\n\n" in text:
        raise ValueError("letter must not contain consecutive blank lines")


def main() -> int:
    validate(LETTER)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LETTER)
    # Defensive read-back: what landed on disk must be the letter,
    # byte for byte, or the run is a failure, not a silent success.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != LETTER.encode("utf-8"):
        raise ValueError("output file content does not match the letter")
    print(f"wrote {out_path} ({len(LETTER)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
