// SPDX-License-Identifier: AGPL-3.0-or-later
(() => {
  const guion = document.currentScript.src;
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
      const d = id ? hay(id) : $('.cabeza'); if (!d) return;
      d.scrollIntoView({ block: 'start' });
      const zona = [d]; if (d.closest('summary')) zona.push(d.closest('.pliego').lastElementChild); else if (id) for (let x = d.nextElementSibling; x && !/^H[23]$/.test(x.tagName); x = x.nextElementSibling) zona.push(x);
      const llano = t => [...t].map(c => c.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase()).join(''), textos = [];
      zona.forEach(z => { const w = document.createTreeWalker(z, NodeFilter.SHOW_TEXT, n => n.parentElement.closest('svg, .entera') ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT); while (w.nextNode()) textos.push(w.currentNode); });
      textos.forEach(n => { const si = [...n.data.matchAll(/[\p{L}\p{N}]+/gu)].filter(m => palabras.includes(llano(m[0]))).map(m => ({ i: m.index, f: m.index + m[0].length })); if (si.length) { const f = senala(n.data, si); $$('mark', f).forEach(m => m.className = 'hallado'); n.replaceWith(f); } });
      if (id) $('mark.hallado')?.closest('.paso[hidden], .pestanas > section[hidden]')?.dispatchEvent(new Event('beforematch'));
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

  // Las páginas largas (ADR 4). Todo se ve sin JavaScript; aquí se añaden los pasos, las pestañas y las ventanas de las citas
  // Al abrir un apartado se pliega el que estaba abierto, salvo tras «Desplegar todo»
  let libre = false;
  const solo = p => { if (!libre) document.querySelectorAll('.pliego[open]').forEach(x => { if (x !== p) x.open = false; }); };
  const hay = (id, d = id && document.getElementById(id)) => { d?.closest('.pestanas > section')?.dispatchEvent(new Event('beforematch')); const p = d?.closest('.pliego'); if (p && !p.open) { solo(p); p.open = true; } return d; };
  const boton = (t, clase, alPulsar) => { const b = document.createElement('button'); b.type = 'button'; b.textContent = t; b.className = clase; b.onclick = alPulsar; return b; };
  // Compartir la página: un toque copia su dirección pública, aunque se esté viendo una copia. Donde se puede, el aviso ofrece además enviarla
  function compartir() {
    const abre = document.querySelector('.abre-compartir'), url = document.querySelector('link[rel=canonical]').href;
    const v = document.createElement('div'), t = document.createElement('b'); v.id = 'compartir'; if ('popover' in v) v.popover = 'manual'; else v.hidden = true;
    t.setAttribute('role', 'status'); v.append(t); document.body.append(v); let reloj;
    const cierra = () => { clearTimeout(reloj); if ('popover' in v) v.hidePopover(); else v.hidden = true; };
    if (navigator.share) v.append(boton('Enviar con una aplicación', '', () => { cierra(); navigator.share({ title: document.title, url }).catch(() => {}); }));
    abre.onclick = async () => {
      let bien = true; try { await navigator.clipboard.writeText(url); } catch (_) { const c = document.createElement('textarea'); c.value = url; c.style.cssText = 'position:fixed;top:0;opacity:0'; document.body.append(c); c.select(); bien = document.execCommand('copy'); c.remove(); abre.focus(); }
      if ('popover' in v) v.showPopover(); else v.hidden = false;
      t.textContent = bien ? 'Enlace copiado' : 'No se ha podido copiar el enlace';
      const r = abre.getBoundingClientRect(); v.style.top = r.bottom + 8 + 'px'; v.style.left = Math.max(16, Math.min(r.right - v.offsetWidth, innerWidth - v.offsetWidth - 16)) + 'px';
      clearTimeout(reloj); reloj = setTimeout(cierra, navigator.share ? 5000 : 2200);
    };
    t.onclick = cierra; addEventListener('resize', cierra); document.addEventListener('pointerdown', e => { if (!v.contains(e.target) && !abre.contains(e.target)) cierra(); });
  }
  // Una imagen, en PNG para pegarla en un documento: con la letra de la guía y siempre en colores claros, que son los que se imprimen bien
  const enPng = async d => {
    const muestra = document.createElement('i'), pincel = document.createElement('canvas').getContext('2d', { willReadFrequently: true }), copia = d.cloneNode(true), tono = {};
    muestra.className = 'claro ' + [...document.querySelector('.libro').classList].find(c => c.startsWith('s-')); muestra.hidden = true; const punto = document.createElement('i'); muestra.append(punto); document.body.append(muestra);
    let x = new XMLSerializer().serializeToString(copia).replace(/var\((--[\w-]+)\)/g, (_, n) => tono[n] ||= (() => { punto.style.color = `var(${n})`; pincel.fillStyle = getComputedStyle(punto).color; pincel.fillRect(0, 0, 1, 1); return `rgb(${[...pincel.getImageData(0, 0, 1, 1).data].slice(0, 3)})`; })());
    muestra.remove();
    const [, , w, h] = d.getAttribute('viewBox').split(' ').map(Number), k = w > h ? 2.5 : 3;
    let letra = ''; try { const f = await fetch(new URL('fuentes/atkinson-hyperlegible-next-latin-wght-normal.woff2', guion)); const b = await f.blob(); const u = await new Promise((si, no) => { const l = new FileReader(); l.onload = () => si(l.result); l.onerror = no; l.readAsDataURL(b); }); letra = `<style>@font-face{font-family:Atkinson;src:url("${u}") format("woff2");font-weight:200 800}</style>`; } catch (_) {}
    x = x.replace(/<svg ([^>]*)>/, `<svg $1 width="${w * k}" height="${h * k}">${letra}`);
    const im = new Image(); im.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(x); await im.decode();
    const c = document.createElement('canvas'), g = c.getContext('2d'); c.width = w * k; c.height = h * k;
    const pinta = () => { g.fillStyle = '#fff'; g.fillRect(0, 0, c.width, c.height); g.drawImage(im, 0, 0, c.width, c.height); };
    pinta(); if (/AppleWebKit(?!.*Chrom)/.test(navigator.userAgent)) { await new Promise(r => setTimeout(r, 120)); pinta(); }       // Safari carga la letra después de dar la imagen por lista
    return new Promise((si, no) => c.toBlob(b => b ? si(b) : no(), 'image/png'));
  };
  // Las imágenes se ven en grande al pulsarlas (ADR 6). Los iconos y el dibujo de cada apartado, no
  function ampliar() {
    const figuras = [...document.querySelectorAll('figure > .dibujo')]; if (!figuras.length) return;
    const trazo = d => `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${d}"/></svg>`;
    const v = document.createElement('dialog'), hoja = document.createElement('div'), papel = document.createElement('div'), pie = document.createElement('p'), barra = document.createElement('div');
    v.id = 'ampliada'; v.setAttribute('aria-label', 'Imagen en grande'); hoja.className = 'hoja'; hoja.tabIndex = 0; papel.className = 'papel'; barra.className = 'zoom';
    const b = (rotulo, d, haz) => { const x = boton('', 'flecha', haz); x.title = rotulo; x.setAttribute('aria-label', rotulo); if (d) x.innerHTML = trazo(d); return x; };
    let base = 0, z = 1, ancho = 0, origen;
    // Se abre a lo ancho: una infografía vertical que cupiera entera se vería más pequeña que en la página
    const mide = () => { const [, , w, h] = papel.firstChild.getAttribute('viewBox').split(' ').map(Number), W = hoja.clientWidth, H = hoja.clientHeight - 16; base = Math.min(W, Math.max(H * w / h, ancho * 1.5)); if (w > h) base = Math.max(base, Math.min(H * w / h, ancho * 1.6)); };      // en el móvil, la apaisada se recorre de lado
    const pon = n => {
      const cx = (hoja.scrollLeft + hoja.clientWidth / 2) / hoja.scrollWidth, cy = (hoja.scrollTop + hoja.clientHeight / 2) / hoja.scrollHeight;
      z = Math.max(.5, Math.min(4, n)); papel.style.width = base * z + 'px'; igual.textContent = Math.round(z * 100) + '\u00a0%'; menos.disabled = z <= .5; mas.disabled = z >= 4;
      hoja.scrollLeft = cx * hoja.scrollWidth - hoja.clientWidth / 2; hoja.scrollTop = cy * hoja.scrollHeight - hoja.clientHeight / 2;
      hoja.classList.toggle('agarra', hoja.scrollWidth > hoja.clientWidth + 1 || hoja.scrollHeight > hoja.clientHeight + 1);
    };
    const menos = b('Alejar', 'M5 12h14', () => pon(z - .25)), igual = b('Volver al tamaño inicial', '', () => pon(1)), mas = b('Acercar', 'M5 12h14M12 5v14', () => pon(z + .25)), cierra = b('Cerrar', 'M18 6 6 18M6 6l12 12', () => v.close());
    const cara = (t, d) => { copiar.innerHTML = trazo(d) + `<span role="status">${t}</span>`; }, reposo = () => cara('Copiar', 'M10 8h10a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H10a2 2 0 0 1-2-2V10a2 2 0 0 1 2-2ZM4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2'); let vuelve;
    const copiar = boton('', 'flecha copia', async () => {       // la promesa va dentro: Safari solo deja copiar en el mismo toque
      clearTimeout(vuelve); cara('Copiando…', 'M5 12v.01M12 12v.01M19 12v.01'); try { await navigator.clipboard.write([new ClipboardItem({ 'image/png': enPng(papel.firstChild) })]); cara('Copiada', 'M20 6 9 17l-5-5'); } catch (_) { cara('No copiada', 'M12 3v11M12 19v.01'); } vuelve = setTimeout(reposo, 2200); }); copiar.title = 'Copiar la imagen'; reposo();
    igual.classList.add('igual'); cierra.classList.add('cierra'); barra.append(menos, igual, mas); if (navigator.clipboard?.write && window.ClipboardItem) barra.append(copiar); barra.append(cierra); hoja.append(papel); v.append(barra, hoja, pie); document.querySelector('.libro').append(v);
    let agarre = null, movido = false;       // con el ratón se arrastra, igual que con el dedo
    v.addEventListener('pointerdown', () => { movido = false; });
    hoja.onpointerdown = e => { if (e.pointerType === 'mouse' && !e.button) agarre = [e.clientX, e.clientY, hoja.scrollLeft, hoja.scrollTop]; };
    addEventListener('pointermove', e => { if (!agarre) return; const x = e.clientX - agarre[0], y = e.clientY - agarre[1]; if (Math.abs(x) + Math.abs(y) > 4) movido = true; hoja.scrollLeft = agarre[2] - x; hoja.scrollTop = agarre[3] - y; });
    addEventListener('pointerup', () => { agarre = null; });
    v.addEventListener('click', e => { if ((e.target === hoja || e.target === v) && !movido) v.close(); });
    v.addEventListener('keydown', e => { if (e.ctrlKey || e.metaKey) return; if (e.key === '+') pon(z + .25); else if (e.key === '-') pon(z - .25); else if (e.key === '0') pon(1); });
    v.addEventListener('close', () => { papel.replaceChildren(); origen?.focus({ preventScroll: true }); }); addEventListener('resize', () => { if (v.open) { mide(); pon(z); } });
    figuras.forEach(d => {
      const marco = document.createElement('div'), texto = d.parentElement.querySelector('figcaption')?.textContent || '';
      const abre = boton('', 'amplia', () => { origen = abre; ancho = d.getBoundingClientRect().width; papel.replaceChildren(d.cloneNode(true)); pie.textContent = texto; v.showModal(); mide(); z = 1; pon(1); hoja.scrollTo(0, 0); hoja.focus({ preventScroll: true }); });
      abre.title = 'Ver en grande'; abre.setAttribute('aria-label', 'Ver en grande: ' + texto); abre.innerHTML = `<i>${trazo('M15 3h6v6M21 3l-7 7M9 21H3v-6M3 21l7-7')}</i>`;
      marco.className = 'marco'; d.before(marco); marco.append(d, abre);
    });
  }
  function larga() {
    const $$ = (s, d = document) => [...d.querySelectorAll(s)], pliegos = $$('.pliego');
    if (pliegos.length) {
      const todos = boton('', 'despliega', () => { const abrir = pliegos.some(p => !p.open); libre = abrir; pliegos.forEach(p => p.open = abrir); });
      const rotulo = document.createElement('span'); todos.innerHTML = '<i><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m7 6 5 5 5-5"/><path d="m7 13 5 5 5-5"/></svg></i>'; todos.prepend(rotulo);
      const pon = () => { const abre = pliegos.some(p => !p.open); rotulo.textContent = abre ? 'Desplegar todo' : 'Plegar todo'; todos.classList.toggle('abierto', !abre); }; pon();
      pliegos.forEach(p => p.addEventListener('toggle', pon));
      pliegos.forEach(p => p.firstElementChild.addEventListener('click', e => {      // el título pulsado se queda donde estaba
        if (p.open || libre) return;
        const s = e.currentTarget, y = s.getBoundingClientRect().top, fija = () => { const d = s.getBoundingClientRect().top - y; if (Math.abs(d) > 1) scrollBy({ top: d, behavior: 'instant' }); };
        const raiz = document.documentElement; raiz.style.overflowAnchor = 'none';
        const fin = performance.now() + 450, sigue = () => { fija(); if (performance.now() < fin) requestAnimationFrame(sigue); else raiz.style.overflowAnchor = ''; };      // mientras dura la animación de plegar
        solo(p); sigue();
      }));
      const d = document.createElement('p'); d.className = 'todos'; d.append(todos); pliegos[0].before(d);
    }
    $$('.charla[data-pasos]').forEach(c => {
      const pasos = $$('.paso', c); if (pasos.length < 2) return; let k = 0, entera = false;
      const barra = document.createElement('div'), n = document.createElement('output'); barra.className = 'mandos';
      const pon = () => {
        c.classList.toggle('porpasos', !entera); pasos.forEach((p, i) => entera || i === k ? p.removeAttribute('hidden') : p.setAttribute('hidden', 'until-found'));
        barra.hidden = entera; antes.disabled = !k; despues.disabled = k === pasos.length - 1; n.textContent = `Mensaje ${k + 1} de ${pasos.length}`; globos.forEach((g, i) => { g.className = i < k ? 'visto' : ''; if (i === k) g.setAttribute('aria-current', 'step'); else g.removeAttribute('aria-current'); }); modo.textContent = entera ? 'Ver mensaje a mensaje' : 'Ver entera';
      };
      const ve = i => { k = i; pon(); if (c.getBoundingClientRect().top < 70 || pasos[k].getBoundingClientRect().bottom > innerHeight - 70) c.scrollIntoView({ block: 'start' }); if (document.activeElement === document.body) (despues.disabled ? antes : despues).focus({ preventScroll: true }); };
      const flecha = (rotulo, clase, trazo, i) => { const b = boton('', clase, () => ve(k + i)); b.title = rotulo; b.setAttribute('aria-label', rotulo); b.innerHTML = `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${trazo}"/></svg>`; return b; };
      const antes = flecha('Mensaje anterior', 'flecha', 'M19 12H5m7-7-7 7 7 7', -1), despues = flecha('Mensaje siguiente', 'flecha lleno', 'M5 12h14m-7-7 7 7-7 7', 1);
      const globos = pasos.map((p, i) => { const b = boton('', '', () => ve(i)); b.title = `Mensaje ${i + 1}`; b.setAttribute('aria-label', b.title); b.innerHTML = `<svg viewBox="0 0 32 30" aria-hidden="true"><path d="M7 2h18a5 5 0 0 1 5 5v11a5 5 0 0 1-5 5H15l-6 5v-5H7a5 5 0 0 1-5-5V7a5 5 0 0 1 5-5Z"/><text x="16" y="17.5">${i + 1}</text></svg>`; return b; });
      const fila = document.createElement('div'); fila.className = 'globos'; fila.append(...globos); n.className = 'solo-lector'; const modo = boton('', 'enlace', () => { entera = !entera; pon(); c.scrollIntoView({ block: 'start' }); });
      pasos.forEach((p, i) => p.addEventListener('beforematch', () => { k = i; pon(); }));       // lo que encuentra «Buscar en la página»
      const arriba = document.createElement('p'); arriba.className = 'modo'; arriba.append(modo); barra.append(antes, fila, despues, n); c.prepend(arriba); c.append(barra); pon();
    });
    $$('.pestanas').forEach((c, x) => {
      const hojas = $$(':scope > section', c), lista = document.createElement('div'); lista.className = 'lista-pestanas'; lista.setAttribute('role', 'tablist');
      const ve = i => hojas.forEach((h, j) => { j === i ? h.removeAttribute('hidden') : h.setAttribute('hidden', 'until-found'); const b = lista.children[j]; b.setAttribute('aria-selected', j === i); b.tabIndex = j === i ? 0 : -1; });
      hojas.forEach((h, i) => {
        const t = h.querySelector('h3'), b = boton(t.textContent, '', () => ve(i)); t.className = 'oculto'; b.id = `pestana-${x}-${i}`; h.id = `hoja-${x}-${i}`;
        b.setAttribute('role', 'tab'); b.setAttribute('aria-controls', h.id); h.setAttribute('role', 'tabpanel'); h.setAttribute('aria-labelledby', b.id); h.addEventListener('beforematch', () => ve(i)); lista.append(b);
      });
      lista.onkeydown = e => { const i = [...lista.children].indexOf(document.activeElement), j = { ArrowRight: i + 1, ArrowLeft: i - 1, Home: 0, End: hojas.length - 1 }[e.key]; if (j === undefined) return; e.preventDefault(); const y = (j + hojas.length) % hojas.length; ve(y); lista.children[y].focus(); };
      c.prepend(lista); ve(0);
    });
    if ($$('a.cita').length && 'popover' in HTMLElement.prototype) {
      const v = document.createElement('div'); v.id = 'cita'; v.popover = 'auto'; v.setAttribute('role', 'dialog'); v.setAttribute('aria-label', 'Referencia'); document.querySelector('.libro').append(v);
      document.addEventListener('click', e => {
        const a = e.target.closest('a.cita'); if (!a || e.ctrlKey || e.metaKey || e.shiftKey) return;
        e.preventDefault();
        const p = document.createElement('p'), ir = document.createElement('a'); p.innerHTML = document.getElementById(a.dataset.ref).innerHTML; p.querySelector('a')?.remove();
        ir.href = a.href; ir.target = '_blank'; ir.rel = 'noopener'; ir.textContent = 'Abrir la fuente'; v.replaceChildren(p, ir); v.showPopover(); desde = scrollY;
        const r = a.getClientRects()[0], w = v.offsetWidth, h = v.offsetHeight, abajo = r.bottom + 8 + h < innerHeight;
        v.style.left = Math.max(16, Math.min(r.left, document.documentElement.clientWidth - w - 16)) + 'px'; v.style.top = Math.max(16, abajo ? r.bottom + 8 : r.top - h - 8) + 'px'; ir.focus({ preventScroll: true });
      });
      let desde = 0; addEventListener('scroll', () => v.matches(':popover-open') && Math.abs(scrollY - desde) > 80 && v.hidePopover(), { passive: true });
    }
    // Un enlace a un apartado lo abre; al imprimir sale todo
    const ve = () => { const id = decodeURIComponent(location.hash.slice(1)); if (id && !id.includes('~')) { const h = hay(id); h?.scrollIntoView({ block: 'start', behavior: 'instant' }); setTimeout(() => { if (h && Math.abs(h.getBoundingClientRect().top - 90) > 60 && h.getBoundingClientRect().top < innerHeight) h.scrollIntoView({ block: 'start', behavior: 'instant' }); }, 250); } };
    addEventListener('hashchange', ve); if (pliegos.length) ve();
    document.addEventListener('click', e => { const a = e.target.closest('a[href^="#"]'); if (a) hay(decodeURIComponent(a.hash.slice(1))); });
    let quien = [];
    addEventListener('beforeprint', () => { quien = [...pliegos.filter(p => !p.open).map(p => { p.open = true; return () => p.open = false; }), ...$$('.paso[hidden], .pestanas > section[hidden]').map(p => { p.removeAttribute('hidden'); return () => p.setAttribute('hidden', 'until-found'); }), ...$$('.pestanas h3.oculto').map(t => { t.className = ''; return () => t.className = 'oculto'; })]; });
    addEventListener('afterprint', () => { quien.forEach(f => f()); quien = []; });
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
    larga(); ampliar(); compartir(); buscador();
  });
})();
