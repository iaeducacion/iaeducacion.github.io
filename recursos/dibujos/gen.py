# SPDX-License-Identifier: AGPL-3.0-or-later
"""Dibujos propios de la guía. --c, el color del apartado; --t, su tono claro; --l, la línea; --p, el papel."""
from pathlib import Path
D=Path(__file__).parent
def s(n,vb,x): (D/f'{n}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {vb}"><g stroke="var(--l)" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round" fill="none">{x}</g></svg>\n')
P='fill="var(--p)"';C='fill="var(--c)"';T='fill="var(--t2)"'
def lin(x,y,ws,d=9): return ''.join(f'<path d="M{x} {y+i*d}h{w}"/>' for i,w in enumerate(ws))
s('empezar','120 90',f'<path {T} d="M14 12h58a6 6 0 0 1 6 6v26a6 6 0 0 1-6 6H36L24 61V50H14a6 6 0 0 1-6-6V18a6 6 0 0 1 6-6Z"/>{lin(19,24,[46,38,24])}<path {P} d="M52 36h54a6 6 0 0 1 6 6v24a6 6 0 0 1-6 6h-8v11L85 72H52a6 6 0 0 1-6-6V42a6 6 0 0 1 6-6Z"/>{lin(57,48,[44,30])}')
s('preparar','120 90',f'<rect {P} x="16" y="14" width="78" height="66" rx="4"/><path {C} d="M16 28V18a4 4 0 0 1 4-4h70a4 4 0 0 1 4 4v10Z"/><path d="M42 28v52M68 28v52M16 45h78M16 62h78"/><path {T} d="M42 45h26v17H42zM68 28h26v17H68zM16 62h26v18H20a4 4 0 0 1-4-4Z"/><path d="M30 8v11M55 8v11M80 8v11"/><path {T} d="m72 74 28-36 9 7-28 36-12 5Z"/><path {C} d="m100 38 4-5a3 3 0 0 1 4-1l4 4a3 3 0 0 1 1 4l-4 5Z"/><path d="m72 74 9 7"/>')
s('alumnado','120 90',f'<path {P} d="M18 8h50l16 16v58H18Z"/><path {T} d="M68 8v16h16Z"/>{lin(28,34,[44,38,46,30,40],10)}<circle {T} cx="78" cy="50" r="19"/><path stroke="var(--c)" stroke-width="4" d="M68 47h21"/><path stroke="var(--c)" stroke-width="3" d="M68 55q2.500-4 5 0t5 0 5 0 5 0"/><path stroke="var(--l)" stroke-width="7" d="m92 65 15 16"/>')
s('responsable','120 90',f'<path {C} d="M12 20a4 4 0 0 1 4-4h26l8 9h50a4 4 0 0 1 4 4v8H12Z"/><path {P} d="M24 22h64v24H24Z"/>{lin(32,28,[40],8)}<path {T} d="M10 36h96l-6 42a4 4 0 0 1-4 3H20a4 4 0 0 1-4-3Z"/><path stroke-width="4" d="M50 55v-7a8 8 0 0 1 16 0v7"/><rect {C} x="44" y="54" width="28" height="20" rx="3"/><path stroke="var(--p)" stroke-width="3.500" d="M58 61v6"/>')
s('herramientas','120 90',f'<path {T} d="M44 50 36 12l8-6 6 7 6 37Z"/><path d="m36 12 14 1"/><path {C} d="M62 50V8h13v42Z"/><path stroke="var(--p)" d="M75 16h-5M75 24h-7M75 32h-5M75 40h-7"/><path {P} d="m82 50 7-32 8 2-7 32Z"/><path {C} d="M87 19c-2-8 3-10 7-16 3 7 7 9 4 18Z"/><path {P} d="M34 46h62l-5 35a4 4 0 0 1-4 3H43a4 4 0 0 1-4-3Z"/><path {T} d="M36 58h58l-2 12H38Z"/>')
s('guia','120 90',f'<path {P} d="M60 22C48 12 30 11 12 14v60c18-3 36-2 48 8 12-10 30-11 48-8V14c-18-3-36-2-48 8Z"/><path d="M60 22v60"/>{lin(22,29,[26,26,20],11)}{lin(72,29,[26,18],11)}<path {T} d="M72 50h26v14H72z"/><path {C} d="M88 12v22l6-5 6 5V13c-4-1-8-1-12-1Z"/>')
# El experimento de Lucía: sin texto dentro; lo explica el pie
def maceta(x,y,h,hojas,ab):
    o=f'<path stroke="var(--verde)" stroke-width="3.500" d="M{x} {y}c-3-{h*.3:.0f} 4-{h*.6:.0f} 0-{h}"/>'
    for i in range(hojas):
        yy=y-h*(i+1)/hojas; k=1 if i%2 else -1
        o+=f'<path fill="var(--hoja)" stroke="var(--verde)" d="M{x} {yy:.0f}c{4*k}-9 {14*k}-10 {19*k}-7c{-2*k} 7-{0} 9-{0} 9c{-7*k} 4 {-15*k} 2 {-19*k}-2Z"/>'
    return o+f'<path fill="var(--barro)" d="M{x-15} {y}h30l-4 26h-22Z"/><path fill="var(--barro)" d="M{x-17} {y-2}h34v8h-34Z"/>'
