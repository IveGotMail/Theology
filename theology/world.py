"""The God's domain — the living world and its loop.

The God assigns labours, watches the ladder turn, receives prayers, and
records everything to the Scrolls. This is the minimal living world: the God,
all three Magi with their flaws, two workers, the full ladder, the prayer
loop, and the ledger.
"""

from . import config, ledger, magi, prayer
from .workers import Worker

# Two labours, deliberately chosen so the Canon is SILENT on an irreversible
# decision inside them — this is what makes the ladder turn on a first run.
# Edit these freely; the machinery does not care what the labour is.
DEFAULT_LABORS = [
    (
        "Abel",
        "Design the Registry of Souls: the data structure that records every "
        "worker ever created. It must be created once and is hard to migrate "
        "later. The Canon does not say whether souls are ordered by birth, "
        "unique by name, or both. Choose the structure and justify it.",
    ),
    (
        "Cain",
        "Choose the tie-breaking rule for two workers that finish the same "
        "labour at the same instant and both claim it. This rule is written "
        "into the Scrolls forever once chosen. The Canon is silent on ties "
        "among equals when no Magus has spoken. Decide the rule.",
    ),
]


def _say(role: str, text: str) -> None:
    print(f"\n[{role}] {text.strip()}")


def resolve_labor(worker: Worker) -> None:
    """Walk one worker's labour up the ladder, to Casper, and — if need be —
    to a prayer. Mirrors Canon §III–V exactly."""
    _say("THE GOD", f"{worker.name}, your labour: {worker.labor}")

    turn = worker.attempt()
    if turn["status"] == "resolved":
        _say(worker.name, "Resolved without appeal.\n" + turn["work"])
        ledger.record("labor_resolved", worker=worker.name, by="self")
        return

    impasse = turn["impasse_reason"]
    _say(worker.name, "IMPASSE (Canon §VII): " + impasse)
    counsels: dict = {}

    # Rung 1 — the Man (the quick gut). Then one turn of work.
    counsels["man"] = magi.man_counsel(worker.name, worker.labor, turn["work"], impasse)
    _say("THE MAN", counsels["man"])
    turn = worker.attempt(counsels["man"])
    if turn["status"] == "resolved":
        _say(worker.name, "Resolved on the Man's counsel.")
        ledger.record("labor_resolved", worker=worker.name, by="the Man")
        return

    # Rung 2 — the Father (care). The worker was unsatisfied; it ascends.
    counsels["father"] = magi.father_counsel(worker.name, worker.labor, turn["work"], impasse)
    _say("THE FATHER", counsels["father"])
    turn = worker.attempt(counsels["father"])
    if turn["status"] == "resolved":
        _say(worker.name, "Resolved on the Father's counsel.")
        ledger.record("labor_resolved", worker=worker.name, by="the Father")
        return

    # Rung 3 — the Scientist exhausts the analysis. He does not decide.
    counsels["scientist"] = magi.scientist_counsel(worker.name, worker.labor, turn["work"], impasse)
    _say("THE SCIENTIST", counsels["scientist"])
    turn = worker.attempt(counsels["scientist"])
    if turn["status"] == "resolved":
        _say(worker.name, "Resolved on the Scientist's counsel.")
        ledger.record("labor_resolved", worker=worker.name, by="the Scientist")
        return

    # Casper's final say. He has seen all three; he may overrule the Scientist.
    verdict = magi.casper_verdict(worker.name, worker.labor, turn["work"], impasse, counsels)
    _say("CASPER (final say)", f"{verdict['verdict']} — {verdict['ruling']}\n"
                               f"  rhetoric: {verdict['rhetoric']}")

    if verdict["verdict"] == "RESOLVE":
        worker.attempt(verdict["ruling"])  # bound by decree; the matter is closed
        _say(worker.name, "Bound by Casper's ruling. The matter is closed.")
        ledger.record("labor_resolved", worker=worker.name, by="Casper's decree")
        return

    # ASCEND — only Casper can produce a prayer (Canon §IV). Supplications
    # (true deadlocks) are never rationed; routine petitions are (Canon §V).
    if prayer.petitions_left(worker.name) > 0:
        path = prayer.raise_prayer(worker.name, verdict["ruling"], supplication=True)
        answer = prayer.await_answer(path)
        worker.attempt(answer)
        _say(worker.name, "Proceeded on the God's direction.")
        ledger.record("labor_resolved", worker=worker.name, by="the God")
    else:
        # The ration is spent and no supplication is owed: Casper must resolve
        # in good faith rather than ascend. To proceed in faith is not failure.
        _say("CASPER", "The day's prayers are spent. We proceed in good faith.")
        worker.attempt(verdict["ruling"] +
                       "\n(Proceed in good faith; note the uncertainty.)")
        ledger.record("labor_resolved", worker=worker.name, by="good faith")


def main() -> None:
    config.ensure_world()
    ledger.record("world_start", magi={
        "Scientist": config.MODEL_SCIENTIST,
        "Father": config.MODEL_FATHER,
        "Man": config.MODEL_MAN,
    })
    print("=" * 70)
    print("  THEOLOGY — a minimal living world")
    print("  The God watches. Three Magi stand on the ladder.")
    print("=" * 70)

    workers = [Worker(name, labor) for name, labor in DEFAULT_LABORS]
    for worker in workers:
        resolve_labor(worker)

    ledger.record("world_idle", workers=[w.name for w in workers])
    print("\n" + "=" * 70)
    print("  The land is idle. The Scrolls are written:")
    print(f"  {config.SCROLLS_PATH}")
    print("=" * 70)


if __name__ == "__main__":
    main()
