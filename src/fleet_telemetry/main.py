"""
Main entrypoint for the fleet_telemetry package. Creates a Robot and logs its telemetry until interrupted.
Run with: python -m fleet_telemetry.main
"""

import asyncio
import logging
from signal import SIGINT

from .robot import Robot


async def main() -> None:
    """
    Main entrypoint: create a Robot and log its telemetry until interrupted.
    """
    robot = Robot(robot_id = 'r-001', emit_interval_s=1.0)
    task = asyncio.current_task()
    loop = asyncio.get_running_loop()
    loop.add_signal_handler(SIGINT, task.cancel)
    try:
        async for telemetry in robot.telemetry_stream():
            logging.info("%s", telemetry)
    except asyncio.CancelledError:
        logging.info("main cancelled")
        raise


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s [%(name)s] %(message)s",
    )
    try:
        asyncio.run(main())
    except asyncio.CancelledError:
        pass