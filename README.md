# Voxflow Sales Intelligence — CSV edition

Adattamento del Sales Intelligence & Account Prioritization System per Voxflow.ch.
Importa account CSV, applica regole locali spiegabili ed esporta priorità e brief discovery. Nessuna API, LLM, scraping o chiave. Internet serve solo per installare Streamlit, non per analizzare i CSV.

## Avvio

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## ICP e posizionamento

Dal one pager fornito: costruzioni, ingegneria, installatori, manifattura e servizi industriali B2B. Il bisogno da verificare è il divario fra storie prodotte sul campo e comunicazione pubblicata. Il settore da solo non basta. Dimensioni e geografie non limitano il punteggio: il documento non stabilisce soglie validate.

Voxflow raccoglie materiale tramite WhatsApp, usa AI Twin per l’identità comunicativa, mantiene approvazione umana e distribuisce sui canali. Radar aggiunge opportunità da temi esterni. Questo strumento prepara la vendita di Voxflow; non implementa i suoi motori AI o social.

## Importazione

Scarica i template nell’app. Un account per riga, company univoca. Schema di esempio: `sample_data/accounts.csv` (tutti dati sintetici). Indicatori yes/no/unknown; blank equivale a sconosciuto. employees intero positivo facoltativo; date ISO non future. Fonte: riferimento verificabile alle informazioni della riga. File UTF-8 con separatore virgola, punto e virgola o tab. Intestazioni obbligatorie ma celle facoltative salvo company. Gli errori bloccano l’intero import senza elaborazione parziale.

## Regole v1

Fit 0–100: field_activity 30, content_gap 20, collection_pain 20, marketing_owner 10, approval_need 5, brand_voice_need 5, settore operativo elencato in engine.py 10. Solo yes assegna punti; unknown non significa no, riduce la completezza. Per settori non riconosciuti nessun bonus; normalizzare la categoria prima di importare.

Timing 100 solo con trigger, source e data negli ultimi 90 giorni inclusi; altrimenti 0. Non si interpreta semanticamente il trigger: inserire solo eventi commercialmente pertinenti e validarli. Overall arrotondato = 85% fit + 15% timing. È un indice di priorità, non una probabilità di chiusura.

Priorità discovery richiede score ≥75, field_activity/content_gap/collection_pain=yes, source presente e almeno 80% dei sei indicatori noti. Approfondire se ≥45 o evidenze insufficienti. Altrimenti deprioritizzare. Le evidenze sono dichiarazioni del CSV, non verifiche autonome. Una fonte presente non ne certifica l’attendibilità.

Storico CSV separato: company,industry,outcome (won/lost), una riga per deal. Statistiche descrittive per settore con numerosità e win rate. Non altera lo scoring: distingue ipotesi del one pager e risultati osservati senza inventare correlazioni.

## Output e dati

Tabella ordinata, dettaglio contributi, export CSV e brief Markdown con ipotesi e domande collegate agli indicatori importati. Le domande sui dati sconosciuti sono esplicitamente da validare. Nessun outreach automatico. Tutto resta in memoria nel processo Streamlit locale; nessun database o trasmissione esterna. Esportare prima di chiudere.

La versione CSV sostituisce le precedenti dipendenze Anthropic, agenti LLM e database. I PDF e le schermate della precedente versione non fanno parte di questa edizione.

## Verifica

```sh
python3 -m unittest discover -s tests -v
```
