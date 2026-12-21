import json
m=json.load(open('tools/map.json'))
W,H=m['W'],m['H']
LABEL={'DE','FR','IT','ES','PL','RO','NL','BE','CZ','PT','SE','GR','HU','AT','BG','DK','FI','SK','IE','HR','LT','SI','LV','EE'}
off={'NL':(-6,-2),'BE':(-8,2),'DK':(0,4),'SI':(0,1),'HR':(2,6)}
s=[f'<svg id="map" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="group" aria-label="Mapa da Europa">']
s.append('<!-- Mapa: Natural Earth 1:50m Admin 0 (domínio público) -->')
s.append('<g class="others">')
CHP=None
for n,p in m['other']:
    if n=='Switzerland':
        CHP=p; continue
    s.append(f'<path class="other" d="{p}"/>')
s.append('</g><g class="countries">')
for c,p in m['eu'].items():
    s.append(f'<path class="cty" data-code="{c}" d="{p}"/>')
s.append(f'<path class="cty" data-code="CH" d="{CHP}"/>')
s.append('</g><g class="labels">')
import re as _re
_n=[float(v) for v in _re.findall(r'-?\d+\.?\d*',CHP)]
_xs=_n[0::2];_ys=_n[1::2]
s.append(f'<text class="lbl" data-lbl="CH" x="{round((min(_xs)+max(_xs))/2,1)}" y="{round((min(_ys)+max(_ys))/2+3,1)}">CH</text>')
for c in LABEL:
    x,y,_=m['dots'][c]
    dx,dy=off.get(c,(0,0))
    s.append(f'<text class="lbl" data-lbl="{c}" x="{x+dx}" y="{y+dy+3}">{c}</text>')
s.append('</g><g class="markers">')
mk=m['markers']
lux,luy,_=m['dots']['LU']; mtx,mty,_=m['dots']['MT']
# leader lines for LU and MT
s.append(f'<line class="lead" x1="{lux}" y1="{luy}" x2="{mk["LU"][0]}" y2="{mk["LU"][1]}"/>')
s.append(f'<line class="lead" x1="{mtx}" y1="{mty}" x2="{mk["MT"][0]}" y2="{mk["MT"][1]}"/>')
for c,(x,y) in mk.items():
    s.append(f'<g class="mk" data-code="{c}"><circle class="dot" cx="{x}" cy="{y}" r="9"/><text x="{x}" y="{y+2.8}">{c}</text></g>')
s.append('</g></svg>')
svg='\n'.join(s)
t=open('tools/template.html').read().replace('<!--MAP-->',svg)
open('index.html','w').write(t)
print(len(t))
