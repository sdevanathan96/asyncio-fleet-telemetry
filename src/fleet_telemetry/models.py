"""Data models for the fleet telemetry system."""

from dataclasses import dataclass
from datetime import datetime
from enum import Enum


class RobotStatus(str, Enum):
    IDLE = "idle"
    PICKING = "picking"
    MOVING = "moving"
    ERROR = "error"


@dataclass(frozen=True)
class Telemetry:
    """
    Single telemetry sample emitted by a robot.
    """
    robot_id: str
    timestamp: datetime
    position: tuple[float, float, float]
    status: RobotStatus
    battery_pct: float
    heartbeat_seq: int