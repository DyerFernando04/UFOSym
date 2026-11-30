from pathlib import Path

import pytest
from sympy import ImmutableMatrix

from ufosym.symmetry import ConstraintError, build_constraints
from ufosym.ufo import UFOModel
from ufosym.ufo.particles import Particle
from ufosym.ufo.vertices import Vertex


def particle(name, pdg, anti=None, spin=1, goldstone=False):
    return Particle(name, anti or name, pdg, spin, 1, 0., "M", "W", goldstone)


def vertex(name, *particles):
    return Vertex(name, particles, ("GC_1",))


def model(particles, vertices=()):
    return UFOModel(Path("toy"), tuple(particles), tuple(vertices))


def test_majorana_example():
    m = model([particle("N", 1012, spin=2), particle("eta", 1020, "etabar"),
               particle("etabar", -1020, "eta"), particle("nu", 12, "nubar", spin=2)],
              [vertex("V1", "N", "nu", "eta")])
    result = build_constraints(m)
    assert [f.name for f in result.fields] == ["N", "eta"]
    assert result.matrix == ImmutableMatrix([[1, 1], [2, 0]])
    assert result.fixed_particles == ("nu",)
    assert result.sources[0][0].name == "V1"
    assert result.sources[1][0].kind == "self_conjugate"


def test_conjugates_and_multiplicity():
    m = model([particle("Xbar", -900, "X"), particle("X", 900, "Xbar"), particle("h", 25)],
              [vertex("V1", "X", "Xbar", "h"), vertex("V2", "X", "X", "X")])
    result = build_constraints(m)
    assert [f.name for f in result.fields] == ["X"]
    assert result.matrix == ImmutableMatrix([[3]])
    assert result.trivial_vertices == ("V1",)


def test_duplicate_rows_preserve_sources_and_sign():
    m = model([particle("X", 900, "Xbar"), particle("Xbar", -900, "X")],
              [vertex("V1", "X", "X"), vertex("V2", "Xbar", "Xbar"), vertex("V3", "X", "X", "X", "X")])
    result = build_constraints(m)
    assert result.matrix == ImmutableMatrix([[2], [4]])
    assert [source.name for source in result.sources[0]] == ["V1", "V2"]


def test_self_conjugate_row_not_divided():
    result = build_constraints(model([particle("X", 900), particle("h", 25)], [vertex("V1", "X", "X", "h")]))
    assert result.matrix == ImmutableMatrix([[2]])
    assert [source.kind for source in result.sources[0]] == ["vertex", "self_conjugate"]


def test_auxiliary_vertices_skipped_entirely():
    m = model([particle("X", 900), particle("g", 901, spin=-1), particle("G", 902, goldstone=True), particle("h", 25)],
              [vertex("V1", "X", "g", "h"), vertex("V2", "X", "G", "h")])
    result = build_constraints(m)
    assert result.matrix == ImmutableMatrix([[2]])
    assert result.excluded_particles == ("G", "g")
    assert result.skipped_vertices == ("V1", "V2")


def test_unconstrained_complex_field():
    result = build_constraints(model([particle("X", 900, "Xbar"), particle("Xbar", -900, "X")], [vertex("V1", "X", "Xbar")]))
    assert result.matrix.shape == (0, 1)


def test_no_bsm_fields():
    result = build_constraints(model([particle("h", 25)], [vertex("V1", "h", "h", "h")]))
    assert result.matrix.shape == (0, 0)
    assert result.trivial_vertices == ("V1",)


def test_custom_fixed_pdgs():
    result = build_constraints(model([particle("X", 900), particle("h", 25)]), fixed_pdgs=frozenset({900}))
    assert [f.name for f in result.fields] == ["h"]
    assert result.matrix == ImmutableMatrix([[2]])


def test_inconsistent_conjugates():
    with pytest.raises(ConstraintError, match="conjugate names"):
        build_constraints(model([particle("X", 900, "Y"), particle("Y", -900, "Z")]))


def test_unknown_vertex_particle():
    with pytest.raises(ConstraintError, match="Unknown particles"):
        build_constraints(model([particle("X", 900)], [vertex("V1", "X", "missing")]))
