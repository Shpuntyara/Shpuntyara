"""Render the profile's branch links, archive header and closing illustration."""
from pathlib import Path
from gear_gallery import STYLE, glint, light
from profile_art import GOLD, METAL, report, rule, text

MAGIC = """
<style>
@media(prefers-reduced-motion:no-preference){
 @keyframes sketch{0%,15%{stroke-dashoffset:106;opacity:0}27%,52%{opacity:1}72%,100%{stroke-dashoffset:0;opacity:0}}
 @keyframes bubble{0%{opacity:0}25%,65%{opacity:.9}100%{transform:translate(6px,-68px);opacity:0}}
 @keyframes scan{0%,15%{opacity:0}25%,65%{opacity:.86}80%,100%{opacity:0;transform:translateY(112px)}}
 @keyframes fall{0%{opacity:0}25%,70%{opacity:.55}100%{transform:translate(-3px,45px);opacity:0}}
 .sketch{animation:sketch 6s ease infinite}
 .bubble{animation:bubble 3s ease-in infinite}
 .scan{animation:scan 4s ease-in-out infinite}
 .fall{animation:fall 1.8s linear infinite}
}
</style>"""


def panel(key, scene, h, title, body, gap=0):
    report('archive/'+key,scene,h,title,body,STYLE+MAGIC,gap=gap,shading=.40)


def links():
    green, blue = '#b7ea83', '#87dcff'
    draft = light(34,82,72,GOLD,kind='fire') + glint(351,302,GOLD)
    draft += """<path d="M349 300Q290 285 257 298T181 299" fill="none" stroke="#ffe590"
    stroke-width="4" stroke-linecap="round" stroke-dasharray="100 110" pathLength="100"
    stroke-dashoffset="106" opacity="0" class="sketch"/>"""
    ledger = light(320,246,61,'#f95931') + glint(222,108,GOLD,2)
    ledger += light(43,179,65,GOLD,1,'fire')
    lab = light(196,180,102,'#b4ff14')
    for i,x in enumerate((154,180,220,193,248)):
        lab += f'<circle cx="{x}" cy="205" r="{4+i%3}" class="bubble" style="animation-delay:-{i*.61}s" opacity="0" fill="#efffb2"/>'
    helm = light(460,220,100,'#ff8521',kind='fire') + glint(227,115,GOLD,3)
    planner = light(241,50,45,blue)
    planner += """<path d="M139 60L332 93" opacity="0" class="scan" stroke="#99fcff" stroke-width="5"/>"""
    for key,scene,title,size,tint,effect,small in [
        ('mydev','draft','My dev work',78,green,draft,False),
        ('myprod','ledger','My master work',66,GOLD,ledger,False),
        ('dev','alchemy','Development',82,green,lab,True),
        ('prod','helm','Production',89,GOLD,helm,True),
        ('windows','planner','Windows app',78,blue,planner,True)]:
        body = effect + rule(679,94,320,tint)
        body += text(679,190+size*.22,title,size,METAL)
        if not small:
            body += text(679,269,'VIEW COMMITS  ↗',29,tint,spacing=5)
        panel(key,scene,330,title,body,16 if small else 12)


def archive():
    s = text(500,98,'DARNASSUS',18,'#dfbefb',spacing=5)
    s += text(500,164,'Archive',62,METAL)
    s += rule(500,194,270,'#d7adff')
    s += text(500,235,'Experiments   /   Tags',25,'#f3dffc')
    for i,(x,y) in enumerate([(771,241),(852,225),(959,217),(51,195)]):
        s += light(x,y,31,'#df9cff',i*1.1)
    for i,x in enumerate((876,881,887,894)):
        s += f'<path d="M{x} 163l-3 15" stroke="#cee5ff" stroke-width="1.5" opacity="0" class="fall" style="animation-delay:-{i*.42}s"/>'
    panel('archive','darnassus',330,'Darnassus · Archive',s,12)


def closing():
    s = light(129,128,97,'#ff9b24',kind='fire') + light(841,75,64,'#ffd680',1)
    for i,(x,y) in enumerate([(94,132),(152,140),(202,152),(945,20)]):
        s += glint(x,y,GOLD,i*1.45)
    s += text(500,109,'Every calculation is a battle.',37,METAL)
    s += rule(500,140,357)
    s += text(500,190,'Every upgrade is a victory.',37,METAL)
    panel('epilogue','victory',280,'Every calculation is a battle. Every upgrade is a victory.',s)


if __name__ == '__main__':
    Path('art/archive').mkdir(exist_ok=True)
    links()
    archive()
    closing()
