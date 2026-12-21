"""Render the auction comparison, simulation report and tool standards."""
from pathlib import Path
from profile_art import GOLD, ICE, IVORY, METAL, report, rule, text

STYLE = """
<defs>
<linearGradient id="sunsteel" x2="0" y2="1">
 <stop stop-color="#fffbd8"/><stop offset=".46" stop-color="#ffc262"/>
 <stop offset=".51" stop-color="#8f4921"/><stop offset="1" stop-color="#e59637"/>
</linearGradient>
<linearGradient id="froststeel" x2="0" y2="1">
 <stop stop-color="#e9ffff"/><stop offset=".46" stop-color="#7ce7ef"/>
 <stop offset=".51" stop-color="#1b516a"/><stop offset="1" stop-color="#4dc3dd"/>
</linearGradient>
<linearGradient id="soot" x2="0" y2="1">
 <stop stop-color="#100c0b"/><stop offset="1" stop-color="#100c0b" stop-opacity="0"/>
</linearGradient>
<style>
@media(prefers-reduced-motion:no-preference){
 @keyframes glint{0%,34%,58%,100%{opacity:0}44%{opacity:.95}}
 @keyframes edge{0%,22%{stroke-dashoffset:24;opacity:0}32%,54%{opacity:1}68%,100%{stroke-dashoffset:-104;opacity:0}}
 @keyframes ring{0%,55%{transform:scale(.3);opacity:0}62%{opacity:.86}85%,100%{transform:scale(1.3);opacity:0}}
 @keyframes fire{0%,100%{opacity:.19}35%{opacity:.52}60%{opacity:.25}78%{opacity:.47}}
 .glint{animation:glint 6s ease infinite}
 .edge{animation:edge 6s ease-in-out infinite}
 .ripple{animation:ring 5s ease-out infinite}
 .fire{animation:fire 2.4s ease-in-out infinite}
}
</style></defs>"""


def light(x,y,r,c,delay=0,kind='pulse'):
    return f'<circle cx="{x}" cy="{y}" r="{r}" color="{c}" class="{kind}" opacity=".22" fill="url(#spark)" style="animation-delay:-{delay}s"/>'


def glint(x,y,c,delay=0):
    return f'''<g transform="translate({x} {y})" class="glint" opacity="0" style="animation-delay:-{delay}s">
    <circle r="30" fill="url(#spark)" color="{c}"/>
    <path d="M-25 0L-3 -2 0 -18 3 -2 25 0 3 2 0 18 -3 2Z" fill="#fffde7"/></g>'''


def render(name,scene,height,title,body,offset=0,gap=0):
    report('gear/'+name,scene,height,title,body,STYLE,offset=offset,gap=gap,
           shading=.17 if name=='standards' else .64)


def inspection():
    s = light(129,136,37,ICE) + light(330,160,34,ICE,2)
    s += text(525,50,'ICECROWN',18,'#b3ecff',spacing=5)
    s += text(525,108,'Inspect a build',52,METAL)
    s += text(525,149,'Fury Warrior   /   10,000 gold',23,IVORY)
    render('inspect','icecrown',185,'Inspect a build · Icecrown',s,gap=9)

    s = text(500,52,'FURY WARRIOR    /    EMPTY NECK SLOT    /    415.39 DPS',18,GOLD,spacing=1.6)
    s += rule(500,80,540)
    s += light(106,213,58,'#ff401d') + glint(102,169,'#ffb566')
    s += light(877,264,50,'#49bfff',2.5) + glint(869,273,ICE,3)
    s += '<path d="M500 112V295" stroke="#ad8656" opacity=".58"/><path d="M500 193l6 10 -6 10 -6 -10Z" fill="url(#metal)"/>'
    for x,color,label,dps,price,items in [
        (326,GOLD,'Highest DPS','421.11','29g 99s 99c',['Vermilion Necklace of Strength']),
        (675,ICE,'Best gain per gold','417.91','3g 22s 98c',['Quicksilver Pendant of Strength','Engraved Pauldrons of Strength'])]:
        s += text(x,134,label,29,color)
        s += text(x,189,dps+' DPS',43,METAL)
        s += text(x,225,price,24,color)
        for i,item in enumerate(items):
            s += text(x,265+27*i,item,20,IVORY)
    s += rule(500,324,777)
    s += text(500,375,'The cheaper build gains 4.1× more DPS per gold.',31,METAL)
    s += text(500,411,'The other deals 3.20 more DPS. Quick search ranks only the builds it tests.',20)
    s += text(500,465,'VIEW MEASUREMENTS  ↗',18,ICE,spacing=3)
    s += rule(274,458,99,ICE)+rule(726,458,99,ICE)
    render('compare','jewels',500,'Gear comparison · Two recommendations from the same auction',s)