v=f'<path fill="var(--suelo)" stroke="none" d="M0 0h640v250H0Z"/>'
v+=f'<rect fill="var(--cielo)" x="36" y="20" width="250" height="150" rx="3"/><circle fill="var(--sol)" stroke="none" cx="244" cy="56" r="20"/><path d="M161 20v150M36 92h250"/><path fill="var(--sol)" opacity=".28" stroke="none" d="M36 170h250l70 80H70Z"/><path {P} d="M22 200h278v12H22Z"/>'
v+=maceta(70,174,92,5,1)+maceta(130,174,100,6,1)+maceta(196,174,94,5,1)
v+=f'<path fill="var(--p)" d="M236 156h26v8l5 7v29h-36v-29l5-7Z"/><path {C} d="M231 178h36v14h-36Z"/><path d="M234 156h30"/>'
v+=f'<path {P} d="M390 200h228v12H390ZM390 84h228v10H390Z"/><path d="M398 94v106M610 94v106M398 212v38M610 212v38"/>'
v+=maceta(440,174,46,3,0)+maceta(504,174,52,3,0)+maceta(568,174,44,3,0)
v+=''.join(f'<path {f} d="M{x} {84-h}h{w}v{h}h-{w}Z"/>' for x,w,h,f in [(410,14,46,C),(424,18,52,P),(442,12,40,T),(454,20,48,P),(520,16,50,T),(536,13,42,C)])
s('judias','640 250',v)

# Grupos: cinco grupos de un color que se reorganizan en cinco equipos con uno de cada
COL=['var(--c-empezar)','var(--c-preparar)','var(--c-alumnado)','var(--c-responsable)','var(--c-herramientas)']
def persona(x,y,k): return f'<path fill="{COL[k]}" d="M{x-10} {y+22}c0-17 20-17 20 0Z"/><circle fill="{COL[k]}" cx="{x}" cy="{y}" r="7"/>'
def corro(cx,cy,ks): return f'<circle {P} cx="{cx}" cy="{cy}" r="46"/>'+''.join(persona(cx+dx,cy+dy,k) for (dx,dy),k in zip([(0,-32),(-26,-13),(26,-13),(-14,12),(14,12)],ks))
g='<path fill="var(--suelo)" stroke="none" d="M0 0h640v270H0Z"/>'
for i in range(5): g+=corro(72+124*i,62,[i]*5)+corro(72+124*i,208,range(5))
g+=''.join(f'<path stroke-width="3" d="M{x} 118v28m-8-9 8 10 8-10"/>' for x in (196,320,444))
s('grupos','640 270',g)

# Fracciones: arriba, sumar 1; abajo, multiplicar
def frac(x,y,n,d,w=22,h=16): return f'<g fill="var(--l)" stroke="none" font-family="Atkinson, sans-serif" font-weight="700" font-size="19" text-anchor="middle"><text x="{x}" y="{y-5}">{n}</text><text x="{x}" y="{y+18}">{d}</text></g><path d="M{x-11} {y}h22"/>'
def barra(x,y,n,d,W,c): return f'<rect {P} x="{x}" y="{y}" width="{W}" height="24"/><rect fill="{c}" x="{x}" y="{y}" width="{W*n/d:.1f}" height="24"/>'+''.join(f'<path stroke-width="1.500" d="M{x+W*i/d:.1f} {y}v24"/>' for i in range(1,d))
f='<path fill="var(--suelo)" stroke="none" d="M0 0h640v420H0Z"/>'
for i,(n,d) in enumerate([(1,2),(2,3),(3,4),(4,5),(5,6)]): f+=frac(48,38+48*i,n,d)+barra(90,26+48*i,n,d,520,C[6:-1])
for i,(n,d) in enumerate([(1,2),(2,4),(3,6)]): f+=frac(48,294+48*i,n,d)+barra(90,282+48*i,n,d,520,'var(--c-alumnado)')
f+='<path stroke-dasharray="3 7" d="M24 254h592"/>'
s('fracciones','640 420',f)

