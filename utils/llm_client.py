"""
llm_client.py
Thin wrapper around the Anthropic Messages API used by all three agents.

Design goals:
- One place to change models / retries / JSON-parsing behavior.
- Agents ask for either free-text narrative output or strict JSON, and this
  module handles the plumbing (system prompt, JSON extraction, error surfacing)
  so agent code stays focused on *what* to ask, not *how* to call the API.
"""

import json
import os
import re
import streamlit as st
from anthropic import Anthropic

DEFAULT_MODEL = "claude-sonnet-5"


def get_api_key() -> str | None:
    return st.session_state.get("anthropic_api_key") or os.environ.get("ANTHROPIC_API_KEY")


def get_client() -> Anthropic:
    api_key = get_api_key()
    if not api_key:
        raise RuntimeError(
            "No Anthropic API key found. Add one in the sidebar or set the "
            "ANTHROPIC_API_KEY environment variable."
        )
    return Anthropic(api_key=api_key)


def call_llm(system_prompt: str, user_prompt: str, max_tokens: int = 1500,
             model: str | None = None) -> str:
    """Return raw text response from the model."""
    client = get_client()
    model = model or st.session_state.get("llm_model", DEFAULT_MODEL)
    response = client.messages.create(
        model=model,
        max_tokens=max_tokens,
        system=system_prompt,
        messages=[{"role": "user", "content": user_prompt}],
    )
    parts = [block.text for block in response.content if block.type == "text"]
    return "\n".join(parts).strip()


def call_llm_json(system_prompt: str, user_prompt: str, max_tokens: int = 1500,
                   model: str | None = None) -> dict:
    """
    Call the model and parse a JSON object out of the response.
    Adds a strong instruction to return JSON only, and tolerates the model
    wrapping the JSON in ```json fences despite that instruction.
    """
    json_system = (
        system_prompt
        + "\n\nRespond with ONLY a single valid JSON object. "
          "No preamble, no explanation, no markdown code fences."
    )
    raw = call_llm(json_system, user_prompt, max_tokens=max_tokens, model=model)
    cleaned = re.sub(r"^```(json)?|```$", "", raw.strip(), flags=re.MULTILINE).strip()
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError as e:
        # Best-effort recovery: grab the largest {...} block in the text
        match = re.search(r"\{.*\}", cleaned, re.DOTALL)
        if match:
            try:
                return json.loads(match.group(0))
            except json.JSONDecodeError:
                pass
        raise ValueError(f"Model did not return valid JSON: {e}\nRaw response:\n{raw}")
