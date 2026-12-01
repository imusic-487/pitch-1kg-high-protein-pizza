"""Write the 1 kg high-protein pizza pitch to /output/entry.txt.

Stdlib only. The entry is a single deterministic string; the program
writes it verbatim so every run produces byte-identical output.
"""

from pathlib import Path

ENTRY = (
    "One kilo of pizza, over 140 grams of protein, zero compromise. "
    "The base is Greek-yogurt dough \u2014 250g thick yogurt kneaded into "
    "300g strong bread flour \u2014 soft inside, blistered and chewy at the "
    "edges. Spread 150g of garlicky tomato passata, scatter 150g of torn "
    "low-fat mozzarella so it pools and browns, then pile on 150g of smoky "
    "chicken breast. Into a home oven at 250\u00b0C for 10\u201312 minutes until "
    "the crust sings. That's a whole kilo on the scales and over 140g of "
    "protein on the plate \u2014 a Friday-night pizza that eats like a cheat "
    "meal and works like a gym meal. Bake it tonight."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate_entry(text: str) -> str:
    """Gate-check the entry the same way the sealed scorer does."""
    if not (1 <= len(text) <= 600):
        raise ValueError(f"entry must be 1-600 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")  # raises if the text is not valid UTF-8
    return text


def write_entry(path: Path, text: str) -> int:
    """Write the validated entry text and return its character count."""
    validated = validate_entry(text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(validated, encoding="utf-8")
    return len(validated)


def main() -> None:
    count = write_entry(OUTPUT_PATH, ENTRY)
    print(f"Wrote {count} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
