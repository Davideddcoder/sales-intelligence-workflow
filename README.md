Sales Intelligence & Account Prioritization System
Decision-support system for B2B sales teams that combines historical sales patterns, market signals and AI-assisted analysis to improve account prioritization and discovery preparation.
Core Idea
Good sales decisions should not rely only on intuition.
This project analyzes historical win/loss patterns together with current market signals to help sales professionals decide:
Which accounts deserve attention.
Why they deserve attention.
How to prepare better discovery conversations.
The salesperson always owns validation, outreach, discovery and qualification.
Screenshots
Historical Win/Loss Analysis
Historical sales data is analyzed to identify recurring patterns behind successful opportunities.
Opportunity Prioritization
Target companies are prioritized using historical fit and current business signals.
Discovery Preparation
The system prepares account context and discovery questions while keeping customer conversations fully human-driven.
Note: Screenshots use synthetic demo data for demonstration purposes. The application architecture is designed to work with real historical sales data and LLM-supported analysis.
Architecture
Historical Sales Data
↓
Historical Intelligence
(win/loss analysis)
↓
Ideal Customer Profile (ICP)
↓
Market Signals
(hiring, expansion, technology changes)
↓
Account Prioritization
(score + reasoning)
↓
Discovery Preparation
(account brief + questions)
↓
Salesperson
validates → contacts → qualifies
Problem
Sales teams spend significant time deciding which companies are worth pursuing, without always having structured intelligence about who converts, why, and whether the timing is right.
Prioritization can rely too heavily on intuition instead of combining:
historical sales performance;
customer patterns;
current business signals.
Account research quality can also vary depending on available time and sales workload.
Solution
This system combines two decision inputs:
Historical deal patterns.
Current market signals about target companies.
The output is:
transparent opportunity scoring;
recommended next action;
structured account briefs;
discovery preparation.
Every score includes reasoning, and discovery questions are connected to specific company signals.
The system supports sales judgment rather than replacing it.
Workflow
Analyze historical won/lost opportunities.
Build an evidence-based Ideal Customer Profile (ICP).
Evaluate target companies using market signals.
Prioritize opportunities based on fit and timing.
Generate an account brief for discovery preparation.
Human salesperson validates, contacts and qualifies.
System Components
Historical Intelligence — Learning From Successful Deals
The system analyzes previous won and lost opportunities to identify patterns behind successful outcomes.
It evaluates:
industries with higher conversion rates;
company characteristics;
recurring customer challenges;
successful opportunity patterns;
lost deal patterns.
The result is an evidence-based Ideal Customer Profile (ICP) that helps sales teams understand which accounts are more likely to be relevant.
AI helps structure insights, while statistics are calculated directly from the data.
Market Intelligence — Understanding Business Timing
Account relevance depends not only on company fit, but also on timing.
The system analyzes business signals such as:
company expansion;
new locations;
technology investments;
IT hiring activity;
organizational changes.
These signals help sales professionals understand whether there may be a relevant business reason to start a conversation.
The objective is not to predict customer decisions, but to improve account research and prioritization.
Opportunity Prioritization — Focusing Sales Effort
The system combines historical patterns and current market signals to evaluate target accounts.
For each company, it provides:
historical fit score;
market timing score;
overall opportunity score;
transparent reasoning;
recommended next action.
Possible outcomes:
🟢 Prioritize discovery call
🟡 Research further before contacting
🔴 Deprioritize
A strong sales process is not about pursuing every opportunity, but allocating effort where potential value is higher.
Discovery Preparation — Improving Customer Conversations
After prioritization, the system generates an account brief containing:
company context;
relevant business signals;
potential challenges;
discovery hypotheses;
signal-based questions.
The objective is not to automate outreach.
The objective is to help the salesperson enter conversations with stronger preparation and better questions.
Tech Stack
Backend: Python
Interface: Streamlit
AI Support: Anthropic API (Claude)
Data Processing: Pandas
Storage: SQLite
Export: Markdown + PDF
The AI layer supports structured analysis and reasoning, while scoring logic and data processing remain transparent.
Demo Scenarios
The application includes three scenarios showing different prioritization outcomes:
High Priority
Expanding manufacturer with new plant opening and IT hiring.
Recommendation:
Prioritize discovery call.
Medium Priority
Growing logistics company with funding and operational changes.
Recommendation:
Research further before contacting.
Low Priority
Stable retail company with limited growth signals.
Recommendation:
Deprioritize.
A good prioritization system should not only find opportunities, but also recognize when sales effort should be allocated elsewhere.
Business Value
Converts historical sales data into an evidence-based ICP.
Helps sales teams focus effort on higher-potential accounts.
Reduces repetitive account research.
Creates better-prepared discovery conversations.
Provides transparent reasoning instead of black-box scoring.
Future Improvements
CRM integration (Salesforce / HubSpot).
Real-time company intelligence signals.
Automated data enrichment.
Machine learning scoring models.
Feedback loop from closed opportunities.
What This Project Does Not Do
This is not an autonomous sales agent.
It does not:
send emails;
contact prospects;
replace SDR or AE activities;
make independent sales decisions.
The salesperson remains responsible for:
Validation → Outreach → Discovery → Qualification
Why I Built This
My background in financial markets developed a data-driven approach to decision making.
Improving a strategy requires analyzing historical outcomes, understanding context and identifying recurring patterns.
I wanted to explore how the same mindset could be applied to B2B sales:
using evidence from past opportunities and current signals to improve account prioritization while keeping customer relationships fundamentally human.
The goal was not to automate sales decisions, but to improve the quality of human decisions.
