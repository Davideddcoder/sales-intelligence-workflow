"""Voxflow sales intelligence: CSV input, local deterministic analysis."""
import csv
import io
import streamlit as st
from pathlib import Path
from engine import FIELDS, validate_accounts, score, brief, history_summary

ROOT = Path(__file__).parent
st.set_page_config(page_title='Voxflow · Sales Intelligence', layout='wide')
st.title('Voxflow · Sales Intelligence')
st.caption('CSV → qualificazione trasparente → discovery. Nessuna API o chiave richiesta.')
st.info('ICP iniziale dal one pager: aziende B2B operative con storie sul campo e difficoltà nel trasformarle in contenuti. È un’ipotesi commerciale, non un modello validato su clienti Voxflow.')
with st.expander('Come viene calcolata la priorità'):
    st.write('Fit: attività sul campo 30, contenuti poco pubblicati 20, raccolta difficile 20, referente marketing 10, approvazione 5, voce aziendale 5, settore operativo 10. Score = 85% fit + 15% timing. Il timing vale 100 solo con trigger, fonte e data entro 90 giorni; altrimenti 0 (nessun segnale recente verificabile).')
    st.write('Priorità discovery: score ≥75, attività sul campo, gap contenuti e raccolta difficile confermati nel CSV, fonte presente e almeno 80% dei sei indicatori compilati. Altrimenti approfondire se score ≥45 o dati insufficienti; nei restanti casi deprioritizzare. Yes/no sono dichiarazioni importate da validare. Paese e dimensione non hanno soglie arbitrarie.')
accounts, historical = st.tabs(['Account da CSV', 'Storico vendite (facoltativo)'])
with accounts:
    template = (','.join(FIELDS) + '\n').encode()
    st.download_button('Scarica template CSV', template, 'voxflow_accounts_template.csv', 'text/csv')
    st.caption('Colonne obbligatorie nel template; celle mancanti ammesse salvo company. Indicatori: yes / no / unknown. employees: intero. signal_date: YYYY-MM-DD. Separatore virgola, punto e virgola o tab; UTF-8. source: URL o riferimento verificabile alle evidenze. Una riga per azienda.')
    upload = st.file_uploader('Importa gli account', type='csv')
    demo = st.checkbox('Usa dati sintetici dimostrativi', value=False)
    raw = upload.getvalue() if upload else (ROOT / 'sample_data/accounts.csv').read_bytes() if demo else None
    if raw:
        try:
            rows = validate_accounts(raw)
            results = sorted([score(r) for r in rows], key=lambda r: r['overall_score'], reverse=True)
        except (ValueError, UnicodeError, csv.Error) as exc:
            st.error(str(exc))
        else:
            if demo and not upload:
                st.warning('Aziende ed evidenze interamente sintetiche. Date fisse: la priorità può cambiare con il trascorrere del tempo.')
            table = [{k: r[k] for k in ('company', 'industry', 'fit_score', 'timing_score', 'overall_score', 'coverage', 'action')} for r in results]
            st.dataframe(table, use_container_width=True)
            out = io.StringIO()
            writer = csv.DictWriter(out, fieldnames=FIELDS + ['fit_score', 'timing_score', 'overall_score', 'coverage', 'action'], extrasaction='ignore')
            writer.writeheader()
            # Neutralize formula prefixes for opening exported CSV in spreadsheet apps.
            writer.writerows({k: "'" + v if isinstance(v, str) and v.startswith(('=', '+', '-', '@')) else v for k, v in r.items()} for r in results)
            st.download_button('Esporta account e priorità', out.getvalue().encode('utf-8-sig'), 'voxflow_priorities.csv', 'text/csv')
            company = st.selectbox('Apri brief discovery', [r['company'] for r in results])
            selected = next(r for r in results if r['company'] == company)
            st.json(selected['components'])
            report = brief(selected)
            st.markdown(report)
            st.download_button('Scarica brief Markdown', report, 'voxflow_discovery.md', 'text/markdown')
with historical:
    st.write('Statistiche reali del CSV, separate dall’ICP iniziale e dallo scoring. Ogni riga rappresenta un deal. Non si assumono clienti o conversioni Voxflow non documentati.')
    st.download_button('Template storico', 'company,industry,outcome\n', 'voxflow_history_template.csv', 'text/csv')
    history = st.file_uploader('Importa deal won/lost', type='csv', key='history')
    if history:
        try:
            summary = history_summary(history.getvalue())
        except (ValueError, UnicodeError, csv.Error) as exc:
            st.error(str(exc))
        else:
            st.dataframe(summary, use_container_width=True)
            st.caption('Win rate descrittivo: campioni piccoli non dimostrano un ICP. Questi dati non modificano automaticamente le regole di priorità.')
st.caption('Dati elaborati in memoria nel processo locale; nessun salvataggio automatico. Esporta prima di chiudere la sessione.')
