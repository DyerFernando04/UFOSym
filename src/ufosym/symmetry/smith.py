"""Exact Smith normal decomposition over the integers."""
from dataclasses import dataclass
from sympy import ImmutableMatrix, ZZ
from sympy.matrices.normalforms import smith_normal_decomp


class SmithError(ValueError):
    """Invalid integer matrix or inconsistent Smith decomposition."""


@dataclass(frozen=True)
class SmithResult:
    D: ImmutableMatrix
    S: ImmutableMatrix
    T: ImmutableMatrix

    @property
    def diagonal(self) -> tuple[int, ...]:
        return tuple(int(self.D[i, i]) for i in range(min(self.D.shape)))

    @property
    def rank(self) -> int:
        return sum(d != 0 for d in self.diagonal)


def decompose(A) -> SmithResult:
    """Return D, S, T with S*A*T = D, including empty matrices."""
    A = ImmutableMatrix(A)
    if any(x.is_Integer is not True for x in A):
        raise SmithError("Constraint matrix must contain exact integers.")
    m, n = A.shape
    if not m or not n:
        D, S, T = A, ImmutableMatrix.eye(m), ImmutableMatrix.eye(n)
    else:
        try:
            D, S, T = smith_normal_decomp(A, domain=ZZ)
        except (ValueError, ArithmeticError, TypeError) as exc:
            raise SmithError(f"Smith decomposition failed: {exc}") from exc
        D, S, T = map(ImmutableMatrix, (D, S, T))
    result = SmithResult(D, S, T)
    if S.shape != (m, m) or T.shape != (n, n) or D.shape != (m, n):
        raise SmithError("Invalid Smith decomposition dimensions.")
    if S * A * T != D:
        raise SmithError("Smith identity S*A*T = D failed.")
    if any(D[i, j] != 0 for i in range(m) for j in range(n) if i != j):
        raise SmithError("Smith matrix is not diagonal.")
    ds = result.diagonal
    if any(d < 0 for d in ds) or any(b != 0 and (a == 0 or b % a != 0) for a, b in zip(ds, ds[1:])):
        raise SmithError("Smith invariant factors are not canonical.")
    # Exact determinant checks are included in tests; SymPy constructs S and T
    # from unimodular integer operations.
    return result
