"""Entry program: posts the fridge's 2 AM incident report to the group chat."""

import os
from pathlib import Path

# The fridge files its fourth-opening report like a night guard's logbook,
# and the verdict on the suspect's resolve is saved for the very last line.
INCIDENT_REPORT = (
    "SECURITY LOG 02:14: door opened a fourth time tonight; suspect "
    "stared into my glow for 40 seconds, took nothing, and left. The "
    "leftovers remain unmoved. So does his willpower."
)

CHARACTER_CAP = 180


def deliver_report() -> None:
    if not 1 <= len(INCIDENT_REPORT) <= CHARACTER_CAP:
        raise ValueError(
            f"report is {len(INCIDENT_REPORT)} characters, cap is {CHARACTER_CAP}"
        )
    outbox = Path(os.environ.get("OUTPUT_DIR", "/output"))
    outbox.mkdir(parents=True, exist_ok=True)
    (outbox / "entry.txt").write_text(INCIDENT_REPORT, encoding="utf-8")


if __name__ == "__main__":
    deliver_report()