def blade(y,n,color,delay):
    # The guard is the shared zero point. Only the blade encodes fight count.
    w = 497*n/47206
    alloy = 'sunsteel' if color=='#ffc469' else 'froststeel'
    return f'''<g transform="translate(375 {y})" color="{color}">
    <path d="M-62 -4H0V4H-62Z" fill="#502916" stroke="#d79c5b"/>
    <path d="M-51 -4l5 8m5 -8 5 8m5 -8 5 8m5 -8 5 8" stroke="#eaac63" stroke-width="2"/>
    <path d="M-69 0l10 -7 8 7 -8 7Z" fill="url(#metal)"/>
    <path d="M0 -8H{w-32:.2f}L{w:.2f} 0 {w-32:.2f} 8H0Z" fill="url(#{alloy})" stroke="currentColor" stroke-width="1.5"/>
    <path d="M0 -4H{w-37:.2f}" pathLength="100" class="edge" opacity="0" stroke="#fff" stroke-dasharray="17 125" stroke-width="4" style="animation-delay:-{delay}s"/>
    <path d="M-14 -20L2 -13 8 0 2 13 -14 20 -7 8 -7 -8Z" fill="url(#metal)" stroke="#532f1b"/>
    <path d="M-10 0L-3 -8 4 0 -3 8Z" fill="currentColor" stroke="#331a12"/>
    </g>'''


def combat():
    s = '<rect width="1000" height="500" fill="#0c0506" opacity=".28"/>'
    s += light(64,306,81,'#ff8022',kind='fire')
    s += text(500,50,'COMBAT BENCHMARK',21,GOLD,spacing=4)
    s += text(500,105,'3,032 fewer fights per search',45,METAL)
    s += text(500,144,'Forever   /   Fury   /   17 slots',21)
    s += rule(500,170,490)
    for j,(name,a,b) in enumerate([('Cold search',47206,44174),('After preparation',39046,36014)]):
        y = 221 + j*112
        s += text(119,y+7,name,22)
        s += text(119,y+46,f'−{100*(a-b)/a:.2f}%',30,ICE)
        for k,(n,color) in enumerate([(a,'#ffc469'),(b,'#6be8f5')]):
            row = y+42*k
            s += text(289,row+7,['Before','After'][k],20,color,'end')
            s += blade(row,n,color,5.4-j*1.6-k*.6)
            s += text(966,row+7,f'{n:,}',22,IVORY,'end')
    s += rule(500,410,731)
    s += text(500,446,'Equivalent necklaces share combat results. Prices stay separate.',22)
    s += text(500,478,'5 pairs per mode   ·   All 20 runs matched the reference recommendations.',18,GOLD)
    render('combat','arena',500,'Combat benchmark · Physical fight counts',s)


def links():
    s = light(391,66,55,'#ff8b21',kind='fire') + light(34,215,58,'#ff8833',1,'fire')
    s += '<g transform="translate(266 167)"><circle r="55" class="ripple" fill="none" stroke="#ffb751" stroke-width="4" opacity="0"/></g>'
    for title,key,scene,color,fx in [
        ('Benchmarks','bench','target',GOLD,s),
        ('Sim rules','rules','grimoire','#e2baff',light(238,81,75,'#bf5ffc')+glint(236,99,'#dfafff'))]:
        body = fx+rule(695,102,330,color)+text(695,211,title,83,METAL)
        body += text(695,272,'OPEN REPORT  ↗' if key=='bench' else 'VIEW RULES  ↗',30,color,spacing=5)
        render(key,scene,333,title,body,gap=19)


def arsenal():
    s = '<rect y="65" width="1000" height="35" fill="url(#soot)"/>'
    s += text(500,58,'Arsenal',48,METAL)+rule(285,42,164)+rule(715,42,164)
    for i,name in enumerate(['Rust','Go','Python','TypeScript','PostgreSQL','Docker','Linux','CI/CD']):
        x = [176,393,609,827][i%4]
        y = 270 if i<4 else 475
        s += f'<ellipse cx="{x}" cy="{y-6}" rx="115" ry="36" fill="url(#shadow)"/>'
        s += text(x,y,name,26,IVORY)
        s += glint(x,111 if i<4 else 313,GOLD,i*.75)
    for x in (22,979):
        s += light(x,314,79,'#ff861a',x%3,'fire')
    render('standards','standards',563,'Arsenal · Development and infrastructure tools',s,offset=65)


if __name__ == '__main__':
    Path('art/gear').mkdir(exist_ok=True)
    inspection()
    combat()
    links()
    arsenal()
