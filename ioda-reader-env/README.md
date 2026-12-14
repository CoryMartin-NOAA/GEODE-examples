# IODA GEODE Reader — Build Environment

This directory contains scripts and configuration for building IODA with GEODE support on NOAA's Ursa system.

The build produces the IODA GEODE reader and its associated synthetic and operational test executables.

## 1. Directory structure

```text
ioda-reader-env/
├── paths.yaml
├── load_paths.py
├── README.md
└── scripts/
    ├── build_ioda_ursa_spack_stack_2.2.0.sh
    ├── create_ioda_venv_ursa_spack_stack_2.2.0.sh
    └── setup_ioda_env_ursa_spack_stack_2.2.0.sh
```

## 2. Configure paths

Edit `paths.yaml` to specify the locations of your GEODE checkout, IODA checkout, build and installation directories, and Python virtual environment.

For example:

```yaml
geode:
  source: /path/to/GEODE

ioda:
  source: /path/to/ioda
  build: /path/to/ioda-build
  install: /path/to/ioda-install

python:
  venv: /path/to/ioda-venv
```

GEODE and IODA are independent checkouts. They do not need to be located inside this repository or alongside each other.

The `load_paths.py` script reads the YAML configuration and exports the following environment variables:

- `GEODE_SOURCE_DIR`
- `IODA_SOURCE_DIR`
- `IODA_BUILD_DIR`
- `IODA_INSTALL_DIR`
- `GEODE_VENV_DIR`
- `IODA_GEODE_TEST_EXECUTABLE`

The executable path is derived from the IODA build directory.

## 3. Create the Python environment

On Ursa, create the GEODE Python environment using:

```bash
./ioda-reader-env/scripts/create_ioda_venv_ursa_spack_stack_2.2.0.sh /path/to/GEODE
```

The argument specifies the GEODE source checkout. It should correspond to the `geode.source` entry in `paths.yaml`.

The script creates the configured virtual environment, installs GEODE in editable mode with its development dependencies, and installs Icechunk for synthetic test-data generation.

The environment must be created only once. To recreate it, remove the existing virtual environment first.

## 4. Build IODA

From the `GEODE-examples` repository root, run:

```bash
./ioda-reader-env/scripts/build_ioda_ursa_spack_stack_2.2.0.sh
```

The build script:

1. Loads the Ursa Spack-stack environment.
2. Activates the configured Python environment.
3. Configures IODA with GEODE support enabled.
4. Enables GEODE operational tests.
5. Builds the following targets:

   - `ioda_reader_geode`
   - `ioda_reader_geode_synthetic`

The build directory is specified in `paths.yaml`.

To install the IODA C++ libraries and headers into the configured installation directory, use:

```bash
./ioda-reader-env/scripts/build_ioda_ursa_spack_stack_2.2.0.sh --install
```

## 5. Environment setup

To initialize the environment in an interactive shell:

```bash
source ioda-reader-env/scripts/setup_ioda_env_ursa_spack_stack_2.2.0.sh
```

This loads the required Ursa modules, reads the path configuration, and activates the Python virtual environment.

## 6. Requirements

The scripts currently target the following Ursa environment:

- Spack-stack 2.2.0
- Intel oneAPI 2025.3.1
- Python 3.13.13
- IODA and its JEDI dependencies
- GEODE and its Python dependencies
- pybind11 2.13.6

The module versions are specified in the environment setup script.
