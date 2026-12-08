"""Validate dated evidence and compute non-overlapping form windows. Standard library only."""
import datetime as dt
import json
import math
import sys
from urllib.parse import urlparse


def stamp(value):
    try:
        t = dt.datetime.fromisoformat(value.replace('Z', '+00:00'))
        if t.tzinfo is None or t.utcoffset() is None:
            raise ValueError
        return t
    except (ValueError, AttributeError, TypeError):
        raise ValueError('Timestamp must be ISO-8601 with timezone') from None


def evidence(record, cutoff, season):
    for key in ('source_url', 'provider', 'season', 'observed_at', 'event_at'):
        if not record.get(key):
            raise ValueError(f'Missing evidence field: {key}')
    url = urlparse(record['source_url'])
    if url.scheme not in ('http', 'https') or not url.hostname or url.username or url.password:
        raise ValueError('Invalid source URL')
    if record['season'] != season:
        raise ValueError('Season mismatch')
    observed = stamp(record['observed_at'])
    event = stamp(record['event_at'])
    if event > observed or observed > cutoff:
        raise ValueError('Future or inconsistent evidence')
    if record.get('published_at'):
        published = stamp(record['published_at'])
        if not event <= published <= observed:
            raise ValueError('Inconsistent publication date')
    return record


def form(matches, player_id, season, competition_id, as_of, metrics):
    """Rates only for played matches; unknown never becomes zero. No cross-competition mixing."""
    cutoff = stamp(as_of)
    if not metrics or len(set(metrics)) != len(metrics):
        raise ValueError('Unique metric names required')
    seen = set(); played = []; dnp = 0
    for row in matches:
        evidence(row, cutoff, season)
        if row.get('player_id') != player_id or row.get('competition_id') != competition_id:
            raise ValueError('Player/competition mismatch')
        fixture = row.get('fixture_id')
        if not fixture or fixture in seen:
            raise ValueError('Missing or duplicate fixture ID')
        seen.add(fixture)
        mins = row.get('minutes')
        if type(mins) is not int or not 0 <= mins <= 120:
            raise ValueError('Invalid minutes')
        if row.get('status') != 'finished':
            raise ValueError('Only completed matches allowed')
        if mins == 0:
            dnp += 1
        else:
            played.append(row)
    played.sort(key=lambda r: stamp(r['event_at']), reverse=True)
    def window(rows, metric):
        known = []
        for r in rows:
            value = r.get('metrics', {}).get(metric)
            if value is None: continue
            if type(value) not in (int,float) or not math.isfinite(value) or value < 0:
                raise ValueError(f'Invalid metric: {metric}')
            known.append((value, r['minutes']))
        mins = sum(m for _,m in known)
        total_mins = sum(r['minutes'] for r in rows)
        return {'per90': round(90*sum(v for v,_ in known)/mins,6) if mins else None,
                'known_minutes': mins, 'total_minutes': total_mins,
                'known_matches':len(known),'matches':len(rows),
                'coverage':round(mins/total_mins,6) if total_mins else None}
    result = {}
    for metric in metrics:
        bins = [(played[:3], .30),(played[3:5], .25),(played[5:10], .20),(played[10:], .25)]
        # Do not silently reweight missing/incomplete bins into a definitive rate.
        parts = [(window(rows,metric),w) for rows,w in bins]
        weighted = sum(p['per90']*w for p,w in parts) if all(p['per90'] is not None and p['coverage']==1 for p,w in parts) else None
        result[metric] = {'last3':window(played[:3],metric),'last5':window(played[:5],metric),'last10':window(played[:10],metric),'season':window(played,metric),'weighted_per90':round(weighted,6) if weighted is not None else None}
    return {'player_id':player_id,'competition_id':competition_id,'season':season,'as_of':as_of,'played':len(played),'confirmed_dnp':dnp,'metrics':result,'model':'observed form; not calibrated xFP'}

if __name__ == '__main__':
    with open(sys.argv[1],encoding='utf-8') as f: data=json.load(f)
    print(json.dumps(form(**data),indent=2,ensure_ascii=False))
