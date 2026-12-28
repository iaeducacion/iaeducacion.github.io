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

# Pantalla del aula: el docente maneja el chat y el grupo pregunta
p='<path fill="var(--suelo)" stroke="none" d="M0 0h640v300H0Z"/>'
p+=f'<rect {P} x="150" y="18" width="340" height="150" rx="6"/><path {T} d="M296 34h170a8 8 0 0 1 8 8v26a8 8 0 0 1-8 8H296a8 8 0 0 1-8-8V42a8 8 0 0 1 8-8Z"/>{lin(302,49,[140,90],13)}'
p+=f'<path d="M174 90h190a8 8 0 0 1 8 8v48a8 8 0 0 1-8 8H174a8 8 0 0 1-8-8V98a8 8 0 0 1 8-8Z"/>{lin(180,106,[170,150,164],15)}'
p+=f'<path {P} d="M36 210h104v12H36ZM48 222v46M128 222v46"/><path {T} d="M62 180h48l6 30H56Z"/><path {C} d="M150 268c0-74 58-74 58 0Z"/><circle fill="var(--barro)" cx="179" cy="190" r="17"/><path stroke-width="6" stroke="var(--c)" d="M158 232l-38-26"/>'
for i,x in enumerate((262,342,422,502,582)):
    c=['var(--c-empezar)','var(--c-preparar)','var(--c-responsable)','var(--c-herramientas)','var(--c-guia)'][i]
    if i in (1,3): p+=f'<circle fill="{["var(--barro)","var(--sol)"][i%2]}" cx="{x+34}" cy="206" r="8"/><path fill="{c}" d="M{x+8} 268l19-54 14 3-13 72Z"/>'
    p+=f'<path fill="{c}" d="M{x-30} 300c0-56 60-56 60 0Z"/><circle fill="{["var(--barro)","var(--sol)"][i%2]}" cx="{x}" cy="238" r="17"/>'
s('pantalla','640 300',p)

# Circulación doble: pulmones arriba, cuerpo abajo; el lado izquierdo del corazón queda a la derecha del dibujo
R,A='var(--rojo)','var(--azul)'
q='<path fill="var(--suelo)" stroke="none" d="M0 0h640v440H0Z"/>'
def tubo(c,d): return f'<path stroke="{c}" stroke-width="15" stroke-linejoin="round" d="{d}"/>'
def punta(c,x,y,g): return f'<path fill="var(--p)" stroke="none" transform="translate({x} {y}) rotate({g})" d="M-5-6 6 0-5 6Z"/>'
q+=tubo(A,'M290 250V206H176V72H250')+tubo(R,'M390 72H464V178H350V206')+tubo(R,'M350 262V290H464V382H390')+tubo(A,'M250 382H130V228H266')
q+=f'<path fill="var(--t2)" d="M316 34c-40-12-74 12-76 72 24 10 58 8 76-6ZM324 34c40-12 74 12 76 72-24 10-58 8-76-6Z"/><path d="M320 18v44"/>'
q+=f'<rect {P} x="246" y="348" width="148" height="68" rx="14"/><circle fill="var(--barro)" cx="320" cy="366" r="9"/><path fill="var(--barro)" d="M303 404c0-30 34-30 34 0Z"/>'
q+=f'<path fill="{A}" d="M316 196h-30c-26 0-32 16-32 34v8c0 26 28 50 62 66Z"/><path fill="{R}" d="M324 196h30c26 0 32 16 32 34v8c0 26-28 50-62 66Z"/><path stroke="var(--p)" stroke-width="4" d="M258 236h54M328 236h54"/>'
q+=punta(A,176,140,-90)+punta(A,206,72,0)+punta(R,430,72,0)+punta(R,464,130,90)+punta(R,410,290,0)+punta(R,464,340,90)+punta(A,190,382,180)+punta(A,130,300,-90)+punta(A,200,228,0)
s('circulacion','640 440',q)

