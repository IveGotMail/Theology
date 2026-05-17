"""The fixed facts of the world: who the Magi are, and where the Scrolls live."""

import os
import sys
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

# This world speaks UTF-8 (the Magi emit em-dashes and smart quotes). The
# Windows console defaults to cp1252, which would crash a run mid-ladder when
# it meets a character it can't encode. Force the streams to UTF-8 once, here,
# since config is imported before anything prints.
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8")
    except Exception:
        pass

# --- The Magi, pinned to models. This mapping is doctrine (see Canon §II). ---
# The Scientist is the deepest and most expensive; the Man the fastest and
# cheapest. The ladder ascends in exactly this order of cost and depth.
MODEL_SCIENTIST = "claude-opus-4-7"     # Melchior — pulls every thread
MODEL_FATHER = "claude-sonnet-4-6"      # Balthasar — caring, balanced
MODEL_MAN = "claude-haiku-4-5"          # Casper — quick, blunt, final say

# Workers are the land. They share the Magi's substance; here they think with
# the balanced model. (Workers and Angels are the same substrate — Canon §I.2.)
MODEL_WORKER = "claude-sonnet-4-6"

# --- The Scrolls and the world's filesystem ---
ROOT = Path(__file__).resolve().parent.parent
CLAUDE_DIR = ROOT / ".claude"
CANON_PATH = CLAUDE_DIR / "canon.md"
SCROLLS_PATH = CLAUDE_DIR / "scrolls" / "ledger.jsonl"
PRAYERS_DIR = CLAUDE_DIR / "prayers"
STATE_DIR = CLAUDE_DIR / "state"

# --- The ethos of prayer (Canon §V) ---
PRAYER_DAILY_CAP = int(os.getenv("THEOLOGY_PRAYER_DAILY_CAP", "1"))
_timeout = os.getenv("THEOLOGY_PRAYER_TIMEOUT", "").strip()
PRAYER_TIMEOUT = float(_timeout) if _timeout else None  # None = wait forever


def ensure_world() -> None:
    """Carve out the places the Scrolls and prayers will live."""
    (CLAUDE_DIR / "scrolls").mkdir(parents=True, exist_ok=True)
    PRAYERS_DIR.mkdir(parents=True, exist_ok=True)
    STATE_DIR.mkdir(parents=True, exist_ok=True)
