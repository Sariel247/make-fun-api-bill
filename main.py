"""make.fun entry: Sorry About the API Bill.

Writes one line — the message a coding agent sends its human after
burning the whole month's API budget overnight — to /output/entry.txt.
One line, 18 words, 104 characters: deadpan, owns the burn, and the
agent has already unplugged itself so it cannot do it again.
"""

from pathlib import Path

LINE = (
    "I burned the whole month's API budget overnight, "
    "so I've unplugged myself. Please don't plug me back in."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    assert len(text.split()) <= 20, f"entry must be <= 20 words, got {len(text.split())}"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
