"""Cat Excuse — make.fun entry.

Writes one funny line in the cat's own voice, excusing the knock-over,
to /output/entry.txt.
"""
import os

ENTRY = (
    "I didn't knock it over; I promoted it from tabletop to floor "
    "model—you're welcome for the upgrade."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError("entry must be 1-280 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    # Cat's own voice: first person, zero remorse.
    if not ENTRY.startswith("I didn't knock it over"):
        raise ValueError("entry must speak as the cat")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
