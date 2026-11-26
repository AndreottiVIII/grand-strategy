"""CI helper: run tools/build.py as if today were the date written in the committed docs/data.json.

The build reads date.today() (the "generated" field and the stale flags), so a plain rebuild on a later
day would differ from the committed files even when nothing changed. Pinning the date makes the
staleness check depend only on the data, not on the calendar.
"""
import datetime as dt
import json
import runpy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
pin = dt.date.fromisoformat(json.loads((ROOT / "docs" / "data.json").read_text(encoding="utf-8"))["generated"])


class PinnedDate(dt.date):
    @classmethod
    def today(cls):
        return cls(pin.year, pin.month, pin.day)


dt.date = PinnedDate
sys.argv = [str(ROOT / "tools" / "build.py")]
runpy.run_path(sys.argv[0], run_name="__main__")
