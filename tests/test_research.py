import unittest, sys, io, json
from pathlib import Path
root=Path(__file__).resolve().parents[1]; sys.path[:0]=[str(root/'scripts'),str(root/'providers')]
from research import form
from platform_catalog import resolve
from api_football import Client, player_rows

class ResearchTests(unittest.TestCase):
    def setUp(self):
        self.row={'player_id':'p','competition_id':'c','fixture_id':'f','season':'2026/27','status':'finished','minutes':45,'metrics':{'goals':1,'xg':None},'provider':'fixture','source_url':'https://example.org/data','event_at':'2026-12-01T20:00:00+00:00','observed_at':'2026-12-02T10:00:00+00:00'}
    def runform(self,rows):return form(rows,'p','2026/27','c','2026-12-07T12:00:00+00:00',['goals','xg'])
    def test_per90(self): self.assertEqual(self.runform([self.row])['metrics']['goals']['season']['per90'],2)
    def test_missing(self): self.assertIsNone(self.runform([self.row])['metrics']['xg']['season']['per90'])
    def test_no_weight_imputation(self): self.assertIsNone(self.runform([self.row])['metrics']['goals']['weighted_per90'])
    def test_duplicate(self):
        with self.assertRaises(ValueError): self.runform([self.row,self.row])
    def test_future(self):
        with self.assertRaises(ValueError): self.runform([dict(self.row,observed_at='2026-12-08T12:00:00+00:00')])
    def test_wrong_competition(self):
        with self.assertRaises(ValueError): self.runform([dict(self.row,competition_id='x')])
    def test_naive_timestamp(self):
        with self.assertRaises(ValueError): self.runform([dict(self.row,event_at='2026-12-01T20:00:00')])
    def test_confirmed_dnp(self): self.assertEqual(self.runform([dict(self.row,minutes=0)])['confirmed_dnp'],1)
    def test_weighted(self):
        rows=[dict(self.row,fixture_id=str(i),event_at=f'2026-11-{i+1:02}T20:00:00+00:00') for i in range(11)]
        self.assertEqual(self.runform(rows)['metrics']['goals']['weighted_per90'],2)
    def test_partial_coverage(self):
        r=self.runform([self.row,dict(self.row,fixture_id='g',metrics={})]); self.assertEqual(r['metrics']['goals']['season']['coverage'],.5)
    def test_deferred(self):
        with self.assertRaises(ValueError): resolve('fifa','2026')
    def test_partial_blocked(self):
        with self.assertRaises(ValueError): resolve('bundesliga','2026/27')
    def test_active(self): self.assertEqual(resolve('ucl','2026/27')['id'],'ucl')

class ApiTests(unittest.TestCase):
    def test_cache_budget(self):
        calls=[]
        def opener(req,timeout):
            calls.append(req.full_url);return io.BytesIO(b'{"response":[],"errors":[]}')
        c=Client(key='test',max_requests=1,opener=opener);c.get('fixtures',league=1);c.get('fixtures',league=1)
        self.assertEqual(len(calls),1)
        with self.assertRaises(RuntimeError): c.get('fixtures',league=2)
    def test_errors(self):
        c=Client(key='test',opener=lambda *a,**k:io.BytesIO(b'{"response":[],"errors":{"key":"invalid"}}'))
        with self.assertRaises(RuntimeError):c.get('fixtures')
    def test_mapping_unknown(self):
        p={'response':[{'team':{'id':1},'players':[{'player':{'id':2},'statistics':[{'games':{'minutes':90},'goals':{'total':1}}]}]}]}
        row=player_rows(p)[0];self.assertEqual(row['metrics']['goals'],1);self.assertIsNone(row['metrics']['recoveries']);self.assertIsNone(row['metrics']['xg'])
