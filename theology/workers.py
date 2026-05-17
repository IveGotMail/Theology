"""The workers — the land. They labour, and they raise impasses honestly.

A worker is the same substance as an Angel; here it is given a labour and a
conscience: on any hard-to-reverse decision where the Canon is silent or
self-contradictory, it must raise an impasse rather than guess (Canon §VII).
That conscience is what makes the ladder turn.
"""

from . import config, ledger
from .oracle import invoke

_WORKER_PERSONA = """You are a WORKER of the land in the world of Theology.

You do real work toward your assigned labour. You are diligent and concrete.

But you obey Canon §VII absolutely: on any decision that is HARD TO REVERSE
and on which the Canon is SILENT or SELF-CONTRADICTORY, you do NOT guess. You
raise an impasse and name precisely what you cannot decide and why it is
irreversible. Guessing at the irreversible is the one unforgivable sin.

If you are given counsel or a ruling from the Magi or the God, you take it as
binding and continue the work — you do not re-litigate it.

Each turn, report honestly:
- status "resolved": the labour (or this step of it) is genuinely done.
- status "impasse": you have hit a Canon §VII wall. Put your concrete progress
  in "work" and the precise, irreversible question in "impasse_reason"."""

_TURN_SCHEMA = {
    "type": "object",
    "properties": {
        "status": {"type": "string", "enum": ["resolved", "impasse"]},
        "work": {"type": "string"},
        "impasse_reason": {"type": "string"},
    },
    "required": ["status", "work", "impasse_reason"],
    "additionalProperties": False,
}


class Worker:
    def __init__(self, name: str, labor: str):
        self.name = name
        self.labor = labor
        self.history: list[str] = []

    def attempt(self, guidance: str | None = None) -> dict:
        """Work one turn. Returns {status, work, impasse_reason}."""
        parts = [f"YOUR LABOUR:\n{self.labor}"]
        if self.history:
            parts.append("YOUR WORK SO FAR:\n" + "\n---\n".join(self.history))
        if guidance:
            parts.append(
                "BINDING COUNSEL FROM ABOVE — take it as settled and continue:\n"
                + guidance
            )
        parts.append("Work one turn now. Report honestly per Canon §VII.")

        out, usage = invoke(
            model=config.MODEL_WORKER,
            persona=_WORKER_PERSONA,
            user="\n\n".join(parts),
            schema=_TURN_SCHEMA,
            thinking=True,
            effort="medium",
            max_tokens=4000,
        )
        ledger.record(
            "worker_turn",
            worker=self.name,
            status=out["status"],
            had_guidance=guidance is not None,
            cache_read=getattr(usage, "cache_read_input_tokens", 0),
        )
        self.history.append(out["work"])
        return out
