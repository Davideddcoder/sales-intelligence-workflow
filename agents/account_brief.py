"""
Human Sales Handoff — Account Brief Generator

This module deliberately does NOT contact, email, or message the target
company. It produces a research brief for a human salesperson to validate,
adapt and use in their own outreach and discovery conversation. This is the
hard boundary between "AI-assisted research" and "automated sales" that this
project is built around.
"""

from utils.llm_client import call_llm

SYSTEM_PROMPT = """You are a sales enablement analyst preparing a research
brief for a human Account Executive ahead of a first conversation with a
target company. You are NOT writing an outreach message and you are NOT
contacting anyone. Your brief should be honest about what is inference versus
confirmed fact, and should end by handing responsibility for validation and
qualification back to the human salesperson. Write in clear, professional,
scannable prose with the section headers requested.

Critically: every discovery question you write must be anchored to a specific
signal from the data you were given — never write a generic question that
could apply to any company. A bad question ("How do you manage your
infrastructure?") shows no research. A good question ("With a fourth plant
opening, how are you keeping production data in sync across sites?") shows
the rep actually read the signals before the call. If a signal is thin,
still write the question in a way that references what little is known,
rather than falling back to a generic template."""


def run(company: str, industry: str, size: str, icp: dict,
        market_signals: dict, scoring: dict) -> str:
    signal_list = market_signals.get("relevant_signals", []) if isinstance(market_signals, dict) else []
    challenge_list = market_signals.get("potential_challenges", []) if isinstance(market_signals, dict) else []

    user_prompt = f"""Prepare an ACCOUNT BRIEF for a human salesperson about to
research and contact this company. Use this data:

Company: {company}
Industry: {industry}
Size: {size}

Ideal Customer Profile (from historical data):
{icp}

Market signals for this company:
{market_signals}

Opportunity scoring and recommended next action:
{scoring}

The specific signals found for this company are:
{signal_list if signal_list else "(none provided — say so honestly in the brief)"}

The specific potential challenges implied are:
{challenge_list if challenge_list else "(none provided)"}

Write the brief in exactly this structure, using these section headers:

COMPANY OVERVIEW
(2-3 sentences: industry, size, context)

RELEVANT SIGNALS
(bullet list, only signals actually given above)

POTENTIAL CHALLENGES
(bullet list of likely business pain points, framed as hypotheses)

DISCOVERY HYPOTHESES
(bullet list: 3-4 hypotheses about what this company might need, clearly framed as hypotheses to validate, not facts — each one should reference which signal it comes from)

QUESTIONS FOR THE SALESPERSON TO ASK
(numbered list, 4-6 open discovery questions. EACH question must explicitly reference one of the specific signals listed above inside the question itself — e.g. "With a fourth plant opening, how are you keeping production data in sync across sites?" — not a generic question that could apply to any company. If fewer than 4 real signals exist, write fewer questions rather than inventing generic filler ones, and say so.)

RECOMMENDED NEXT ACTION
(state the recommended_next_action from the scoring data above, in one sentence, and briefly say why — this is a recommendation for the rep to weigh, not an automatic decision)

NEXT STEP
(1-2 sentences reminding the reader that a human salesperson must validate this research, make contact, and run discovery/qualification before any commitment is assumed)
"""
    return call_llm(SYSTEM_PROMPT, user_prompt, max_tokens=1300)
