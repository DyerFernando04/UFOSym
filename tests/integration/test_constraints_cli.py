# Reuse the existing parametrized UFO fixture (absolute and relative imports).
from test_loader import toy_ufo
from ufosym.cli import main


def test_constraints_cli(toy_ufo, capsys):
    assert main(["constraints", str(toy_ufo), "--trust-ufo", "--matrix", "--sources"]) == 0
    output = capsys.readouterr().out
    assert "Matrix shape: 1 x 1" in output
    assert "Row 1: [2]" in output
    assert "V_1: X X h" in output
    assert "self-conjugate: X" in output
