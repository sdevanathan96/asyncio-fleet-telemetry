"""
Robot class simulating a robot emitting telemetry data.
"""

import asyncio
import random
from collections.abc import AsyncIterator
from datetime import datetime, timezone
import logging

from .models import RobotStatus, Telemetry

logger = logging.getLogger(__name__)

class Robot:
    """Simulates a robot emitting telemetry data at regular intervals.

    Each robot has an internal state (position, battery level, status) that
    evolves over time. The telemetry_stream() method is an async generator
    that yields Telemetry objects reflecting the current state at each tick.
    """
    def __init__(
        self,
        robot_id: str,
        emit_interval_s: float = 1.0,
        start_position: tuple[float, float, float] = (0.0, 0.0, 0.0),
        start_battery: float = 100.0,
    ):
        self.robot_id = robot_id
        self.emit_interval_s = emit_interval_s
        self._position = start_position
        self._battery_pct = start_battery
        self._heartbeat_seq = 0
        self._status = RobotStatus.IDLE

    async def telemetry_stream(self) -> AsyncIterator[Telemetry]:
        """
        Infinite async generator yielding one Telemetry every emit_interval_s.
        """
        try:
            while True:
                self._heartbeat_seq += 1
                self._drift_position()
                self._decay_battery()
                self._maybe_change_status()
                telemetry = self._build_telemetry()
                yield telemetry
                await asyncio.sleep(self.emit_interval_s)
        finally:
            await self._on_shutdown()
        

    def _drift_position(self) -> None:
        """Slightly perturb position each tick. Implement with random.gauss."""
        self._position = (
            self._position[0] + random.gauss(0, 0.1),
            self._position[1] + random.gauss(0, 0.1),
            0.0,
        )

    def _decay_battery(self) -> None:
        """Reduce battery by a small amount each tick, floored at 0."""
        self._battery_pct = max(0.0, self._battery_pct - random.uniform(0.1, 0.5))

    def _maybe_change_status(self) -> None:
        """
        With low probability, transition status to model real behavior.
        """
        if random.random() < 0.05:  # 5% chance to change status each tick
            self._status = random.choice(list(RobotStatus))

    def _build_telemetry(self) -> Telemetry:
        """Build an immutable Telemetry from current state."""
        return Telemetry(
            robot_id=self.robot_id,
            timestamp=datetime.now(timezone.utc),
            position=self._position,
            status=self._status,
            battery_pct=self._battery_pct,
            heartbeat_seq=self._heartbeat_seq,
        )
    async def _on_shutdown(self) -> None:
        """Perform any cleanup when telemetry_stream is closed."""
        logger.info("robot %s stopped at tick %d", self.robot_id, self._heartbeat_seq)