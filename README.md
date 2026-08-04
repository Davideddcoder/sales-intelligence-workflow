```markdown
# Sales Intelligence & Account Prioritization System

> Helping B2B sales teams identify better opportunities and prepare stronger customer conversations through data-driven insights.

---

## Overview

Sales teams often spend significant time answering three questions:

**Which accounts should we focus on?**  
**Why are they relevant?**  
**How should we approach the first conversation?**

This project explores how historical sales data and market signals can support better commercial decisions.

The system helps sales professionals prioritize accounts, understand business context and prepare discovery conversations — while keeping validation, outreach and qualification fully human-driven.

---

# The Idea

Good sales decisions should not rely only on intuition.

Drawing from a data-driven approach used in financial markets, this project applies a similar mindset to B2B sales:

**Analyze past outcomes → identify patterns → evaluate current context → make better decisions.**

The goal is not to automate sales.

The goal is to improve the quality of human decisions.

---

# How It Works

```
Historical Deals
        ↓
Win/Loss Analysis
        ↓
Ideal Customer Profile
        ↓
Market Signals
        ↓
Account Prioritization
        ↓
Discovery Preparation
        ↓
Sales Conversation
```

---

# Core Capabilities

## 1. Learn From Successful Deals

### Historical Intelligence

The system analyzes previous won and lost opportunities to understand what characteristics correlate with successful outcomes.

It identifies:

- industries and company profiles with higher conversion rates;
- recurring customer challenges;
- successful opportunity patterns;
- signals associated with lost deals.

The result is an evidence-based Ideal Customer Profile (ICP) that helps sales teams understand which accounts are more likely to be relevant.

AI helps structure insights, while statistics are calculated directly from the underlying data.

---

## 2. Understand Business Timing

### Market Intelligence

A good account is not only about fit.

Timing matters.

The system evaluates business signals such as:

- company expansion;
- new locations;
- technology investments;
- IT hiring;
- organizational changes.

These signals help sales professionals understand whether there may be a relevant business reason to start a conversation.

---

## 3. Prioritize Sales Effort

### Opportunity Scoring

The system combines:

**Historical fit**  
+
**Current market context**

to create a transparent opportunity assessment.

Each account receives:

- fit score;
- timing score;
- overall score;
- reasoning;
- recommended next action.

Possible outcomes:

🟢 Prioritize discovery call  
🟡 Research further before contacting  
🔴 Deprioritize

A strong sales process is not about pursuing every opportunity — it is about allocating effort where it has the highest potential value.

---

## 4. Prepare Better Discovery Conversations

### Account Brief

Before contacting an account, the system generates a structured preparation brief:

- company context;
- relevant business signals;
- possible challenges;
- discovery hypotheses;
- signal-based questions.

The purpose is not to replace the salesperson.

The purpose is to help the salesperson enter the conversation with stronger preparation and better questions.

---

# Demo

The application includes three scenarios:

| Account | Situation | Recommendation |
|---|---|---|
| Manufacturing company | Expansion, new plant, IT hiring | Prioritize discovery |
| Logistics company | Growth, funding, operational changes | Research further |
| Retail company | Stable business, cost reduction | Deprioritize |

The system is designed to identify opportunities — but also to recognize when pursuing an account is unlikely to create value.

---

# Screenshots

## Historical Analysis

![Historical Analysis](docs/images/historical-analysis.png)

Understanding patterns behind successful and unsuccessful opportunities.

---

## Account Prioritization

![Account Scoring](docs/images/account-scoring.png)

Ranking opportunities based on historical fit and market timing.

---

## Discovery Preparation

![Discovery Prep](docs/images/discovery-prep.png)

Preparing customer conversations while keeping sales execution human-driven.

---

# Business Value

This project demonstrates how data and AI can support modern B2B sales workflows by:

- transforming historical sales data into actionable insights;
- reducing repetitive account research;
- helping sales teams focus effort on higher-potential opportunities;
- improving discovery preparation;
- creating a more structured decision-making process.

---

# Tech Stack

| Component | Technology |
|---|---|
| Backend | Python |
| Interface | Streamlit |
| AI Support | Anthropic API (Claude) |
| Data Processing | Pandas |
| Storage | SQLite |
| Export | Markdown + PDF |

---

# Future Improvements

- CRM integration (Salesforce / HubSpot)
- Real-time company intelligence signals
- Automated data enrichment
- Machine learning scoring models
- Feedback loop from closed opportunities

---

# What This Project Does Not Do

This is not an autonomous sales agent.

It does not:

- send emails;
- contact prospects;
- replace SDR/AE activities;
- make independent sales decisions.

The salesperson remains responsible for:

**validation → outreach → discovery → qualification**

---

# Why I Built This

My background in financial markets shaped a data-driven approach to decision making.

Improving a trading strategy requires analyzing historical outcomes, understanding market context and identifying recurring patterns.

I wanted to explore how the same mindset could apply to B2B sales:

using evidence from past outcomes and current signals to improve account prioritization while keeping customer relationships fundamentally human.

The objective was not to automate sales decisions.

The objective was to improve the quality of human decisions.
```