# Planta: entra agua y dióxido de carbono; sale oxígeno
def flecha(x1,y1,x2,y2,c):
    import math
    a=math.atan2(y2-y1,x2-x1); p=lambda t:f'{x2-15*math.cos(a+t):.0f} {y2-15*math.sin(a+t):.0f}'
    return f'<path stroke="{c}" stroke-width="6" d="M{x1} {y1}L{x2} {y2}M{p(.55)}L{x2} {y2}L{p(-.55)}"/>'
def hoja(x,y,k,t=1): return f'<path fill="var(--hoja)" stroke="var(--verde)" d="M{x} {y}c{20*k*t:.0f}-{42*t:.0f} {74*k*t:.0f}-{46*t:.0f} {104*k*t:.0f}-{24*t:.0f}c{-14*k*t:.0f} {34*t:.0f} {-62*k*t:.0f} {46*t:.0f} {-104*k*t:.0f} {24*t:.0f}Z"/><path stroke="var(--verde)" d="M{x} {y}q{42*k*t:.0f}-{26*t:.0f} {80*k*t:.0f}-{22*t:.0f}"/>'
l='<path fill="var(--cielo)" stroke="none" d="M0 0h640v232H0Z"/><path fill="var(--barro)" stroke="none" d="M0 232h640v88H0Z"/><path d="M0 232h640"/>'
l+='<circle fill="var(--sol)" cx="78" cy="62" r="30"/>'+''.join(f'<path stroke="var(--sol)" stroke-width="5" d="M{a} {b}l{c} {d}"/>' for a,b,c,d in [(118,76,30,11),(110,92,24,20),(94,103,12,28)])
l+='<path stroke="var(--verde)" stroke-width="7" d="M320 234C316 180 326 120 320 56"/>'+hoja(319,196,1)+hoja(319,168,-1)+hoja(321,118,1,.8)+hoja(321,96,-1,.7)+hoja(320,62,1,.45)+hoja(320,62,-1,.45)
l+='<path stroke="var(--p)" stroke-width="4" d="M320 234v62M320 246c-14 16-32 18-52 34M320 250c14 14 34 18 54 32M320 268c-8 10-16 14-22 26M320 268c8 10 16 14 24 24"/>'
l+=flecha(196,292,250,284,'var(--azul)')+flecha(444,292,390,284,'var(--azul)')+flecha(112,196,200,172,'var(--azul)')+flecha(436,160,530,112,'var(--naranja)')
s('planta','640 320',l)

# Rúbrica: tres partes del texto llevan a su casilla
r='<path fill="var(--suelo)" stroke="none" d="M0 0h640v250H0Z"/>'+f'<path {P} d="M40 22h200l26 26v184H40Z"/><path {T} d="M240 22v26h26Z"/>'
M=[(62,'var(--c-empezar)',0),(122,'var(--c-preparar)',2),(182,'var(--c-alumnado)',1)]
for y,c,k in M:
    r+=f'<rect fill="{c}" stroke="none" opacity=".3" x="56" y="{y-8}" width="150" height="17" rx="3"/>'+lin(62,y,[138,170,120],13)
    r+=f'<path stroke="{c}" stroke-width="3" stroke-dasharray="2 7" d="M212 {y}H372"/>'
    r+=''.join(f'<rect fill="{c if i==k else "var(--p)"}" x="{384+74*i}" y="{y-18}" width="64" height="40" rx="4"/>' for i in range(3))
    r+=f'<path stroke="var(--p)" stroke-width="5" d="m{404+74*k} {y+3} 8 8 15-18"/>'
s('rubrica','640 250',r)
