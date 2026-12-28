// SPDX-License-Identifier: AGPL-3.0-or-later
// Mide el buscador con las búsquedas de busquedas.json: cuántas enseñan una buena respuesta entre los tres primeros resultados.
//   node herramientas/busquedas.mjs [--fallos] [archivo.json]      Acaba con error si acierta menos del 85 %
import { readFileSync } from 'node:fs';
const aqui = new URL('..', import.meta.url), lee = f => readFileSync(new URL(f, aqui), 'utf8'), w = {}, args = process.argv.slice(2);
(0, eval)(lee('recursos/buscador.js')); new Function('window', lee('recursos/indice.js'))(w);
const busca = BUSCADOR.crear(w.INDICE, w.IGUALES), hay = new Set(w.INDICE.map(x => `${x.p.slice(0, -5)}#${x.a}`)); let n = 0, tres = 0, uno = 0;
for (const { q, vale } of JSON.parse(lee(args.find(a => a.endsWith('.json')) || 'herramientas/busquedas.json'))) {
  if (!vale.some(v => hay.has(v))) continue;      // ese apartado ya no existe
  const r = busca(q).hay.map(x => `${x.p.slice(0, -5)}#${x.a}`), i = r.findIndex(x => vale.includes(x));
  n++; tres += i >= 0 && i < 3; uno += i === 0;
  if ((i < 0 || i > 2) && args.includes('--fallos')) console.log(`${q}\n   sale: ${r.slice(0, 4).join(' ')}\n   vale: ${vale.join(' ')}${i > 2 ? ` (en el puesto ${i + 1})` : ''}`);
}
console.log(`${tres} de ${n} entre los tres primeros (${Math.round(100 * tres / n)} %); ${uno}, el primero`);
if (tres / n < .85) process.exitCode = 1;
