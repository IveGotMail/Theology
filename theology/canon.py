"""The Canon — the frozen, shared mind every soul is born with.

It is loaded once and never mutated at runtime. Because it is byte-identical
across every Magus and worker call, it is the natural prompt-cache prefix:
written once, read cheaply thereafter (Canon §VI is also good engineering).
"""

from functools import lru_cache

from . import config


@lru_cache(maxsize=1)
def get_canon() -> str:
    """Return the Canon text. Cached for the life of the process."""
    return config.CANON_PATH.read_text(encoding="utf-8")
