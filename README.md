# Sales Intelligence & Account Prioritization System

Decision-support system for B2B sales teams that combines historical sales patterns, market signals and AI-assisted analysis to improve account prioritization and discovery preparation.

---

## Core Idea

Good sales decisions should not rely only on intuition.

This project analyzes historical win/loss patterns together with current market signals to help sales professionals decide:

- Which accounts deserve attention.
- Why they deserve attention.
- How to prepare better discovery conversations.

The salesperson always owns validation, outreach, discovery and qualification.

---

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

Note: Screenshots were generated using synthetic demo data. The application architecture is designed to work with real historical sales data and LLM-supported analysis.
The demo mode allows the workflow to be evaluated without external API dependencies.

---

# Architecture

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

---

# Problem

Sales teams spend significant time deciding which companies are worth pursuing.

Without structured intelligence, prioritization can rely too much on intuition instead of combining:

- historical sales outcomes;
- customer patterns;
- current business signals.

Account research quality can also vary depending on available time and workload.

---

# Solution

This system combines two decision inputs:

- Historical deal patterns.
- Current market signals about target companies.

It provides:

- evidence-based Ideal Customer Profile (ICP);
- transparent opportunity scoring;
- recommended next actions;
- structured discovery preparation.

The system supports sales judgment rather than replacing it.

---

# Workflow

The process follows a simple decision-support workflow:

1. Analyze historical won/lost opportunities.
2. Identify patterns behind successful accounts.
3. Evaluate target companies using market signals.
4. Prioritize opportunities based on fit and timing.
5. Prepare discovery conversations.
6. Human salesperson validates, contacts and qualifies.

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
| Data Processing | Pandas |
| AI Layer | Anthropic Claude API (optional) |
| Storage | SQLite |
| Export | Markdown + PDF |

The system keeps data processing and scoring logic transparent, while AI is used to structure and explain insights.

---

# Demo Scenarios

The application includes three scenarios showing different prioritization outcomes.

---

### High Priority

Expanding manufacturer with:

- new plant opening;
- IT hiring activity;
- increasing operational complexity.

Expected outcome:

**Prioritize discovery call**

---

### Medium Priority

Growing logistics company with:

- recent funding;
- operational expansion;
- new leadership.

Expected outcome:

**Research further before contacting**

---

### Low Priority

Stable retail company with:

- limited growth signals;
- no major changes;
- cost-control focus.

Expected outcome:

**Deprioritize**

A strong prioritization system should not only identify opportunities, but also recognize when sales effort should be allocated elsewhere.

---

# Business Value

The system helps sales teams:

- transform historical sales data into an evidence-based ICP;
- prioritize accounts using transparent reasoning;
- reduce repetitive account research;
- prepare better discovery conversations;
- avoid spending time on weak-fit opportunities.

---

# Future Improvements

Possible future extensions include:

- CRM integration with Salesforce or HubSpot;
- real-time company intelligence signals;
- automated data enrichment;
- machine learning scoring models;
- feedback loops from closed opportunities.

---

# What This Project Does Not Do

This is not an autonomous sales agent.

The system does not:

- send emails;
- contact prospects;
- replace SDR or AE activities;
- make independent sales decisions.

The salesperson remains responsible for:

Validation → Outreach → Discovery → Qualification

---

# Why I Built This

My background in financial markets developed a data-driven approach to decision making.

Improving a strategy requires analyzing:

- historical outcomes;
- market context;
- recurring patterns;
- the environment in which decisions were made.

I wanted to explore how the same mindset could be applied to B2B sales:

using historical evidence and current signals to improve account prioritization while keeping customer conversations fundamentally human.

The goal was not to automate sales decisions, but to improve the quality of human decisions.