# Tres veces (7 − 2)
r='<path fill="var(--suelo)" stroke="none" d="M0 0h640v220H0Z"/>'
for f in range(3):
    y=22+62*f
    r+=f'<path stroke-width="3" d="M112 {y}q-14 24 0 48M528 {y}q14 24 0 48"/>'
    for k in range(7):
        x=128+56*k; r+=f'<rect fill="{"var(--p)" if k>4 else "var(--c)"}" x="{x}" y="{y+2}" width="44" height="44" rx="4"/>'
        if k>4: r+=f'<path stroke="var(--c-preparar)" stroke-width="5" d="m{x+10} {y+12} 24 24m0-24-24 24"/>'
s('parentesis','640 220',r)

# Notas, borrador y versión final
b='<path fill="var(--suelo)" stroke="none" d="M0 0h640v230H0Z"/>'
b+=f'<g transform="rotate(-4 110 115)"><path fill="var(--sol)" d="M40 40h140v140H40Z"/><path d="M58 70h60M58 92h40M58 146h84"/><circle cx="142" cy="96" r="16"/><path d="M126 104l-26 30M150 112l8 26"/></g>'
b+=f'<path {P} d="M250 26h112l28 28v152H250Z"/><path {T} d="M362 26v28h28Z"/>{lin(268,62,[74,104,96,104,60,104,84],19)}<path stroke="var(--c-preparar)" stroke-width="4" d="M266 100h70M330 138q22-14 44 0M268 176l8 8 14-18"/>'
b+=f'<path {P} d="M460 26h112l28 28v152H460Z"/><path {C} d="M572 26v28h28Z"/><rect {T} x="478" y="110" width="104" height="44"/><path d="m482 150 26-24 16 14 20-22 34 32"/><path stroke-width="5" d="M478 56h70"/>{lin(478,78,[104,90],15)}{lin(478,174,[104,70],15)}'
b+=''.join(f'<path stroke-width="4" d="M{x} 116h28m-10-10 10 10-10 10"/>' for x in (202,412))
s('borradores','640 230',b)

def txt(x,y,t,n=17,a='start',c='var(--l)'): return f'<text fill="{c}" stroke="none" font-family="Atkinson, sans-serif" font-weight="700" font-size="{n}" text-anchor="{a}" x="{x}" y="{y}">{t}</text>'
SU=lambda h: f'<path fill="var(--suelo)" stroke="none" d="M0 0h640v{h}H0Z"/>'
# Predicción de la palabra siguiente
p=SU(210)+f'<rect {P} x="24" y="76" width="220" height="58" rx="10"/>'+txt(134,111,'El corazón bombea…',19,'middle')
for y,t,w,c in [(38,'sangre',196,'var(--c)'),(105,'agua',34,'var(--t2)'),(172,'aire',14,'var(--t2)')]:
    p+=f'<path stroke-width="3" d="M250 105C290 105 290 {y} 326 {y}"/>'+txt(336,y+6,t,19)+f'<rect fill="{c}" x="410" y="{y-14}" width="{w}" height="28" rx="4"/>'
