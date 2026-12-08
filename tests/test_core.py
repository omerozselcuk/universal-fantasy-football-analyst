import unittest, sys, json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'scripts'))
from engine import score, project
from optimizer import optimize

def load(path): return json.loads((root/path).read_text())

class ScoringTests(unittest.TestCase):
    def setUp(self):
        self.ucl=load('platforms/ucl-2026-27.json')
        self.fpl=load('platforms/fpl-2026-27.json')
        self.stats=load('examples/scenarios.json')['scenarios'][0]['stats']
    def test_ucl_recoveries(self): self.assertEqual(score(self.ucl,'DEF',self.stats),8)
    def test_minutes_threshold(self): self.assertEqual(score(self.ucl,'DEF',dict(self.stats,minutes=59)),3)
    def test_conceded_floor(self): self.assertEqual(score(self.ucl,'DEF',dict(self.stats,goals_conceded=3)),3)
    def test_red_yellow(self): self.assertEqual(score(self.ucl,'DEF',dict(self.stats,red_cards=1,yellow_cards=1)),5)
    def test_fpl_threshold_capped(self):
        for n,expected in [(9,6),(10,8),(20,8)]: self.assertEqual(score(self.fpl,'DEF',dict(self.stats,bonus_points=0,defensive_contributions=n)),expected)
    def test_dnp(self): self.assertEqual(score(self.ucl,'FWD',{'minutes':0}),0)
    def test_missing(self):
        with self.assertRaises(ValueError): score(self.ucl,'DEF',{'minutes':90})
    def test_draft(self):
        with self.assertRaises(ValueError): score(load('platforms/deferred/fifa-2026-draft.json'),'DEF',self.stats)
    def test_projection(self):
        data=load('examples/scenarios.json'); result=project(self.ucl,data['position'],data['scenarios']); self.assertAlmostEqual(result['xfp'],5.6); self.assertEqual(result['p10'],0)
    def test_invalid_prob(self):
        with self.assertRaises(ValueError): project(self.ucl,'DEF',[{'probability':.5,'stats':self.stats}])

class TransferTests(unittest.TestCase):
    def setUp(self): self.data=load('examples/transfers.json')
    def test_two(self):
        result=optimize(self.data); self.assertEqual(result['net_gain'],6); self.assertEqual(result['bank'],3)
    def test_club_limit(self):
        self.data['club_cap']=1; self.assertEqual(optimize(self.data)['in'],['C'])
    def test_reserve(self):
        self.data['min_bank']=5; self.assertEqual(optimize(self.data)['in'],['C'])
    def test_hit(self):
        self.data['free_transfers']=1; self.assertEqual(optimize(self.data)['in'],['C'])
    def test_no_transfer(self):
        self.data['pool'][0]['xfp']=0; self.data['pool'][1]['xfp']=0; self.assertEqual(optimize(self.data)['in'],[])
    def test_duplicate(self):
        self.data['pool'][0]['id']='A'
        with self.assertRaises(ValueError): optimize(self.data)
