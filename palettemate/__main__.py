import sys
import random

def random_hex_color() -> str:
    """Return a random colour as a six‑character hex string prefixed with '#'."""
    return f"#{random.randint(0, 0xFFFFFF):06x}"

def generate_palette(count: int = 5) -> list[str]:
    """Return a list of *count* distinct random hex colours.

    The colour space is large enough that collisions are astronomically unlikely
    for the tiny palettes we generate, but we still guard against accidental
    duplicates to keep the output tidy.
    """
    palette = set()
    while len(palette) < count:
        palette.add(random_hex_color())
    return list(palette)

def main() -> None:
    """CLI entry‑point.

    Usage:
        python -m palettemate [COUNT]
    where COUNT is an optional integer >= 1 (default 5).
    """
    try:
        count = int(sys.argv[1]) if len(sys.argv) > 1 else 5
        if count < 1:
            raise ValueError
    except ValueError:
        print("ERROR: COUNT must be a positive integer", file=sys.stderr)
        sys.exit(1)

    palette = generate_palette(count)
    # Print space‑separated hex codes for easy copy‑paste
    print(" ".join(palette))

if __name__ == "__main__":
    main()
