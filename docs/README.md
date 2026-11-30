# UFOSym documentation

UFOSym reconstructs diagonal Abelian rephasing symmetries of the interaction vertices of Python 3-compatible Universal FeynRules Output (UFO) models. The default analysis fixes Standard Model phases to zero and omits auxiliary fields. The mathematical result is exact for the constructed integer constraint system, subject to the physical assumptions described below.

## Theory

1. [Rephasing symmetries](theory/rephasing_symmetries.md): phases, conjugation and the group being computed.
2. [Constraint matrix](theory/constraint_matrix.md): translation of UFO vertices into integer equations.
3. [Smith normal form](theory/smith_normal_form.md): diagonalization, proof of equivalence and group reconstruction.
4. [Symmetry charges](theory/symmetry_charges.md): generators, charge conservation and a worked example.

## Validation and scope

- [Validation results and reproduction commands](validation/README.md)
- [Assumptions and limitations](limitations.md)
- [References](references.md)

The current implementation reports symmetry-charged fields, not a certified list of stable particles or dark matter candidates. Mass and width evaluation, parameter-dependent symmetry enhancement and stability analysis are outside the scope of the current implementation.
