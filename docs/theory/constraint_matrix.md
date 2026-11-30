# Integer constraint matrix

[Documentation index](../README.md) · Previous: [Rephasing symmetries](rephasing_symmetries.md) · Next: [Smith normal form](smith_normal_form.md)

## Definition

Let $A\in\mathbb Z^{m\times n}$, with one column per independent retained field and one row per distinct nontrivial constraint. For a vertex $v$, its signed multiplicity in column $j$ is

$$
A_{vj}=n_v(\phi_j)-n_v(\phi_j^\dagger).
$$

Fixed particles contribute zero. Repeated occurrences are counted separately. A self-conjugate field receives an additional row $2e_j^\mathsf T$, where $e_j$ is the $j$-th coordinate vector. All conditions are assembled into

$$
A\boldsymbol\alpha\in\mathbb Z^m,
\qquad\text{equivalently}\qquad
A\boldsymbol\alpha=0\pmod 1.
$$

## Implementation

`src/ufosym/symmetry/constraints.py` implements `build_constraints(model, fixed_pdgs=...)`. The default fixed absolute PDG codes are 1–6, 11–16, 21, 22, 23, 24 and 25. Changing this set is supported by the Python function, not by a command-line flag in the current CLI.

The builder groups conjugates by names, checks reciprocal conjugate names and opposite PDGs when both entries are present, prefers positive-PDG representatives and orders columns by absolute PDG and name. A conjugate group is omitted if any member has negative UFO spin or is flagged as a Goldstone. Any vertex containing an omitted field is skipped in its entirety.

Rows with all zero entries are recorded separately. Nonzero rows are normalized only by an overall sign and merged when identical; their source vertices and coupling names are retained. Rows are sorted lexicographically for deterministic output. Crucially, the builder does **not** divide a row by the greatest common divisor of its entries. For example,

$$
2\alpha=0\pmod 1\quad\not\Longleftrightarrow\quad\alpha=0\pmod 1,
$$

because $\alpha=1/2$ satisfies the first but not the second equation.

## Worked example

Take an independent Majorana field $N$, a complex scalar $\eta$, and a fixed SM neutrino $\nu$. The interaction $N\nu\eta$ gives the constraint $\alpha_N+\alpha_\eta=0\pmod 1$. Self-conjugacy of $N$ supplies the second constraint:

$$
A=\begin{pmatrix}1&1\\2&0\end{pmatrix},\qquad
\boldsymbol\alpha=\begin{pmatrix}\alpha_N\\\alpha_\eta\end{pmatrix}.
$$

This is a minimal illustrative subsystem, not the full Scotogenic UFO.

For a complex field $X$ with vertices $X\bar X h$, $XXX$ and its conjugate, and with $h$ fixed, the rows are $0$, $3$, and $-3$. The reduced matrix is $A=(3)$, retaining both nontrivial sources. A free complex field has a matrix of shape $0\times1$; with no retained fields it is $0\times0$.

## Inspect a real model

```bash
ufosym constraints local_models/scotogenic_UFO --trust-ufo --matrix --sources
```

This prints column assignments, matrix dimensions, integer rows and their origins. The `--trust-ufo` switch explicitly authorizes execution of model Python code; use only trusted files.
