"""Optional API-Football reader. No fantasy-specific metric equivalences inferred."""
import json
import os
import urllib.parse
import urllib.request

BASE='https://v3.football.api-sports.io/'
ENDPOINTS={'leagues','fixtures','fixtures/players','fixtures/lineups','fixtures/statistics','injuries','players','teams/statistics'}

class Client:
    def __init__(self, key=None, max_requests=25, opener=None):
        self.key=key or os.environ.get('API_FOOTBALL_KEY')
        if not self.key: raise ValueError('Set API_FOOTBALL_KEY in environment')
        if type(max_requests) is not int or max_requests<1: raise ValueError('Invalid request budget')
        self.remaining=max_requests
        self.opener=opener or urllib.request.urlopen
        self.cache={}

    def get(self, endpoint, **params):
        if endpoint not in ENDPOINTS: raise ValueError('Unsupported endpoint')
        query=urllib.parse.urlencode(sorted(params.items()))
        url=BASE+endpoint+('?' +query if query else '')
        if url in self.cache: return self.cache[url]
        if self.remaining<=0: raise RuntimeError('Request budget exhausted')
        self.remaining-=1
        request=urllib.request.Request(url,headers={'x-apisports-key':self.key,'Accept':'application/json'})
        with self.opener(request,timeout=20) as response:
            data=json.load(response)
        if data.get('errors') or not isinstance(data.get('response'),list):
            raise RuntimeError('API error or unexpected response shape')
        self.cache[url]=data
        return data

    def all_pages(self, endpoint, **params):
        if 'page' in params: raise ValueError('Pagination managed by client')
        first=self.get(endpoint,**params)
        pages=first.get('paging',{}).get('total',1)
        if type(pages) is not int or pages<1: raise ValueError('Invalid pagination')
        result=list(first['response'])
        for page in range(2,pages+1):
            result.extend(self.get(endpoint,**params,page=page)['response'])
        return result


def player_rows(payload):
    """Map basic per-fixture data; null remains null, no invented xG/recoveries."""
    out=[]
    for team in payload['response']:
        for player in team['players']:
            stat=player['statistics']
            if len(stat)!=1: raise ValueError('Ambiguous per-fixture statistics')
            s=stat[0]
            def get(group,key): return (s.get(group) or {}).get(key)
            out.append({'player_id':f"api-football:{player['player']['id']}",
                        'team_id':f"api-football:{team['team']['id']}",
                        'minutes':get('games','minutes'),
                        'metrics':{'goals':get('goals','total'),'assists':get('goals','assists'),
                        'shots':get('shots','total'),'shots_on_target':get('shots','on'),
                        'key_passes':get('passes','key'),'tackles':get('tackles','total'),
                        'interceptions':get('tackles','interceptions'),'saves':get('goals','saves'),
                        'xg':None,'xa':None,'recoveries':None}})
    return out
