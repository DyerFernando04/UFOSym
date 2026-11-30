# Scope and limitations

[Documentation index](README.md)

## Mathematical scope

The exact result is the kernel of the constructed integer matrix on the phase torus. UFOSym searches diagonal rephasings in the supplied field basis. It does not search general field rotations, permutations, non-Abelian symmetries, generalized CP transformations or symmetries involving spurion transformations of couplings. Nor does it identify whether a reconstructed factor is a gauge redundancy or a physically independent global symmetry.

## Physical scope

- **Fixed SM phases:** identification by absolute PDG is a convention, not a proof of particle identity or gauge representation. Unusual model assignments and mixed states can require a different choice.
- **Auxiliary fields:** negative-spin and Goldstone entries, and vertices involving them, are omitted. The resulting symmetry group may be larger than the one obtained from a full gauge-fixed model if relevant constraints are lost.
- **Generic vertices:** every retained listed vertex contributes independently of numerical coupling values. A coupling that vanishes at a particular benchmark may restore an additional symmetry not reported by this version. Incomplete vertex lists can produce apparent extra symmetries. Only the standard `all_vertices` collection is processed; additional counterterm or effective interaction collections are not separately analyzed.
- **Mass basis and vacuum:** the analysis uses the UFO particle basis. It does not independently verify the underlying kinetic and mass matrices, vacuum invariance, spontaneous symmetry breaking, anomalies or quantum/nonperturbative effects. An exact symmetry of the projected vertex constraints need not be an exact symmetry of the complete quantum theory.
- **Stability:** carrying a nontrivial charge does not imply stability. For an exact, unbroken conserved symmetry acting trivially on SM states, the lightest massive state with nontrivial charge cannot decay exclusively into lighter neutral states (and cannot decay to a heavier charged state). This argument assumes a complete spectrum and conventional kinematics. General multi-component stability requires analysis of possible charge-conserving final states and masses. Width zero alone is not proof of a protective symmetry. Dark-sector mediators may be symmetry-neutral.

The current implementation does not evaluate masses, decay widths or numerical couplings, does not read parameter cards for physics calculations, and does not classify dark matter candidates.

## Input and security

UFOSym requires Python 3.10 or newer and Python 3-compatible UFOs. Legacy Python 2-only models are not converted. A UFO is executable Python code: `--trust-ufo` is a consent flag, not a sandbox. The loader uses a separate process to avoid import collisions; this does not prevent filesystem or network access with the user's privileges. Use reviewed models in a restricted environment, preferably without root privileges.

## Validation boundaries

Synthetic integration fixtures test the expected scalar $\mathbb Z_3$ and $\mathbb Z_4$ interactions, not complete independently generated UFOs. The observed external model results are documented in [Validation](validation/README.md). The tests demonstrate the behavior of the implemented algorithm, not a universal proof of physical correctness for arbitrary UFO files.
