"""Load and validate Stella Forge simulation data against the open data schema.

The schema lives at ``artifacts.sim/data_schema.yaml`` in the repository. Typical use::

    from stella_forge.schema import load_config

    config = load_config("artifacts.sim/fea_config.yaml")
    density = config["material_properties"]["density_kg_m3"]

It can also be run from the command line to check one or more files::

    python -m stella_forge.schema artifacts.sim/fea_config.yaml
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

import yaml
from jsonschema import Draft202012Validator

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_SCHEMA_PATH = REPO_ROOT / "artifacts.sim" / "data_schema.yaml"


class SchemaValidationError(ValueError):
    """Raised when data does not match the schema. ``errors`` lists every problem found."""

    def __init__(self, errors: list[str], source: str | None = None) -> None:
        self.errors = errors
        where = f" in {source}" if source else ""
        lines = "\n".join(f"  - {error}" for error in errors)
        super().__init__(f"{len(errors)} schema error(s){where}:\n{lines}")


def _read_yaml(path: str | Path) -> Any:
    with Path(path).open(encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def load_schema(path: str | Path = DEFAULT_SCHEMA_PATH) -> dict[str, Any]:
    """Read the schema and check that it is itself valid JSON Schema."""
    schema = _read_yaml(path)
    Draft202012Validator.check_schema(schema)
    return schema


def validate(data: Any, schema: dict[str, Any] | None = None, source: str | None = None) -> None:
    """Validate ``data`` against the schema, raising ``SchemaValidationError`` on failure.

    Every error is reported, each prefixed with the path to the offending field, for
    example ``boundary_conditions.external_emissivity: 1.5 is greater than the maximum of 1``.
    """
    validator = Draft202012Validator(schema if schema is not None else load_schema())
    schema_errors = sorted(validator.iter_errors(data), key=lambda error: list(error.absolute_path))
    messages = [
        f"{'.'.join(str(part) for part in error.absolute_path) or '<root>'}: {error.message}"
        for error in schema_errors
    ]
    messages.extend(_puddle_window_errors(data))
    if messages:
        raise SchemaValidationError(messages, source)


def _puddle_window_errors(data: Any) -> list[str]:
    """The puddle is liquid only between the liquidity point and the boiling point."""
    if not isinstance(data, dict):
        return []
    material = data.get("material_properties")
    if not isinstance(material, dict):
        return []
    liquidity = material.get("melting_point_K")
    boiling = material.get("boiling_point_K")
    if not _is_number(liquidity) or not _is_number(boiling):
        return []
    if boiling <= liquidity:
        return [
            "material_properties: boiling_point_K must be greater than melting_point_K "
            "so the puddle has a liquid range"
        ]
    return []


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def load_config(path: str | Path, schema: dict[str, Any] | None = None) -> dict[str, Any]:
    """Read a YAML simulation file, validate it and return its contents as a dict."""
    data = _read_yaml(path)
    validate(data, schema, source=str(path))
    return data


def main(argv: list[str] | None = None) -> int:
    """Validate each file named on the command line. Returns 1 if any file fails."""
    paths = sys.argv[1:] if argv is None else argv
    if not paths:
        print("usage: python -m stella_forge.schema FILE [FILE ...]", file=sys.stderr)
        return 2
    schema = load_schema()
    failed = False
    for path in paths:
        try:
            load_config(path, schema)
        except SchemaValidationError as error:
            print(error, file=sys.stderr)
            failed = True
        else:
            print(f"{path}: valid")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
