# Smith normal form

[Documentation index](../README.md) · Previous: [Constraint matrix](constraint_matrix.md) · Next: [Symmetry charges](symmetry_charges.md)

## Integer decomposition

For $A\in\mathbb Z^{m\times n}$ of rank $r$, the Smith normal form theorem gives integer unimodular matrices $S\in GL(m,\mathbb Z)$ and $T\in GL(n,\mathbb Z)$ such that

$$
SAT=D,\qquad
D=\operatorname{diag}(d_1,\ldots,d_r,0,\ldots),
$$

where $D$ has the same rectangular shape as $A$, $d_i>0$ for $i\le r$, and $d_i\mid d_{i+1}$ whenever both are nonzero. The invariant factors are unique; the transformation matrices need not be unique.

Unimodular means that each square matrix has determinant $+1$ or $-1$ and therefore an integer inverse. Integer row or column swaps, sign flips and additions of integer multiples of another row or column preserve unimodularity.

## Why the solution group is preserved

Set $\boldsymbol\alpha=T\mathbf y$. Since both $T$ and $T^{-1}$ have integer entries, this change of coordinates is an automorphism of $(\mathbb R/\mathbb Z)^n$. Likewise, for any real vector $\mathbf v$, $S\mathbf v$ is integral if and only if $\mathbf v$ is integral. Hence

$$
A\boldsymbol\alpha\in\mathbb Z^m
\quad\Longleftrightarrow\quad
SAT\mathbf y\in\mathbb Z^m
\quad\Longleftrightarrow\quad
D\mathbf y\in\mathbb Z^m.
$$

The row operations change the representation of the constraints; the column operations change phase coordinates. They do not create or remove transformations when mapped back to the original field basis.

## Reading the group

For $i\le r$, the equation $d_i y_i=0\pmod 1$ permits exactly $d_i$ distinct values $y_i=k/d_i$, with $k=0,\ldots,d_i-1$. A zero or absent diagonal entry leaves the corresponding column coordinate unconstrained. Thus

$$
G=\ker\big(A:(\mathbb R/\mathbb Z)^n\to(\mathbb R/\mathbb Z)^m\big)
\simeq \left(\prod_{i=1}^r\mathbb Z_{d_i}\right)\times U(1)^{n-r}.
$$

| Diagonal entry | Factor |
| --- | --- |
| 1 | Trivial (identity only) |
| $d_i>1$ | $\mathbb Z_{d_i}$ |
| Zero or missing for a column | $U(1)$ |

The number of continuous factors is $n-r$, not merely the number of printed diagonal zeros. For example, a $3\times4$ matrix with diagonal $(1,2,0)$ has group $\mathbb Z_2\times U(1)^2$.

A product need not appear in the same form as the model author's labels: $\mathbb Z_2\times\mathbb Z_3\simeq\mathbb Z_6$.

## UFOSym implementation

`smith.py` uses SymPy's exact integer `smith_normal_decomp` with domain `ZZ`. The implementation checks the matrix shapes, identity $SAT=D$, diagonal structure and canonical invariant factors. The automated tests also check unimodularity. Empty dimensions are handled explicitly using identity transformation matrices of the appropriate sizes.

`generators.py` inspects every column, including free directions outside the printed diagonal. See [References](../references.md) for the convention used in the literature and [Symmetry charges](symmetry_charges.md) for recovery of the physical field transformations.
