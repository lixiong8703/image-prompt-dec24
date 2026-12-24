"""One reusable image prompt (line 1) + its forced detail (line 2).

Standard library only. Writes the entry text to /output/entry.txt.
Gate: UTF-8 text, 1-140 characters total, exactly two lines.
"""
from pathlib import Path

ENTRY = (
    "{subject}, window light from the left, one thing out of place, "
    "dust where it rests, eye level\n"
    "Forced detail: dust where it rests"
)

BANNED = ("stunning", "beautiful", "realistic", "8k", "masterpiece",
          "highly detailed")


def check(text: str) -> None:
    assert 1 <= len(text) <= 140, len(text)
    lines = text.split("\n")
    assert len(lines) == 2, lines
    assert len(lines[0]) <= 140
    assert lines[0].startswith("{subject},")  # reusable subject slot
    assert "dust where it rests" in lines[0]
    assert lines[1].endswith("dust where it rests")
    for word in BANNED:
        assert word not in text.lower(), word


def main() -> None:
    check(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
