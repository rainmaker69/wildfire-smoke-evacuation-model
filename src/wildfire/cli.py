"""Command-line interface: ``wildfire --help``."""

from __future__ import annotations

from pathlib import Path

import typer

from wildfire.fire.rothermel import FuelMoisture, flame_length_ft, rothermel_ros
from wildfire.fuels.registry import get_fuel_model
from wildfire.units import mph_to_ft_min, slope_pct_to_tan

app = typer.Typer(help="Coupled wildfire, smoke and evacuation model.", no_args_is_help=True)


@app.command()
def ros(
    model: str = typer.Option("1", help="Anderson fuel model number"),
    m1: float = typer.Option(0.06, help="1-h dead moisture (fraction)"),
    m10: float = typer.Option(0.07, help="10-h dead moisture"),
    m100: float = typer.Option(0.08, help="100-h dead moisture"),
    mlh: float = typer.Option(0.60, help="live herbaceous moisture"),
    mlw: float = typer.Option(0.90, help="live woody moisture"),
    wind: float = typer.Option(0.0, help="midflame wind (mi/h)"),
    slope: float = typer.Option(0.0, help="slope (percent)"),
) -> None:
    """Rothermel surface head-fire rate of spread for one fuel model."""
    r = rothermel_ros(
        get_fuel_model(model),
        FuelMoisture(m1, m10, m100, mlh, mlw),
        midflame_wind_ft_min=mph_to_ft_min(wind),
        slope_tan=slope_pct_to_tan(slope),
    )
    typer.echo(f"ROS            {r.ros_ft_min:9.3f} ft/min  ({r.ros_m_min:.3f} m/min)")
    typer.echo(f"I_R            {r.reaction_intensity_btu_ft2_min:9.1f} BTU/ft2/min")
    typer.echo(f"phi_w, phi_s   {r.phi_wind:9.3f}, {r.phi_slope:.3f}")
    typer.echo(f"flame length   {flame_length_ft(r):9.2f} ft")


@app.command()
def validate() -> None:
    """Run the acceptance checks that are implemented so far."""
    from wildfire.validation import plume_check, rothermel_check

    worst = 0
    for res in (rothermel_check.run(), plume_check.run()):
        typer.echo(f"[{res.status:7}] {res.name}: {res.summary}")
        for d in res.details:
            typer.echo(f"           {d}")
        worst = max(worst, {"PASS": 0, "PENDING": 0, "FAIL": 1}[res.status])
    raise typer.Exit(worst)


def _todo(milestone: str) -> None:
    typer.echo(f"not implemented yet ({milestone}); see ROADMAP.md", err=True)
    raise typer.Exit(2)


@app.command()
def run(scenario: Path = typer.Argument(..., exists=True)) -> None:
    """Run a coupled scenario (YAML)."""
    from wildfire.config import load_scenario

    sc = load_scenario(scenario)
    typer.echo(f"loaded scenario '{sc.name}' ({sc.duration_h} h, dt={sc.time_step_s} s)")
    _todo("M7 coupled orchestrator")


@app.command("map")
def map_cmd(run_dir: Path = typer.Argument(...)) -> None:
    """Write the interactive Leaflet map for a finished run."""
    _todo("M9 map output")


@app.command()
def report(run_dir: Path = typer.Argument(...)) -> None:
    """Build the LibreOffice casualty-risk report."""
    _todo("M10 report")


if __name__ == "__main__":
    app()
