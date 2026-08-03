"""
Sales Intelligence & Account Prioritization System
Streamlit MVP — portfolio project

This is a sales operations tool: it helps a B2B sales team decide which
accounts deserve time first and how to prepare for the first conversation.
AI is used under the hood to interpret data and draft language — it is a
supporting technology, not the product itself. The product is better account
prioritization and better-prepared discovery calls.

This app does NOT contact companies, send messages, or make autonomous
decisions. Every output is decision support, meant to be reviewed and
validated by a human salesperson before any customer conversation.
"""

import streamlit as st
import pandas as pd

from db import (
    init_db, replace_sales_history, get_sales_history_count, fetch_sales_history_df,
    save_icp_snapshot, get_latest_icp, save_analyzed_company,
    list_analyzed_companies, get_analyzed_company, delete_analyzed_company,
)
from agents import historical_intelligence, market_intelligence, opportunity_discovery, account_brief
from utils.export import build_markdown_report, build_pdf_report

st.set_page_config(page_title="Sales Intelligence & Account Prioritization System", layout="wide")
init_db()

# Three ready-made demo scenarios: a high-, medium-, and low-priority account.
# Deliberately includes a low-priority case — a good prioritization system
# has to be able to say "no" to a weak-fit account, not just rank everything
# as promising.
DEMO_SCENARIOS = {
    "🟢 High priority — expanding manufacturer": {
        "company": "Meridian Fabrication Group",
        "industry": "Manufacturing",
        "size": "200-1000 employees",
        "raw_signals": (
            "Announced a fourth manufacturing plant opening next quarter. "
            "Job postings in the last month for 'Data Analyst' and 'IT Systems "
            "Administrator'. Local trade press mentioned the company recently "
            "went through a compliance audit. Currently running on an on-prem "
            "ERP system across existing plants."
        ),
    },
    "🟡 Medium priority — fast-growing logistics company": {
        "company": "Vantage Regional Logistics",
        "industry": "Logistics",
        "size": "50-200 employees",
        "raw_signals": (
            "Expanded from 2 to 5 warehouses in the last 18 months. Closed a "
            "funding round 6 months ago. Hired a new VP of Operations last "
            "quarter. LinkedIn post about rolling out a new warehouse "
            "management system (WMS)."
        ),
    },
    "🔴 Low priority — stable, cost-cutting retail chain": {
        "company": "Palmer Retail Group",
        "industry": "Retail",
        "size": "50-200 employees",
        "raw_signals": (
            "Single distribution center, no expansion announced. No hiring "
            "activity in the last 6 months. Local news mentioned the company "
            "is focused on cost-cutting this year. No technology investment "
            "signals found."
        ),
    },
}

# ---------------------------------------------------------------------------
# Sidebar — API key / model config + navigation
# ---------------------------------------------------------------------------
with st.sidebar:
    st.title("⚙️ Configuration")
    api_key_input = st.text_input("Anthropic API key", type="password",
                                   value=st.session_state.get("anthropic_api_key", ""),
                                   help="Not stored anywhere except this browser session.")
    if api_key_input:
        st.session_state["anthropic_api_key"] = api_key_input
    st.session_state["llm_model"] = st.selectbox(
        "Model", ["claude-sonnet-5", "claude-opus-4-8", "claude-haiku-4-5-20251001"], index=0)

    st.divider()
    st.caption(
        "**Principle:** AI supports sales professionals by improving "
        "opportunity prioritization and customer preparation. It does not "
        "replace research validation, outreach, discovery or qualification — "
        "a human salesperson owns every customer conversation."
    )

st.title("📊 Sales Intelligence & Account Prioritization System")
st.caption("Helping sales teams prioritize the right accounts and walk into "
           "discovery calls better prepared — AI supports the analysis, "
           "the sales judgment stays with the human.")

tab1, tab2, tab3, tab4 = st.tabs([
    "1️⃣ Win/Loss Pattern Analysis",
    "2️⃣ Account Scoring & Prioritization",
    "3️⃣ Discovery Call Prep",
    "📁 Prioritized Accounts",
])

