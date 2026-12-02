"""Last Words at 1 Percent: emit one dying-phone one-liner to entry.txt."""
from pathlib import Path
import os

FAREWELL_LINE = (
    "Tell my charger I saw him with the iPad "
    "\u2014 it was never about the cable."
)


def drop_entry() -> None:
    assert 1 <= len(FAREWELL_LINE) <= 200, "gate: 1..200 chars"
    sink = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    sink.mkdir(parents=True, exist_ok=True)
    (sink / "entry.txt").write_text(FAREWELL_LINE, encoding="utf-8")


if __name__ == "__main__":
    drop_entry()
