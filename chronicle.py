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

from profile_art import GOLD, ICE, IVORY, METAL, illustration, report, rule, text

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
    s = text(500,57,'Development Chronicle',43,METAL)
    s += text(500,90,f'Gildra  /  dev    ·    {first:%d %b} – {days[-1]:%d %b %Y}',19,IVORY)
    s += rule(500,111,450)
    s += text(500,180,f'{sum(values):,}',76,METAL)
    s += text(500,213,'COMMITS',18,GOLD,spacing=4)
    for x,value,caption in [(257,sum(n>0 for n in values),'Active days'),(743,merges,'Merges included')]:
        s += text(x,172,value,43,METAL)
        s += text(x,201,caption,20,IVORY)
        s += rule(x,133,117)
    for x,direction in [(412,1),(588,-1)]:
        s += f'<g transform="translate({x} 165) scale({direction} 1)" fill="url(#metal)">'
        s += '<path d="M8 41Q-51 8 -22 -39Q-46 6 8 41Z"/>'
        for j,(dx,dy) in enumerate([(0,36),(-10,28),(-18,19),(-24,9),(-28,-2),(-29,-14),(-27,-25)]):
            s += f'<g transform="translate({dx} {dy}) rotate({-58+j*14})">'
            s += '<path d="M0 0Q-10 -4 -9 -18Q-1 -13 0 0 M1 0Q1 -10 8 -16Q9 -6 1 0"/></g>'
        s += '</g>'

    s += illustration('vellum',20,218,960,327)
    s += '<g class="journal">'
    ink = '#392013'
    s += text(94,291,'Commits per day',24,ink,'start')
    s += text(905,291,'Shpuntyara  /  Warsaw time',17,ink,'end')
    left,right,bottom,span = 122,896,421,96
    scale = max(1,peak)
    step = (right-left)/(len(values)-1)
    unit = 10 ** max(0,len(str(scale))-1)
    tick = next(v for v in (max(1,unit//2),unit,2*unit,5*unit) if scale/v <= 4)
    for n in range(0,scale+1,tick):
        y = bottom-span*n/scale
        s += text(left-10,y+5,n,15,ink,'end',sans=True)
        s += f'<path d="M{left} {y}H{right}" stroke="#6e401d" opacity=".33" stroke-dasharray="2 5"/>'
    points = [(left+step*i,bottom-span*n/scale) for i,n in enumerate(values)]
    path = 'M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in points)
    s += f'''<path d="{path} V{bottom} H{left}Z" fill="url(#wash)"/>
    <path d="{path}" fill="none" stroke="#542618" stroke-width="2.5" stroke-linejoin="round"/>
    <g class="writing"><path d="{path}" pathLength="100" class="draw" fill="none"
    stroke="#0c5853" stroke-width="2.9" stroke-linejoin="round"/>
    <g style="offset-path:path('{path}');offset-rotate:0deg;offset-anchor:0 0" class="pen">
    <g transform="rotate(25)">{illustration('quill',-1,-48,49,49)}</g></g></g>'''
    if peak:
        index = values.index(peak)
        x,y = points[index]
        s += f'<path d="M{x} {y-6}l6 6 -6 6 -6 -6Z" fill="#932017" stroke="#fff1ac"/>'
        s += text(500,291,f'Peak   ·   {days[index]:%d %b}   ·   {peak:,}',19,'#7c2112')
    colors = ['#b58a54','#b7742d','#954317','#76201a','#0d5758']
    for i,((x,y),n) in enumerate(zip(points,values)):
        color = colors[sum(n>=v for v in (1,10,30,100))]
        s += f'<path d="M{x:.2f} 433l3.5 6 -3.5 6 -3.5 -6Z" fill="{color}"/>'
        if i in (0,22,44,66,89):
            s += text(x,466,days[i].strftime('%d %b'),17,ink)
    s += text(100,495,'Daily activity',18,ink,'start')
    for i,(color,caption) in enumerate(zip(colors,['0','1–9','10–29','30–99','100+'])):
        x=425+i*99
        s += f'<path d="M{x} 482l6 7 -6 7 -6 -7Z" fill="{color}"/>'+text(x+12,495,caption,16,ink,'start')
    s += '</g>'
    effects = '<ellipse cx="951" cy="212" rx="39" ry="17" class="pulse" color="#ffaf47" fill="url(#spark)" opacity=".15"/>'
    report('chronicle','time',545,'Gildra dev · 90 complete days of commits by Shpuntyara',s,effects)


if __name__ == '__main__':
    activity(json.loads(Path(sys.argv[1]).read_text()) if len(sys.argv)>1 else history())
