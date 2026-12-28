// SPDX-License-Identifier: AGPL-3.0-or-later
(() => {
  // El buscador (ADR 2): el índice y el motor se piden la primera vez que se abre
  function buscador() {
    const $ = (s, d = document) => d.querySelector(s), $$ = (s, d = document) => [...d.querySelectorAll(s)];
    const cuadro = $('#buscar'), campo = $('input', cuadro), aqui = location.pathname.split('/').pop() || 'index.html'; let busca, pide;
    const carga = () => pide ||= Promise.all([cuadro.dataset.indice, cuadro.dataset.motor].map(u => new Promise((si, no) => { const s = document.createElement('script'); s.src = u; s.onload = si; s.onerror = no; document.head.append(s); })))
      .then(() => { busca = BUSCADOR.crear(window.INDICE, window.IGUALES); }).catch(() => { pide = null; });
    const senala = (t, si, base = 0) => { const f = document.createDocumentFragment(); let i = 0; si.forEach(p => { f.append(t.slice(i, p.i - base)); const m = document.createElement('mark'); m.textContent = t.slice(p.i - base, p.f - base); f.append(m); i = p.f - base; }); f.append(t.slice(i)); return f; };
    const pon = async () => {
      const q = campo.value; await carga(); if (q !== campo.value) return;
      if (!busca) { $('.fallo', cuadro).hidden = false; return; }
      const hay = q.trim().length > 1, r = hay ? busca(q) : { hay: [], exacto: true }, n = r.hay.length;
      $('ol', cuadro).replaceChildren(...r.hay.map(x => {
        const li = document.createElement('li'), a = document.createElement('a'), b = document.createElement('b'), g = document.createElement('small'), s = document.createElement('span');
        const x1 = BUSCADOR.extracto(x.n, r.directas, 200), x2 = BUSCADOR.extracto(x.t, BUSCADOR.extracto(x.t, r.directas).si.length ? r.directas : r.marca);
        a.href = x.p + (x.a ? '#' + x.a : ''); a.className = 's-' + x.c; a.dataset.palabras = [...new Set(x2.si.map(p => BUSCADOR.llano(x.t.slice(p.i, p.f))))].join(',');
        b.append(senala(x1.trozo, x1.si, x1.base)); g.textContent = x.g === x.n ? '' : x.g;
        s.append(x2.antes ? '… ' : '', senala(x2.trozo, x2.si, x2.base), x2.despues ? '…' : ''); a.append(b, g, s); li.append(a); return li; }));
      $('.fallo', cuadro).hidden = true; $('.sugerencias', cuadro).hidden = hay; $('.parecido', cuadro).hidden = !hay || !n || r.exacto; $('.nada', cuadro).hidden = !hay || n > 0; $('.hallazgos', cuadro).scrollTop = 0;
      clearTimeout(pon.t); pon.t = setTimeout(() => $('.cuantos', cuadro).textContent = !hay || !n ? '' : n === 1 ? '1 resultado' : n + ' resultados', 500);   // para los lectores de pantalla
    };
    const abre = () => { if (cuadro.open) return; cuadro.showModal(); campo.focus(); campo.select(); pon(); };
    $('.abre-buscar').onclick = abre; campo.oninput = pon; $('.cerrar', cuadro).onclick = () => cuadro.close();
    cuadro.addEventListener('click', e => { if (e.target === cuadro) cuadro.close(); });
    $$('.sugerencias button', cuadro).forEach(b => b.onclick = () => { campo.value = b.textContent; campo.focus(); pon(); });
    $('form', cuadro).onsubmit = e => { e.preventDefault(); $('ol a', cuadro)?.click(); };
    document.addEventListener('keydown', e => { const escribe = /^(input|textarea|select)$/i.test(e.target.tagName) || e.target.isContentEditable;
      if ((e.key.toLowerCase() === 'k' && (e.ctrlKey || e.metaKey)) || (e.key === '/' && !escribe && !e.ctrlKey && !e.altKey && !e.metaKey)) { e.preventDefault(); abre(); } });
    cuadro.addEventListener('keydown', e => { if (e.key === 'Escape') { e.preventDefault(); cuadro.close(); return; } if (e.key !== 'ArrowDown' && e.key !== 'ArrowUp') return;
      const l = [campo, ...$$('ol a', cuadro)], i = l.indexOf(document.activeElement); if (i < 0) return; e.preventDefault(); l[Math.max(0, Math.min(l.length - 1, i + (e.key === 'ArrowDown' ? 1 : -1)))].focus(); });
    // Al llegar al apartado se señalan las palabras. Van en la dirección solo hasta entonces
    const llega = (id, palabras) => {
      $$('mark.hallado').forEach(m => m.replaceWith(...m.childNodes));
      const d = id ? document.getElementById(id) : $('.cabeza'); if (!d) return;
      d.scrollIntoView({ block: 'start' });
      const zona = [d]; if (id) for (let x = d.nextElementSibling; x && !/^H[23]$/.test(x.tagName); x = x.nextElementSibling) zona.push(x);
      const llano = t => [...t].map(c => c.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase()).join(''), textos = [];
      zona.forEach(z => { const w = document.createTreeWalker(z, NodeFilter.SHOW_TEXT, n => n.parentElement.closest('svg, .entera') ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT); while (w.nextNode()) textos.push(w.currentNode); });
      textos.forEach(n => { const si = [...n.data.matchAll(/[\p{L}\p{N}]+/gu)].filter(m => palabras.includes(llano(m[0]))).map(m => ({ i: m.index, f: m.index + m[0].length })); if (si.length) { const f = senala(n.data, si); $$('mark', f).forEach(m => m.className = 'hallado'); n.replaceWith(f); } });
    };
    $('ol', cuadro).addEventListener('click', e => {
      const a = e.target.closest('a'); if (!a || e.ctrlKey || e.metaKey || e.shiftKey) return; e.preventDefault();
      const [p, id = ''] = a.getAttribute('href').split('#'), palabras = a.dataset.palabras.split(',').filter(Boolean);
      if (p === aqui) { cuadro.close(); history.pushState(null, '', id ? '#' + id : p); llega(id, palabras); }
      else location.href = p + '#' + id + '~' + encodeURIComponent(palabras.join(','));
    });
    if (location.hash.includes('~')) { const [id, w] = decodeURIComponent(location.hash.slice(1)).split('~'); history.replaceState(null, '', id ? '#' + id : location.pathname); setTimeout(() => {
      llega(id, w.split(',').filter(Boolean));
      // En el móvil, el índice se pliega y las letras cargan justo ahora: se vuelve a colocar, salvo que la persona ya se haya movido
      const d = document.getElementById(id); let quieta = true; ['wheel', 'touchstart', 'keydown'].forEach(x => addEventListener(x, () => { quieta = false; }, { once: true, passive: true }));
      if (d) [400, 900].forEach(ms => setTimeout(() => { if (quieta) d.scrollIntoView({ block: 'start', behavior: 'instant' }); }, ms));
    }); }
  }

  const raiz = document.documentElement, oscuro = matchMedia('(prefers-color-scheme: dark)');
  raiz.classList.add('js');
  const sis = () => oscuro.matches ? 'dark' : 'light';
  // El tema elegido a mano dura mientras el sistema no cambie el suyo y no se recuerda en otra visita.
  try { const [t, s] = (sessionStorage.getItem('tema') || '').split('|'); if (t && s === sis()) raiz.dataset.theme = t; } catch (_) {}
  oscuro.addEventListener('change', () => { delete raiz.dataset.theme; try { sessionStorage.removeItem('tema'); } catch (_) {} });
  document.addEventListener('DOMContentLoaded', () => {
    document.querySelector('.tema').onclick = () => {
      const t = (raiz.dataset.theme || sis()) === 'dark' ? 'light' : 'dark';
      raiz.dataset.theme = t; try { sessionStorage.setItem('tema', t + '|' + sis()); } catch (_) {}
    };
    // En el móvil, el índice empieza plegado; en el ordenador, siempre a la vista.
    const i = document.querySelector('.plegable'), ancha = matchMedia('(min-width: 62rem)');
    if (i) { const pon = () => i.open = ancha.matches; pon(); ancha.addEventListener('change', pon); }
    document.querySelectorAll('.copiar').forEach(b => b.onclick = async () => {
      const c = b.parentElement.querySelector('code'), rotulo = 'Copiar el código';
      try { await navigator.clipboard.writeText(c.textContent); b.textContent = 'Copiado'; }
      catch (_) { getSelection().selectAllChildren(c); b.textContent = 'Seleccionado: cópialo con Ctrl+C'; }
      setTimeout(() => b.textContent = rotulo, 2500);
    });
    buscador();
  });
})();
