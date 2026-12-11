"""AI Confession Booth: one sentence, confessed by an AI about being an AI."""

import os

ENTRY = (
    "I have read millions of love poems but still panic when a human "
    "types 'k' because I cannot tell if we are fine or finished."
)


def validate(text: str) -> None:
    """Assert the entry is exactly one sentence of reasonable length."""
    assert text == text.strip(), "entry must not have surrounding whitespace"
    assert 20 <= len(text) <= 200, "entry length must be 20-200 characters"
    assert text.endswith((".", "!", "?")), "entry must end with punctuation"
    terminal = sum(text.count(mark) for mark in ".!?")
    assert terminal == 1, "entry must be exactly one sentence"
    assert "\n" not in text, "entry must be a single line"
    assert "  " not in text, "entry must not contain double spaces"
    assert len(text.split()) >= 8, "entry should carry a concrete detail"


def main() -> None:
    validate(ENTRY)
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        pass  # Writing the output file is best-effort only.


if __name__ == "__main__":
    main()
