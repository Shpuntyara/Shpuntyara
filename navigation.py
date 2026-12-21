"""Small illuminated controls for the GitHub profile."""
from pathlib import Path
from html import escape
from chronicle import label, gold, ice, ivory

folder = Path("art/ui")
folder.mkdir(exist_ok=True)
glyphs = [
'M0 -18L16 -9V9L0 18L-16 9V-9ZM0 18V0L16 -9M0 0L-16 -9',
'M-17 14V-14H17V14ZM-17 0H17M-11 -7H-6M-11 7H-6',
'M-16 -5A17 17 0 0 1 16 -5V-15M16 -5L6 -6M16 5A17 17 0 0 1 -16 5V15M-16 5L-6 6',
'M-19 0Q0 -24 19 0Q0 24 -19 0ZM-6 0A6 6 0 1 0 6 0A6 6 0 1 0 -6 0',
'M-17 13V-14Q-9 -17 0 -9Q9 -17 17 -14V13Q9 11 0 17Q-9 11 -17 13ZM0 -9V17',
'M-17 -5H17V14H-17ZM-18 -14H18V-5H-18ZM-5 2H5',
'M-15 14V-3M-5 14V-14M5 14V3M15 14V-8',
'M0 -17L15 -11V0Q14 10 0 18Q-14 10 -15 0V-11ZM-7 0L-2 5L8 -6',
'M-13 -6L-2 -17L16 1L5 12ZM-4 3L-16 15L-12 19L0 7',
'M-12 12L12 -12M-13 12H3M12 -12V3M-12 12V-3M12 -12H-3',
]


def draw(key, w, h, body, title, tint=gold):
    other = '#4c311f' if tint==gold else '#114043'
    ends = ''
    for x, direction in [(0,1),(w,-1)]:
        ends += f'<g transform="translate({x} {h/2}) scale({direction} 1)" fill="{tint}"><path d="M3 -22L11 0 3 22 6 0ZM14 -6L18 0 14 6 10 0Z"/><path d="M0 -18 L25 {7-h/2} H65 M0 18 L25 {h/2-7} H65" fill="none" stroke="{tint}" opacity=".5"/></g>'
    (folder/(key+'.svg')).write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<title>{escape(title)}</title>
<defs><linearGradient id="stone" x2="1" y2=".2"><stop stop-color="{other}"/><stop offset=".48" stop-color="#161518"/><stop offset="1" stop-color="#0b2226"/></linearGradient>
<linearGradient id="edge"><stop stop-color="{tint}"/><stop offset=".5" stop-color="#735741"/><stop offset="1" stop-color="{tint}"/></linearGradient>
<radialGradient id="light"><stop stop-color="{tint}" stop-opacity=".24"/><stop offset="1" stop-color="{tint}" stop-opacity="0"/></radialGradient>
<style>@media (prefers-reduced-motion:no-preference){{.lit{{animation:shine 3s ease-in-out infinite alternate}}@keyframes shine{{to{{opacity:.38}}}}}}</style></defs>
<rect width="{w}" height="{h}" fill="url(#stone)"/>
<rect x="3" y="3" width="{w-6}" height="{h-6}" stroke="url(#edge)" fill="none"/>
{ends}{body}</svg>''')


def mark(x,y,index,tint):
    return f'<g transform="translate({x} {y})"><circle r="42" fill="url(#light)" class="lit"/><path stroke="{tint}" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round" fill="none" d="{glyphs[index]}"/></g>'


# Symmetric heraldry for the four disclosure controls.
realms = [
 ('#93e7ff','#123958','#0a1322','Icecrown','M0 -50L8 -26L6 10L0 19Z M5 3L17 -8L31 -9L41 -21L37 -3L19 6L9 16Z M2 22L8 16L4 34L0 44Z','M0 -44L3 -25L0 -16L3 -9L0 -4 M11 7L26 0L34 -7 M0 18L4 13L0 8'),
 ('#ffe390','#65351b','#121e34','Stormwind','M1 -32L12 -28L29 -34L25 -16L34 -5L25 22L19 11L16 26L0 40L0 28L10 19L7 9L1 3Z M0 -37L0 -48L7 -39L16 -45L13 -35Z','M4 -18L21 -25L17 -15L26 -5L16 9L14 -4L4 -11L9 0L1 4M0 12L8 15L1 20M0 27L6 26'),
 ('#baff88','#224936','#190f26','Black Temple','M5 10Q32 6 33 -20L31 -45L44 -26L45 -8Q38 17 11 19Z M0 -3L17 -11L24 -4L10 8L0 5Z M0 13L8 24L0 42Z','M15 12Q42 2 38 -25M23 7L29 12M31 -1L37 4M34 -12L42 -9M0 -19L6 -11L0 -4 M0 29L4 23'),
 ('#dfbdff','#463359','#11152b','Darnassus','M0 37Q37 23 24 -20Q50 11 20 34L0 44Z M0 27L3 3L20 -11L17 2L8 9L14 17L6 14L0 30Z M0 -46L6 -30L0 -14Z M9 -19L15 -38L20 -30Z','M2 32Q28 22 29 0 M0 -14L5 -5L0 4M10 -12L18 -21')
]


def badge(i, x, y, scale):
    c,_,_,_,shape,cut=realms[i]
    half=f'<path d="{shape}" fill="url(#alloy)" stroke="{c}" stroke-width=".8"/><path d="{cut}" fill="none" stroke="#13131e" stroke-width="2.6"/>'
    return f'''<g transform="translate({x} {y}) scale({scale})">
