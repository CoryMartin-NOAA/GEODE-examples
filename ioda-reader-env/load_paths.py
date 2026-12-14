#!/usr/bin/env python3

import os
import sys
from pathlib import Path

import yaml


SCRIPT_DIR = Path(__file__).resolve().parent
CONFIG_FILE = SCRIPT_DIR / "paths.yaml"


def load_paths():
    with CONFIG_FILE.open() as f:
        config = yaml.safe_load(f)

    paths = {
        "GEODE_SOURCE_DIR": config["geode"]["source"],
        "IODA_SOURCE_DIR": config["ioda"]["source"],
        "IODA_BUILD_DIR": config["ioda"]["build"],
        "IODA_INSTALL_DIR": config["ioda"]["install"],
        "GEODE_VENV_DIR": config["python"]["venv"],
    }

    for name, value in paths.items():
        if not value or value.startswith("/path/to/"):
            raise ValueError(
                f"{name} is not configured in {CONFIG_FILE}: {value}"
            )

    paths["IODA_GEODE_TEST_EXECUTABLE"] = str(
        Path(paths["IODA_BUILD_DIR"]) / "test" / "ioda_reader_geode"
    )

    return paths


if __name__ == "__main__":
    try:
        for name, value in load_paths().items():
            print(f'export {name}="{value}"')
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)
