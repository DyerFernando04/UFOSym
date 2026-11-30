"""Integer constraints for diagonal rephasing symmetries of UFO vertices."""
from dataclasses import dataclass

from sympy import ImmutableMatrix

from ..ufo.loader import UFOModel
from ..ufo.particles import Particle

SM_ABS_PDGS = frozenset((*range(1, 7), *range(11, 17), 21, 22, 23, 24, 25))


class ConstraintError(ValueError):
    """Inconsistent particle data or constraint configuration."""


@dataclass(frozen=True)
class Field:
    representative: Particle
    members: tuple[str, ...]

    @property
    def name(self) -> str:
        return self.representative.name

    @property
    def self_conjugate(self) -> bool:
        return self.representative.self_conjugate


@dataclass(frozen=True)
class ConstraintSource:
    kind: str
    name: str
    particles: tuple[str, ...]
    couplings: tuple[str, ...] = ()


@dataclass(frozen=True)
class ConstraintSystem:
    fields: tuple[Field, ...]
    matrix: ImmutableMatrix
    sources: tuple[tuple[ConstraintSource, ...], ...]
    fixed_particles: tuple[str, ...]
    excluded_particles: tuple[str, ...]
    skipped_vertices: tuple[str, ...]
    trivial_vertices: tuple[str, ...]


def _auxiliary(p: Particle) -> bool:
    return p.spin < 0 or p.goldstone


def build_constraints(
    model: UFOModel,
    *,
    fixed_pdgs: frozenset[int] = SM_ABS_PDGS,
) -> ConstraintSystem:
    """Build A alpha = 0 mod 1 from physical, generic UFO interactions.

    Coupling values are not evaluated. Ghost/Goldstone vertices are omitted
    entirely; the resulting group is conditional on this projection.
    fixed_pdgs specifies absolute PDGs whose phases are set to zero.
    """
    fixed_pdgs = frozenset(abs(pdg) for pdg in fixed_pdgs)
    by_name = {p.name: p for p in model.particles}
    if len(by_name) != len(model.particles):
        raise ConstraintError("Duplicate particle names.")

    groups: dict[tuple[str, ...], list[Particle]] = {}
    for p in model.particles:
        partner = by_name.get(p.antiname)
        if partner is not None and partner.antiname != p.name:
            raise ConstraintError(f"Inconsistent conjugate names for {p.name}.")
        if partner is not None and not p.self_conjugate and partner.pdg != -p.pdg:
            raise ConstraintError(f"Inconsistent conjugate PDGs for {p.name}.")
        key = tuple(sorted({p.name, p.antiname}))
        groups.setdefault(key, []).append(p)

    fields = []
    fixed, excluded = set(), set()
    for members in groups.values():
        names = {p.name for p in members}
        # A pair must be treated consistently as one independent field.
        if any(_auxiliary(p) for p in members):
            excluded.update(names)
        elif any(abs(p.pdg) in fixed_pdgs for p in members):
            fixed.update(names)
        else:
            rep = min(members, key=lambda p: (p.pdg <= 0, p.name))
            fields.append(Field(rep, tuple(sorted(names))))

    fields.sort(key=lambda f: (abs(f.representative.pdg), f.name))
    lookup = {
        name: (i, 1 if name == field.name else -1)
        for i, field in enumerate(fields)
        for name in field.members
    }
    rows: dict[tuple[int, ...], list[ConstraintSource]] = {}
    skipped, trivial = [], []

    def add_row(row: list[int], source: ConstraintSource) -> bool:
        first = next((value for value in row if value), 0)
        if not first:
            return False
        # Only a sign flip is allowed; never divide by a gcd.
        key = tuple(-value if first < 0 else value for value in row)
        rows.setdefault(key, []).append(source)
        return True

    for vertex in model.vertices:
        missing = set(vertex.particles) - by_name.keys()
        if missing:
            raise ConstraintError(f"Unknown particles in {vertex.name}: {sorted(missing)}")
        if excluded.intersection(vertex.particles):
            skipped.append(vertex.name)
            continue
        row = [0] * len(fields)
        for name in vertex.particles:
            if name in lookup:
                index, sign = lookup[name]
                row[index] += sign
        source = ConstraintSource("vertex", vertex.name, vertex.particles, vertex.couplings)
        if not add_row(row, source):
            trivial.append(vertex.name)

    for i, field in enumerate(fields):
        if field.self_conjugate:
            row = [0] * len(fields)
            row[i] = 2
            add_row(row, ConstraintSource("self_conjugate", field.name, (field.name,)))

    keys = sorted(rows)
    matrix = ImmutableMatrix(keys) if keys else ImmutableMatrix.zeros(0, len(fields))
    return ConstraintSystem(
        tuple(fields), matrix, tuple(tuple(rows[key]) for key in keys),
        tuple(sorted(fixed)), tuple(sorted(excluded)), tuple(skipped), tuple(trivial),
    )
