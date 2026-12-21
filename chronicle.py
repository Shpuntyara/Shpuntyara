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

from profile_art import GOLD, ICE, IVORY, METAL, report, rule, text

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
    s = text(500,64,'Development Chronicle',43,METAL)
    s += text(500,101,f'Gildra  /  dev    ·    {first:%d %b} – {days[-1]:%d %b %Y}',20,IVORY)
    s += rule(500,124,460)
    metrics = [(f'{sum(values):,}','Commits'),(sum(n>0 for n in values),'Active days'),
               (peak,'Peak day'),(merges,'Merges included')]
    for i,(val,key) in enumerate(metrics):
        x = 230+i*180
        s += text(x,178,val,44,METAL)+text(x,209,key,19,IVORY)
    for x in (320,500,680):
        s += f'<path d="M{x} 147v60" stroke="{GOLD}" opacity=".28"/>'
    s += '<rect x="29" y="226" width="942" height="295" rx="8" fill="#060510" opacity=".56"/>'
    s += text(51,255,'Commits per day',22,GOLD,'start')
    s += text(949,255,'Shpuntyara   /   Warsaw time',17,IVORY,'end')
    left, right, bottom, span = 91, 943, 405, 116
    step = (right-left)/(len(values)-1)
    scale = max(1,peak)
    unit = 10 ** max(0,len(str(scale))-1)
    tick = next(v for v in (max(1,unit//2),unit,2*unit,5*unit) if scale/v <= 4)
    for n in range(0,scale+1,tick):
        y = bottom-span*n/scale
        s += text(left-13,y+5,n,15,'#decfb8','end',sans=True)
        s += f'<path d="M{left} {y}H{right}" stroke="#edd4ae" opacity=".26" stroke-dasharray="3 5"/>'
    points = [(left+step*i,bottom-span*n/scale) for i,n in enumerate(values)]
    path = f'M{left} {points[0][1]:.2f}'
    for (x0,y0),(x,y) in zip(points,points[1:]):
        mid = (x0+x)/2
        path += f' C{mid:.2f} {y0:.2f} {mid:.2f} {y:.2f} {x:.2f} {y:.2f}'
    s += f'''<path d="{path} V{bottom} H{left}Z" fill="url(#area)"/>
    <defs><path id="curve" d="{path}" fill="none"/></defs>
    <use xlink:href="#curve" stroke="#ffd387" stroke-width="2.5"/>'''
    colors = ['#41404a','#93613d','#d29a4a','#ffce83',ICE]
    for i,((x,y),n) in enumerate(zip(points,values)):
        color = colors[sum(n>=v for v in (1,10,30,100))]
        s += f'<rect x="{x-3.8:.2f}" y="448" width="7.6" height="18" rx="1" fill="{color}"/>'
        if i in (0,22,44,66,89):
            s += text(x,432,days[i].strftime('%d %b'),16,IVORY,'end' if i==89 else 'middle',sans=True)
    # A shared moving window links the same date on the curve and the activity strip.
    s += f'''<clipPath id="scan"><rect class="scan" x="{left-10}" y="280" width="20" height="132"/></clipPath>
    <g class="motion">
    <g class="scan"><path d="M{left} 287V405M{left} 448V466" stroke="#ffe0a4" stroke-width="2"/>
    <rect x="{left-18}" y="289" width="36" height="116" fill="url(#ray)"/></g>
    <g clip-path="url(#scan)"><use xlink:href="#curve" stroke="#ffaf33" stroke-width="11" filter="url(#glow)"/><use xlink:href="#curve" stroke="#fff9cd" stroke-width="4"/></g></g>'''
    if peak:
        index = values.index(peak)
        x,y = points[index]
        side = -1 if x>500 else 1
        s += f'''<path d="M{x} {y}V405M{x} 448V466" stroke="{GOLD}" stroke-dasharray="3 4" opacity=".8"/>
        <circle cx="{x}" cy="{y}" r="16" color="#ffac46" fill="url(#spark)" class="pulse"/>
        <path d="M{x} {y-6}l6 6 -6 6 -6 -6Z" fill="#fff3c4" stroke="#cf842d"/>
        <path d="M{x+side*6} {y-4}l{side*12} -9h{side*14}" stroke="{GOLD}"/>'''
        s += text(x+side*40,y-8,f'{days[index]:%d %b}  ·  {peak:,}',17,GOLD,'end' if side<0 else 'start',sans=True)
    s += text(51,501,'Daily activity',18,IVORY,'start')
    for i,(color,caption) in enumerate(zip(colors,['0','1–9','10–29','30–99','100+'])):
        x=449+i*104
        s += f'<rect x="{x}" y="488" width="13" height="13" fill="{color}"/>'+text(x+21,501,caption,16,IVORY,'start',sans=True)
    effects = '<ellipse cx="951" cy="212" rx="39" ry="17" class="pulse" color="#ffaf47" fill="url(#spark)" opacity=".15"/>'
    report('chronicle','time',545,'Gildra dev · 90 complete days of commits by Shpuntyara',s,effects)


if __name__ == '__main__':
    activity(json.loads(Path(sys.argv[1]).read_text()) if len(sys.argv)>1 else history())
