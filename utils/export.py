"""
export.py
Turns a saved analyzed-company record into a Markdown report, and optionally
a PDF, for handoff to the human sales team.
"""

from datetime import datetime
from io import BytesIO

from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, ListFlowable, ListItem
from reportlab.lib.enums import TA_LEFT


def build_markdown_report(record: dict) -> str:
    ts = record.get("created_at") or datetime.now().isoformat(timespec="seconds")
    md = f"""# Account Brief — {record['company']}

*Generated {ts} — AI-Assisted Sales Intelligence Workflow*

**Industry:** {record.get('industry', '-')}
**Size:** {record.get('size', '-')}

## Opportunity Score

| Metric | Score |
|---|---|
| Historical fit | {record.get('historical_fit_score', '-')}/100 |
| Market timing | {record.get('market_timing_score', '-')}/100 |
| **Overall opportunity score** | **{record.get('overall_score', '-')}/100** |

### Recommended next action
**{record.get('recommended_next_action', '-')}**

### Scoring rationale
{record.get('scoring_reasoning', '')}

## Market Signals
{record.get('market_signals', '')}

## Account Brief

{record.get('account_brief', '')}

---
*This report is decision support for a human salesperson. It does not
replace research validation, direct customer conversation, discovery or
qualification — all of which remain the responsibility of the salesperson.*
"""
    return md


def build_pdf_report(record: dict) -> bytes:
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=LETTER,
                             topMargin=0.75 * inch, bottomMargin=0.75 * inch,
                             leftMargin=0.75 * inch, rightMargin=0.75 * inch)
    styles = getSampleStyleSheet()
    h1 = ParagraphStyle("H1", parent=styles["Heading1"], spaceAfter=10)
    h2 = ParagraphStyle("H2", parent=styles["Heading2"], spaceBefore=14, spaceAfter=6)
    body = ParagraphStyle("Body", parent=styles["BodyText"], alignment=TA_LEFT, spaceAfter=8, leading=15)
    small = ParagraphStyle("Small", parent=styles["BodyText"], fontSize=8, textColor="#666666")

    story = []
    story.append(Paragraph(f"Account Brief — {record['company']}", h1))
    story.append(Paragraph(
        f"Generated {record.get('created_at', '')} — AI-Assisted Sales Intelligence Workflow",
        small))
    story.append(Spacer(1, 10))
    story.append(Paragraph(f"<b>Industry:</b> {record.get('industry', '-')} &nbsp;&nbsp; "
                            f"<b>Size:</b> {record.get('size', '-')}", body))

    story.append(Paragraph("Opportunity Score", h2))
    story.append(ListFlowable([
        ListItem(Paragraph(f"Historical fit: {record.get('historical_fit_score', '-')}/100", body)),
        ListItem(Paragraph(f"Market timing: {record.get('market_timing_score', '-')}/100", body)),
        ListItem(Paragraph(f"<b>Overall opportunity score: {record.get('overall_score', '-')}/100</b>", body)),
    ], bulletType="bullet"))
    if record.get("recommended_next_action"):
        story.append(Paragraph(
            f"<b>Recommended next action: {record['recommended_next_action']}</b>", body))
    if record.get("scoring_reasoning"):
        story.append(Paragraph("Scoring rationale", h2))
        for line in str(record["scoring_reasoning"]).split("\n"):
            if line.strip():
                story.append(Paragraph(line.strip(), body))

    if record.get("market_signals"):
        story.append(Paragraph("Market Signals", h2))
        for line in str(record["market_signals"]).split("\n"):
            if line.strip():
                story.append(Paragraph(line.strip(), body))

    story.append(Paragraph("Account Brief", h2))
    for para in str(record.get("account_brief", "")).split("\n\n"):
        if para.strip():
            story.append(Paragraph(para.strip().replace("\n", "<br/>"), body))

    story.append(Spacer(1, 14))
    story.append(Paragraph(
        "This report is decision support for a human salesperson. It does not replace "
        "research validation, direct customer conversation, discovery or qualification — "
        "all of which remain the responsibility of the salesperson.", small))

    doc.build(story)
    return buffer.getvalue()
