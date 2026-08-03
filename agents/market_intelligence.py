"""
Agent 2 — Market Intelligence

Purpose:
Turn external signals about a target company (growth, hiring, new locations,
technology investments, digital transformation moves, etc.) into a structured
"why now" read on market timing.

Important design note:
This MVP does NOT auto-scrape the web on its own — that keeps the project
honest about data provenance and avoids presenting unverified scraped data as
fact. Instead, the salesperson (or a future integration with a company
intelligence API / news feed) supplies the raw signals as text — e.g. pasted
LinkedIn updates, news snippets, job postings, funding announcements — and
this agent structures and reasons over them. The "Future improvements"
section of the README describes how this would plug into live data feeds.
"""

from utils.llm_client import call_llm_json

SYSTEM_PROMPT = """You are a B2B market intelligence analyst. Given raw notes
about a target company (news, hiring activity, growth signals, tech
investments, etc. supplied by a salesperson or research tool), you extract and
structure the signals that suggest good timing for a sales conversation. You
only use information present in the notes — you do not fabricate facts about
the company. If the notes are thin, say so honestly rather than inventing
detail."""


def run(company: str, industry: str, size: str, raw_signals: str) -> dict:
    """
    raw_signals: free text pasted by the user — news snippets, LinkedIn posts,
    job listings, funding news, etc. Can be sparse; the agent will note if so.

    Returns dict shaped as:
    {
      "company": ...,
      "relevant_signals": [...],
      "timing_rationale": "...",
      "potential_challenges": [...],
      "signal_strength": "strong" | "moderate" | "weak"
    }
    """
    user_prompt = f"""Target company: {company}
Industry: {industry}
Company size: {size}

Raw signals/notes supplied by the salesperson (may be incomplete):
\"\"\"
{raw_signals.strip() or "(no signals provided)"}
\"\"\"

Produce a JSON object with this exact shape:
{{
  "company": "{company}",
  "relevant_signals": ["3-6 short bullet strings, only signals actually present in the notes"],
  "timing_rationale": "2-3 sentences on why timing may or may not be good right now",
  "potential_challenges": ["2-4 short bullet strings on likely business challenges implied by the signals"],
  "signal_strength": "strong | moderate | weak, based on how much concrete signal was actually provided"
}}"""
    return call_llm_json(SYSTEM_PROMPT, user_prompt, max_tokens=900)
