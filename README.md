# Sales Intelligence & Account Prioritization System

Decision-support system for B2B sales teams that combines historical sales patterns and market signals to improve account prioritization and discovery preparation.

A portfolio project demonstrating how data-driven analysis — supported by AI —
can help B2B sales teams prioritize the right accounts and prepare better for
customer conversations.

**AI supports sales professionals by improving opportunity prioritization and
customer preparation.** AI is the supporting technology here, not the product.
The product is a sharper account list and a better-prepared discovery call.

> **This is not an automated sales agent and it does not replace SDR or AE
> work.** It analyzes historical deal patterns and market signals so a human
> salesperson can decide where to spend their time and how to open a
> conversation — the human always owns validation, outreach, discovery and
> qualification.

*"I use data and AI to help sales teams identify better opportunities and
have more informed customer conversations."*

## Problem

Sales teams spend significant time deciding which companies are worth
pursuing, without always having structured intelligence about who converts,
why, and whether the timing is right. Prioritization often relies on gut feel
rather than a defensible read of historical performance combined with
current market signals — and account research quality varies a lot depending
on how much time a given rep had that week.

## Solution

This system combines two intelligence sources — **historical deal patterns**
and **market signals about a target company** — into a single, transparent
opportunity score, a clear recommended next action, and a discovery-call
brief a salesperson can act on immediately. Every score comes with
plain-language reasoning and every discovery question is tied to a specific
signal about the company — nothing here is a black box, and nothing here is
generic.

## Architecture

```text
Historical Sales Data
        │
        ▼
Historical Intelligence
(win/loss analysis)
        │
        ▼
Ideal Customer Profile (ICP)
        │
        ▼
Market Signals
(hiring, expansion, technology changes)
        │
        ▼
Account Prioritization
(score + reasoning)
        │
        ▼
Discovery Preparation
(account brief + questions)
        │
        ▼
Salesperson
validates → contacts → qualifies
```

**Win/Loss Pattern Analysis** (`agents/historical_intelligence.py`)
Takes a CSV of historical deals (industry, size, outcome, pain points, deal
value, sales cycle, etc.). Computes real statistics with pandas — win rate,
top industries/sizes/pain points for won vs. lost deals — then uses AI to turn
those statistics into a readable **Ideal Customer Profile (ICP)**: best-fit
industries, company size, winning characteristics, common pain points,
successful opportunity patterns, and the patterns that tend to correlate with
lost deals. AI only interprets numbers that were actually computed from the
data; it never invents statistics.

**Market Signal Analysis** (`agents/market_intelligence.py`)
Takes a target company plus raw signal notes supplied by the salesperson
(news, hiring activity, funding announcements, tech investments, new
locations — pasted in manually in this MVP). Structures those signals into a
"why now" read on market timing, and is explicit when the signals provided
are thin rather than fabricating detail.

**Opportunity Scoring & Prioritization** (`agents/opportunity_discovery.py`)
Combines the ICP with the market signals for one target company and produces
a 0–100 historical-fit score, a 0–100 market-timing score, an overall score,
plain-language reasoning behind each number, and a **Recommended Next
Action** — Prioritize discovery call / Research further before contacting /
Deprioritize. The action comes from fixed, auditable score thresholds, not a
separate AI judgment call, so a sales manager can see exactly why an account
landed where it did. Critically, the system is willing to recommend
**Deprioritize** — a working prioritization tool has to be able to say "no"
to a weak-fit account, not rank every account as promising.

**Discovery Call Prep — Human Sales Handoff** (`agents/account_brief.py`)
Generates an **Account Brief** — company overview, relevant signals,
potential challenges, discovery hypotheses (explicitly framed as hypotheses,
not facts), and open discovery questions. Every discovery question is
required to reference a specific signal found for that company — e.g. *"With
a fourth plant opening, how are you keeping production data in sync across
sites?"* — instead of a generic question that could apply to any company. The
system never drafts an outreach message and never contacts anyone; the brief
exists to make the human salesperson's first conversation better prepared,
and it ends by handing responsibility for validation, contact, and
qualification back to that salesperson.

## Tech stack

