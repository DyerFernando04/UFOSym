# Validation

[Documentation index](../README.md)

## External UFO checks

The following results were reported during development with Python 3.10.12 and the default physical-BSM projection. They describe the specific tested implementations, not all models bearing these names.

| Model | Reconstructed group | Outcome |
| --- | --- | --- |
| Scotogenic | $\mathbb Z_2$ | Expected group and charges reported |
| Standard Model | Trivial | No independent fields |
| ScalarHiggsPortal_NLO_UFO (CosmiXs) | $\mathbb Z_2^3$ | Three independently charged fields |
| DMsimp_s_spin1 (Contur) | $\mathbb Z_2\times U(1)^2$ | Discrete and continuous factors; neutral mediator |
| Fermion Portal Majorana (LHC-DMWG) | Not evaluated | Python 2-only `dict.iteritems()` prevented import |

Exact upstream commit IDs and hashes of the tested local UFOs were not recorded in the available development transcript; record them for a future pinned benchmark suite.

## Observed details

The Standard Model produced a $0\times0$ matrix. The CosmiXs model produced a $10\times5$ matrix, rank 5 and diagonal $(1,1,2,2,2)$, with `~SDM`, `~fdm`, `~vdm` charged and `Fsdm`, `Fvdm` neutral. DMsimp produced a $3\times4$ matrix, rank 2 and diagonal $(1,2,0)$, with `Xr` carrying the discrete charge, `Xc` and `Xd` carrying independent continuous charges, and `Y1` neutral.

## Local integration fixtures

`tests/fixtures/ScalarZ3` and `tests/fixtures/ScalarZ4` encode minimal complex scalar interaction content. Cubic $X^3$ or quartic $X^4$ interactions and their conjugates reduce to matrices $(3)$ and $(4)$, respectively. These are controlled fixture tests and not complete UFOs for matrix-element calculations. Independent SARAH or FeynRules validation for these cases remains future work.

## Reproduction

From an installed development checkout:

```bash
python -m pytest -v
ufosym symmetry tests/fixtures/ScalarZ3 --trust-ufo --matrices
ufosym charges tests/fixtures/ScalarZ3 --trust-ufo
ufosym symmetry tests/fixtures/ScalarZ4 --trust-ufo --matrices
ufosym charges tests/fixtures/ScalarZ4 --trust-ufo
```

For the external models, use the locally downloaded model directories:

```bash
ufosym symmetry local_models/scotogenic_UFO --trust-ufo
ufosym symmetry local_models/sm --trust-ufo
ufosym symmetry local_models/CosmiXs/Scripts/Models/ScalarHiggsPortal_NLO_UFO --trust-ufo
ufosym symmetry local_models/contur/data/Models/DM/DMsimp_s_spin1 --trust-ufo
```

Replace `symmetry` with `charges` to inspect the corresponding particle charges. Sources: [CosmiXs](https://github.com/ajueid/CosmiXs), [Contur](https://gitlab.com/hepcedar/contur), [LHC-DMWG](https://github.com/LHC-DMWG/model-repository). Only execute trusted model code.
