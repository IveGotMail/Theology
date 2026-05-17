"""The Oracle — the single channel through which every soul speaks to a model.

All Magi and all workers pass through here. Centralising the call means the
Canon is cached once and the cache behaviour is observable in one place.

Prompt-cache layout (see shared/prompt-caching.md):
  system = [ <Canon: shared, frozen> , <persona: frozen per role> ]
Both blocks carry a cache breakpoint. The Canon block is byte-identical across
every call in the world, so within a 5-minute window it is written once and
read at ~0.1x cost by every subsequent Magus and worker. Volatile content (the
actual impasse, prior work, counsels) goes in `messages`, never in `system`,
so it never invalidates the cached prefix.

NOTE: a cache prefix only engages above a model-dependent minimum (~4096
tokens for Opus 4.7 / Haiku 4.5, ~2048 for Sonnet 4.6). A short Canon will
silently not cache — correctness is unaffected; only the discount is. The
ledger records `cache_read` so you can watch caching switch on as the Canon
and persona prompts grow.
"""

import json

import anthropic

from .canon import get_canon

_client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from the environment


def invoke(
    *,
    model: str,
    persona: str,
    user: str,
    schema: dict,
    thinking: bool = False,
    effort: str | None = None,
    max_tokens: int = 4000,
) -> tuple[dict, object]:
    """Speak to a model as a given persona, constrained to a JSON schema.

    Returns (parsed_json, usage). `usage` carries cache_read_input_tokens so
    callers can record cache behaviour to the Scrolls.
    """
    system = [
        {
            "type": "text",
            "text": get_canon(),
            "cache_control": {"type": "ephemeral"},  # shared frozen prefix
        },
        {
            "type": "text",
            "text": persona,
            "cache_control": {"type": "ephemeral"},  # frozen per role
        },
    ]

    output_config: dict = {
        "format": {"type": "json_schema", "schema": schema},
    }
    if effort:  # the Man (Haiku) takes no effort parameter — he does not deliberate
        output_config["effort"] = effort

    kwargs = dict(
        model=model,
        max_tokens=max_tokens,
        system=system,
        messages=[{"role": "user", "content": user}],
        output_config=output_config,
    )
    if thinking:
        kwargs["thinking"] = {"type": "adaptive"}

    response = _client.messages.create(**kwargs)
    text = next(b.text for b in response.content if b.type == "text")
    return json.loads(text), response.usage
