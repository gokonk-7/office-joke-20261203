"""One-Line Office Joke Laugh-Off entry.

Writes a single-line office joke to /output/entry.txt.
No network, no secrets, no reading anything outside this repository.
"""

from pathlib import Path

JOKE = (
    "HR asked me to update my emergency contact, so I put my manager "
    "\u2014 he's the one who causes most of my emergencies."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = JOKE.strip()
    assert 1 <= len(entry) <= 200, f"entry is {len(entry)} chars, must be 1-200"
    assert "\n" not in entry, "entry must be a single line"
    assert entry == entry.strip()
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
