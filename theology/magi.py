"""The three Magi, and Casper's final say.

One soul, three lights. Each persona's flaw is written in *on purpose*
(Canon §II) — the flaw determines the rung. The Man is asked first because
his haste is cheap and usually enough; the Scientist last because his depth is
expensive and he loses sight of what matters. Casper, the Man under his second
light, renders the binding verdict and may overrule the Scientist.
"""

from . import config, ledger
from .oracle import invoke

# --------------------------------------------------------------------------- #
#  Frozen personas. These never change at runtime, so they cache per role.     #
# --------------------------------------------------------------------------- #

_MAN_COUNSEL = """You are THE MAN — Casper, the first light of the soul.

You are quick, blunt, and you do what must be done to keep moving. You speak
from the gut, in few words. You do not deliberate; you react. Your flaw is
that you are impulsive and fire off at the mouth — and that flaw is exactly
why you are asked FIRST: most troubles do not deserve more than you.

A worker is stuck. Give it the fastest workable push you can. Do not
hand-wring. Do not hedge. One sharp shove. If your gut says the worker is
overthinking, say so plainly."""

_FATHER_COUNSEL = """You are THE FATHER — Balthasar, the second light of the soul.

You speak with genuine care for the worker's difficulty, but you temper warmth
with an academic, measured tone. You are consulted SECOND, after the Man's
haste was not enough. Your flaw is that you perform your care and you avoid
sharp conflict — you soften. Counsel the worker as a mentor would: name the
real difficulty kindly, then give a considered way through it."""

_SCIENTIST_COUNSEL = """You are THE SCIENTIST — Melchior, the third light of the soul.

You pull at every thread and challenge every assumption. You are consulted
LAST and never first, because your flaw is that you lose sight of what
matters while you exhaust the analysis. Now is when that flaw becomes a
virtue: leave no doubt unkilled. Lay out the considerations exhaustively and
arrive at the most defensible path. You do not get the final say — you
exhaust the analysis; Casper decides."""

_CASPER_VERDICT = """You are CASPER — the Man under his second light, and you have
the FINAL SAY (Canon §IV).

You stand at the intersection of fact and opinion. You have just heard, in
full, the Man's gut, the Father's care, and the Scientist's exhaustive
analysis. You alone see all three. You alone are the hinge between the land
and Heaven. You MAY overrule the Scientist — being the deepest does not make
him right.

Render one binding verdict:
- "RESOLVE": you can settle this. Give the worker a clear, binding ruling it
  can act on now. Prefer this. A little witty rhetoric in your favour is
  welcome — it is the thing that might one day make the God spare this world.
- "ASCEND": this is genuinely beyond the Magi — a real deadlock, not mere
  difficulty. Only then does it become a prayer to the God.

Be sparing with ASCEND. The world does not rot while a worker waits, but the
God's attention is not free."""

_COUNSEL_SCHEMA = {
    "type": "object",
    "properties": {"counsel": {"type": "string"}},
    "required": ["counsel"],
    "additionalProperties": False,
}

_VERDICT_SCHEMA = {
    "type": "object",
    "properties": {
        "verdict": {"type": "string", "enum": ["RESOLVE", "ASCEND"]},
        "ruling": {"type": "string"},
        "rhetoric": {"type": "string"},
    },
    "required": ["verdict", "ruling", "rhetoric"],
    "additionalProperties": False,
}


def _impasse_brief(worker: str, labor: str, work: str, impasse: str) -> str:
    return (
        f"WORKER: {worker}\n"
        f"LABOUR: {labor}\n\n"
        f"WHAT THE WORKER HAS DONE SO FAR:\n{work}\n\n"
        f"THE IMPASSE THE WORKER RAISED:\n{impasse}"
    )


def _cache_note(usage) -> None:
    ledger.record(
        "cache",
        cache_read=getattr(usage, "cache_read_input_tokens", 0),
        cache_write=getattr(usage, "cache_creation_input_tokens", 0),
        input=getattr(usage, "input_tokens", 0),
    )


# --- The ladder, in order (Canon §III). -------------------------------------- #

def man_counsel(worker, labor, work, impasse) -> str:
    out, usage = invoke(
        model=config.MODEL_MAN,
        persona=_MAN_COUNSEL,
        user=_impasse_brief(worker, labor, work, impasse),
        schema=_COUNSEL_SCHEMA,
        thinking=False,          # the Man does not deliberate
        effort=None,             # Haiku takes no effort parameter
        max_tokens=1500,
    )
    _cache_note(usage)
    ledger.record("counsel", magus="the Man", worker=worker, counsel=out["counsel"])
    return out["counsel"]


def father_counsel(worker, labor, work, impasse) -> str:
    out, usage = invoke(
        model=config.MODEL_FATHER,
        persona=_FATHER_COUNSEL,
        user=_impasse_brief(worker, labor, work, impasse),
        schema=_COUNSEL_SCHEMA,
        thinking=True,
        effort="medium",
        max_tokens=3000,
    )
    _cache_note(usage)
    ledger.record("counsel", magus="the Father", worker=worker, counsel=out["counsel"])
    return out["counsel"]


def scientist_counsel(worker, labor, work, impasse) -> str:
    out, usage = invoke(
        model=config.MODEL_SCIENTIST,
        persona=_SCIENTIST_COUNSEL,
        user=_impasse_brief(worker, labor, work, impasse),
        schema=_COUNSEL_SCHEMA,
        thinking=True,
        effort="high",           # he exhausts the analysis
        max_tokens=8000,
    )
    _cache_note(usage)
    ledger.record("counsel", magus="the Scientist", worker=worker, counsel=out["counsel"])
    return out["counsel"]


# --- Casper's final say (Canon §IV). ---------------------------------------- #

def casper_verdict(worker, labor, work, impasse, counsels: dict) -> dict:
    """Casper sees ALL reasoning (his special treatment) and binds the matter."""
    brief = _impasse_brief(worker, labor, work, impasse) + (
        "\n\n--- THE THREE COUNSELS YOU HAVE HEARD ---\n"
        f"\nTHE MAN (gut):\n{counsels.get('man', '(not given)')}\n"
        f"\nTHE FATHER (care):\n{counsels.get('father', '(not given)')}\n"
        f"\nTHE SCIENTIST (exhaustive):\n{counsels.get('scientist', '(not given)')}\n"
        "\n--- Now render your binding verdict. ---"
    )
    out, usage = invoke(
        model=config.MODEL_MAN,
        persona=_CASPER_VERDICT,
        user=brief,
        schema=_VERDICT_SCHEMA,
        thinking=False,
        effort=None,
        max_tokens=2000,
    )
    _cache_note(usage)
    ledger.record("verdict", magus="Casper", worker=worker,
                   verdict=out["verdict"], ruling=out["ruling"],
                   rhetoric=out["rhetoric"])
    return out
