"""Tier 3 — one cheap live call. Proves the SDK surface, not the world.

Hits ONLY the Man (Haiku, the cheapest model) exactly once, through the same
oracle.invoke() path the real Magi use. If this passes, output_config +
json_schema + the no-thinking/no-effort Haiku path + key loading + JSON
parsing are all correct, and Tier 4 is safe to attempt.

Run:  py tier3_smoke.py     (needs ANTHROPIC_API_KEY in .env)
"""

import os
import sys

from theology import config

if not os.getenv("ANTHROPIC_API_KEY"):
    sys.exit("No ANTHROPIC_API_KEY found. Copy .env.example to .env and add your key.")

from theology.oracle import invoke  # imported after the key check (constructs client)

SCHEMA = {
    "type": "object",
    "properties": {"counsel": {"type": "string"}},
    "required": ["counsel"],
    "additionalProperties": False,
}

print("Calling the Man (Haiku) once, through the real oracle path...\n")

out, usage = invoke(
    model=config.MODEL_MAN,
    persona="You are THE MAN. Blunt, one sentence. No deliberation.",
    user="A worker asks: in one short sentence, what is your gut counsel for "
         "someone overthinking a reversible decision?",
    schema=SCHEMA,
    thinking=False,
    effort=None,
    max_tokens=300,
)

print("THE MAN SAID:")
print(" ", out["counsel"])
print()
print("usage:",
      "input=", getattr(usage, "input_tokens", "?"),
      "cache_read=", getattr(usage, "cache_read_input_tokens", "?"),
      "cache_write=", getattr(usage, "cache_creation_input_tokens", "?"))
print("\nTIER 3 GREEN. The SDK surface is correct. Tier 4 (full world) is safe.")
