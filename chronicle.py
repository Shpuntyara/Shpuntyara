"""Render public Gildra activity. Uses only Python's standard library."""
import json
import os
import sys
import random
from collections import Counter
from datetime import datetime, timedelta, time
from pathlib import Path
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

from profile_art import GOLD, ICE, IVORY, METAL, beam, report, rule, text

ZONE = ZoneInfo("Europe/Warsaw")
end = datetime.now(ZONE).date()
start = end - timedelta(days=90)
gold, ice, ivory = '#e6b975', '#79dfd4', '#fff0d3'


def history():
    url = 'https://api.github.com/repos/Gildra-Foundation/Gildra/commits'
    def fetch(suffix):
        req = Request(url + suffix, headers={'Authorization': 'Bearer ' + os.environ['GH_TOKEN'],
                                             'User-Agent': 'Shpuntyara-profile'})
        with urlopen(req, timeout=40) as response:
            return json.load(response)
    head = fetch('/dev')['sha']
    since = datetime.combine(start, time.min, ZONE).astimezone(ZoneInfo('UTC')).strftime('%Y-%m-%dT%H:%M:%SZ')
    seen = set()
    for page in range(1, 501):
        batch = fetch(f'?sha={head}&since={since}&per_page=100&page={page}')
        for item in batch:
            if item['sha'] in seen:
                raise RuntimeError('Overlapping pages')
            seen.add(item['sha'])
            if (item['author'] or {}).get('login','').lower() == 'shpuntyara':
                yield item['commit']['committer']['date'], len(item['parents'])
        if len(batch) < 100:
            return
    raise RuntimeError('Incomplete history')


def label(x, y, value, size=20, color=ivory, anchor='middle', serif=False, spacing=0):
    family = 'Georgia,Times New Roman,serif' if serif else 'Arial,sans-serif'
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}" font-family="{family}" font-size="{size}" letter-spacing="{spacing}">{value}</text>'