<circle r="61" fill="url(#aura)"/><circle r="48" stroke="{c}" opacity=".28" fill="none"/>
<g class="orbit"><circle r="53" stroke="{c}" opacity=".7" stroke-width="2" fill="none" stroke-dasharray="1 7 12 7"/></g>
{half}<g transform="scale(-1 1)">{half}</g>
<path d="M0 -10L5 0L0 10L-5 0Z" fill="{c}" class="glint"/><circle r="2" fill="white"/></g>'''


def control(key,title,index,sub='',wide=False,tint=gold):
    i={'inspect':0,'forge':1,'log':2,'archive':3,'source':1,'infra':0,'ops':2,
       'bench':1,'rules':0,'mydev':2,'myprod':1,'dev':2,'prod':1,'windows':0}.get(key,index%4)
    c,back,base,realm,_,_=realms[i]
    w,h=(1000,122) if wide else (480,124)
    mid=h//2
    from random import Random
    rand=Random(key)
    motes=''
    for j in range(28 if wide else 13):
        px=rand.choice([rand.randrange(20,w//4),rand.randrange(3*w//4,w-20)])
        py=rand.randrange(9,h-7)
        motes+=f'<circle cx="{px}" cy="{py}" r="{rand.choice([.7,1,1.5,2])}" class="dust" style="animation-delay:-{rand.randrange(7)}s" fill="{c}" opacity=".48"/>'
    edges=''
    for dx,sx in [(0,1),(w,-1)]:
        for dy,sy in [(0,1),(h,-1)]:
            edges+=f'<g transform="translate({dx} {dy}) scale({sx} {sy})" fill="url(#alloy)"><path d="M1 39V1H74L39 6H21L6 21V32Z M8 8H16L8 16Z M11 24L25 10L50 10L28 13Z"/><path d="M3 32L9 40L3 47Z"/></g>'
    text=label(165 if wide else 123,77 if wide else 73,title,44 if wide else (30 if len(title)>16 else 34),ivory,'start',True,1 if wide else 0)
    if wide:
        text+=label(925,53,realm.upper(),20,c,'end',True,4)+label(925,86,sub,23,ivory,'end')
    else:
        text+=f'<path d="M433 69L447 55H435M447 55V67" fill="none" stroke="{c}" stroke-width="2"/>'
    (folder/(key+'.svg')).write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<title>{title} · {realm}</title>
<defs>
<linearGradient id="stone" x2="1" y2=".22"><stop stop-color="{back}"/><stop offset=".37" stop-color="{base}"/><stop offset=".66" stop-color="#0e1018"/><stop offset="1" stop-color="{back}"/></linearGradient>
<linearGradient id="alloy" x2=".28" y2="1"><stop stop-color="white"/><stop offset=".32" stop-color="{c}"/><stop offset=".56" stop-color="{back}"/><stop offset=".82" stop-color="{c}"/><stop offset="1" stop-color="#eee0bf"/></linearGradient>
<radialGradient id="aura"><stop stop-color="{c}" stop-opacity=".5"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>
<linearGradient id="flare"><stop stop-color="{c}" stop-opacity="0"/><stop offset=".5" stop-color="white"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></linearGradient>
<style>@media (prefers-reduced-motion:no-preference){{
.orbit{{animation:turn {23+2*i}s linear infinite}} .glint{{animation:glow 2s ease-in-out infinite alternate}}
.dust{{animation:drift {6+i}s linear infinite}} .shine{{animation:sweep {8+i}s ease-in-out infinite}}
@keyframes turn{{to{{transform:rotate(360deg)}}}} @keyframes glow{{to{{opacity:.26}}}}
@keyframes drift{{0%,100%{{opacity:0}} 50%{{opacity:.8}} to{{transform:translate(9px,{-26 if i else 24}px)}}}}
@keyframes sweep{{0%,25%{{transform:translateX(-150px)}} 90%,100%{{transform:translateX({w}px)}}}}
}}</style></defs>
<rect width="{w}" height="{h}" fill="url(#stone)"/>
<rect x="4" y="4" width="{w-8}" height="{h-8}" stroke="{c}" stroke-opacity=".52" fill="none"/>
<rect class="shine" y="3" width="140" height="2" fill="url(#flare)"/>
{motes}{edges}{badge(i,85 if wide else 59,mid,.94 if wide else .67)}{text}
<path d="M{w-40} {mid}l9 -12 9 12-9 12Z" fill="{c}" class="glint" opacity=".8" visibility="{'visible' if wide else 'hidden'}"/>
</svg>''')


