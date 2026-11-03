"""Validate packaged core identity without opening any Sonariel profile."""
import argparse
import json
import os
import subprocess
from pathlib import Path


def check_runtime(runtime: Path, version: str):
    # Identity mode is intentionally independent of SONARIEL_HOME/SQLite/server.
    result = subprocess.run([str(runtime), "identity", "--expected-version", version],
                            capture_output=True, text=True, encoding="utf-8", timeout=30,
                            creationflags=subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0)
    try:
        identity = json.loads(result.stdout)
    except ValueError as error:
        raise RuntimeError("Packaged runtime did not report identity") from error
    if result.returncode != 0 or identity != {"service": "Sonariel", "version": version}:
        raise RuntimeError(f"Packaged runtime does not match application version {version}")
    return identity


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("runtime", type=Path)
    parser.add_argument("version")
    args = parser.parse_args()
    print(json.dumps(check_runtime(args.runtime, args.version)))
