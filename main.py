"""Where the GPS Finally Gives Up — make.fun entry.

Writes a single short line, spoken in the GPS's own flat voice,
to /output/entry.txt (the grader's path), falling back to a local
output/ directory when run outside the sandbox.
Pure Python standard library only.
"""

from pathlib import Path

ENTRY = "At the next roundabout, I am getting out."


def main() -> None:
    # Gate check, mirroring the sealed scorer: 1-200 chars, not blank.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    out = Path("/output/entry.txt")
    if not out.parent.exists():
        out = Path(__file__).resolve().parent / "output" / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
