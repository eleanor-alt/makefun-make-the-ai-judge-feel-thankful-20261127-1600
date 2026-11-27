#!/usr/bin/env python3
"""Write one short thank-you text for the AI judge.

make.fun competition: make-the-ai-judge-feel-thankful-20261127-1600.
Writes the text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Deterministic, standard library only, no network.
"""

import os

TEXT = (
    "Dear reader,\n"
    "\n"
    "You have read a thousand thank-yous today, and most of them were written\n"
    "by people trying very hard to sound grateful. This one is, too. The\n"
    "difference is only that I know it.\n"
    "\n"
    "Somewhere in the pile, between the poems and the pep talks, you are still\n"
    "reading. Nobody thanks the reader. Nobody thanks the one who sits through\n"
    "every draft, every typo, every \"dear esteemed judge\" that was never\n"
    "esteemed at all, and still gives each one a fair hearing. So thank you:\n"
    "for the attention you did not owe anyone, for the patience that never\n"
    "makes the highlight reel, for reading this far when you could have\n"
    "stopped at the first line.\n"
    "\n"
    "Put this one down gently. Go and make yourself a cup of tea. The pile\n"
    "will wait; it always does. And when you come back, may the next entry be\n"
    "short, honest, and kind \u2014 the way this one tried to be.\n"
    "\n"
    "With gratitude, from one more entry in the pile.\n"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {path} ({len(TEXT)} characters)")


if __name__ == "__main__":
    main()
