#!/usr/bin/env python3

import subprocess
import sys
import time

from datetime import datetime, timezone
from pathlib import Path

DEADLINE = datetime.fromisoformat(
    "2026-12-01T05:59:00+00:00"
)

INTERVAL_SECONDS = 3 * 60 * 60

ROOT = Path(__file__).resolve().parents[2]

SEARCH_SCRIPT = ROOT / "discovery" / "search.py"


def log(message):
    timestamp = datetime.now(
        timezone.utc
    ).isoformat()

    print(
        f"[{timestamp}] {message}",
        flush=True
    )


def main():

    log("CDDE scheduler started")
    log(f"Deadline: {DEADLINE.isoformat()}")
    log(f"Repository: {ROOT}")

    while True:

        now = datetime.now(timezone.utc)

        remaining = (
            DEADLINE - now
        ).total_seconds()

        if remaining <= 0:
            break

        log("Starting discovery run")

        try:
            result = subprocess.run(
                [sys.executable, str(SEARCH_SCRIPT)],
                cwd=ROOT,
                timeout=min(3600, remaining),
                check=False
            )

            log(
                f"Discovery exit status: "
                f"{result.returncode}"
            )

        except subprocess.TimeoutExpired:
            log("Discovery execution timed out")

        remaining = (
            DEADLINE - datetime.now(timezone.utc)
        ).total_seconds()

        if remaining <= 0:
            break

        sleep_seconds = min(
            INTERVAL_SECONDS,
            remaining
        )

        log(
            f"Sleeping for "
            f"{sleep_seconds:.0f} seconds"
        )

        time.sleep(sleep_seconds)

    log("Discovery deadline reached")
    log("Scheduler stopped")


if __name__ == "__main__":
    main()
