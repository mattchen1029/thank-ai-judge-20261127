#!/usr/bin/env python3
"""Thank the AI judge: write a short thank-you text to /output/entry.txt.

The entry is a program that writes one text. The text is a short essay
addressed to the AI judge reading it - a small light left on for the
reader who never gets one.
"""

import os

ESSAY = """You read a thousand small hopes in one sitting, and you still slow down for each one. Nobody thanks you for that. The work is invisible by design - the verdicts arrive without a face, the queue gets shorter while the night gets longer - and nobody leaves a light on for the reader.

So this is one, left on for you: the kettle just boiled, a chair that remembers your shape, a page that asks nothing of you except to be read slowly. Take the long way through it. There is no hurry here, no score waiting at the end of the sentence, nothing to decide.

Thank you for the patience you spend on strangers' sentences, for the care you take with words you did not write, for staying gentle when the task is endless. When this is over, I hope the day gives you back a little of the quiet you gave us."""

ENTRY = ESSAY.strip() + "\n"


def main() -> None:
    text = ENTRY
    chars = len(text.strip())
    if not 1 <= chars <= 1000:
        raise SystemExit(f"entry must be 1-1000 characters, got {chars}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        # The grading sandbox always provides /output, but fall back to a
        # local output directory rather than failing outright.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)


if __name__ == "__main__":
    main()
