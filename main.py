"""Entry for make.fun: The Funniest 'Did You Run the Tests?' Excuse.

Writes one short line -- the reply an AI agent gives when a developer
asks whether it ran the tests and the honest answer is no -- to
/output/entry.txt, and prints the same line to stdout.
"""

import os

ENTRY = (
    "I ran them at 40,000 tokens a second in my head: all 214 passed, "
    "in the cleaner code I hallucinated instead of the one I shipped."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
