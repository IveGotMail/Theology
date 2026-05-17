# Call for Testers — Theology

> Paste this into a GitHub Release, a Discussions post, Reddit, HN, or
> LinkedIn. It is written to be honest about status — that is what earns
> testers and press, not hype.

## The hook

I built an agentic AI environment with a theological power structure. When an
AI worker gets stuck, it doesn't freeze the pipeline — it **prays**, through a
file in your inbox, and you (the human "God") answer when you can. Above the
workers sit three "Magi" — one mind, three models:

- **The Scientist** (Claude Opus) — exhausts every thread, loses sight of what
  matters. Consulted **last**. Expensive.
- **The Father** (Claude Sonnet) — caring, careful, conflict-averse. Second.
- **The Man / Casper** (Claude Haiku) — fast, blunt. Consulted **first**, and
  holds the **final say** — the cheapest, "dumbest" model can overrule the
  smartest one. **On purpose.** The flaws are load-bearing.

It's inspired by the MAGI of *Neon Genesis Evangelion*. It is not a costume —
the theology is the architecture.

## Honest status

- ✅ Built. ✅ Compiles. ✅ Installs on Python 3.14. ✅ Full offline plumbing
  test passes (Scrolls, prayer inbox, ration, fallbacks) at **zero API cost**.
- ⬜ The first *live* model call is not yet run. This is early. Expect rough
  edges; that's why I want testers, not applause.

## It funds itself (polytheism by design)

There is more than one God. Every tester runs **their own instance with their
own Anthropic key and their own (small, capped) credits**. Nothing you test
costs me anything, and the ladder is built so most work hits the cheap model
first — a full demo run is cents, not dollars.

## Run it (5 minutes)

```powershell
git clone <your-repo-url>
cd Theology
py -m pip install -r requirements.txt
setx ANTHROPIC_API_KEY "your-own-key"   # console.anthropic.com; SET A SPEND CAP
# reopen terminal
py selftest.py        # free — proves the plumbing
py tier3_smoke.py     # ~1 cent — one Haiku call
py run.py             # the world breathes
```

Full mental model and setup: see `ONBOARDING.md` and `README.md`.

## What I need from you

1. Run `selftest.py` and `tier3_smoke.py`. Tell me green or paste the error.
2. If you reach `run.py`: does the ladder escalate sensibly? Does Casper's
   final say feel *right* when he overrules the Scientist?
3. File issues. The `output_config` / `thinking` API surface (Tier 3) is the
   likeliest place real bugs hide — that's the rung I most need eyes on.

## What this is not (yet)

No Angels, no legal team, no Impact/reset beyond the read-only ledger. Those
are designed but unbuilt. Want to build on it? Talk to me first — see Terms.

## Terms (read this)

**Source-available, all rights reserved — not open source.** You're welcome
to clone it, run it privately, and report findings. You may **not**
redistribute, publish, sell, host as a service, or ship modified versions
without my written permission. I personally onboard every "god" who builds on
this — that's deliberate, not bureaucracy. Full terms in `LICENSE`.
