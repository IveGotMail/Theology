"""Offline self-test — exercises ALL the plumbing with ZERO API calls.

Deliberately imports only config / canon / ledger / prayer. It does NOT import
oracle / magi / workers / world, because importing oracle constructs an
Anthropic client (needs a key). This proves the Scrolls, the prayer inbox, the
ration, and the Canon all work on Windows before a single token is spent.

Run:  py selftest.py
"""

import json

from theology import canon, config, ledger, prayer


def check(label, cond):
    print(f"  [{'PASS' if cond else 'FAIL'}] {label}")
    if not cond:
        raise SystemExit(f"SELF-TEST FAILED: {label}")


print("=" * 64)
print("  THEOLOGY — offline self-test (no API, no cost)")
print("=" * 64)

# --- The world's filesystem ------------------------------------------------
config.ensure_world()
check("world directories carved", config.PRAYERS_DIR.exists()
      and config.STATE_DIR.exists() and config.SCROLLS_PATH.parent.exists())

# --- The Canon (the cached, frozen mind) -----------------------------------
text = canon.get_canon()
check("Canon loads and is non-trivial", len(text) > 500)
check("Canon caches in-process (same object)", canon.get_canon() is text)

# --- The Scrolls (append-only, read-only) ----------------------------------
before = len(ledger.read_all())
ledger.record("selftest_mark", note="hello from selftest")
after = ledger.read_all()
check("Scrolls grew by exactly one line", len(after) == before + 1)
check("last line is our mark", after[-1]["event"] == "selftest_mark"
      and after[-1]["note"] == "hello from selftest")
check("every line has a UTC timestamp", all("ts" in e for e in after))

# --- The prayer ration (Canon §V) ------------------------------------------
worker = "SelfTestWorker"
# Reset today's ration for a clean run.
ration_file = config.STATE_DIR / f"petitions-{__import__('datetime').date.today().isoformat()}.json"
if ration_file.exists():
    ration_file.unlink()

cap = config.PRAYER_DAILY_CAP
check(f"worker starts with full ration ({cap})",
      prayer.petitions_left(worker) == cap)

# A supplication (true deadlock) must NOT spend the ration.
sup_path = prayer.raise_prayer(worker, "a real deadlock", supplication=True)
check("supplication did not spend ration",
      prayer.petitions_left(worker) == cap)
check("supplication file written as pending",
      json.loads(sup_path.read_text(encoding="utf-8"))["status"] == "pending")

# A routine petition DOES spend the ration.
pet_path = prayer.raise_prayer(worker, "a routine question", supplication=False)
check("petition spent one of the ration",
      prayer.petitions_left(worker) == cap - 1)

# --- Answering a prayer is just touching a file ----------------------------
body = json.loads(sup_path.read_text(encoding="utf-8"))
body["answer"] = "Proceed thus, my child."
body["status"] = "answered"
sup_path.write_text(json.dumps(body, indent=2), encoding="utf-8")

config.PRAYER_TIMEOUT = 0.0  # don't actually block the test
answer = prayer.await_answer(sup_path, poll=0.01)
check("await_answer returns the God's words",
      answer == "Proceed thus, my child.")

# Unanswered + timeout → proceed in good faith (the world does not rot).
config.PRAYER_TIMEOUT = 0.0
faith = prayer.await_answer(pet_path, poll=0.01)
check("unanswered prayer yields a good-faith instruction",
      "good faith" in faith.lower())

print("=" * 64)
print("  ALL OFFLINE PLUMBING PASSES.")
print("  Tiers 1-2 green. Tier 3 (one cheap live call) needs your key.")
print("=" * 64)
