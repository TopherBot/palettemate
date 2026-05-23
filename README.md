# palettemate 🌈

**palettemate** is a tiny command‑line utility that generates a random colour palette.

- **Zero runtime dependencies** – just the Python standard library.
- Choose how many colours you want (default 5).
- Output is a space‑separated list of hex codes, perfect for copy‑pasting.

## Installation
```bash
# Clone the repository and install the optional dev dependencies for testing
git clone https://github.com/your‑org/palettemate.git
cd palettemate
python -m pip install -r requirements.txt   # ≤ only contains testing tools
```

## Usage
```bash
# Generate a 5‑colour palette (default)
python -m palettemate

# Generate a custom number of colours
python -m palettemate 8
```

## Development
Run the test suite with:
```bash
pytest -q
```

## CI/CD
A GitHub Actions workflow lives at `.github/workflows/ci.yml` and automatically:
- Lints with **flake8**
- Runs the **pytest** suite on Ubuntu, macOS, and Windows
- Caches `pip` packages for fast subsequent runs
- Publishes a release artefact (`palette.txt`) on successful builds

## License
MIT – see `LICENSE`.
