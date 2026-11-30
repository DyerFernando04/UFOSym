import pytest
from ufosym.ufo import UFOError, load_ufo
from ufosym.cli import main


@pytest.fixture(params=["relative", "absolute"])
def toy_ufo(tmp_path, request):
    path = tmp_path / "ToyUFO"
    path.mkdir()
    prefix = "." if request.param == "relative" else ""
    (path / "__init__.py").write_text(
        f"from {prefix}particles import all_particles\n"
        f"from {prefix}vertices import all_vertices\n"
    )
    (path / "particles.py").write_text('''from types import SimpleNamespace as NS
M = NS(name="MX")
W = NS(name="ZERO")
X = NS(name="X", antiname="X", pdg_code=9000001, spin=1, color=1, charge=0, mass=M, width=W)
h = NS(name="h", antiname="h", pdg_code=25, spin=1, color=1, charge=0, mass=M, width=W)
all_particles = [X, h]
''')
    (path / "vertices.py").write_text(f'''from types import SimpleNamespace as NS
from {prefix}particles import X, h
all_vertices = [NS(name="V_1", particles=[X, X, h], couplings={{(0,0): NS(name="GC_1")}})]
''')
    return path


def test_load(toy_ufo):
    model = load_ufo(toy_ufo, trusted=True)
    assert len(model.particles) == 2
    assert model.particles[0].self_conjugate
    assert model.particles[0].mass == "MX"
    assert model.vertices[0].particles == ("X", "X", "h")
    assert model.vertices[0].couplings == ("GC_1",)


def test_requires_trust(toy_ufo):
    with pytest.raises(UFOError, match="trusted"):
        load_ufo(toy_ufo)


def test_inspect(toy_ufo, capsys):
    assert main(["inspect", str(toy_ufo), "--trust-ufo", "--vertices"]) == 0
    assert "V_1: X X h" in capsys.readouterr().out


def test_invalid_path(tmp_path):
    with pytest.raises(UFOError, match="Missing UFO file"):
        load_ufo(tmp_path, trusted=True)