# ---------------------------------------------------------------------------
# TAB 1 — Win/Loss Pattern Analysis  →  builds the Ideal Customer Profile
# ---------------------------------------------------------------------------
with tab1:
    st.header("Win/Loss Pattern Analysis")
    st.write(
        "Upload closed (won/lost) historical deals. The system computes real "
        "statistics from your data first — win rate, top industries, common "
        "pain points — and only then uses AI to turn those statistics into a "
        "readable Ideal Customer Profile (ICP). The numbers always come from "
        "your data, never from the model."
    )

    col_a, col_b = st.columns([2, 1])
    with col_a:
        uploaded = st.file_uploader("Upload historical sales CSV", type=["csv"])
    with col_b:
        st.write("")
        st.write("")
        use_sample = st.button("Use sample dataset instead")

    df = None
    if uploaded is not None:
        df = pd.read_csv(uploaded)
    elif use_sample:
        df = pd.read_csv("sample_data/sample_sales_data.csv")

    if df is not None:
        missing = historical_intelligence.validate_columns(df)
        if missing:
            st.error(f"CSV is missing required columns: {', '.join(missing)}. "
                     f"Required: company, industry, size, outcome.")
        else:
            replace_sales_history(df)
            st.success(f"Loaded {len(df)} historical deals into the database.")
            with st.expander("Preview data"):
                st.dataframe(df, use_container_width=True)

    existing_count = get_sales_history_count()
    if existing_count:
        st.info(f"{existing_count} historical deals currently loaded.")
        if st.button("🔍 Build Ideal Customer Profile", type="primary"):
            if not st.session_state.get("anthropic_api_key"):
                st.warning("Add your Anthropic API key in the sidebar first.")
            else:
                with st.spinner("Computing statistics and building ICP..."):
                    hist_df = fetch_sales_history_df()
                    try:
                        result = historical_intelligence.run(hist_df)
                        save_icp_snapshot(result["icp"], len(hist_df))
                        st.session_state["last_stats"] = result["stats"]
                        st.session_state["last_icp"] = result["icp"]
                    except Exception as e:
                        st.error(f"ICP generation failed: {e}")

    icp, num_records, created_at = get_latest_icp()
    if icp:
        st.subheader("📋 Ideal Customer Profile (ICP)")
        st.caption(f"Built from {num_records} historical deals · {created_at}")
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("**Industries that convert best:**")
            for ind in icp.get("industries", []):
                st.markdown(f"- {ind}")
            st.markdown(f"**Company size:** {icp.get('company_size', '-')}")
            st.markdown("**Winning characteristics:**")
            for s in icp.get("winning_characteristics", []):
                st.markdown(f"- {s}")
        with c2:
            st.markdown("**Common pain points:**")
            for c in icp.get("common_pain_points", []):
                st.markdown(f"- {c}")
        st.markdown("**Successful opportunity patterns**")
        st.info(icp.get("successful_opportunity_patterns", ""))
        st.markdown("**Watch-out patterns (what tends to correlate with lost deals)**")
        st.warning(icp.get("watch_out_patterns", ""))

        if "last_stats" in st.session_state:
            with st.expander("Underlying statistics (computed directly from your data, not the LLM)"):
                st.json(st.session_state["last_stats"])
    else:
        st.caption("No ICP yet — upload data and run the analysis above.")

