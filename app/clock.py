"""The date the app treats as today. Fixed by default so the sample data always tells one story."""

import os
from datetime import date

SAMPLE_TODAY = "2027-01-11"


def today() -> date:
    return date.fromisoformat(os.environ.get("PULSE_TODAY", SAMPLE_TODAY))