s('prediccion','640 210',p)
# Quitar lo que identifica
p=SU(230)+f'<path {P} d="M34 24h190v182H34Z"/><rect fill="var(--cielo)" x="52" y="42" width="54" height="60"/><circle fill="var(--barro)" cx="79" cy="64" r="11"/><path fill="var(--c)" d="M60 102c0-28 38-28 38 0Z"/>'+lin(120,56,[84,60,74],16)+lin(52,128,[150,134,146,120],18)
p+=flecha(236,115,290,115,'var(--c)')
p+=f'<path {T} d="M302 46h40v138h-40Z"/><path stroke-width="4" d="M312 66h20M312 86h20M312 106h20M312 126h20M312 146h20M312 166h20"/>'+flecha(354,115,408,115,'var(--c)')
p+=f'<path {P} d="M430 48h170a10 10 0 0 1 10 10v104a10 10 0 0 1-10 10H470l-24 26v-26h-16a10 10 0 0 1-10-10V58a10 10 0 0 1 10-10Z"/>'+lin(442,80,[144,128,140,104],20)
s('datos','640 230',p)
# Dos asistentes: el largo con muchas correcciones, el breve con una
p=SU(240)+f'<rect {C} x="24" y="92" width="136" height="54" rx="10"/><path stroke="var(--p)" stroke-width="4" d="M42 112h98M42 128h66"/>'
p+='<path stroke-width="3" d="M166 112C200 112 196 74 226 74M166 128C214 128 184 230 250 230H372C408 230 384 122 406 122"/>'
p+=f'<path {P} d="M232 20h150v200H232Z"/>'+lin(248,42,[116,104,118,96,112,118,88,110,102],19)+'<path stroke="var(--c-preparar)" stroke-width="5" d="M248 61h80M262 99h60M248 137h104M280 175h64M248 194h50"/>'
p+=f'<path {P} d="M412 58h150v124H412Z"/>'+lin(428,82,[116,104,112,96,70],19)+'<path stroke="var(--c-preparar)" stroke-width="5" d="M444 120h60"/><circle fill="var(--verde)" cx="584" cy="58" r="22"/><path stroke="var(--p)" stroke-width="5" d="m573 58 8 9 15-17"/>'
s('comparar','640 240',p)
# De la petición a la aplicación
p=SU(230)+f'<path {T} d="M36 50h140a10 10 0 0 1 10 10v72a10 10 0 0 1-10 10H78l-24 24v-24H36a10 10 0 0 1-10-10V60a10 10 0 0 1 10-10Z"/>'+lin(44,76,[122,108,84],20)
p+=flecha(196,98,232,98,'var(--c)')+f'<rect fill="var(--l)" x="246" y="38" width="150" height="124" rx="8"/><path stroke="var(--hoja)" stroke-width="5" d="M264 62h40M280 82h86M280 102h62M264 142h30"/><path stroke="var(--sol)" stroke-width="5" d="M314 62h52M280 122h74"/>'+flecha(406,98,442,98,'var(--c)')
p+=f'<rect {P} x="460" y="18" width="112" height="190" rx="14"/><path {C} d="M516 44l36 58h-72Z"/>'+''.join(f'<rect {f} x="476" y="{y}" width="80" height="20" rx="6"/>' for y,f in [(116,T),(142,'fill="var(--verde)"'),(168,T)])
p+='<path stroke="var(--c)" stroke-width="4" stroke-dasharray="3 9" d="M514 214C480 228 160 232 106 176"/>'
s('aplicacion','640 230',p)
# En línea y local
def orden(x): return f'<rect {P} x="{x}" y="150" width="120" height="76" rx="6"/><path {T} d="M{x-14} 226h148l10 14H{x-24}Z"/>'+lin(x+16,170,[86,70,80],16)
p=SU(262)+'<path stroke-width="2.5" stroke-dasharray="2 9" d="M320 20v224"/>'+orden(84)+orden(436)
p+='<path fill="var(--cielo)" d="M78 104c-34 0-34-44-2-44 6-34 58-40 72-10 34-18 66 8 54 32 20 4 16 22-4 22Z"/>'+''.join(f'<rect {f} x="116" y="{y}" width="56" height="14" rx="3"/>' for y,f in [(58,C),(77,C)])
p+=flecha(124,146,124,110,'var(--c)')+flecha(164,110,164,146,'var(--c)')
p+=f'<path stroke="var(--c)" stroke-width="6" d="M476 128V96a20 20 0 0 1 40 0v32"/><rect {C} x="462" y="104" width="68" height="40" rx="6"/><circle fill="var(--p)" cx="496" cy="124" r="6"/>'
s('local','640 262',p)