| Layer | Choice |
|---|---|
| Backend | Python |
| Interface | Streamlit |
| AI (supporting technology) | Anthropic API (Claude) |
| Storage | SQLite (`data/sales_intelligence.db`) |
| Export | Markdown + PDF (ReportLab) |

The storage layer (`db.py`) is a thin, dependency-free SQLite wrapper by
design — swapping it for a real CRM or data warehouse connection later means
changing one file, not the core logic.

## Running it

```bash
pip install -r requirements.txt
streamlit run app.py
```

Add your Anthropic API key in the sidebar (or set the `ANTHROPIC_API_KEY`
environment variable before launching). A sample historical dataset is
included at `sample_data/sample_sales_data.csv` — click "Use sample dataset"
in the app to build an ICP without preparing your own CSV.

## Demo scenarios

The **Account Scoring & Prioritization** tab includes three one-click demo
scenarios, deliberately spanning all three outcomes:

| Scenario | Profile | Expected outcome |
|---|---|---|
| 🟢 High priority | Expanding manufacturer, new plant, growing IT hiring | Strong historical fit + strong timing → **Prioritize discovery call** |
| 🟡 Medium priority | Fast-growing logistics company, recent funding, new VP Ops | Moderate fit, strong timing → **Research further before contacting** |
| 🔴 Low priority | Stable retail chain, no growth signals, cost-cutting focus | Weak fit + weak timing → **Deprioritize** |

The low-priority scenario is included on purpose: a prioritization system
that only ever says "this looks promising" isn't trustworthy. Being willing
to recommend deprioritizing a weak-fit account is what makes the other two
recommendations credible.

## Workflow

1. Analyze historical won/lost opportunities.
2. Build an evidence-based Ideal Customer Profile (ICP).
3. Evaluate a target company using market signals.
4. Prioritize the opportunity with transparent reasoning.
5. Generate an account brief for the salesperson.
6. Human validates, contacts and qualifies.

## Business value

- Turns scattered historical deal data into a defensible, auditable ICP
  instead of tribal knowledge.
- Gives reps a transparent, explainable score and a clear recommended next
  action (not a black-box number) to decide which accounts deserve time
  first.
- Produces discovery questions grounded in real signals instead of generic
  templates, so first calls start from genuine research.
- Is willing to recommend deprioritizing a weak-fit account, helping reps
  avoid spending effort where it's unlikely to pay off.
- Keeps a clear audit trail: every saved account keeps its score, signals,
  reasoning, and recommended action, so managers can review prioritization
  logic later.

## Future improvements

- **CRM integration** — pull historical deal data directly from Salesforce/
  HubSpot instead of CSV upload.
- **Real-time market signals** — connect the market signal analysis to a
  company intelligence API or news feed instead of manually pasted notes.
- **Machine learning scoring** — augment the AI-assisted scoring with a model
  trained on the company's own historical conversion data as it grows.
- **Feedback loop from closed deals** — feed actual won/lost outcomes for
  scored accounts back into the ICP so it keeps improving over time.

## What this project deliberately does NOT do

- It does not send emails, LinkedIn messages, or any outreach.
- It does not scrape the web automatically — market signals are supplied by
  the user (a placeholder for a future live data integration).
- It does not make autonomous go/no-go decisions — every score is decision
  support, and every brief ends by handing the account back to a human.
- It is not a "sales agent" and does not automate SDR work — it improves the
  research and prioritization that happens before a human picks up the phone.

## Why I Built This

My interest in this project comes from a data-driven approach to decision making.

While studying financial markets, I learned that improving a strategy requires understanding historical outcomes, market context and recurring patterns rather than relying only on intuition.

I wanted to explore how the same mindset could be applied to B2B sales: using historical evidence to improve account prioritization while keeping customer conversations fundamentally human.

## Screenshots

### Historical Win/Loss Analysis

![Historical Analysis](docs/images/historical-analysis.png)

Historical sales data is analyzed to identify recurring patterns behind successful opportunities.

---

### Opportunity Prioritization

![Account Scoring](docs/images/account-scoring.png)

Target companies are prioritized using historical fit and current business signals.

---

### Discovery Preparation

![Discovery Prep](docs/images/discovery-prep.png)

The system prepares account context and discovery questions while keeping customer conversations fully human-driven.
