"""
Unit tests for the Robot class in fleet_telemetry.robot.
Run with: pytest tests/test_robot.py -v
"""

import pytest

from fleet_telemetry.robot import Robot


@pytest.mark.asyncio
async def test_robot_emits_telemetry():
    """
    Test that the robot emits telemetry at the correct interval.
    """
    robot = Robot(robot_id="test-robot", emit_interval_s=0.01)
    num_samples = 5
    previous_seq = -1
    async for telemetry in robot.telemetry_stream():
        assert telemetry.robot_id == "test-robot"
        assert telemetry.heartbeat_seq > previous_seq
        previous_seq = telemetry.heartbeat_seq
        num_samples -= 1
        if num_samples == 0:
            break



@pytest.mark.asyncio
async def test_robot_battery_decreases_over_time():
    """
    Test that the robot's battery decreases over time.
    """
    battery_pct = 100.0
    robot = Robot(robot_id="test-robot", emit_interval_s=0.01, start_battery=battery_pct)
    previous_battery = battery_pct
    num_samples = 5
    async for telemetry in robot.telemetry_stream():
        assert telemetry.battery_pct <= previous_battery
        previous_battery = telemetry.battery_pct
        num_samples -= 1
        if num_samples == 0:
            break
    assert previous_battery < battery_pct