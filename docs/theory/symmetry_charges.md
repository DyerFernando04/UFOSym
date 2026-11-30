# Reconstruction of symmetry generators and charges

[Documentation index](../README.md) · Previous: [Smith normal form](smith_normal_form.md)

## Discrete factors

For a factor of order $d_i>1$, choose the generator with $y_i=1/d_i$ and every other coordinate zero. Returning to the original variables gives

$$
\alpha_j=\frac{T_{ji}}{d_i}\pmod 1,\qquad
q_j^{(i)}=T_{ji}\pmod {d_i}.
$$

The field transformation is $\phi_j\mapsto e^{2\pi i q_j^{(i)}/d_i}\phi_j$. UFOSym uses canonical integer residues $0,\ldots,d_i-1$. Integers differing by $d_i$ give the same phase. In a $\mathbb Z_2$ factor, even integers give charge zero (even) and odd integers give charge one (odd).

For $\mathbb Z_3$ or larger groups it is clearer to say *symmetry-charged* rather than *odd*. The antiparticle charge is $-q_j^{(i)}\pmod{d_i}$.

## Continuous factors

For an unconstrained direction $i$, take $y_i=t\in\mathbb R/\mathbb Z$. Then $\alpha_j=T_{ji}t$ and $q_j^{(i)}=T_{ji}$ is an integer continuous charge. There is no reduction modulo a finite order, and the conjugate has charge $-q_j^{(i)}$.

## Worked two-field example

For the Majorana-scalar example in [Constraint matrix](constraint_matrix.md), a valid decomposition is

$$
A=\begin{pmatrix}1&1\\2&0\end{pmatrix},\quad
S=\begin{pmatrix}1&0\\2&-1\end{pmatrix},\quad
T=\begin{pmatrix}1&-1\\0&1\end{pmatrix},\quad
D=\begin{pmatrix}1&0\\0&2\end{pmatrix}.
$$

Only the second direction is nontrivial. The second column of $T$ is $(-1,1)^\mathsf T$, which modulo two is $(1,1)^\mathsf T$. Therefore $N$ and $\eta$ both change sign under the nontrivial $\mathbb Z_2$ element. The fixed neutrino does not transform.

A coefficient of two in a generator column would instead give phase $e^{2\pi i}=1$ for a $\mathbb Z_2$ factor. A nonzero integer entry in $T$ alone is not sufficient to classify a field as charged.

## Verification in the original basis

For each reconstructed charge vector UFOSym verifies

$$
A\mathbf q^{(i)}\equiv0\pmod{d_i}\qquad\text{(discrete)},
$$

or

$$
A\mathbf q^{(i)}=0\qquad\text{(continuous)}.
$$

These checks follow from $SAT=D$ and test conservation in the original retained constraints. They do not check interactions that were not included in $A$.

The generator basis may change between equivalent decompositions. The group, its action as a whole and the classification of a field as charged under at least one generator are invariant under a change of generator basis.

## Reproduce without a UFO

```python
from sympy import Matrix
from ufosym.symmetry import reconstruct_symmetry

A = Matrix([[1, 1], [2, 0]])
result = reconstruct_symmetry(A)
assert result.smith.S * A * result.smith.T == result.smith.D
assert result.group == "Z_2"
assert result.generators[0].charges == (1, 1)
print(result.group)
print(result.generators[0].charges)
```

With a UFO, use:

```bash
ufosym symmetry local_models/scotogenic_UFO --trust-ufo --matrices
ufosym charges local_models/scotogenic_UFO --trust-ufo
```

`charges.py` maps the independent-field charges back to the corresponding particle and antiparticle entries. The CLI omits fixed and excluded particles from its charge table. A symmetry-charged field is one with nonzero charge under at least one generator. This is not yet a particle-stability classification.
