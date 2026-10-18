"""Offline Voxflow qualification. Scores are explicit hypotheses, not probabilities."""
import csv
import io
from datetime import date

FIELDS = ['company', 'industry', 'employees', 'country', 'field_activity',
          'content_gap', 'collection_pain', 'marketing_owner', 'approval_need',
          'brand_voice_need', 'trigger', 'signal_date', 'source']
FLAGS = FIELDS[4:10]
SECTORS = {'construction', 'engineering', 'installation', 'manufacturing',
           'industrial services', 'edilizia', 'ingegneria', 'installazione',
           'manifattura', 'servizi industriali'}
WEIGHTS = {'field_activity': 30, 'content_gap': 20, 'collection_pain': 20,
           'marketing_owner': 10, 'approval_need': 5, 'brand_voice_need': 5}
LABELS = {'field_activity': 'Attività sul campo', 'content_gap': 'Storie poco pubblicate',
          'collection_pain': 'Raccolta materiali difficile', 'marketing_owner': 'Referente marketing',
          'approval_need': 'Necessità di approvazione', 'brand_voice_need': 'Coerenza di voce'}

def read_csv(raw):
    text = raw.decode('utf-8-sig') if isinstance(raw, bytes) else raw
    try:
        dialect = csv.Sniffer().sniff(text[:8192], delimiters=',;\t')
    except csv.Error:
        dialect = csv.excel
    reader = csv.DictReader(io.StringIO(text), dialect=dialect)
    if not reader.fieldnames:
        raise ValueError('CSV vuoto o senza intestazioni.')
    names = [n.strip().lower() for n in reader.fieldnames]
    if len(names) != len(set(names)):
        raise ValueError('Intestazioni duplicate.')
    reader.fieldnames = names
    rows = []
    for number, row in enumerate(reader, 2):
        if None in row or any(v is None for v in row.values()):
            raise ValueError(f'Riga {number}: numero di celle diverso dalle intestazioni.')
        clean = {k: v.strip() for k, v in row.items()}
        if any(clean.values()):
            rows.append(clean)
    if not rows:
        raise ValueError('Il CSV non contiene record.')
    return names, rows

def validate_accounts(raw):
    names, rows = read_csv(raw)
    missing = set(FIELDS) - set(names)
    if missing:
        raise ValueError('Colonne mancanti: ' + ', '.join(sorted(missing)))
    seen = set()
    for i, row in enumerate(rows, 2):
        if not row['company']:
            raise ValueError(f'Riga {i}: company obbligatoria.')
        key = row['company'].casefold()
        if key in seen:
            raise ValueError(f'Riga {i}: azienda duplicata, unire le evidenze prima di importare.')
        seen.add(key)
        for flag in FLAGS:
            row[flag] = row[flag].lower()
            if row[flag] not in ('yes', 'no', 'unknown', ''):
                raise ValueError(f'Riga {i}: {flag} deve essere yes, no o unknown.')
        if row['employees']:
            try:
                if int(row['employees']) < 1:
                    raise ValueError()
            except ValueError:
                raise ValueError(f'Riga {i}: employees deve essere un intero positivo.')
        if row['signal_date']:
            try:
                parsed = date.fromisoformat(row['signal_date'])
                if parsed > date.today():
                    raise ValueError()
            except ValueError:
                raise ValueError(f'Riga {i}: signal_date deve essere YYYY-MM-DD e non futura.')
    return rows

