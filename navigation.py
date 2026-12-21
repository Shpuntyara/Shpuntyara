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


def control(key,title,index,sub='',wide=False,tint=gold):
    w = 1000 if wide else 480
    h = 88 if wide else 78
    s = mark(57,h//2,index,tint)
    s += label(103 if wide else 87,55 if wide else 48,escape(title),32 if wide else 28,ivory,'start',True,1)
    if sub:
        s += label(905,53,escape(sub),22,tint,'end')
    arrow='M-10 -4L0 6L10 -4' if wide else 'M-6 6L6 -6M-5 -6H6V5'
    s+=f'<path transform="translate({w-49} {h//2})" d="{arrow}" fill="none" stroke="{tint}" stroke-width="2.6"/>'
    draw(key,w,h,s,title+' '+sub,tint)


for i,(k,title) in enumerate([('source','Gildra'),('infra','Infrastructure'),('ops','DevOps')]):
    control(k,title,i,tint=ice if i==1 else gold)
for k,title,ico,sub,c in [
    ('inspect','Inspect a build',3,'Fury Warrior   /   10,000 gold',ice),
    ('forge','From the forge',8,'5 selected commits   /   20 Dec 2026',gold),
    ('log','Commit log',4,'Development   /   Production   /   Windows',ice),
    ('archive','Archive',5,'Experiments   /   Branches   /   Tags',gold)]:
    control(k,title,ico,sub,True,c)
for i,(k,title,ico) in enumerate([
    ('bench','Benchmark report',6),('rules','Simulation rules',7),
    ('mydev','My dev commits',4),('myprod','My master commits',4),
    ('dev','Development',0),('prod','Production',1),('windows','Windows app',2),
    ('branches','All branches',4),('tags','All tags',5),
    ('cleanup','Code cleanup',8),('launcher','Launcher preview',2),
    ('prune','Combat pruning',3),('reuse','Combat reuse',2),
    ('speed','Simulator performance',6),('rotation','Rotations',2),
    ('validation','Import validation',7),('console','WowArcana console',1)]):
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
    ('DEV verification','Both recommendations matched after the upgrade.',7),
    ('Import recovery','Interrupted imports resume on the intended catalog build.',2),
    ('Combat benchmarks','Compared cold and prepared searches across 20 runs.',6),
    ('Retail calibration','Identical searches can join the same player’s running calibration.',3),
    ('Production release','Shipped Rust gear selection for Retail and Forever.',8)]):
    c=gold if i%2==0 else ice
    s=mark(60,53,icon,c)+label(112,44,title,28,ivory,'start',True)+label(112,79,sub,21,c,'start')
    s+=label(935,62,'↗',27,c)
    draw('entry'+str(i),1000,106,s,title,c)
