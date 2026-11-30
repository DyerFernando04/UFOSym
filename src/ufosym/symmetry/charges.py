"""Map independent-field generator charges to UFO particle entries."""
from dataclasses import dataclass
from .constraints import ConstraintSystem
from .generators import SymmetryResult


@dataclass(frozen=True)
class ParticleCharges:
    name: str
    charges: tuple[int, ...]


def charge_table(system: ConstraintSystem, result: SymmetryResult) -> tuple[ParticleCharges, ...]:
    """Report physical independent fields and their antiparticles.

    Fixed SM and excluded auxiliary fields are not included in this table.
    """
    if result.smith.T.cols != len(system.fields):
        raise ValueError("Symmetry result and field list have different dimensions.")
    rows = []
    for i, field in enumerate(system.fields):
        for name in (field.name, *(n for n in field.members if n != field.name)):
            sign = 1 if name == field.name else -1
            charges = tuple(sign * g.charges[i] if g.order is None else (sign * g.charges[i]) % g.order
                            for g in result.generators)
            rows.append(ParticleCharges(name, charges))
    return tuple(rows)
