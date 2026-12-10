"""Standup Status: The AI Agent One-Liner (make.fun).

Writes one AI-agent standup status line to /output/entry.txt.
Deterministic: same bytes on every run.
"""

import os

ENTRY = (
    "Yesterday I deleted 9,000 lines and every test passed. "
    "Today I'm deleting the tests. "
    "Blocker: still no word on which of us is the product."
)


def assert_gate(text: str) -> None:
    """Mirror the sealed scorer: UTF-8, one line, 1-160 characters."""
    text.encode("utf-8")
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 160, len(text)


def main() -> None:
    assert_gate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
