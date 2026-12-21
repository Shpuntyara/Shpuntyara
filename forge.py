from chronicle import panel, label as t, gold, ice, ivory

icons = [
'M-16 20Q-15 5 -6 6L0 11L6 6Q15 5 16 20ZM-9 -9A9 12 0 1 0 9 -9A9 12 0 1 0 -9 -9',
'M-20 -7L-15 -19H15L20 -7ZM-16 -5V17H16V-5M-6 17V2H5V17M-20 -7Q-15 4 -10 -7Q-5 4 0 -7Q5 4 10 -7Q15 4 20 -7',
'M0 -23L20 -11V11L0 23L-20 11V-11ZM-20 -11L0 1L20 -11M0 1V23M-10 -17L10 -5V5',
'M-17 18L13 -12L21 -21L18 -10L-12 20M-21 6L-6 21M-19 -19L-16 -8L13 19L18 14L-9 -17ZM6 21L21 6',
'M-19 15L-3 -4L4 2L19 -19M6 -19H19V-6M-19 21H21',
'M-20 -8A20 8 0 1 0 20 -8A20 8 0 1 0 -20 -8M-20 -8V10A20 8 0 0 0 20 10V-8M-20 1A20 8 0 0 0 20 1',
'M-16 -12L0 -21L16 -12V2Q14 15 0 22Q-14 15 -16 2ZM0 -20V19',
'M-20 14L-9 3L-5 7L-16 18ZM-12 -7L1 -20L19 -2L6 11ZM-5 -14L13 4',
'M-18 -14Q-10 -18 0 -10Q10 -18 18 -14V16Q10 12 0 20Q-10 12 -18 16ZM0 -10V20',
'M0 -23L17 -6L0 22L-17 -6ZM-17 -6H17M0 -23L-6 -6L0 22L6 -6Z',
'M-20 -4H20L14 3L6 5L4 13L12 18H-11L-6 13L-9 5ZM-16 -12H15V-5H-16Z',
'M-19 19V-18H-11V-10H-4V-18H4V-10H11V-18H19V19H5V7Q0 0 -5 7V19Z',
'M-14 -14A20 20 0 0 1 18 2L19 -10M18 2L7 -1M14 14A20 20 0 0 1 -18 -2L-19 10M-18 -2L-7 1'
]
def seal(x,y,i,c,delay=0,scale=1):
    ticks=''.join(f'<path transform="rotate({a})" d="M0 -35v{5 if a%45==0 else 2}"/>' for a in range(0,360,15))
    return f'''<g transform="translate({x} {y}) scale({scale})" stroke="{c}" fill="none">
    <circle r="38" fill="#121416"/><circle r="31" opacity=".42"/>
    <g class="gear">{ticks}</g>
    <path d="M0 -43l4 5 -4 5 -4 -5Z M0 43l4 -5 -4 -5 -4 5Z" fill="{c}"/>
    <g class="spark" style="animation-delay:-{delay}s"><circle r="30" fill="{c}" opacity=".13" stroke="none"/></g>
    <path d="{icons[i]}" stroke-width="2.3" stroke-linejoin="round" stroke-linecap="round"/></g>'''

s=t(500,49,'THE GEAR SEARCH',29,ivory,serif=True,spacing=5)+t(500,83,'Forever   /   Fury Warrior   /   10,000 gold   /   Quick search',21,gold)
for d,c in [('M130 178 C243 178 215 271 333 271',gold),('M130 362 C243 362 215 271 333 271',ice),('M333 271H606',gold),('M606 271 C738 271 685 178 837 178',gold),('M606 271 C738 271 685 362 837 362',ice)]:
    s+=f'<g fill="none" stroke="{c}"><path d="{d}" opacity=".12" stroke-width="9"/><path d="{d}" opacity=".55" stroke-width="2"/><path class="flow" d="{d}" stroke-width="4" stroke-linecap="round" stroke-dasharray="4 76"/></g>'
for i,(x,y,a,b,c) in enumerate([(130,178,'Character','415.39 DPS',gold),(130,362,'Auction','236,858 listings',ice),(333,271,'Rust selection','72 builds visited',gold),(606,271,'Combat tests','48 builds scored',ice),(837,178,'Highest DPS','421.11 DPS',gold),(837,362,'Best value','417.91 DPS',ice)]):
    s+=seal(x,y,i,c,i*.6,1.12)+t(x,y+76,a,26,ivory,serif=True)+t(x,y+105,b,21,c)
s+=t(333,190,'Budget &amp; gear rules',20,gold)+t(606,190,'ForeverSims',20,ice)
s+=t(837,310,'29g 99s 99c',19,ivory)+t(837,494,'3g 22s 98c',19,ivory)
s+=t(46,513,'EU 111    ·    20 DEC 2026    ·    DEV',16,gold,'start',spacing=2)
panel('search',542,'How a Fury Warrior gets two recommendations',s)

s=t(46,49,'COMBAT BENCHMARK',24,gold,'start',True,3)+t(953,48,'Forever   /   Fury   /   17 slots',20,ivory,'end')
s+=t(46,99,'3,032 fewer fights per search',36,ivory,'start',True)+t(46,133,'Equivalent necklaces share combat results. Prices stay separate.',21,ice,'start')
for j,(name,a,b) in enumerate([('Cold search',47206,44174),('After preparation',39046,36014)]):
    y=188+j*103
    s+=t(46,y,name,22,ivory,'start')+t(46,y+35,f'−{100*(a-b)/a:.2f}%',26,ice,'start',True)
    for k,(n,col) in enumerate([(a,gold),(b,ice)]):
        w=round(n/47206*535)
        s+=t(339,y+31*k,['Before','After'][k],18,col,'end')+f'<path class="trace" pathLength="1" stroke="{col}" stroke-width="11" d="M360 {y-6+31*k}h{w}"/>'+t(967,y+k*31,f'{n:,}',19,ivory,'end')
s+=t(46,380,'5 pairs per mode   ·   All 20 runs matched the reference recommendations.',20,ivory,'start')
panel('performance',409,'Physical fight counts for a fixed quick search on DEV',s)
s=t(500,47,'ARSENAL',27,gold,serif=True,spacing=6)
for i,(name,icon) in enumerate(zip(['Rust','Go','Python','TypeScript','PostgreSQL','Docker','Linux','CI/CD'],[3,6,7,8,9,10,11,12])):
    x=122+i%4*252
    y=110+i//4*122
    s+=seal(x,y,icon,[gold,ice][i%2],i*.3,.9)+t(x,y+64,name,22)
panel('arsenal',323,'Development and infrastructure tools',s)
s=t(500,61,'Every calculation is a battle. Every upgrade is a victory.',29,ivory,serif=True)
s+='<path stroke="url(#metal)" d="M170 86H830"/><path fill="#94e9de" class="spark" d="M500 78l7 8-7 8-7-8Z"/>'
panel('epilogue',115,'Shpuntyara · Gildra',s)
