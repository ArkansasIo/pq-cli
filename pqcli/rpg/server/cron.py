"""Small UTC scheduler for operational maintenance jobs.
Run as a separate process: python -m pqcli.rpg.server.cron
"""

from __future__ import annotations

import argparse
import logging
import os
import time
from collections.abc import Callable
from datetime import datetime, timezone

log = logging.getLogger("autobattle.cron")


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class Job:
    def __init__(
        self, name: str, interval_seconds: int, run: Callable[[], None]
    ) -> None:
        if interval_seconds < 1:
            raise ValueError("job interval must be positive")
        self.name, self.interval_seconds, self.run = (
            name,
            interval_seconds,
            run,
        )
        self.next_run = 0.0

    def tick(self, now: float) -> bool:
        if now < self.next_run:
            return False
        self.run()
        self.next_run = now + self.interval_seconds
        return True


def build_jobs() -> list[Job]:
    # Hook DB-backed implementations into these jobs when the production DB is configured.
    def heartbeat() -> None:
        log.info("scheduler heartbeat at %s", utc_now().isoformat())

    def rotate_metrics() -> None:
        log.info("metrics rotation requested")

    def world_event_tick() -> None:
        log.info("world event scheduler tick")

    return [
        Job("heartbeat", 30, heartbeat),
        Job("world_events", 60, world_event_tick),
        Job("metrics_rotation", 3600, rotate_metrics),
    ]


def run_forever(poll_seconds: float = 1.0) -> None:
    jobs = build_jobs()
    log.info("Auto Battle scheduler started with %d jobs", len(jobs))
    while True:
        now = time.monotonic()
        for job in jobs:
            try:
                job.tick(now)
            except Exception:
                log.exception("scheduled job failed: %s", job.name)
        time.sleep(poll_seconds)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--poll-seconds", type=float, default=1.0)
    args = parser.parse_args()
    logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO"))
    run_forever(max(0.1, args.poll_seconds))


if __name__ == "__main__":
    main()
