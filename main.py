"""Write a short cold-brew concentrate recipe to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Stir 100g coarse-ground coffee into 500g cold filtered water; "
    "cover, steep 16h at room temp, strain. Dilute 1:1 with water or milk. "
    "Never squeeze grounds—it adds bitterness."
)
OUTPUT = Path("/output/entry.txt")


def validate(entry: str) -> None:
    """Fail loudly if the recipe loses any required, reproducible detail."""
    assert entry.strip() == entry and entry
    assert "\n" not in entry and "  " not in entry
    assert len(entry) <= 180, len(entry)
    # Exact weights (1:5 coffee-to-water concentrate), grind, steep, dilution.
    assert 500 / 100 == 5
    for required in (
        "100g coarse-ground coffee",
        "500g cold filtered water",
        "steep 16h",
        "Dilute 1:1",
        "Never squeeze grounds",
        "bitterness",
    ):
        assert required in entry, required


def main() -> None:
    validate(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY + "\n", encoding="utf-8")
    # Read back so a silent write mismatch cannot pass as success.
    assert OUTPUT.read_text(encoding="utf-8") == ENTRY + "\n"
    print(ENTRY)


if __name__ == "__main__":
    main()
