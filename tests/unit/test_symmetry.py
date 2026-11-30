import pytest
from sympy import ImmutableMatrix as M, Rational
from ufosym.symmetry import decompose, reconstruct_symmetry, SmithError, charge_table, build_constraints
from ufosym.ufo.loader import UFOModel
from ufosym.ufo.particles import Particle
from ufosym.ufo.vertices import Vertex
from pathlib import Path


@pytest.mark.parametrize("A, orders", [
    (M([[1, 1], [2, 0]]), (2,)),
    (M([[3]]), (3,)),
    (M([[4]]), (4,)),
    (M([[2, 0], [0, 2]]), (2, 2)),
    (M([[2, 0], [0, 3]]), (6,)),
    (M([[1, 1]]), (None,)),
    (M([[2, 0, 0], [0, 4, 0]]), (2, 4, None)),
    (M.zeros(0, 2), (None, None)),
    (M.zeros(2, 0), ()),
    (M.zeros(0, 0), ()),
    (M.zeros(2, 3), (None, None, None)),
    (M([[1]]), ()),
    (M([[-2], [4], [6]]), (2,)),
])
def test_group_and_decomposition(A, orders):
    result = reconstruct_symmetry(A)
    s = result.smith
    assert s.S * A * s.T == s.D
    assert abs(s.S.det()) == abs(s.T.det()) == 1
    assert tuple(g.order for g in result.generators) == orders
    for g in result.generators:
        residues = A * M(len(g.charges), 1, g.charges)
        assert all(x == 0 if g.order is None else x % g.order == 0 for x in residues)


def test_original_example():
    result = reconstruct_symmetry(M([[1, 1], [2, 0]]))
    assert result.generators[0].charges == (1, 1)


def test_reject_non_integer():
    with pytest.raises(SmithError, match="exact integers"):
        decompose(M([[Rational(1, 2)]]))


@pytest.mark.parametrize("order", [3, None])
def test_antiparticle_charges(order):
    x = Particle("X", "Xbar", 900, 1, 1, 0, "MX", "ZERO", False)
    xb = Particle("Xbar", "X", -900, 1, 1, 0, "MX", "ZERO", False)
    vertices = (Vertex("V1", ("X",)*3, ("GC1",)),) if order else ()
    system = build_constraints(UFOModel(Path("toy"), (x, xb), vertices))
    result = reconstruct_symmetry(system.matrix)
    rows = {row.name: row.charges[0] for row in charge_table(system, result)}
    assert rows["X"] == 1
    assert rows["Xbar"] == (2 if order else -1)
