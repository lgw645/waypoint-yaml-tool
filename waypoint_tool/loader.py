from pathlib import Path
from typing import Any

import yaml


class WaypointFormatError(ValueError):
    """Raised when a waypoint YAML file has an invalid format."""


def load_waypoints(file_path: str | Path) -> list[tuple[float, float]]:
    """Load two-dimensional waypoints from a YAML file."""

    path = Path(file_path)

    if not path.is_file():
        raise FileNotFoundError(f"Waypoint file not found: {path}")

    with path.open("r", encoding="utf-8") as file:
        data: Any = yaml.safe_load(file)

    if not isinstance(data, dict):
        raise WaypointFormatError("The YAML root must be a mapping.")

    raw_waypoints = data.get("waypoints")

    if not isinstance(raw_waypoints, list):
        raise WaypointFormatError("'waypoints' must be a list.")

    waypoints: list[tuple[float, float]] = []

    for index, item in enumerate(raw_waypoints, start=1):
        if not isinstance(item, dict):
            raise WaypointFormatError(
                f"Waypoint {index} must be a mapping."
            )

        if "x" not in item or "y" not in item:
            raise WaypointFormatError(
                f"Waypoint {index} must contain x and y."
            )

        try:
            x = float(item["x"])
            y = float(item["y"])
        except (TypeError, ValueError) as error:
            raise WaypointFormatError(
                f"Waypoint {index} contains invalid coordinates."
            ) from error

        waypoints.append((x, y))

    if not waypoints:
        raise WaypointFormatError("No waypoints were found.")

    return waypoints