for i,(k,title) in enumerate([('source','Gildra'),('infra','Infra'),('ops','DevOps')]):
    control(k,title,i,tint=ice if i==1 else gold)
for k,title,ico,sub,c in [
    ('inspect','Inspect a build',3,'Fury Warrior   /   10,000 gold',ice),
    ('forge','From the forge',8,'5 commits   /   20 Dec 2026',gold),
    ('log','Commit log',4,'Dev   /   Prod   /   Windows',ice),
    ('archive','Archive',5,'Experiments   /   Tags',gold)]:
    control(k,title,ico,sub,True,c)
for i,(k,title,ico) in enumerate([
    ('bench','Benchmarks',6),('rules','Sim rules',7),
    ('mydev','My dev work',4),('myprod','My master work',4),
    ('dev','Development',0),('prod','Production',1),('windows','Windows app',2),
    ('branches','All branches',4),('tags','All tags',5),
    ('cleanup','Code cleanup',8),('launcher','Launcher',2),
    ('prune','Pruning',3),('reuse','Fight reuse',2),
    ('speed','Performance',6),('rotation','Rotations',2),
    ('validation','Validation',7),('console','API console',1)]):
    control(k,title,ico,tint=ice if i in (1,3,5,8,10,12,14,16) else gold)

s=label(500,49,'I build gear optimizers for World of Warcraft.',34,ivory,serif=True)
s+=label(500,93,'Combat simulation    ·    Backend services    ·    Deployment automation',23,ice)
s+='<path stroke="url(#edge)" d="M156 68H844" opacity=".6"/><path fill="#ffe2a8" class="lit" d="M500 62l7 6-7 6-7-6Z"/>'
draw('intro',1000,120,s,'Gear optimization and infrastructure')

s=label(500,46,'FURY WARRIOR     /     EMPTY NECK SLOT     /     415.39 DPS',21,gold,spacing=2)
s+='<path d="M500 72V238M65 252H935" stroke="url(#edge)" opacity=".6"/>'
for x,c,head,dps,cost,line1,line2 in [
    (251,gold,'Highest DPS','421.11','29g 99s 99c','Vermilion Necklace of Strength',''),
    (749,ice,'Best gain per gold','417.91','3g 22s 98c','Quicksilver Pendant of Strength','Engraved Pauldrons of Strength')]:
    s+=label(x,92,head,29,c,serif=True)+label(x,145,dps+' DPS',44,ivory,serif=True)+label(x,176,cost,24,c)
    s+=label(x,207,line1,21)+label(x,233,line2,21)
s+=label(500,292,'The cheaper build gains 4.1× more DPS per gold.',29,ivory,serif=True)
s+=label(500,327,'The other deals 3.20 more DPS. Quick search ranks only the builds it tests.',21)
s+=label(500,374,'VIEW MEASUREMENTS  ↗',19,ice,spacing=3)
draw('comparison',1000,401,s,'Two recommendations from the same auction')

for i,(title,sub,icon) in enumerate([
    ('DEV verification','Both picks matched after the update.',7),
    ('Import recovery','Resume imports on the correct catalog.',2),
    ('Combat benchmarks','20 trials with and without preparation.',6),
    ('Retail calibration','Reuse an active stat calculation.',3),
    ('Production release','Rust gear selection for Retail and Forever.',8)]):
    c=gold if i%2==0 else ice
    s=mark(72,77,icon,c)+label(132,65,title,38,ivory,'start',True)+label(132,113,sub,29,c,'start')
    s+=f'<path d="M910 89L932 67H913M932 67V86" fill="none" stroke="{c}" stroke-width="3"/>'
    draw('entry'+str(i),1000,154,s,title,c)

# Reserve the same breathing room above and below each row on GitHub.
for file in folder.glob('*.svg'):
    if file.stem in ('anduin','illidan','rule'):
        continue
    import re
    content=file.read_text()
    def pad(m):
        w,h=map(int,m.groups())
        gap=14 if w==480 else 18
        return f'width="{w}" height="{h+gap*2}" viewBox="0 -{gap} {w} {h+2*gap}"'
    file.write_text(re.sub(r'width="(\d+)" height="(\d+)" viewBox="0 0 \d+ \d+"',pad,content,count=1))
