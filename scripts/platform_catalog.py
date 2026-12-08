"""Reject deferred and incomplete profiles before active analysis."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def catalog(): return json.loads((ROOT/'platforms/catalog.json').read_text(encoding='utf-8'))

def resolve(platform, season):
    entry=next((p for p in catalog()['platforms'] if p['id']==platform and p['season']==season),None)
    if not entry or entry['status']!='scoring_ready':
        raise ValueError('Platform not scoring-ready; verify game/season rules before analysis')
    profile=json.loads((ROOT/'platforms'/entry['profile']).read_text(encoding='utf-8'))
    if profile.get('status')!='verified' or profile.get('season')!=season: raise ValueError('Profile mismatch')
    return profile
