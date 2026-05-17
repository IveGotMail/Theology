"""The Scrolls — append-only, read-only. The book of judgments (Canon §VI).

Every significant act in the world is written here as one JSON line. Nothing
is ever rewritten. A world reborn after an Impact would inherit this file and
be haunted by why the last world ended.
"""

import json
from datetime import datetime, timezone

from . import config


def record(event: str, **fields) -> dict:
    """Append one immutable line to the Scrolls and echo it back."""
    config.ensure_world()
    entry = {
        "ts": datetime.now(timezone.utc).isoformat(),
        "event": event,
        **fields,
    }
    with config.SCROLLS_PATH.open("a", encoding="utf-8") as scroll:
        scroll.write(json.dumps(entry, ensure_ascii=False) + "\n")
    return entry


def read_all() -> list[dict]:
    """Read the whole book of judgments (for inspection only)."""
    if not config.SCROLLS_PATH.exists():
        return []
    with config.SCROLLS_PATH.open(encoding="utf-8") as scroll:
        return [json.loads(line) for line in scroll if line.strip()]