def panel(name, h, title, body):
    rng = random.Random(160)
    stars = ''.join(f'<circle cx="{rng.randrange(1000)}" cy="{rng.randrange(h)}" r="{rng.choice([0.6,1,1.4])}" opacity="{rng.choice([.12,.25,.38])}"/>' for _ in range(h//2))
    peaks = ''
    for j in range(3):
        path = ' '.join(f'{x},{h-int((abs(500-x)/500)**2*min(h*.32,100)+rng.randrange(12,50)) + j*12}' for x in range(0,1001,10))
        peaks += f'<polygon points="0,{h} {path} 1000,{h}" fill="#07090e" opacity=".45"/>'
    frame = ''.join(f'<g transform="translate({x} {y}) scale({a} {b})"><path d="M7 62V7H62L42 12H22L12 22V42Z M14 14L21 15L15 21Z M29 17L49 17L35 20L17 38Z" fill="url(#metal)"/></g>' for x,a in [(0,1),(1000,-1)] for y,b in [(0,1),(h,-1)])
    Path('art',name+'.svg').write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{h}" viewBox="0 0 1000 {h}" role="img">
<title>{title}</title>
<defs>
<linearGradient id="sky" x2="1" y2=".35"><stop stop-color="#392317"/><stop offset=".43" stop-color="#161416"/><stop offset="1" stop-color="#0b2427"/></linearGradient>
<linearGradient id="metal"><stop stop-color="#805429"/><stop offset=".5" stop-color="#ffdf99"/><stop offset="1" stop-color="#906636"/></linearGradient>
<linearGradient id="area" x2="0" y2="1"><stop stop-color="#f8a340" stop-opacity=".5"/><stop offset="1" stop-color="#ab5520" stop-opacity=".02"/></linearGradient>
<radialGradient id="halo"><stop stop-color="currentColor" stop-opacity=".34"/><stop offset="1" stop-color="currentColor" stop-opacity="0"/></radialGradient>
<style>
@media (prefers-reduced-motion:no-preference){{
.spark{{animation:pulse 3s ease-in-out infinite alternate}}
.flow{{animation:move 5s linear infinite}}
.trace{{animation:draw 2s ease-out both,highlight 5s ease-in-out infinite}}
@keyframes highlight{{0%,100%{{stroke-opacity:1}}50%{{stroke-opacity:.64}}}}
.gear{{animation:turn 30s linear infinite}}
@keyframes pulse{{to{{opacity:.32}}}} @keyframes move{{to{{stroke-dashoffset:-240}}}}
@keyframes draw{{from{{stroke-dasharray:1;stroke-dashoffset:1}}to{{stroke-dasharray:1;stroke-dashoffset:0}}}}
@keyframes turn{{to{{transform:rotate(360deg)}}}}
}}
</style></defs>
<rect width="1000" height="{h}" fill="url(#sky)"/>
<g fill="#eaba70">{stars}</g>{peaks}
<rect x="7" y="7" width="986" height="{h-14}" fill="none" stroke="#996c3c"/>
{frame}
{body}
</svg>''')


def activity(rows):
    counts = Counter()
    merges = 0
    for stamp, parents in rows:
        day = datetime.fromisoformat(stamp).astimezone(ZONE).date()
        if start <= day < end:
            counts[day] += 1
            merges += parents > 1
    days = [start + timedelta(days=i) for i in range(90)]
    values = [counts[day] for day in days]
    render_history(values, merges, start)
    print(sum(values),len(counts),max(values),merges)


def render_history(values, merges, first):
    days = [first + timedelta(days=i) for i in range(90)]
    peak = max(values)
    s = text(49,54,'GILDRA   /   DEV',18,GOLD,'start',4)
    s += text(46,102,'Development Chronicle',41,METAL,'start')
    s += text(49,139,f'{first:%d %b} – {days[-1]:%d %b %Y}',21,IVORY,'start')
    s += rule(258,161,430)
    metrics = [(f'{sum(values):,}','Commits'),(sum(n>0 for n in values),'Active days'),
               (peak,'Peak day'),(merges,'Merges included')]
    for i,(val,key) in enumerate(metrics):
        x = 89+i*124
        s += text(x,221,val,42,METAL)+text(x,253,key,17,IVORY)
    s += '<g transform="translate(0 108)">'
    s += text(45,193,'Commits per day',22,GOLD,'start')
    s += text(955,193,'Shpuntyara   /   Warsaw time',18,IVORY,'end')

    for y in (213,265,317):
        s += f'<path d="M45 {y}h910" stroke="#dbc8a3" opacity=".2" stroke-dasharray="3 5"/>'
    path=''
    for i,n in enumerate(values):
        x=45+910*i/89
        y=317-104*n/max(peak,1)
        if i:
            path+=f' C{x-5:.1f} {prev:.1f} {x-5:.1f} {y:.1f} {x:.1f} {y:.1f}'
        prev=y
    path = f'M45 {317-104*values[0]/max(peak,1):.1f}' + path
    s += f'<path d="{path} V317 H45Z" fill="url(#area)"/><path class="trace" pathLength="1" d="{path}" fill="none" stroke="#ffca78" stroke-width="2.6"/>'
    for i in (0,22,44,66,89):
        s+=label(round(45+910*i/89),344,days[i].strftime('%d %b'),17,ivory,'start' if i==0 else 'end' if i==89 else 'middle')
    for i,n in enumerate(values):
        color = ['#373338','#79532e','#d29a4a','#ffce83',ice][sum(n>=v for v in (1,10,30,100))]
        s+=f'<rect x="{45+10.12*i:.1f}" y="363" width="8" height="19" rx="1" fill="{color}"/>'
    s += label(45,414,'Daily activity',18,ivory,'start')
    for i,(c,t) in enumerate(zip(['#373338','#79532e','#d29a4a','#ffce83',ice],['0','1–9','10–29','30–99','100+'])):
        x=464+i*104
        s+=f'<rect x="{x}" y="400" width="13" height="13" fill="{c}"/>'+label(x+21,413,t,16,ivory,'start')
    s += beam(path,'#fff5bf',12) + '</g>'
    effects = """
    <path d="M590.4 199V232" stroke="#fffad4" stroke-width="2" class="sand" stroke-dasharray="3 4"/>
    <ellipse cx="590" cy="233" rx="31" ry="14" class="pulse" color="#ffae24" fill="url(#spark)" opacity=".32"/>
    """
    report('chronicle','time',548,'Gildra dev · 90 complete days of commits by Shpuntyara',s,effects)


if __name__ == '__main__':
    activity(json.loads(Path(sys.argv[1]).read_text()) if len(sys.argv)>1 else history())
