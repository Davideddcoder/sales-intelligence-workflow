"""
Agent 1 — Historical Sales Intelligence

Purpose:
Analyze historical sales data (won/lost deals) to surface the Ideal Customer
Profile (ICP): the characteristics, signals and pain points that correlate
with successful opportunities.

Approach:
1. Compute deterministic statistics with pandas (this is the trustworthy,
   auditable part — win rates, common industries/sizes, pain points).
2. Hand those statistics to the LLM to turn into a structured, readable ICP
   narrative. The LLM never invents numbers — it only interprets stats we
   computed ourselves.
"""

import pandas as pd
from utils.llm_client import call_llm_json

REQUIRED_COLUMNS = ["company", "industry", "size", "outcome"]
OPTIONAL_COLUMNS = ["pain_point", "deal_value", "sales_cycle_days",
                    "geography", "decision_maker_role", "tech_environment"]


def validate_columns(df: pd.DataFrame) -> list[str]:
    """Return a list of missing required columns (empty list = OK)."""
    return [c for c in REQUIRED_COLUMNS if c not in df.columns]


def _is_won(value) -> bool:
    if value is None:
        return False
    return str(value).strip().lower() in {"won", "win", "closed won", "yes", "success"}


def compute_statistics(df: pd.DataFrame) -> dict:
    """Deterministic, auditable stats computed directly from the data — no LLM involved."""
    df = df.copy()
    df["_won"] = df["outcome"].apply(_is_won)

    total = len(df)
    won_df = df[df["_won"]]
    lost_df = df[~df["_won"]]

    def top_values(frame, col, n=5):
        if col not in frame.columns:
            return []
        return (
            frame[col].dropna().astype(str).str.strip()
            .value_counts().head(n).to_dict()
        )

    stats = {
        "total_deals": total,
        "won_deals": len(won_df),
        "lost_deals": len(lost_df),
        "win_rate_pct": round(len(won_df) / total * 100, 1) if total else 0,
        "won_top_industries": top_values(won_df, "industry"),
        "lost_top_industries": top_values(lost_df, "industry"),
        "won_top_sizes": top_values(won_df, "size"),
        "won_top_pain_points": top_values(won_df, "pain_point"),
        "lost_top_pain_points": top_values(lost_df, "pain_point"),
        "won_top_geographies": top_values(won_df, "geography"),
        "won_top_decision_makers": top_values(won_df, "decision_maker_role"),
        "won_top_tech_environments": top_values(won_df, "tech_environment"),
    }

    if "deal_value" in df.columns:
        stats["avg_deal_value_won"] = round(pd.to_numeric(won_df["deal_value"], errors="coerce").mean(), 2) \
            if len(won_df) else None
    if "sales_cycle_days" in df.columns:
        stats["avg_sales_cycle_won"] = round(pd.to_numeric(won_df["sales_cycle_days"], errors="coerce").mean(), 1) \
            if len(won_df) else None

    return stats


SYSTEM_PROMPT = """You are a B2B sales operations analyst. You turn statistical
summaries of a company's historical deal data into a clear Ideal Customer
Profile (ICP). You never invent numbers that were not given to you — you only
interpret and explain the statistics provided. Be concise, concrete and
business-oriented, the way a sales manager would speak to their team."""


def build_icp(stats: dict) -> dict:
    """
    Ask the LLM to turn raw statistics into a structured Ideal Customer Profile (ICP).

    Returns a dict with keys:
      industries, company_size, winning_characteristics, common_pain_points,
      successful_opportunity_patterns, watch_out_patterns
    """
    user_prompt = f"""Here are statistics computed from our historical sales data:

{stats}

Based ONLY on these statistics, produce a JSON object with this exact shape:
{{
  "industries": ["1-3 short strings naming the industries that convert best"],
  "company_size": "one line describing the company size band that converts best",
  "winning_characteristics": ["3-5 short bullet strings describing traits/signals common in WON deals (e.g. multi-location, expanding infrastructure)"],
  "common_pain_points": ["3-5 short bullet strings describing the pain points that showed up most in WON deals"],
  "successful_opportunity_patterns": "2-3 sentence narrative a sales manager could read aloud describing what a winning opportunity looks like end-to-end",
  "watch_out_patterns": "2-3 sentence narrative describing what tends to correlate with LOST deals, so reps know when an account is likely a poor fit"
}}"""
    return call_llm_json(SYSTEM_PROMPT, user_prompt, max_tokens=1200)


def run(df: pd.DataFrame) -> dict:
    """Full Agent 1 pipeline: validate -> compute stats -> build ICP."""
    missing = validate_columns(df)
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(missing)}")
    stats = compute_statistics(df)
    icp = build_icp(stats)
    return {"stats": stats, "icp": icp}
