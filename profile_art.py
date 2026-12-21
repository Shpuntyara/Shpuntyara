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


def report(name, scene, height, title, body, effects):
    jpg = b64encode(Path('art/scenes', scene+'.jpg').read_bytes()).decode('ascii')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
    width="1000" height="{height}" viewBox="0 0 1000 {height}" role="img">
<title>{title}</title>
<defs>
<linearGradient id="metal" x2="0" y2="1"><stop stop-color="#fff9eb"/><stop offset=".54" stop-color="#ffe2a6"/><stop offset="1" stop-color="#cf9551"/></linearGradient>
<linearGradient id="fade" x2="0" y2="1">
<stop stop-color="#060811" stop-opacity=".30"/><stop offset=".38" stop-color="#090812" stop-opacity=".04"/>
<stop offset=".59" stop-color="#050610" stop-opacity=".42"/><stop offset="1" stop-color="#040409" stop-opacity=".80"/></linearGradient>
<linearGradient id="area" x2="0" y2="1"><stop stop-color="#ffa238" stop-opacity=".68"/><stop offset="1" stop-color="#b35b15" stop-opacity=".06"/></linearGradient>
<radialGradient id="spark"><stop stop-color="currentColor"/><stop offset=".18" stop-color="currentColor"/><stop offset="1" stop-color="currentColor" stop-opacity="0"/></radialGradient>
<linearGradient id="ink" x2="0" y2="1"><stop stop-color="#181722" stop-opacity=".85"/><stop offset="1" stop-color="#07080f" stop-opacity=".9"/></linearGradient>
<linearGradient id="ray"><stop stop-color="#ffd693" stop-opacity="0"/><stop offset=".5" stop-color="#ffd693" stop-opacity=".38"/><stop offset="1" stop-color="#ffd693" stop-opacity="0"/></linearGradient>
<filter id="glow" x="-10%" y="-50%" width="120%" height="200%"><feGaussianBlur stdDeviation="3"/></filter>
<style>
.motion{{display:none}}
text{{paint-order:stroke;stroke:#0c0806;stroke-width:2.6px;stroke-linejoin:round}}
@media(prefers-reduced-motion:no-preference){{
@keyframes pulse{{0%,100%{{opacity:.09}}45%{{opacity:.52}}}}
@keyframes stage{{0%{{stroke-dashoffset:15;opacity:0}}3%,22%{{opacity:var(--strength)}}25%,100%{{stroke-dashoffset:-103;opacity:0}}}}
@keyframes wake{{0%,19%,100%{{opacity:0}}6%{{opacity:.94}}}}
.stage{{animation:stage 8s linear infinite}}
.wake{{animation:wake 8s ease-in-out infinite}}
@keyframes traverse{{from{{transform:translateX(0)}}to{{transform:translateX(852px)}}}}
@keyframes visible{{0%,100%{{opacity:0}}6%,94%{{opacity:.8}}}}
.motion{{display:inline;animation:visible 14s linear infinite}}
.scan{{animation:traverse 14s linear infinite}}
.pulse{{animation:pulse 5s ease-in-out infinite}}
}}
</style></defs>

<image width="1000" height="{height}" preserveAspectRatio="xMidYMid slice" xlink:href="data:image/jpeg;base64,{jpg}"/>
<rect width="1000" height="{height}" fill="url(#fade)"/>
{effects.strip()}
{body}
<path d="M24 6H976L994 24V{height-24}L976 {height-6}H24L6 {height-24}V24Z" fill="none" stroke="#d4aa6b" opacity=".56"/>
</svg>'''
    Path('art',name+'.svg').write_text(svg,encoding='utf8')