# ---------------------------------------------------------------------------
# TAB 2 — Account Scoring & Prioritization  (market signals + opportunity score)
# ---------------------------------------------------------------------------
with tab2:
    st.header("Account Scoring & Prioritization")
    icp, num_records, _ = get_latest_icp()
    if not icp:
        st.warning("Build an Ideal Customer Profile in the first tab before scoring a target company.")
    else:
        st.write(
            "Enter a target company and paste any signals you've gathered "
            "(news, LinkedIn updates, job postings, funding news, growth "
            "reports). This app does not scrape the web on its own — the "
            "signals you provide are what get analyzed and scored."
        )

        st.markdown("**Try a demo scenario** — loads a realistic set of signals into the form below:")
        d1, d2, d3 = st.columns(3)
        demo_cols = {list(DEMO_SCENARIOS.keys())[0]: d1,
                     list(DEMO_SCENARIOS.keys())[1]: d2,
                     list(DEMO_SCENARIOS.keys())[2]: d3}
        for label, col in demo_cols.items():
            with col:
                if st.button(label, use_container_width=True):
                    demo = DEMO_SCENARIOS[label]
                    st.session_state["demo_company"] = demo["company"]
                    st.session_state["demo_industry"] = demo["industry"]
                    st.session_state["demo_size"] = demo["size"]
                    st.session_state["demo_signals"] = demo["raw_signals"]
                    st.rerun()

        with st.form("target_company_form"):
            c1, c2, c3 = st.columns(3)
            with c1:
                company = st.text_input("Company name", key="demo_company",
                                         placeholder="e.g. XYZ Manufacturing")
            with c2:
                industry = st.text_input("Industry", key="demo_industry",
                                          placeholder="e.g. Manufacturing")
            with c3:
                size = st.text_input("Company size", key="demo_size",
                                      placeholder="e.g. 200-1000 employees")
            raw_signals = st.text_area(
                "Market signals / notes", key="demo_signals",
                placeholder="Paste news snippets, hiring activity, growth "
                            "announcements, tech investments, new locations, etc.",
                height=150,
            )
            submitted = st.form_submit_button("🔎 Score This Opportunity", type="primary")

        if submitted:
            if not st.session_state.get("anthropic_api_key"):
                st.warning("Add your Anthropic API key in the sidebar first.")
            elif not company or not industry or not size:
                st.warning("Company, industry and size are required.")
            else:
                with st.spinner("Analyzing market signals..."):
                    try:
                        signals = market_intelligence.run(company, industry, size, raw_signals)
                        st.session_state["signals"] = signals
                    except Exception as e:
                        st.error(f"Market signal analysis failed: {e}")
                        signals = None

                if signals:
                    with st.spinner("Scoring the opportunity..."):
                        try:
                            scoring = opportunity_discovery.run(icp, signals, company, industry, size)
                            st.session_state["scoring"] = scoring
                            st.session_state["target"] = {"company": company, "industry": industry, "size": size}
                        except Exception as e:
                            st.error(f"Opportunity scoring failed: {e}")

        signals = st.session_state.get("signals")
        scoring = st.session_state.get("scoring")

        if signals:
            st.subheader("🌐 Market Opportunity Signals")
            st.markdown(f"**Company:** {signals.get('company', '')}")
            st.markdown(f"**Signal strength:** `{signals.get('signal_strength', '-')}`")
            st.markdown("**Relevant signals:**")
            for s in signals.get("relevant_signals", []):
                st.markdown(f"- {s}")
            st.markdown("**Why timing may be good (or not):**")
            st.info(signals.get("timing_rationale", ""))
            st.markdown("**Potential business challenges:**")
            for c in signals.get("potential_challenges", []):
                st.markdown(f"- {c}")

        if scoring:
            st.subheader("🎯 Opportunity Score")
            c1, c2, c3 = st.columns(3)
            c1.metric("Historical fit", f"{scoring.get('historical_fit_score', '-')}/100")
            c2.metric("Market timing", f"{scoring.get('market_timing_score', '-')}/100")
            c3.metric("Overall score", f"{scoring.get('overall_score', '-')}/100")

            action = scoring.get("recommended_next_action", "-")
            action_style = {
                "Prioritize discovery call": st.success,
                "Research further before contacting": st.warning,
                "Deprioritize": st.error,
            }.get(action, st.info)
            st.markdown("**Recommended next action:**")
            action_style(f"**{action}** — {scoring.get('next_action_rationale', '')}")

            st.markdown("**Reasoning:**")
            for r in scoring.get("reasoning", []):
                st.markdown(f"- {r}")

            if action == "Deprioritize":
                st.caption(
                    "This is an intentional 'no' — the system is built to avoid "
                    "recommending outreach on weak-fit accounts, not to make "
                    "every account look promising."
                )
            else:
                st.success("Move to the **Discovery Call Prep** tab to prepare this account for a human salesperson.")

