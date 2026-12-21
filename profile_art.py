"""Shared presentation for the two illustrated profile reports."""
from base64 import b64encode
from pathlib import Path

GOLD = '#ffd18b'
IVORY = '#fff0d3'
ICE = '#98e4de'
METAL = 'url(#metal)'


def text(x, y, value, size, color=IVORY, align='middle', spacing=0, sans=False):
    family = 'Arial,sans-serif' if sans else 'Georgia,Times New Roman,serif'
    return (f'<text x="{x}" y="{y}" text-anchor="{align}" fill="{color}" '
            f'font-family="{family}" font-size="{size}" letter-spacing="{spacing}">{value}</text>')


def rule(x, y, width, color=GOLD):
    return f'''<g transform="translate({x} {y})" fill="{color}">
    <path d="M-{width/2} 0L-14 -1 0 -5 14 -1 {width/2} 0 14 1 0 5 -14 1Z"/></g>'''


def illustration(asset,x,y,width,height):
    data = b64encode(Path('art/scenes',asset+'.png').read_bytes()).decode('ascii')
    return f'<image x="{x}" y="{y}" width="{width}" height="{height}" preserveAspectRatio="none" xlink:href="data:image/png;base64,{data}"/>'


def report(name, scene, height, title, body, effects, *, offset=0, gap=0, shading=1):
    jpg = b64encode(Path('art/scenes', scene+'.jpg').read_bytes()).decode('ascii')
    backing = '<rect width="1000" height="100%" fill="#100c0b"/>' if offset else ''
    viewport = f'0 {-gap} 1000 {height+2*gap}'
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
    width="1000" height="{height+2*gap}" viewBox="{viewport}" role="img">
<title>{title}</title>
<defs>
<linearGradient id="metal" x2="0" y2="1"><stop stop-color="#fff9eb"/><stop offset=".54" stop-color="#ffe2a6"/><stop offset="1" stop-color="#cf9551"/></linearGradient>
<linearGradient id="fade" x2="0" y2="1">
<stop stop-color="#060811" stop-opacity=".30"/><stop offset=".38" stop-color="#090812" stop-opacity=".04"/>
<stop offset=".59" stop-color="#050610" stop-opacity=".42"/><stop offset="1" stop-color="#040409" stop-opacity=".80"/></linearGradient>
<linearGradient id="wash" x2="0" y2="1"><stop stop-color="#7b3016" stop-opacity=".68"/><stop offset="1" stop-color="#a5411d" stop-opacity=".08"/></linearGradient>
<radialGradient id="spark"><stop stop-color="currentColor"/><stop offset=".18" stop-color="currentColor"/><stop offset="1" stop-color="currentColor" stop-opacity="0"/></radialGradient>
<linearGradient id="ink" x2="0" y2="1"><stop stop-color="#181722" stop-opacity=".85"/><stop offset="1" stop-color="#07080f" stop-opacity=".9"/></linearGradient>
<radialGradient id="shadow"><stop stop-color="#03040b" stop-opacity=".9"/><stop offset="1" stop-color="#03040b" stop-opacity="0"/></radialGradient>
<style>
.writing{{display:none}}
.journal text{{stroke:none;font-weight:bold}}
text{{paint-order:stroke;stroke:#0c0806;stroke-width:2.6px;stroke-linejoin:round}}
@media(prefers-reduced-motion:no-preference){{
@keyframes pulse{{0%,100%{{opacity:.09}}45%{{opacity:.52}}}}
@keyframes stage{{0%{{stroke-dashoffset:15;opacity:0}}3%,22%{{opacity:var(--strength)}}25%,100%{{stroke-dashoffset:-103;opacity:0}}}}
@keyframes wake{{0%,19%,100%{{opacity:0}}6%{{opacity:.94}}}}
.stage{{animation:stage 8s linear infinite}}
.wake{{animation:wake 8s ease-in-out infinite}}
@supports (offset-path:path("M0 0L1 1")){{
.writing{{display:inline;animation:visible 18s linear infinite}}
@keyframes visible{{0%,100%{{opacity:0}}3%,86%{{opacity:1}}94%{{opacity:0}}}}
@keyframes write{{0%{{offset-distance:0%}}86%,100%{{offset-distance:100%}}}}
@keyframes inkline{{0%{{stroke-dashoffset:100}}86%,100%{{stroke-dashoffset:0}}}}
.pen{{animation:write 18s linear infinite}}
.draw{{stroke-dasharray:100;animation:inkline 18s linear infinite}}
}}
.pulse{{animation:pulse 5s ease-in-out infinite}}
}}
</style></defs>

{backing}<image y="{offset}" width="1000" height="{height-offset}" preserveAspectRatio="xMidYMid slice" xlink:href="data:image/jpeg;base64,{jpg}"/>
<rect width="1000" height="{height}" opacity="{shading}" fill="url(#fade)"/>
{effects.strip()}
{body}
<path d="M24 6H976L994 24V{height-24}L976 {height-6}H24L6 {height-24}V24Z" fill="none" stroke="#d4aa6b" opacity=".56"/>
</svg>'''
    Path('art',name+'.svg').write_text(svg,encoding='utf8')