def score(row, today=None):
    today = today or date.today()
    components = {LABELS[k]: w if row[k] == 'yes' else 0 for k, w in WEIGHTS.items()}
    components['Settore operativo B2B'] = 10 if row['industry'].lower() in SECTORS else 0
    fit = sum(components.values())
    sourced = bool(row['source'])
    age = (today - date.fromisoformat(row['signal_date'])).days if row['signal_date'] else None
    timing = 100 if row['trigger'] and sourced and age is not None and 0 <= age <= 90 else 0
    total = round(fit * .85 + timing * .15)
    coverage = round(sum(row[k] in ('yes', 'no') for k in FLAGS) / len(FLAGS) * 100)
    qualified = (row['field_activity'] == 'yes' and row['content_gap'] == 'yes'
                 and row['collection_pain'] == 'yes' and sourced and coverage >= 80)
    action = ('Priorità discovery' if total >= 75 and qualified else
              'Approfondire' if total >= 45 or coverage < 80 or not sourced else 'Deprioritizzare')
    return dict(row, fit_score=fit, timing_score=timing, overall_score=total,
                coverage=coverage, action=action, components=components)

def brief(result):
    r = result
    lines = [f"# {r['company']} — Voxflow discovery", '',
             f"Priorità: {r['action']} | Score {r['overall_score']}/100",
             f"Fit {r['fit_score']}/100 | Timing {r['timing_score']}/100 | Completezza {r['coverage']}%",
             '', '## Dati importati',
             f"Settore: {r['industry'] or 'Non disponibile'}; dipendenti: {r['employees'] or 'Non disponibili'}; paese: {r['country'] or 'Non disponibile'}.",
             f"Segnale: {r['trigger'] or 'Non fornito'}",
             f"Data: {r['signal_date'] or 'Non fornita'}; fonte: {r['source'] or 'Non fornita — verificare'}",
             '', '## Motivazione del fit']
    lines += [f'- {name}: {value} punti' for name, value in r['components'].items()]
    lines += ['', '## Ipotesi da verificare',
              'Le attività operative potrebbero produrre storie che il marketing fatica a raccogliere. Non è una necessità confermata.',
              '', '## Domande discovery']
    questions = {
        'field_activity': 'Quali progetti o interventi dei vostri team producono foto e storie utili ogni settimana?',
        'content_gap': 'Quali di queste storie restano oggi fuori dai vostri canali e perché?',
        'collection_pain': 'Come passano oggi foto e informazioni dai tecnici al marketing? Chi deve rincorrere chi?',
        'marketing_owner': 'Chi raccoglie i materiali e chi è responsabile del calendario editoriale?',
        'approval_need': 'Chi deve approvare un contenuto prima che venga pubblicato?',
        'brand_voice_need': 'Quali esempi rappresentano la vostra voce e quali contenuti sembrano troppo generici?'}
    for k, question in questions.items():
        lines.append(f"- [{LABELS[k]}: {r[k] or 'unknown'}, dato CSV da validare] {question}")
    if r['trigger']:
        lines.append(f"- Rispetto al segnale importato «{r['trigger']}», quali storie concrete potremmo raccogliere e chi le conosce?")
    lines += ['', '## Collegamento con Voxflow',
              'WhatsApp per raccogliere messaggi, note vocali e foto; AI Twin per la voce aziendale; approvazione umana e distribuzione sui canali. Radar è un motore complementare di opportunità esterne.',
              'Da validare: disponibilità dei team a condividere materiali, permessi sulle immagini, referente, budget e processo attuale. Nessun contatto viene inviato.']
    return '\n'.join(lines)

def history_summary(raw):
    names, rows = read_csv(raw)
    if not {'company', 'industry', 'outcome'} <= set(names):
        raise ValueError('Storico: servono company, industry, outcome (won/lost).')
    if any(not r['company'] or not r['industry'] or r['outcome'].lower() not in ('won', 'lost') for r in rows):
        raise ValueError('Storico: company e industry obbligatori; outcome solo won/lost.')
    groups = {}
    for r in rows:
        key = r['industry'].casefold()
        group = groups.setdefault(key, {'industry': key, 'deals': 0, 'won': 0})
        group['deals'] += 1
        group['won'] += r['outcome'].lower() == 'won'
    return [dict(g, win_rate=round(100 * g['won'] / g['deals'], 1)) for g in groups.values()]