# ---------------------------------------------------------------------------
# TAB 3 — Discovery Call Prep (Human Sales Handoff)
# ---------------------------------------------------------------------------
with tab3:
    st.header("Discovery Call Prep — Human Sales Handoff")
    st.write(
        "This generates a research brief for the salesperson to validate and "
        "use in their own outreach and discovery call. Every discovery "
        "question is tied to a specific signal found for this company, not a "
        "generic template question. **No message is sent and no company is "
        "contacted by this tool.**"
    )

    target = st.session_state.get("target")
    icp, _, _ = get_latest_icp()
    signals = st.session_state.get("signals")
    scoring = st.session_state.get("scoring")

    if not (target and icp and signals and scoring):
        st.warning("Complete the previous tabs first: build an ICP, then score "
                   "a target company in the Account Scoring tab.")
    else:
        action = scoring.get("recommended_next_action", "-")
        if action == "Deprioritize":
            st.warning(
                f"**{target['company']}** scored {scoring.get('overall_score', '-')}/100 "
                f"and is recommended for **Deprioritize**. You can still generate a brief "
                f"below, but the system's honest read is that this account is a weak fit "
                f"right now — that's a legitimate outcome, not a system error."
            )
        else:
            st.info(f"Ready to generate a brief for **{target['company']}** "
                    f"(overall score: {scoring.get('overall_score', '-')}/100 · "
                    f"recommended action: **{action}**).")
        if st.button("📝 Generate Account Brief", type="primary"):
            if not st.session_state.get("anthropic_api_key"):
                st.warning("Add your Anthropic API key in the sidebar first.")
            else:
                with st.spinner("Preparing account brief..."):
                    try:
                        brief_text = account_brief.run(
                            target["company"], target["industry"], target["size"],
                            icp, signals, scoring,
                        )
                        st.session_state["brief_text"] = brief_text
                    except Exception as e:
                        st.error(f"Account brief generation failed: {e}")

        brief_text = st.session_state.get("brief_text")
        if brief_text:
            st.markdown(brief_text)

            if st.button("💾 Save this account"):
                record = {
                    "company": target["company"],
                    "industry": target["industry"],
                    "size": target["size"],
                    "market_signals": "\n".join(f"- {s}" for s in signals.get("relevant_signals", [])),
                    "historical_fit_score": scoring.get("historical_fit_score"),
                    "market_timing_score": scoring.get("market_timing_score"),
                    "overall_score": scoring.get("overall_score"),
                    "scoring_reasoning": "\n".join(f"- {r}" for r in scoring.get("reasoning", [])),
                    "recommended_next_action": scoring.get("recommended_next_action"),
                    "account_brief": brief_text,
                }
                save_analyzed_company(record)
                st.success("Saved to your prioritized account list. See the 'Prioritized Accounts' tab.")

# ---------------------------------------------------------------------------
# TAB 4 — Prioritized Accounts
# ---------------------------------------------------------------------------
with tab4:
    st.header("Prioritized Target Accounts")
    st.caption(
        "A working prioritization list should include accounts to deprioritize, "
        "not just ones to chase — that's what makes the scoring trustworthy."
    )
    rows = list_analyzed_companies()
    if not rows:
        st.caption("No accounts saved yet.")
    else:
        summary_df = pd.DataFrame([{
            "Company": r["company"], "Industry": r["industry"], "Size": r["size"],
            "Historical fit": r["historical_fit_score"], "Market timing": r["market_timing_score"],
            "Overall score": r["overall_score"], "Recommended action": r["recommended_next_action"],
            "Saved": r["created_at"],
        } for r in rows])
        st.dataframe(summary_df, use_container_width=True)

        options = {f"{r['company']} (score {r['overall_score']}, id {r['id']})": r["id"] for r in rows}
        chosen_label = st.selectbox("View / export an account", list(options.keys()))
        chosen_id = options[chosen_label]
        record = dict(get_analyzed_company(chosen_id))

        st.subheader(f"Account Brief — {record['company']}")
        st.markdown(record["account_brief"])

        col1, col2, col3 = st.columns(3)
        with col1:
            md_report = build_markdown_report(record)
            st.download_button("⬇️ Export Markdown", md_report,
                                file_name=f"{record['company'].replace(' ', '_')}_brief.md",
                                mime="text/markdown")
        with col2:
            pdf_bytes = build_pdf_report(record)
            st.download_button("⬇️ Export PDF", pdf_bytes,
                                file_name=f"{record['company'].replace(' ', '_')}_brief.pdf",
                                mime="application/pdf")
        with col3:
            if st.button("🗑️ Delete this account"):
                delete_analyzed_company(chosen_id)
                st.rerun()
