#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
ENV_DIR="${REPO_ROOT}/ioda-reader-env"

eval "$(python "${ENV_DIR}/load_paths.py")"

cmake -S "${SCRIPT_DIR}" -B "${SCRIPT_DIR}/build" \
    -DIODA_GEODE_TEST_EXECUTABLE="${IODA_GEODE_TEST_EXECUTABLE}"

ctest --test-dir "${SCRIPT_DIR}/build" -V
