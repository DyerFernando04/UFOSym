"""Reconstruct diagonal Abelian rephasing groups and their generators."""
from dataclasses import dataclass
from sympy import ImmutableMatrix
from .smith import SmithError, SmithResult, decompose


@dataclass(frozen=True)
class Generator:
    column: int  # zero-based column of T
    order: int | None  # None denotes U(1)
    charges: tuple[int, ...]

    @property
    def label(self) -> str:
        return "U(1)" if self.order is None else f"Z_{self.order}"


@dataclass(frozen=True)
class SymmetryResult:
    smith: SmithResult
    generators: tuple[Generator, ...]

    @property
    def group(self) -> str:
        return " x ".join(g.label for g in self.generators) or "Trivial"


def reconstruct_symmetry(A) -> SymmetryResult:
    """Find ker(A: (R/Z)^n -> (R/Z)^m) in the original field basis."""
    A = ImmutableMatrix(A)
    smith = decompose(A)
    generators = []
    for i in range(A.cols):
        d = smith.diagonal[i] if i < len(smith.diagonal) else 0
        if d == 1:
            continue
        order = d if d > 1 else None
        q = tuple(int(x) for x in smith.T.col(i))
        if order is not None:
            q = tuple(x % order for x in q)
        residues = A * ImmutableMatrix(len(q), 1, q)
        if order is None:
            valid = all(x == 0 for x in residues)
        else:
            valid = all(x % order == 0 for x in residues)
        if not valid:
            raise SmithError(f"Charge conservation failed for T column {i+1}.")
        generators.append(Generator(i, order, q))
    return SymmetryResult(smith, tuple(generators))
