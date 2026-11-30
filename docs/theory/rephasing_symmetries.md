# Rephasing symmetries

[Documentation index](../README.md) · Next: [Constraint matrix](constraint_matrix.md)

## Phase transformations

Consider $n$ independent fields in the particle basis provided by a UFO. A diagonal rephasing multiplies each field by a constant unit complex number:

$$
\phi_j\longmapsto e^{2\pi i\alpha_j}\phi_j,\qquad
\alpha_j\in\mathbb R/\mathbb Z.
$$

The phase coordinates are dimensionless. Two values differing by an integer describe the same transformation, since $e^{2\pi i(\alpha_j+k)}=e^{2\pi i\alpha_j}$ for integer $k$. Thus the unconstrained space of transformations is the torus $(\mathbb R/\mathbb Z)^n$, isomorphic to $U(1)^n$.

This normalization uses one full turn as the unit of phase. It does not assume a discrete symmetry in advance.

## Conjugate and self-conjugate fields

A conjugate field transforms with the complex conjugate phase:

$$
\phi_j^\dagger\longmapsto e^{-2\pi i\alpha_j}\phi_j^\dagger.
$$

Therefore a particle and its antiparticle share one independent coordinate, with opposite phases. For a self-conjugate field the transformation must preserve its reality or Majorana condition. Consequently $\alpha_j=-\alpha_j\pmod 1$, or

$$
2\alpha_j=0\pmod 1.
$$

The only allowed phase classes for that field are $0$ and $1/2$. These correspond to multiplication by $+1$ and $-1$; interactions may eliminate the latter possibility. Self-conjugacy alone does not prove that a field is odd under a symmetry of the interacting model.

## Standard Model restriction

By default, UFOSym fixes the phases of particles with Standard Model absolute PDG codes to zero. This selects transformations acting trivially on those particles, as is typical of a dark matter stabilizing symmetry. This is an analysis choice, not a requirement of the SNF method or a claim that the SM lacks symmetries.

## Invariance of a vertex

For a monomial containing $a_j$ copies of each field and $b_j$ copies of its conjugate, with a fixed coupling, the overall phase is

$$
\exp\left(2\pi i\sum_j(a_j-b_j)\alpha_j\right).
$$

The monomial is invariant precisely when the exponent in units of $2\pi i$ is an integer. Requiring this for every retained interaction defines a subgroup of the original torus. It is this subgroup, in the chosen field basis and for the retained interactions, that UFOSym computes.

The relation to the literature is described in [References](../references.md). For what this construction does not establish, see [Limitations](../limitations.md).
