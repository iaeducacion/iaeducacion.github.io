// SPDX-License-Identifier: AGPL-3.0-or-later
(() => {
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
  });
})();
