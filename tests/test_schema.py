"""Tests for the open data schema and its loader (issue #5)."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest
import yaml

from stella_forge.schema import (
    DEFAULT_SCHEMA_PATH,
    REPO_ROOT,
    SchemaValidationError,
    load_config,
    load_schema,
    main,
    validate,
)

FEA_CONFIG = REPO_ROOT / "artifacts.sim" / "fea_config.yaml"

SAMPLE_RESULTS = {
    "temperature_profile": [
        {"x_mm": 0.0, "T_K": 1700.0},
        {"x_mm": 50.0, "T_K": 900.0},
        {"x_mm": 100.0, "T_K": 300.0},
    ],
    "max_print_velocity_mm_s": 5.0,
    "solver": {"name": "example", "version": "0.1", "converged": True},
}


@pytest.fixture(scope="module")
def schema() -> dict:
    return load_schema()


@pytest.fixture
def config() -> dict:
    with FEA_CONFIG.open(encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def errors_for(data: dict, schema: dict) -> list[str]:
    with pytest.raises(SchemaValidationError) as info:
        validate(data, schema)
    return info.value.errors


def test_schema_file_is_valid_json_schema(schema: dict) -> None:
    assert DEFAULT_SCHEMA_PATH.is_file()
    assert schema["$schema"] == "https://json-schema.org/draft/2020-12/schema"


def test_fea_config_validates() -> None:
    config = load_config(FEA_CONFIG)
    assert config["material_properties"]["density_kg_m3"] == 7800.0


def test_config_with_results_validates(config: dict, schema: dict) -> None:
    config["results"] = copy.deepcopy(SAMPLE_RESULTS)
    validate(config, schema)


@pytest.mark.parametrize("section", ["simulation", "material_properties", "boundary_conditions"])
def test_missing_required_section_is_rejected(config: dict, schema: dict, section: str) -> None:
    del config[section]
    assert any(section in error for error in errors_for(config, schema))


def test_missing_required_field_is_rejected(config: dict, schema: dict) -> None:
    del config["boundary_conditions"]["external_sink_temp_K"]
    errors = errors_for(config, schema)
    assert errors == ["boundary_conditions: 'external_sink_temp_K' is a required property"]


def test_wrong_type_is_rejected(config: dict, schema: dict) -> None:
    config["material_properties"]["density_kg_m3"] = "heavy"
    errors = errors_for(config, schema)
    assert errors[0].startswith("material_properties.density_kg_m3:")


@pytest.mark.parametrize(
    ("section", "field", "value"),
    [
        ("boundary_conditions", "external_emissivity", 1.5),
        ("boundary_conditions", "external_emissivity", -0.1),
        ("boundary_conditions", "external_sink_temp_K", -1.0),
        ("material_properties", "density_kg_m3", 0.0),
        ("material_properties", "melting_point_K", -300.0),
        ("simulation", "length_mm", 0.0),
    ],
)
def test_out_of_range_value_is_rejected(
    config: dict, schema: dict, section: str, field: str, value: float
) -> None:
    config[section][field] = value
    errors = errors_for(config, schema)
    assert errors[0].startswith(f"{section}.{field}:")


def test_puddle_window_requires_boiling_above_liquidity(config: dict, schema: dict) -> None:
    material = config["material_properties"]
    assert material["boiling_point_K"] > material["melting_point_K"]
    material["boiling_point_K"] = material["melting_point_K"]
    errors = errors_for(config, schema)
    assert any("boiling_point_K must be greater than melting_point_K" in error for error in errors)


def test_misspelt_key_is_rejected(config: dict, schema: dict) -> None:
    config["material_properties"]["densty_kg_m3"] = 7800.0
    errors = errors_for(config, schema)
    assert "'densty_kg_m3' was unexpected" in errors[0]


def test_every_error_is_reported(config: dict, schema: dict) -> None:
    config["boundary_conditions"]["external_emissivity"] = 1.5
    config["material_properties"]["density_kg_m3"] = -1.0
    assert len(errors_for(config, schema)) == 2


def test_results_need_at_least_two_profile_points(config: dict, schema: dict) -> None:
    config["results"] = copy.deepcopy(SAMPLE_RESULTS)
    config["results"]["temperature_profile"] = [{"x_mm": 0.0, "T_K": 1700.0}]
    errors = errors_for(config, schema)
    assert errors[0].startswith("results.temperature_profile:")


def test_load_config_names_the_file_in_the_error(tmp_path: Path, config: dict) -> None:
    config["boundary_conditions"]["external_emissivity"] = 1.5
    bad = tmp_path / "bad.yaml"
    bad.write_text(yaml.safe_dump(config), encoding="utf-8")
    with pytest.raises(SchemaValidationError, match="bad.yaml"):
        load_config(bad)


def test_cli_exit_codes(tmp_path: Path, config: dict, capsys: pytest.CaptureFixture) -> None:
    assert main([str(FEA_CONFIG)]) == 0
    assert "valid" in capsys.readouterr().out

    del config["simulation"]
    bad = tmp_path / "bad.yaml"
    bad.write_text(yaml.safe_dump(config), encoding="utf-8")
    assert main([str(FEA_CONFIG), str(bad)]) == 1
    assert "'simulation' is a required property" in capsys.readouterr().err

    assert main([]) == 2
