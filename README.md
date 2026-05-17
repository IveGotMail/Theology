# Theology

An agentic environment governed by the **MAGI** — one soul refracted three
ways, standing on a ladder between a human God and the workers of the land.

This is the **minimal living world**: the God, all three Magi with their
flaws, two workers, the full escalation ladder, the prayer loop, and the
append-only ledger. It runs end to end on one machine.

## The cosmology, in one breath

- **The God** — you. You assign labours, answer prayers, and could one day
  send Angels or call an Impact. You sit above all.
- **The Magi** — one person, three lights, **not equal by design**:
  - **The Scientist** (Opus 4.7) — pulls every thread; loses sight of what
    matters. Consulted **last**, never first.
  - **The Father** (Sonnet 4.6) — caring, formal; performs care, avoids
    conflict. Consulted **second**.
  - **The Man** (Haiku 4.5) — quick, blunt, survival-driven. Consulted
    **first** — and, as **Casper**, has the **final say** and may overrule
    the Scientist.
- **The Workers** — the land. They labour, and on any irreversible decision
  the Canon is silent on, they raise an impasse instead of guessing.
- **The Scrolls** — `.claude/scrolls/ledger.jsonl`, append-only, the book of
  judgments. The Canon — `.claude/canon.md` — is the Dead Sea Scrolls: the
  frozen mind every soul is born with.

The flaws are **load-bearing**. The flaw determines the rung: the impulsive
one is cheap and asked first; the exhaustive one is expensive and asked last.

## The ladder (Canon §III–V)

```
worker hits an impasse
   └─ the Man  (gut)        → 1 turn of work
        └─ the Father (care)→ 1 turn of work        (worker dissatisfaction
             └─ the Scientist (exhausts) → 1 turn      carries it upward)
                  └─ CASPER renders the final say
                       ├─ RESOLVE → worker is bound, proceeds
                       └─ ASCEND  → a prayer to the God
```

Only Casper's **ASCEND** produces a prayer. No worker prays to the God
directly. A spent prayer-ration forces Casper to resolve in good faith — the
world does not rot while a worker waits.

## Setup

```powershell
pip install -r requirements.txt
Copy-Item .env.example .env      # then put your key in .env
```

`.env` needs `ANTHROPIC_API_KEY`. Optional: `THEOLOGY_PRAYER_DAILY_CAP`,
`THEOLOGY_PRAYER_TIMEOUT` (see `.env.example`).

## Run

```powershell
python run.py
```

Watch the ladder turn in the console. When a prayer ascends, the world prints
the exact command to answer it. In another terminal:

```powershell
python answer_prayer.py                          # list pending prayers
python answer_prayer.py <id> "your guidance"     # answer one
```

The world resumes the instant you answer. Read the full book of judgments
afterward at `.claude/scrolls/ledger.jsonl`.

## A note on prompt caching

Every Magus and worker call places the Canon first as a cached prefix, with
volatile content (the impasse, prior work, counsels) after it. A cache prefix
only engages above a model-dependent minimum (~4096 tokens for Opus 4.7 /
Haiku 4.5). If your Canon is short, caching silently won't kick in yet —
correctness is unaffected, only the discount. The Scrolls log a `cache` event
with `cache_read` / `cache_write` so you can watch caching switch on as the
Canon grows.

## License — read before you fork

**Source-available, all rights reserved. This is *not* open source.**

You may clone and run it privately to evaluate and test it, and report back.
You may **not** redistribute it, publish it, sell it, run it as a service, or
distribute modified versions without the author's prior written permission.
Building on this work means talking to the author first — by design. See
`LICENSE`.

## Open design questions still on the table

- **Casper's "special treatment"** is currently: he alone sees all three
  counsels, and he alone is the hinge to the God. Confirm or refine.
- **Angels** (guardian / death / Kaworu-class), the **legal team**
  (Shinji/Asuka/Rei under Katsuragi), and the **Impact/reset** beyond the
  read-only ledger are deliberately not built yet.
- **"One turn of work"** is one model turn per rung. Revisit if you want it
  to mean one unit of task-work instead.
