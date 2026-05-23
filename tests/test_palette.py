import pytest
from palettemate import __main__ as pm

@pytest.mark.parametrize("count", [1, 3, 5, 10])
def test_generate_palette_length(count):
    palette = pm.generate_palette(count)
    assert isinstance(palette, list)
    assert len(palette) == count
    # Ensure all entries are valid hex colours
    for colour in palette:
        assert colour.startswith("#")
        assert len(colour) == 7  # # + 6 hex digits
        int(colour[1:], 16)  # should not raise

def test_cli_output(capsys):
    # Simulate CLI with 4 colours
    pm.sys.argv = ["palettemate", "4"]
    pm.main()
    captured = capsys.readouterr()
    out = captured.out.strip().split()
    assert len(out) == 4
    for colour in out:
        assert colour.startswith("#")
        assert len(colour) == 7
