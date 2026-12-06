#!/usr/bin/env python3
"""One Line, 2027: write one sharp sentence predicting AI in 2027
to /output/entry.txt. Stdlib only, no network.
"""
import os

ENTRY = (
    # One sentence, no internal periods (Mrs / 6 am written without dots),
    # so the gate's single-sentence read is unambiguous.
    "In 2027, Mrs Okafor's 6 am alarm still rings, but the factory gate "
    "she walked through for 31 years now opens for a robot that never "
    "sleeps \u2014 and her keycard stopped working on a Tuesday."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside 1-200"
    assert text.count(".") == 1, "entry must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
