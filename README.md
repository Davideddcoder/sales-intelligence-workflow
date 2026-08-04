```markdown
# Sales Intelligence & Account Prioritization System

Decision-support system for B2B sales teams that combines historical sales patterns, market signals and AI-assisted analysis to improve account prioritization and discovery preparation.

## Core idea

Good sales decisions should not rely only on intuition.

This project analyzes historical win/loss patterns together with current market signals to help sales professionals decide:

- Which accounts deserve attention.
- Why they deserve attention.
- How to prepare a better discovery conversation.

The salesperson always owns validation, outreach, discovery and qualification.

---

# Screenshots

## Historical Win/Loss Analysis

![Historical Analysis](docs/images/historical-analysis.png)

Historical sales data is analyzed to identify recurring patterns behind successful opportunities.

---

## Opportunity Prioritization

![Account Scoring](docs/images/account-scoring.png)

Target companies are prioritized using historical fit and current business signals.

---

## Discovery Preparation

![Discovery Prep](docs/images/discovery-prep.png)

The system prepares account context and discovery questions while keeping customer conversations fully human-driven.

**Note**

Screenshots use synthetic demo data for demonstration purposes. The application architecture is designed to work with real historical sales data and LLM-supported analysis.

---

# Architecture

```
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

---

# Problem

Sales teams spend significant time deciding which companies are worth pursuing, without always having structured intelligence about who converts, why, and whether the timing is right.

Prioritization often relies too heavily on intuition rather than a defensible read of historical performance combined with current market signals. Account research quality can also vary depending on how much time a salesperson has available.

---

# Solution

This system combines two decision inputs — historical deal patterns and market signals about a target company — into a transparent opportunity assessment, a clear recommended next action, and a discovery-call brief a salesperson can act on immediately.

Every score comes with plain-language reasoning and every discovery question is tied to a specific signal about the company.

The goal is not to replace sales judgment, but to improve the quality of decisions before customer conversations.

---

# Workflow

1. Analyze historical won/lost opportunities.
2. Build an evidence-based Ideal Customer Profile (ICP).
3. Evaluate a target company using market signals.
4. Prioritize the opportunity with transparent reasoning.
5. Generate an account brief for the salesperson.
6. Human validates, contacts and qualifies.

---

# System Components

## Historical Intelligence — Learning From Successful Deals

The system analyzes historical won and lost opportunities to identify patterns behind successful sales outcomes.

It evaluates:

- industries and company profiles with higher conversion rates;
- recurring customer challenges;
- characteristics shared by successful opportunities;
- patterns associated with lost deals.

The goal is to transform historical sales data into an evidence-based Ideal Customer Profile (ICP), helping sales teams understand which accounts are more likely to be relevant.

AI is used to structure and explain insights, while the underlying statistics are calculated directly from the data.

---

## Market Intelligence — Understanding Business Timing

Account relevance depends not only on company fit, but also on timing.

The system analyzes business signals such as:

- company expansion;
- new locations;
- technology investments;
- IT hiring activity;
- organizational changes.

These signals help identify whether there may be a relevant business context for a conversation.

The objective is not to predict customer decisions, but to help sales professionals focus their research on accounts where timing and business needs appear aligned.

---

## Opportunity Prioritization — Focusing Sales Effort

The system combines historical patterns and current market signals to evaluate target accounts.

For each company, it provides:

- historical fit score;
- market timing score;
- overall opportunity score;
- transparent reasoning;
- recommended next action.

The output helps sales professionals decide where to invest research and conversation time:

- prioritize discovery call;
- research further before contacting;
- deprioritize.

The system supports sales judgment rather than replacing it.

---

## Discovery Preparation — Improving Customer Conversations

After prioritization, the system generates an account brief to help prepare a discovery conversation.

The brief includes:

- company context;
- relevant business signals;
- potential challenges;
- discovery hypotheses;
- questions connected to specific signals.

The goal is not to automate outreach or replace the salesperson.

The goal is to help the salesperson enter conversations with better preparation, stronger hypotheses and a deeper understanding of the customer's situation.

---

# Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python |
| Interface | Streamlit |
| AI Layer | Anthropic API (Claude) |
| Data Processing | Pandas |
| Storage | SQLite |
| Export | Markdown + PDF (ReportLab) |

The AI layer is used for structured analysis and reasoning support. The system logic, scoring and data processing remain transparent and auditable.

---

# Running the Project

```bash
pip install -r requirements.txt
streamlit run app.py
```

Add your Anthropic API key in the sidebar.

A sample historical dataset is included to demonstrate the complete workflow:

Historical analysis → ICP generation → Account prioritization → Discovery preparation.

---

# Demo Scenarios

The application includes three scenarios showing different prioritization outcomes:

| Scenario | Business Context | Decision |
|---|---|---|
| 🟢 Expanding manufacturer | New plant, IT hiring, increasing operational complexity | Prioritize discovery call |
| 🟡 Growing logistics company | Expansion and funding signals, moderate historical fit | Research further before contacting |
| 🔴 Stable retailer | No growth signals, cost reduction environment | Deprioritize |

The objective is to demonstrate that good sales prioritization is not about finding opportunities everywhere, but about identifying where sales effort has the highest potential value.

---

# Business Value

- Turns scattered historical deal data into a defensible, auditable ICP instead of tribal knowledge.
- Gives reps a transparent, explainable score and a clear recommended next action instead of a black-box number.
- Produces discovery questions grounded in real signals instead of generic templates.
- Helps sales teams avoid allocating effort where the probability of success is lower.
- Keeps an audit trail: every saved account keeps its score, signals, reasoning and recommended action.

---

# Future Improvements

- **CRM integration** — pull historical deal data directly from Salesforce or HubSpot instead of CSV upload.
- **Real-time market signals** — connect market signal analysis to company intelligence APIs or news feeds instead of manually pasted notes.
- **Machine learning scoring** — augment AI-assisted scoring with models trained on company-specific conversion data.
- **Feedback loop from closed deals** — feed actual won/lost outcomes back into the ICP to continuously improve prioritization.

---

# What This Project Deliberately Does NOT Do

- It does not send emails, LinkedIn messages or perform outreach.
- It does not scrape the web automatically — market signals are supplied by the user as input.
- It does not make autonomous go/no-go decisions — every score is decision support, and every brief is handed back to a human salesperson.
- It is not an autonomous sales agent and does not automate SDR work — it improves the research and prioritization that happens before a human conversation.

---

# Why I Built This

My interest in this project comes from a data-driven approach to decision making.

While studying financial markets, I learned that improving a strategy requires understanding historical outcomes, market context and recurring patterns rather than relying only on intuition.

I wanted to explore how the same mindset could be applied to B2B sales: using historical evidence to improve account prioritization while keeping customer conversations fundamentally human.

The goal was not to automate sales decisions, but to improve the quality of human decisions.
```
Questa è la versione che metterei su GitHub. È sufficientemente tecnica per dimostrare capacità di costruzione, ma il posizionamento rimane da candidato sales con mentalità data-driven, non da candidato AI engineer.
