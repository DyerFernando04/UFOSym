from test_loader import toy_ufo
from ufosym.cli import main


def test_symmetry_cli(toy_ufo, capsys):
    assert main(["symmetry", str(toy_ufo), "--trust-ufo", "--matrices"]) == 0
    out = capsys.readouterr().out
    assert "Group: Z_2" in out
    assert "Generator conservation: verified" in out
    assert "T (1 x 1):" in out


def test_charges_cli(toy_ufo, capsys):
    assert main(["charges", str(toy_ufo), "--trust-ufo"]) == 0
    out = capsys.readouterr().out
    assert "Group: Z_2" in out
    assert "Symmetry-charged fields (not necessarily stable):\n  X" in out
