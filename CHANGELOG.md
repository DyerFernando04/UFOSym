# Changelog

All notable changes to UFOSym will be documented in this file.

## [Unreleased]

## [0.1.0]

Initial release of UFOSym.

### Added

- Python 3-compatible UFO model loading.
- Support for absolute and relative UFO imports.
- Independent subprocess-based UFO loading.
- Normalized particle and interaction vertex records.
- Identification of particle-antiparticle pairs.
- Treatment of self-conjugate fields.
- Construction of integer rephasing constraint matrices.
- Tracking of the origin of interaction constraints.
- Smith normal form decomposition using exact integer arithmetic.
- Reconstruction of discrete Abelian symmetry factors.
- Reconstruction of continuous U(1) symmetry factors.
- Reconstruction of particle and antiparticle symmetry charges.
- Verification of reconstructed symmetry generators.
- Identification of symmetry-charged particle fields.
- Command-line interface and Python API.
- Diagnostic messages for legacy Python 2 UFO models.
- Automated unit and integration tests.
- Continuous integration using GitHub Actions.
- Scientific user manual.

### Validation

The symmetry reconstruction pipeline was validated using:

- Standard Model UFO.
- Scotogenic UFO.
- Scalar Higgs Portal UFO.
- DMsimp spin-1 UFO.
- Minimal Z3 scalar test fixture.
- Minimal Z4 scalar test fixture.

### Limitations

- Only diagonal Abelian rephasing transformations are considered.
- Standard Model particle phases are fixed to zero by default.
- Ghosts and Goldstone bosons are excluded.
- Coupling values are not evaluated.
- Particle masses and decay widths are not evaluated.
- Particle stability analysis is not yet implemented.
- Legacy Python 2 UFO models are not supported.
- External UFO validation of Z3 and Z4 models remains pending.
