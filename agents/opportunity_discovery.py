"""
Agent 3 — Opportunity Discovery Engine

Purpose:
Combine Agent 1's Ideal Customer Profile with Agent 2's market signals for a
specific target company, and produce a transparent, reasoned opportunity
score. The score is explicitly a decision-support number, not an autonomous
go/no-go — a human still validates and qualifies before any outreach happens.
"""

from utils.llm_client import call_llm_json

SYSTEM_PROMPT = """You are a B2B sales operations analyst who scores target
accounts for a human sales team. You combine an Ideal Customer Profile (built
from historical won/lost deal patterns) with market signals for a specific
company to produce a transparent opportunity score. You always explain your
reasoning in plain business language, and you are conservative: if signals are
weak or the company doesn't clearly match the ICP, say so and score
accordingly rather than inflating the number. This score supports — it never
replaces — a human salesperson's own qualification."""


# Thresholds are fixed and auditable on purpose: the recommended action is a
# rule applied to the score, not a separate judgment invented by the LLM.
# A sales manager reviewing this system can see exactly why an account landed
# in a given bucket, and can move the thresholds without touching prompts.
NEXT_ACTION_THRESHOLDS = (
    (75, "Prioritize discovery call"),
    (45, "Research further before contacting"),
    (0, "Deprioritize"),
)


def determine_next_action(overall_score: int) -> str:
    """Deterministic mapping from overall_score to a recommended next action."""
    try:
        score = int(overall_score)
    except (TypeError, ValueError):
        return "Research further before contacting"
    for threshold, action in NEXT_ACTION_THRESHOLDS:
        if score >= threshold:
            return action
    return "Deprioritize"


def run(icp: dict, market_signals: dict, company: str, industry: str, size: str) -> dict:
    """
    Returns dict shaped as:
    {
      "company": ...,
      "historical_fit_score": 0-100,
      "market_timing_score": 0-100,
      "overall_score": 0-100,
      "reasoning": ["bullet strings explaining the score"],
      "recommended_next_action": one of NEXT_ACTION_THRESHOLDS' labels,
      "next_action_rationale": "one line tying the action to the score"
    }
    """
    user_prompt = f"""Ideal Customer Profile (derived from historical deal data):
{icp}

Market intelligence for the target company:
{market_signals}

Target company basics:
Company: {company}
Industry: {industry}
Size: {size}

Score this opportunity. Be willing to score low and say the fit is weak if
that's what the data supports — a low score with honest reasoning is more
useful to a sales team than an inflated one. Produce a JSON object with this
exact shape:
{{
  "company": "{company}",
  "historical_fit_score": <integer 0-100, how well this company matches the ICP>,
  "market_timing_score": <integer 0-100, how good the timing looks based on market signals>,
  "overall_score": <integer 0-100, your overall weighted judgment>,
  "reasoning": ["3-5 short bullet strings justifying the scores, referencing specific ICP and signal details"]
}}"""
    result = call_llm_json(SYSTEM_PROMPT, user_prompt, max_tokens=900)

    overall_score = result.get("overall_score", 0)
    action = determine_next_action(overall_score)
    result["recommended_next_action"] = action
    threshold_note = {
        "Prioritize discovery call": "score of 75+ indicates strong historical fit and good timing",
        "Research further before contacting": "score of 45-74 indicates partial fit or unclear timing — worth a closer look before reaching out",
        "Deprioritize": "score below 45 indicates weak fit or poor timing based on current data",
    }[action]
    result["next_action_rationale"] = f"Overall score {overall_score}/100 — {threshold_note}."
    return result
