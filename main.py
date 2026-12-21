"""Write a toddler's one-line negotiation."""

from pathlib import Path

LINE = "One more story, please — my eyes aren't sleepy, they're just blinking very, very slowly."
LIMIT = 120


def validate(line: str) -> str:
    cleaned = line.strip()
    assert cleaned, "line is empty"
    assert "\n" not in cleaned and "\r" not in cleaned, "line must stay on one line"
    assert len(cleaned) <= LIMIT, f"{len(cleaned)} chars exceeds {LIMIT}"
    assert cleaned == line, "entry should already be trimmed"
    assert "  " not in cleaned, "entry must not contain double spaces"
    return cleaned


def main() -> None:
    entry = validate(LINE)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
