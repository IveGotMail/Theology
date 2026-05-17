# Onboarding — for a new God

This world is **polytheistic by design**: every human runs their own instance,
with their own API key and their own credits. You are not joining someone
else's running world — you are lighting your own. Nothing here costs the
original author anything; it costs *you* your own key.

## The mental model (read this first)

- **You are the God.** You sit outside the process. The agents only emit text
  and JSON; your Python orchestrator does all I/O. Your kill switch is
  `Ctrl+C` or simply not running it. No agent has tools.
- **The Magi are one soul, three lights, not equal by design:**
  - **Scientist** (Opus) — exhausts every thread; loses sight of what matters.
    Consulted **last**. Expensive.
  - **Father** (Sonnet) — caring, formal, conflict-averse. Consulted **second**.
  - **Man / Casper** (Haiku) — quick, blunt. Consulted **first**, and has the
    **final say** — Casper may overrule the Scientist. Cheap.
  The flaws are load-bearing: the flaw is *why* a Magus sits where it sits.
- **Workers** raise an impasse instead of guessing on anything irreversible
  the Canon is silent on. Their dissatisfaction is what climbs the ladder.
- **Prayers** are the only path to the God, and only Casper's `ASCEND`
  produces one. The world never freezes waiting — spent ration ⇒ proceed in
  good faith.
- **The Canon** (`.claude/canon.md`) is doctrine and the cached prefix. The
  **Scrolls** (`.claude/scrolls/ledger.jsonl`) are the append-only book of
  judgments. Both are detailed in `README.md`.

## Setup (your own world)

```powershell
# 1. Python 3.11+ (3.14 is confirmed working)
py --version

# 2. Get your OWN key: console.anthropic.com  (NOT a Claude.ai subscription;
#    add a small prepaid balance and SET A SPEND CAP in billing settings)

# 3. Set it as an environment variable — never paste it in a file or chat:
setx ANTHROPIC_API_KEY "your-key-here"
#    then close and reopen the terminal

# 4. Install deps
py -m pip install -r requirements.txt
```

`.env` is git-ignored; the key never reaches GitHub. The recommended path is
`setx` (a real env var, no file at all).

## Run, cheapest rung first

```powershell
py selftest.py        # Tier 2: all plumbing, ZERO API cost. Run this first.
py tier3_smoke.py     # Tier 3: ONE Haiku call (~a cent). Proves the SDK path.
py run.py             # Tier 4: the whole world breathes.
```

When a prayer ascends, the console prints the exact command. In a second
terminal:

```powershell
py answer_prayer.py                        # list pending prayers
py answer_prayer.py <id> "your guidance"   # answer one — the world resumes
```

Read the book of judgments afterward at `.claude/scrolls/ledger.jsonl`.

## Verified state at handoff (2026-05-17)

- ✅ Tier 0 compile · ✅ Tier 1 install (Py 3.14) · ✅ Tier 2 offline plumbing
- ⬜ Tier 3 / Tier 4 — **not yet run**; they need a funded key. They may still
  surface real issues (the `output_config` / `thinking` API shapes are the
  likeliest spot). Climb one rung at a time; mark issues, fix, re-run.

## Not built yet (deliberately)

Angels (guardian / death / Kaworu-class), the legal team (Shinji/Asuka/Rei
under Katsuragi), and the Impact/reset beyond the read-only ledger. The
design for these lives in the project history, not yet in code.
