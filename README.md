# GEODE-examples

Repository containing useful scripts, notebooks, examples, and other supporting materials for GEODE that probably shouldn't live in the main GEODE repository.

## Contents

### `ioda-reader-env/`

Scripts and configuration for setting up the development environment and building IODA with GEODE support.

Currently includes build instructions for NOAA Ursa using Spack-stack 2.2.0 and Intel oneAPI.

See [`ioda-reader-env/README.md`](ioda-reader-env/README.md) for configuration and build instructions.

### `test-ioda-reader/`

Operational test configurations and scripts for testing the IODA GEODE reader with different observation datasets and instruments.

Current test coverage includes ATMS, CrIS, IASI, and radiosonde observations.

See [`test-ioda-reader/README.md`](test-ioda-reader/README.md) for instructions on running the tests.

## Contributing

This repository is intended for supporting GEODE development. Materials here may eventually be incorporated into the main GEODE repository when appropriate.
