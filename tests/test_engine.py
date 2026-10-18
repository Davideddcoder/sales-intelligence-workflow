import unittest
from datetime import date
from pathlib import Path
from engine import validate_accounts, score, history_summary, brief
RAW = (Path(__file__).resolve().parents[1] / 'sample_data/accounts.csv').read_bytes()
class EngineTests(unittest.TestCase):
    def test_priorities(self):
        results = [score(r, date(2026,10,18)) for r in validate_accounts(RAW)]
        self.assertEqual([r['action'] for r in results], ['Priorità discovery','Approfondire','Deprioritizzare'])
        self.assertEqual(results[0]['overall_score'],100)
        self.assertIn('Ipotesi da verificare',brief(results[0]))
    def test_missing_source_and_stale(self):
        row=validate_accounts(RAW)[0]
        self.assertEqual(score(row,date(2027,10,18))['timing_score'],0)
        row['source']=''
        self.assertEqual(score(row,date(2026,10,18))['action'],'Approfondire')
    def test_invalid_imports(self):
        for raw in (b'',RAW.replace(b',yes,',b',maybe,',1),RAW+RAW.splitlines()[1]+b'\n',RAW.replace(b',60,',b',abc,',1)):
            with self.assertRaises(ValueError): validate_accounts(raw)
    def test_semicolon_bom(self):
        self.assertEqual(len(validate_accounts(b'\xef\xbb\xbf'+RAW.replace(b',',b';'))),3)
    def test_history(self):
        self.assertEqual(history_summary('company,industry,outcome\nA,installation,won\nB,installation,lost\n')[0]['win_rate'],50)
        with self.assertRaises(ValueError): history_summary('company,industry,outcome\nA,installation,open\n')
