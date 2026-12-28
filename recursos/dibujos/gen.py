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
