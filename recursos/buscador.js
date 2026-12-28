// SPDX-License-Identifier: AGPL-3.0-or-later
// El buscador de la guía. Todo ocurre en el navegador: lo que se escribe no se envía ni se guarda. Es el de «Vibe coding en marcha»,
// solo en castellano, que sigue el modelo del de Escuela Bilateria (ADR 2).
(global => {
  const lista = s => s.trim().split(/\s+/);
  // Palabras que no dicen qué se busca
  const RELLENO = new Set(lista('a al algo alguien algun alguna ante aqui asi aun como con cosa cosas cual cuales cuando de debo del desde donde e el ella ellos en entre era es esa ese eso esta estan estas este esto estoy fue ha hace hacen hacer hacerlo hago han hasta hay he i la las le les lo los mas me mi mis muy ni no nos o os para pero poder por porque puede pueden puedo que quien quiero se sea ser si sin sobre son soy su sus tal tambien te tener tengo tiene tu un una uno unas unos va vez voy y ya yo usar utilizar uso usa sirve quiere quiera queria decir digo dice dicho dije poner pongo ponerlo ponerla deja dejar sale salido salir salen sabe saber nada todo toda todos todas otro otra otros otras mismo misma misma vista ahora luego despues siempre nunca cada mal bien mucho mucha monton hecho hechos dar da doy dan ver ve ven ves necesito llevaba manera forma tipo version llegado dentro igual'));
  const FINALES = /(aciones|acions|acion|acio|iciones|icions|icion|icio|adores|adoras|adora|ador|andola|ando|iendo|arla|arlas|arlo|arlos|erla|erlo|irla|irlo|ados|adas|ado|ada|ades|idos|idas|ido|ida|ares|an|en|ar|er|ir|as|os|es|is|a|o|e|s|i)$/;
  // Qué vale encontrar la palabra en el título, en cómo se pregunta (datos/busqueda.json), en el nombre de la página y en el texto
  const PESO = { n: 6, b: 5, g: 1.5, t: 1 };
  const letra = c => c.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  const llano = s => [...s].map(letra).join('');
  const trozos = s => llano(s).split(/[^a-z0-9]+/).filter(Boolean);
  const raiz = p => { const r = p.replace(FINALES, ''); return r.length >= 3 && p.length >= 4 ? r : p; };

  // De esto trata toda la guía: encontrarlo no distingue un apartado de otro
  const GENERALES = new Set(lista('ia ai inteligencia artificial chat docente docentes profesor profesores profesora profesorado educacion educativo educativa guia asistente asistentes'));

  // Letras de diferencia entre dos palabras, contando como una dos letras cambiadas de orden
  function distancia(a, b, tope) {
    if (Math.abs(a.length - b.length) > tope) return 9;
    const d = [...Array(a.length + 1)].map((_, i) => [i, ...Array(b.length).fill(0)]); for (let j = 0; j <= b.length; j++) d[0][j] = j;
    for (let i = 1; i <= a.length; i++) for (let j = 1; j <= b.length; j++) {
      d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] !== b[j - 1]));
      if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) d[i][j] = Math.min(d[i][j], d[i - 2][j - 2] + 1);
    }
    return d[a.length][b.length];
  }

  function crear(indice, iguales) {
    const grupos = iguales.map(g => new Set(lista(g).flatMap(p => [p, raiz(p)])));
    const partes = indice.map(x => Object.fromEntries(Object.keys(PESO).map(k => {
      const cuenta = new Map(), raices = new Map(), v = trozos(x[k] || '');
      v.forEach(p => { cuenta.set(p, (cuenta.get(p) || 0) + 1); const r = raiz(p); raices.set(r, (raices.get(r) || 0) + 1); });
      return [k, { cuenta, raices, seguido: ' ' + v.join(' ') + ' ', largo: v.length }];
    })));
    const utilesDe = v => { const u = v.filter(p => !RELLENO.has(p)); return u.some(p => !GENERALES.has(p)) ? u : v; };
    // Cada forma de preguntar, por separado: si todo lo que dice está en la búsqueda, es la respuesta
    const preguntas = indice.map(x => (x.n + ',' + (x.b || '')).split(',').map(f => utilesDe(trozos(f))).filter(f => f.length));
    const todas = new Set(partes.flatMap(x => Object.values(x).flatMap(c => [...c.cuenta.keys()])));

    // Las formas en que puede estar una palabra: tal cual, su comienzo, su raíz y otra que aquí dice lo mismo
    function formas(p, ultima) {
      const r = raiz(p), otras = new Set(grupos.filter(g => g.has(p) || g.has(r)).flatMap(g => [...g]));
      const f = { p, r, otras, comienzo: p.length >= (ultima ? 2 : 4) ? [...todas].filter(x => x !== p && x.startsWith(p)) : [] };
      const esta = todas.has(p) || f.comienzo.length || partes.some(x => Object.values(x).some(c => c.raices.has(r))) || otras.size;
      if (!esta && p.length >= 5) {      // puede ser una errata
        const tope = p.length >= 9 ? 2 : 1, cerca = [...todas, ...iguales.flatMap(lista)].filter(x => x[0] === p[0] && x.length > 3).map(x => [distancia(p, x, tope), x]).filter(x => x[0] <= tope).sort((a, b) => a[0] - b[0])[0];
        if (cerca) return { ...formas(cerca[1]), errata: p };
      }
      return f;
    }
    function valor(c, f, corto) {
      if (c.cuenta.has(f.p)) return 1 + Math.min(c.cuenta.get(f.p) - 1, 3) * .12;
      if (f.r.length >= 3 && c.raices.has(f.r)) return .85;
      if (f.comienzo.some(x => c.cuenta.has(x))) return .75;
      for (const x of f.otras) if (c.cuenta.has(x) || c.raices.has(x)) return corto ? .6 : .35;
      return 0;
    }

    return function busca(q, tope = 12) {
      const frases = []; let resto = q.replace(/["“”«»]([^"“”«»]+)["“”«»]/g, (_, f) => { const v = trozos(f).join(' '); if (v) frases.push(v); return ' '; });
      const palabras = [...new Set(trozos(resto))], utiles = utilesDe(palabras);
      const usadas = (utiles.length || frases.length ? utiles : palabras), fs = usadas.map((p, i) => formas(p, i === usadas.length - 1 && !/\s$/.test(q)));
      if (!fs.length && !frases.length) return { hay: [], exacto: true, marcar: [] };
      const tabla = partes.map(x => fs.map(f => {
        let v = 0; for (const k in PESO) v = Math.max(v, 0) + PESO[k] * valor(x[k], f, k !== 't') * (k === 't' ? 1 / (1 + x.t.largo / 400) : k === 'n' ? 1 / (.7 + x.n.largo / 14) : k === 'b' ? 1 / (.7 + x.b.largo / 40) : 1); return v; }));
      const hallada = fs.map((_, i) => tabla.some(v => v[i] > 0));
      const idf = fs.map((f, i) => (GENERALES.has(f.p) ? .3 : 1) * Math.log(1 + partes.length / (1 + partes.reduce((n, x, j) => n + (!tabla[j][i] ? 0 : Object.values(x).some(c => c.cuenta.has(f.p) || c.raices.has(f.r)) ? 1 : .3), 0)))), total = idf.reduce((a, b, i) => a + (hallada[i] ? b : 0), 0) || 1;
      // Una palabra que no está en ninguna parte no descarta lo demás, pero entonces ya no es exacto
      let r = indice.map((x, i) => {
        const cubre = tabla[i].reduce((s, v, j) => s + (v > 0 ? idf[j] : 0), 0) / total, conFrases = frases.every(f => Object.values(partes[i]).some(c => c.seguido.includes(' ' + f + ' ')));
        let p = tabla[i].reduce((s, v, j) => s + v * idf[j], 0) * (fs.length ? cubre * cubre : 1) + (frases.length ? 3 : 0);
        const dice = q => fs.reduce((m, f, j) => Math.max(m, (q === f.p || raiz(q) === f.r ? 1 : f.otras.has(q) ? .6 : 0) * idf[j]), 0);
        p += 6 * preguntas[i].reduce((m, f) => { const v = f.map(dice), parte = v.filter(Boolean).length / v.length; return Math.max(m, parte >= .6 ? v.reduce((a, b) => a + b, 0) * parte ** 3 : 0); }, 0);
        if (palabras.length > 1 && palabras.every(q => partes[i].n.cuenta.has(q))) p *= 1.6;
        if (utiles.length > 1 && ['n', 'b', 't'].some(k => partes[i][k].seguido.includes(' ' + palabras.join(' ')))) p *= 1.4;
        if (x.p === 'creditos.html') p *= .7;
        return { x, p, cubre: fs.length ? cubre : 1, conFrases };
      }).filter(y => y.conFrases && y.p > 0 && y.cubre >= .3).sort((a, b) => b.p - a.p);
      // Lo que queda muy por debajo del primero no ayuda
      r = r.filter(y => y.p >= r[0].p * .12).slice(0, tope);
      const exacto = hallada.every(Boolean) && r.some(y => y.cubre > .99), marcar = f => t => frases.some(x => x.split(' ').includes(t)) || f.some(z => t === z.p || raiz(t) === z.r || (z.p.length > 3 && t.startsWith(z.p)) || z.otras.has(t));
      return { hay: r.map(y => y.x), exacto, marca: marcar(fs), directas: t => fs.some(z => t === z.p || raiz(t) === z.r || (z.p.length > 3 && t.startsWith(z.p))) || frases.some(x => x.split(' ').includes(t)) };
    };
  }

  // El trozo del texto que mejor responde, con las palabras señaladas
  function extracto(texto, marca, largo = 150) {
    const ps = [...texto.matchAll(/[\p{L}\p{N}·]+/gu)].map(m => ({ i: m.index, f: m.index + m[0].length, si: marca(llano(m[0])) })), si = ps.filter(p => p.si);
    let ini = 0;
    if (si.length) { const cuantas = p => si.filter(q => q.i >= p.i && q.f <= p.i + largo).length, mejor = si.reduce((a, b) => cuantas(b) > cuantas(a) ? b : a);
      if (mejor.i > largo * .5) { const antes = texto.lastIndexOf('. ', mejor.i); ini = antes >= 0 && mejor.i - antes < 70 ? antes + 2 : (ps.filter(p => p.i <= mejor.i - 40).pop() || mejor).i; } }
    let fin = Math.min(texto.length, ini + largo); if (fin < texto.length) fin = texto.lastIndexOf(' ', fin);
    return { antes: ini > 0, despues: fin < texto.length, trozo: texto.slice(ini, fin), base: ini, si: si.filter(p => p.i >= ini && p.f <= fin) };
  }
  global.BUSCADOR = { crear, extracto, llano };
})(typeof window === 'undefined' ? globalThis : window);
