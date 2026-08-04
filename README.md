1) Sales Intelligence & Account Prioritization System

Decision-support system for B2B sales teams that combines historical sales patterns, market signals and AI-assisted analysis to improve account prioritization and discovery preparation.

**Core idea**

Good sales decisions should not rely only on intuition.

This project analyzes historical win/loss patterns together with current market signals to help sales professionals decide:

- Which accounts deserve attention.
- Why they deserve attention.
- How to prepare a better discovery conversation.

The salesperson always owns validation, outreach, discovery and qualification.

2) Screenshots

### Historical Win/Loss Analysis

![Historical Analysis](docs/images/historical-analysis.png)

Historical sales data is analyzed to identify recurring patterns behind successful opportunities.

### Opportunity Prioritization

![Account Scoring](docs/images/account-scoring.png)

Target companies are prioritized using historical fit and current business signals.

### Discovery Preparation

![Discovery Prep](docs/images/discovery-prep.png)

The system prepares account context and discovery questions while keeping customer conversations fully human-driven.

3) Architecture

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

4) Problem

Sales teams spend significant time deciding which companies are worth
pursuing, without always having structured intelligence about who converts,
why, and whether the timing is right. Prioritization often relies on gut feel
rather than a defensible read of historical performance combined with
current market signals — and account research quality varies a lot depending
on how much time a given rep had that week.

5) Solution

This system combines two intelligence sources — **historical deal patterns**
and **market signals about a target company** — into a single, transparent
opportunity score, a clear recommended next action, and a discovery-call
brief a salesperson can act on immediately. Every score comes with
plain-language reasoning and every discovery question is tied to a specific
signal about the company — nothing here is a black box, and nothing here is
generic.

6) Workflow

1. Analyze historical won/lost opportunities.
2. Build an evidence-based Ideal Customer Profile (ICP).
3. Evaluate a target company using market signals.
4. Prioritize the opportunity with transparent reasoning.
5. Generate an account brief for the salesperson.
6. Human validates, contacts and qualifies.

7) System Components

### Historical Intelligence — Learning From Successful Deals

The system analyzes historical won and lost opportunities to identify patterns behind successful sales outcomes.

It evaluates:
- industries and company profiles with higher conversion rates;
- recurring customer challenges;
- characteristics shared by successful opportunities;
- patterns associated with lost deals.

The goal is to transform historical sales data into an evidence-based Ideal Customer Profile (ICP), helping sales teams understand which accounts are more likely to be relevant.

AI is used to structure and explain insights, while the underlying statistics are calculated directly from the data.

### Market Intelligence — Understanding Business Timing

Account relevance depends not only on company fit, but also on timing.

The system analyzes business signals such as:
- company expansion;
- new locations;
- technology investments;
- IT hiring activity;
- organizational changes.

These signals help identify whether there may be a relevant business context for a conversation.

The objective is not to predict customer decisions, but to help sales professionals focus their research on accounts where timing and business needs appear aligned.

### Opportunity Prioritization — Focusing Sales Effort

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

### Discovery Preparation — Improving Customer Conversations

After prioritization, the system generates an account brief to help prepare a discovery conversation.

The brief includes:
- company context;
- relevant business signals;
- potential challenges;
- discovery hypotheses;
- questions connected to specific signals.

8) Business value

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

9) Future improvements

- **CRM integration** — pull historical deal data directly from Salesforce/
  HubSpot instead of CSV upload.
- **Real-time market signals** — connect the market signal analysis to a
  company intelligence API or news feed instead of manually pasted notes.
- **Machine learning scoring** — augment the AI-assisted scoring with a model
  trained on the company's own historical conversion data as it grows.
- **Feedback loop from closed deals** — feed actual won/lost outcomes for
  scored accounts back into the ICP so it keeps improving over time.

10) What this project deliberately does NOT do

- It does not send emails, LinkedIn messages, or any outreach.
- It does not scrape the web automatically — market signals are supplied by
  the user (a placeholder for a future live data integration).
- It does not make autonomous go/no-go decisions — every score is decision
  support, and every brief ends by handing the account back to a human.
- It is not an autonomous sales agent and does not automate SDR work — it improves the
  research and prioritization that happens before a human picks up the phone.

11) Why I Built This

My interest in this project comes from a data-driven approach to decision making.

While studying financial markets, I learned that improving a strategy requires understanding historical outcomes, market context and recurring patterns rather than relying only on intuition.

I wanted to explore how the same mindset could be applied to B2B sales: using historical evidence to improve account prioritization while keeping customer conversations fundamentally human. 

The goal was not to automate sales decisions, but to improve the quality of human decisions.
