"""Prayers — petition without paralysis (Canon §V).

A prayer is a JSON file in `.claude/prayers/`. The God answers it by setting
its `answer` and flipping `status` to "answered" — by hand, or with the
`answer_prayer.py` helper. The world polls the file; answering a prayer is
just touching a file. Recalling an Angel would be the same gesture — a miracle.
"""

import json
import time
from datetime import date, datetime, timezone

from . import config, ledger


# ---- The ration (Canon §V): routine petitions are capped; supplications are not.

def _ration_path() -> "object":
    return config.STATE_DIR / f"petitions-{date.today().isoformat()}.json"


def _load_ration() -> dict:
    p = _ration_path()
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    return {}


def petitions_left(worker: str) -> int:
    config.ensure_world()
    used = _load_ration().get(worker, 0)
    return max(0, config.PRAYER_DAILY_CAP - used)


def _spend_petition(worker: str) -> None:
    config.ensure_world()
    ration = _load_ration()
    ration[worker] = ration.get(worker, 0) + 1
    _ration_path().write_text(json.dumps(ration, indent=2), encoding="utf-8")


# ---- Raising and answering prayers.

def raise_prayer(worker: str, petition: str, *, supplication: bool) -> "object":
    """Write a prayer to the inbox. Returns the prayer's path.

    `supplication=True` is a deadlock Casper cannot resolve — never rationed.
    Otherwise it is a routine petition and spends one of the day's ration.
    """
    config.ensure_world()
    if not supplication:
        _spend_petition(worker)

    # Microsecond precision: two prayers from one worker in the same second
    # must not collide on a filename (it would corrupt the Scrolls).
    prayer_id = f"{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%f')}-{worker}"
    path = config.PRAYERS_DIR / f"{prayer_id}.json"
    body = {
        "id": prayer_id,
        "worker": worker,
        "kind": "supplication" if supplication else "petition",
        "petition": petition,
        "status": "pending",
        "answer": None,
        "raised_at": datetime.now(timezone.utc).isoformat(),
        "answered_at": None,
    }
    path.write_text(json.dumps(body, indent=2, ensure_ascii=False), encoding="utf-8")
    ledger.record("prayer_raised", worker=worker, prayer_id=prayer_id,
                   kind=body["kind"], petition=petition)
    return path


def await_answer(path: "object", *, poll: float = 4.0) -> str:
    """Block until the God answers, or until PRAYER_TIMEOUT elapses.

    On timeout the world proceeds in good faith with a written non-answer,
    because the world does not rot while a worker waits (Canon §V).
    """
    prayer_id = json.loads(path.read_text(encoding="utf-8"))["id"]
    print("\n" + "=" * 70)
    print(f"  A PRAYER HAS ASCENDED.  ({prayer_id})")
    print(f"  Open: {path}")
    print("  Answer it with either of:")
    print(f'    python answer_prayer.py {prayer_id} "your guidance here"')
    print("    (or edit the file: set \"answer\" and \"status\": \"answered\")")
    print("=" * 70 + "\n")

    started = time.monotonic()
    nagged = started
    while True:
        body = json.loads(path.read_text(encoding="utf-8"))
        if body.get("status") == "answered" and body.get("answer"):
            ledger.record("prayer_answered", prayer_id=body["id"],
                           worker=body["worker"], answer=body["answer"])
            print(f"  The God has spoken to {body['worker']}.\n")
            return body["answer"]

        now = time.monotonic()
        if config.PRAYER_TIMEOUT is not None and now - started >= config.PRAYER_TIMEOUT:
            ledger.record("prayer_unanswered", prayer_id=body["id"],
                           worker=body["worker"], note="proceeded in good faith")
            print("  No answer came. The worker proceeds in good faith.\n")
            return ("No answer came from the God in time. Proceed on your best "
                    "understanding, in good faith, and note the uncertainty.")
        if now - nagged >= 30:
            print(f"  ...still waiting on the God for {prayer_id}")
            nagged = now
        time.sleep(poll)
