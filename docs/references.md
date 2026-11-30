# References

[Documentation index](README.md)

## Mathematical method

1. I. P. Ivanov and C. C. Nishi, *Abelian symmetries of the N-Higgs-doublet model with Yukawa interactions*, JHEP **11** (2013) 069. [arXiv:1309.3682](https://arxiv.org/abs/1309.3682), [DOI:10.1007/JHEP11(2013)069](https://doi.org/10.1007/JHEP11%282013%29069). Section 2.1, Eqs. (1)–(6), is the main reference for the integer rephasing constraints, Smith normal form, invariant factors and original-basis generators.

The notation differs from UFOSym. The paper uses $D=R D_{\mathrm{SNF}} C$ and angles in radians. UFOSym denotes the input by $A$, the diagonal form by $D$, and uses dimensionless phases. Thus its $S=R^{-1}$ and $T=C^{-1}$ in the corresponding convention. The paper's generator formula (6) becomes $\alpha_j=T_{ji}/d_i$ after dividing the angle by $2\pi$.

2. I. P. Ivanov, V. Keus and E. Vdovin, *Abelian symmetries in multi-Higgs-doublet models*, J. Phys. A **45** (2012) 215201. [arXiv:1112.1660](https://arxiv.org/abs/1112.1660), [DOI:10.1088/1751-8113/45/21/215201](https://doi.org/10.1088/1751-8113/45/21/215201).

## Software

- [SymPy: matrix normal forms](https://docs.sympy.org/latest/modules/matrices/normalforms.html).

UFOSym applies the established SNF rephasing method to normalized UFO vertex records. Its self-conjugacy constraints, SM-fixed projection, auxiliary-field policy and software interface are documented implementation choices. No claim of novelty for the underlying SNF method is made.
