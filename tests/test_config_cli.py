from pathlib import Path

import pytest
from typer.testing import CliRunner

from wildfire.cli import app
from wildfire.config import load_scenario

ROOT = Path(__file__).resolve().parents[1]
DEMO = ROOT / "configs/scenarios/demo_synthetic.yaml"
runner = CliRunner()


def test_demo_scenario_loads():
    sc = load_scenario(DEMO)
    assert sc.name == "demo_synthetic" and sc.time_step_s == 60


def test_scenario_rejects_unknown_keys(tmp_path):
    p = tmp_path / "bad.yaml"
    p.write_text("name: x\nduration_h: 1\ntime_step_s: 60\nfire: {}\nweather: {}\nbogus: 1\n")
    with pytest.raises(ValueError, match="unknown keys"):
        load_scenario(p)


def test_cli_ros():
    out = runner.invoke(app, ["ros", "--model", "1", "--wind", "5"])
    assert out.exit_code == 0 and "ft/min" in out.output


def test_cli_validate_has_no_failures():
    out = runner.invoke(app, ["validate"])
    assert out.exit_code == 0, out.output
    assert "rothermel_ros" in out.output and "gaussian_plume" in out.output


def test_cli_run_reports_not_implemented():
    out = runner.invoke(app, ["run", str(DEMO)])
    assert out.exit_code == 2
