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


def beam(path, color, seconds=8, delay=0, motion="beam"):
    return f'''<path d="{path}" fill="none" stroke="{color}" pathLength="100"
    stroke-width="3" stroke-linecap="round" stroke-dasharray="3 112" opacity="0"
    class="{motion}" style="animation-duration:{seconds}s;animation-delay:{delay}s"/>'''


def report(name, scene, height, title, body, effects):
    jpg = b64encode(Path('art/scenes', scene+'.jpg').read_bytes()).decode('ascii')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
    width="1000" height="{height}" viewBox="0 0 1000 {height}" role="img">
<title>{title}</title>
<defs>
<linearGradient id="metal" x2="0" y2="1"><stop stop-color="#fff9eb"/><stop offset=".54" stop-color="#ffe2a6"/><stop offset="1" stop-color="#cf9551"/></linearGradient>
<linearGradient id="fade" x2="0" y2="1"><stop offset=".60" stop-color="#100e0e" stop-opacity="0"/><stop offset="1" stop-color="#100e0e"/></linearGradient>
<linearGradient id="area" x2="0" y2="1"><stop stop-color="#ffa238" stop-opacity=".68"/><stop offset="1" stop-color="#b35b15" stop-opacity=".06"/></linearGradient>
<linearGradient id="base" x2="0" y2="1"><stop offset=".67" stop-color="#100e0e"/><stop offset="1" stop-color="#09090b"/></linearGradient>
<radialGradient id="spark"><stop stop-color="white"/><stop offset=".18" stop-color="currentColor"/><stop offset="1" stop-color="currentColor" stop-opacity="0"/></radialGradient>
<style>
text{{paint-order:stroke;stroke:#0c0806;stroke-width:2px;stroke-linejoin:round}}
@media(prefers-reduced-motion:no-preference){{
@keyframes pulse{{0%,100%{{opacity:.09}}45%{{opacity:.85}}}}
@keyframes beam{{0%{{stroke-dashoffset:5;opacity:0}}6%,89%{{opacity:1}}100%{{stroke-dashoffset:-104;opacity:0}}}}
@keyframes stage{{0%{{stroke-dashoffset:5;opacity:0}}3%,28%{{opacity:1}}33%,100%{{stroke-dashoffset:-104;opacity:0}}}}
.stage{{animation:stage 6s ease-in-out infinite}}
@keyframes sand{{to{{stroke-dashoffset:-14}}}}
.beam{{animation:beam 8s linear infinite}}
.pulse{{animation:pulse 5s ease-in-out infinite}}
.sand{{animation:sand .9s linear infinite}}
}}
</style></defs>
<rect width="1000" height="{height}" fill="url(#base)"/>
<image width="1000" height="333.333" xlink:href="data:image/jpeg;base64,{jpg}"/>
<rect width="1000" height="334" fill="url(#fade)"/>
{effects.strip()}
{body}
<path d="M24 6H976L994 24V{height-24}L976 {height-6}H24L6 {height-24}V24Z" fill="none" stroke="#d4aa6b" opacity=".56"/>
</svg>'''
    Path('art',name+'.svg').write_text(svg,encoding='utf8')
