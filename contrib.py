import json, os, urllib.request
q='query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{contributionCount contributionLevel weekday}}}}}}'
def fetch():
    req=urllib.request.Request('https://api.github.com/graphql',
        data=json.dumps({'query':q,'variables':{'u':'DataShubhAI'}}).encode(),
        headers={'Authorization':'bearer '+os.environ['GITHUB_TOKEN']})
    r=json.load(urllib.request.urlopen(req))
    return r['data']['user']['contributionsCollection']['contributionCalendar']
def render(cal, label):
    lv=['NONE','FIRST_QUARTILE','SECOND_QUARTILE','THIRD_QUARTILE','FOURTH_QUARTILE']
    themes={'dark':('#0d1117','#d6dde6',['#161b22','#0e4429','#006d32','#26a641','#39d353']),
            'light':('#ffffff','#1f2328',['#ebedf0','#9be9a8','#40c463','#30a14e','#216e39'])}
    for n,(bg,fg,c) in themes.items():
        s=f'<svg xmlns="http://www.w3.org/2000/svg" width="810" height="140" viewBox="0 0 810 140"><rect width="100%" height="100%" fill="{bg}"/><text x="10" y="20" fill="{fg}" font-family="monospace" font-size="14">{label}</text>'
        for x,w in enumerate(cal['weeks']):
            for d in w['contributionDays']:
                s+=f'<rect x="{10+x*15}" y="{32+d["weekday"]*15}" width="11" height="11" rx="2" fill="{c[lv.index(d["contributionLevel"])]}"/>'
        open(f'assets/contrib-{n}.svg','w').write(s+'</svg>')
if __name__=='__main__':
    cal=fetch(); render(cal, f"{cal['totalContributions']} contributions in the last year")
