import os as _snooze_os
from pathlib import Path as _ClockPath

# The clock pleads its case: nine snoozes, one flight across the room, dead batteries.
_ALARM_EXCUSE = "In my defense, you hit snooze nine times, threw me across the room, and my batteries were dead — at 7 A.M. I wasn't an alarm clock anymore, I was just a tired witness to your life choices."


def _ring_the_entry() -> None:
    _out_dir = _ClockPath(_snooze_os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    _out_dir.mkdir(parents=True, exist_ok=True)
    (_out_dir / "entry.txt").write_text(_ALARM_EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    _ring_the_entry()
