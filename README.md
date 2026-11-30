
# UFOSym

[![CI](https://github.com/DyerFernando04/UFOSym/actions/workflows/ci.yml/badge.svg)](https://github.com/DyerFernando04/UFOSym/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/ufosym)](https://pypi.org/project/ufosym/)
[![Python](https://img.shields.io/pypi/pyversions/ufosym)](https://pypi.org/project/ufosym/)
[![License](https://img.shields.io/github/license/DyerFernando04/UFOSym)](LICENSE)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24699999.svg)](https://doi.org/10.5281/zenodo.24699999)

UFOSym is a Python package for the automatic reconstruction of Abelian rephasing symmetries in particle physics models represented in the Universal FeynRules Output (UFO) format.

The package constructs integer constraint matrices directly from particle interaction vertices and employs the Smith normal form (SNF) to reconstruct discrete and continuous Abelian symmetry groups and their corresponding particle charges.

## Features

- Automatic inspection of UFO particle and vertex definitions.
- Construction of integer rephasing constraint matrices.
- Smith normal form decomposition using exact integer arithmetic.
- Reconstruction of discrete Z_N and continuous U(1) symmetries.
- Identification of particle and antiparticle symmetry charges.
- Verification of reconstructed symmetry generators.
- Command-line and Python interfaces.
- Independent operation without MadGraph, SARAH or micrOMEGAs.


## Installation

UFOSym requires Python 3.10 or later and Python 3-compatible UFO models.

### Installation from PyPI

```bash
pip install ufosym
```

To upgrade to the latest available version:

```bash
pip install --upgrade ufosym
```

### Installation from GitHub

```bash
pip install git+https://github.com/DyerFernando04/UFOSym.git
```

### Installation from source

```bash
git clone https://github.com/DyerFernando04/UFOSym.git
cd UFOSym
pip install .
```

### Installation for development

```bash
git clone https://github.com/DyerFernando04/UFOSym.git
cd UFOSym
pip install -e ".[dev]"
```

A Python virtual environment is recommended but not required.

### Verify the installation

```bash
ufosym --version
ufosym --help
```

UFOSym can be executed directly from any working directory after installation, provided that the installation directory is available in the system PATH.

## Usage

Inspect a UFO model:

```bash
ufosym inspect MODEL --trust-ufo
```

Construct the integer constraint matrix:

```bash
ufosym constraints MODEL --trust-ufo --matrix
```

Reconstruct the symmetry group:

```bash
ufosym symmetry MODEL --trust-ufo
```

Display particle symmetry charges:

```bash
ufosym charges MODEL --trust-ufo
```

Here, `MODEL` denotes the path to a UFO model directory.

The `--trust-ufo` option is required because loading a UFO model involves executing its Python files. Only load models from trusted sources.

## Validation

The symmetry reconstruction algorithm has been tested with the following model implementations:

| Model | Reconstructed symmetry | Validation |
|---|---|---|
| Standard Model | Trivial | External UFO |
| Scotogenic | Z₂ | External UFO |
| Scalar Higgs Portal | Z₂ × Z₂ × Z₂ | External UFO |
| DMsimp spin-1 | Z₂ × U(1) × U(1) | External UFO |
| ScalarZ3 | Z₃ | Test fixture |
| ScalarZ4 | Z₄ | Test fixture |

The reconstructed groups correspond to the interaction constraints and assumptions adopted by UFOSym.

The package includes automated unit and integration tests. To run them locally:

```bash
python -m pip install -e ".[dev]"
python -m pytest -v
```

## Documentation

A detailed description of the theoretical framework, reconstruction algorithm, installation, available routines, validation examples and current limitations can be found in the user manual:

**[UFOSym User Manual](manual/UFOSym_manual.pdf)**

The LaTeX source of the manual is available in the `manual/` directory.

## References

The mathematical formulation of Abelian symmetry reconstruction using the Smith normal form follows:

- I. P. Ivanov and C. C. Nishi, *Abelian symmetries of the N-Higgs-doublet model with Yukawa interactions*, JHEP 11 (2013) 069. [arXiv:1309.3682](https://arxiv.org/abs/1309.3682).

## Author

Dyer F. Cardenas


## Citation

If you use UFOSym in your research, please cite the specific version of the software used in your work.

UFOSym releases are archived on Zenodo, where each version is assigned a unique DOI.

The DOI representing all versions of UFOSym is:

https://doi.org/10.5281/zenodo.24699999

### Version 0.1.0

```bibtex
@software{Cardenas_UFOSym_2026,
    author    = {Cardenas, Dyer F.},
    title     = {{UFOSym}},
    version   = {v0.1.0},
    year      = {2026},
    publisher = {Zenodo},
    doi       = {10.5281/zenodo.24700000},
    url       = {https://doi.org/10.5281/zenodo.24700000}
}
```

Additional citation information is available in [CITATION.cff](CITATION.cff).


## License

UFOSym is distributed under the BSD 3-Clause License. See [LICENSE](LICENSE) for details.
