"""Exhaustive bounded transfer search; objective is total squad projection, not XI."""
import itertools, collections, math, json, sys

def optimize(data):
    squad, pool=data['squad'], data['pool']
    bank, free, limit, hit, reserve, club_cap=(data[k] for k in ('bank','free_transfers','max_transfers','hit_cost','min_bank','club_cap'))
    if any(type(v) is not int or v<0 for v in (bank,free,limit,hit,reserve,club_cap)) or club_cap<1: raise ValueError('Invalid constraints')
    if limit>3: raise ValueError('MVP search supports at most 3 transfers')
    ids=[x['id'] for x in squad+pool]
    if len(set(ids))!=len(ids): raise ValueError('Duplicate player ID')
    for group,price in ((squad,'sell'),(pool,'buy')):
        for x in group:
            if type(x[price]) is not int or x[price]<0 or not math.isfinite(x['xfp']) or not x['team'] or not x['position']: raise ValueError('Invalid player input')
    counts=collections.Counter(x['position'] for x in squad)
    if counts!=collections.Counter(data['position_counts']): raise ValueError('Invalid starting position counts')
    estimate=sum(math.comb(len(squad),k)*math.comb(len(pool),k) for k in range(min(limit,len(squad),len(pool))+1))
    if estimate>2_000_000: raise ValueError('Search too large; narrow candidate pool or transfer limit')
    best=None; feasible=0
    for k in range(min(limit,len(squad),len(pool))+1):
        for outs in itertools.combinations(squad,k):
            remaining=[x for x in squad if x not in outs]
            out_pos=collections.Counter(x['position'] for x in outs)
            for ins in itertools.combinations(pool,k):
                if collections.Counter(x['position'] for x in ins)!=out_pos: continue
                new_bank=bank+sum(x['sell'] for x in outs)-sum(x['buy'] for x in ins)
                if new_bank<reserve: continue
                teams=collections.Counter(x['team'] for x in remaining+list(ins))
                if max(teams.values(),default=0)>club_cap: continue
                penalty=max(0,k-free)*hit
                gain=sum(x['xfp'] for x in ins)-sum(x['xfp'] for x in outs)-penalty
                feasible+=1
                key=(round(gain,9),-k,new_bank)
                if best is None or key>best[0]:
                    best=(key,{'out':[x['id'] for x in outs],'in':[x['id'] for x in ins],'net_gain':round(gain,6),'bank':new_bank,'hit':penalty})
    if best is None: raise ValueError('No feasible combination')
    return dict(best[1],feasible_combinations=feasible,objective='squad_xfp_proxy',scope='supplied_candidate_pool')

if __name__=='__main__':
    with open(sys.argv[1]) as f: data=json.load(f)
    print(json.dumps(optimize(data),indent=2))
