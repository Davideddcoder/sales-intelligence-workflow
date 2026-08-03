"""
db.py
Lightweight SQLite persistence layer for the AI-Assisted Sales Intelligence Workflow.

Tables:
- sales_history: raw historical deals uploaded by the user (CSV import)
- analyzed_companies: target companies that have been scored + briefed, saved for later review

This is intentionally simple (no ORM) so it's easy to later swap for a real
CRM / data warehouse connection without touching the agent logic.
"""

import sqlite3
import json
from contextlib import contextmanager
from pathlib import Path

DB_PATH = Path(__file__).parent / "data" / "sales_intelligence.db"


@contextmanager
def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def init_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with get_conn() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS sales_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                company TEXT,
                industry TEXT,
                size TEXT,
                outcome TEXT,
                pain_point TEXT,
                deal_value REAL,
                sales_cycle_days INTEGER,
                geography TEXT,
                decision_maker_role TEXT,
                tech_environment TEXT,
                imported_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS analyzed_companies (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                company TEXT,
                industry TEXT,
                size TEXT,
                market_signals TEXT,
                historical_fit_score INTEGER,
                market_timing_score INTEGER,
                overall_score INTEGER,
                scoring_reasoning TEXT,
                recommended_next_action TEXT,
                account_brief TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)
        # Backfill for databases created before this column existed.
        existing_cols = [r["name"] for r in conn.execute("PRAGMA table_info(analyzed_companies)")]
        if "recommended_next_action" not in existing_cols:
            conn.execute("ALTER TABLE analyzed_companies ADD COLUMN recommended_next_action TEXT")
        conn.execute("""
            CREATE TABLE IF NOT EXISTS icp_snapshots (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                icp_json TEXT,
                num_records INTEGER,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)


def replace_sales_history(df):
    """Wipe and reload the historical sales table from a pandas DataFrame."""
    with get_conn() as conn:
        conn.execute("DELETE FROM sales_history")
        cols = ["company", "industry", "size", "outcome", "pain_point",
                "deal_value", "sales_cycle_days", "geography",
                "decision_maker_role", "tech_environment"]
        for _, row in df.iterrows():
            values = [row.get(c) if c in df.columns else None for c in cols]
            conn.execute(
                f"INSERT INTO sales_history ({', '.join(cols)}) "
                f"VALUES ({', '.join(['?'] * len(cols))})",
                values,
            )


def get_sales_history_count():
    with get_conn() as conn:
        return conn.execute("SELECT COUNT(*) AS c FROM sales_history").fetchone()["c"]


def fetch_sales_history_df():
    import pandas as pd
    with get_conn() as conn:
        return pd.read_sql_query("SELECT * FROM sales_history", conn)


def save_icp_snapshot(icp: dict, num_records: int):
    with get_conn() as conn:
        conn.execute(
            "INSERT INTO icp_snapshots (icp_json, num_records) VALUES (?, ?)",
            (json.dumps(icp), num_records),
        )


def get_latest_icp():
    with get_conn() as conn:
        row = conn.execute(
            "SELECT * FROM icp_snapshots ORDER BY id DESC LIMIT 1"
        ).fetchone()
        if row:
            return json.loads(row["icp_json"]), row["num_records"], row["created_at"]
        return None, 0, None


def save_analyzed_company(record: dict):
    with get_conn() as conn:
        conn.execute("""
            INSERT INTO analyzed_companies
            (company, industry, size, market_signals, historical_fit_score,
             market_timing_score, overall_score, scoring_reasoning,
             recommended_next_action, account_brief)
            VALUES (:company, :industry, :size, :market_signals, :historical_fit_score,
                    :market_timing_score, :overall_score, :scoring_reasoning,
                    :recommended_next_action, :account_brief)
        """, record)


def list_analyzed_companies():
    with get_conn() as conn:
        return conn.execute(
            "SELECT * FROM analyzed_companies ORDER BY overall_score DESC, id DESC"
        ).fetchall()


def get_analyzed_company(company_id: int):
    with get_conn() as conn:
        return conn.execute(
            "SELECT * FROM analyzed_companies WHERE id = ?", (company_id,)
        ).fetchone()


def delete_analyzed_company(company_id: int):
    with get_conn() as conn:
        conn.execute("DELETE FROM analyzed_companies WHERE id = ?", (company_id,))
