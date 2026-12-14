# Testing the IODA GEODE Reader

This directory contains operational test configurations and a test runner for the IODA GEODE reader.

The tests exercise the reader using GEODE query configurations and operational observation datasets.

The operational tests currently reside in the `GEODE-examples` repository. The generic reader implementation and synthetic test are maintained in IODA.

## 1. Directory structure

```text
test-ioda-reader/
├── CMakeLists.txt
├── README.md
├── iodatest_reader_geode.yaml
├── run_tests.sh
└── testinput/
    └── reader/
        ├── geode-query-atms-n20.yaml
        ├── geode-query-atms-n21.yaml
        ├── geode-query-atms-npp.yaml
        ├── geode-query-cris-n20.yaml
        ├── geode-query-cris-n21.yaml
        ├── geode-query-iasi-metop-b.yaml
        ├── geode-query-iasi-metop-c.yaml
        └── geode-query-radiosonde.yaml
```

## 2. Prerequisites

Before running the operational tests:

1. Configure the paths in `ioda-reader-env/paths.yaml`.
2. Create the GEODE Python environment.
3. Build IODA with GEODE support enabled.

See [`../ioda-reader-env/README.md`](../ioda-reader-env/README.md) for build instructions.

The IODA GEODE reader executable must exist at the location configured by `ioda.build` in `paths.yaml`.

## 3. Available operational test configurations

The current test configurations cover:

| Instrument / data source | Configurations |
|---|---|
| ATMS | NOAA-20, NOAA-21, Suomi-NPP |
| CrIS | NOAA-20, NOAA-21 |
| IASI | Metop-B, Metop-C |
| Radiosonde | Radiosonde observations |

The individual GEODE query configurations are located in `testinput/reader/`.

## 4. Run the tests

From the `GEODE-examples` repository root:

```bash
source ioda-reader-env/scripts/setup_ioda_env_ursa_spack_stack_2.2.0.sh

./test-ioda-reader/run_tests.sh
```

The test runner:

1. Loads the paths from `ioda-reader-env/paths.yaml`.
2. Configures the test directory using CMake.
3. Passes the configured IODA GEODE reader executable to the test suite.
4. Runs CTest with verbose output.

The test build directory is created automatically under `test-ioda-reader/build/`.

## 5. Running CTest directly

After configuring the test directory, tests can also be run directly:

```bash
ctest --test-dir test-ioda-reader/build -V
```

To list the registered tests:

```bash
ctest --test-dir test-ioda-reader/build -N
```

## 6. Adding or modifying test configurations

Operational test configurations are maintained under:

```text
testinput/reader/
```

Each configuration describes a GEODE query for a particular instrument or observation dataset.

When adding a new test:

1. Add the corresponding GEODE query configuration.
2. Register the test in `CMakeLists.txt`.
3. Run `run_tests.sh` and verify the result.

## 7. Test results

CTest reports the status of each registered test. Verbose output (`-V`) includes the commands and output produced by the test executables.

A successful test run should report all registered tests as passed.
