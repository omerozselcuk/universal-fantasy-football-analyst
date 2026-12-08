"""Portable scoring and scenario projection; no network access."""
import json, math, sys

def integer(stats, key):
    value=stats.get(key)
    if type(value) is not int or value<0:
        raise ValueError(f"Missing or invalid nonnegative integer: {key}")
    return value

def score(profile, position, stats):
    if profile.get('status')!='verified' or not all(profile.get(k) for k in ('season','source')):
        raise ValueError('Unverified platform profile')
    rule=profile['positions'][position]
    minutes=integer(stats,'minutes')
    if minutes>120: raise ValueError('Minutes exceed 120')
    if minutes==0: return 0
    conceded=integer(stats,'goals_conceded')
    goals=integer(stats,'goals')
    points=1+int(minutes>=60)+goals*rule['goal']
    if minutes>=60 and conceded==0: points+=rule['clean_sheet']
    for key,value in rule['linear'].items():
        count=integer(stats,key)
        if key=='yellow_cards' and integer(stats,'red_cards')>0: count=0
        if key=='outside_box_goals' and count>goals: raise ValueError('Outside-box goals exceed total goals')
        if key in ('player_of_match','red_cards') and count>1: raise ValueError(f'Invalid {key}')
        if key=='bonus_points' and count>3: raise ValueError('Invalid bonus points')
        points+=count*value
    for key,(step,value) in rule['floor'].items():
        points+=(integer(stats,key)//step)*value
    for key,(step,value) in rule['threshold'].items():
        points+=int(integer(stats,key)>=step)*value
    return points

def project(profile, position, scenarios):
    if not scenarios: raise ValueError('Empty scenarios')
    pairs=[]
    for scenario in scenarios:
        prob=scenario['probability']
        if type(prob) not in (int,float) or not math.isfinite(prob) or not 0<=prob<=1: raise ValueError('Invalid probability')
        pairs.append((score(profile,position,scenario['stats']),prob))
    if not math.isclose(sum(p for _,p in pairs),1,abs_tol=1e-9): raise ValueError('Probabilities must sum to 1')
    def quantile(q):
        cumulative=0
        for points,prob in sorted(pairs):
            cumulative+=prob
            if cumulative>=q: return points
        return max(x for x,_ in pairs)
    return {'xfp':round(sum(x*p for x,p in pairs),6),'p10':quantile(.1),'p90':quantile(.9),'p_appearance':sum(s['probability'] for s in scenarios if s['stats']['minutes']>0),'p60':sum(s['probability'] for s in scenarios if s['stats']['minutes']>=60)}

if __name__=='__main__':
    with open(sys.argv[1]) as f: profile=json.load(f)
    with open(sys.argv[2]) as f: data=json.load(f)
    print(json.dumps(project(profile,data['position'],data['scenarios']),indent=2))
