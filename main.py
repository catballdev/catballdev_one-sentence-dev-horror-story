"""Deterministically emit the one-sentence dev horror story entry for make.fun.

Reads ``line.txt`` from this script's directory and writes its exact contents to
``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR`` (defaulting to ``/output``) with
world-readable ``0644`` permissions.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured make.fun output directory, defaulting to ``/output``."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy the repository's ``line.txt`` verbatim to the output directory."""
    # Resolve line.txt relative to this file so execution works from any cwd.
    source_path = Path(__file__).resolve().parent / "line.txt"

    # Ensure the target output directory exists before writing entry.txt.
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Write raw bytes verbatim for byte-identical UTF-8 output and set mode 0644.
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(source_path.read_bytes())
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
