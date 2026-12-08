// EthicalPyme: temas recientes del foro en foro.html.
// Lee los JSON públicos de Discourse (CORS habilitado para el portal).
// Todo el texto del foro se inserta con textContent, nunca como HTML.
(function () {
  'use strict';

  const box = document.getElementById('foro-temas');
  if (!box) return;
  const FORO = box.dataset.foro;
  const MAX = 8;

  const fecha = new Intl.DateTimeFormat('es-MX', { day: 'numeric', month: 'short', year: 'numeric' });

  function el(tag, cls, text) {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text !== undefined) n.textContent = text;
    return n;
  }

  function enlace(href, text, cls) {
    const a = el('a', cls, text);
    a.href = href;
    return a;
  }

  function mensaje(texto, conEnlace) {
    box.replaceChildren();
    const p = el('p', 'muted', texto + ' ');
    if (conEnlace) p.append(enlace(FORO + '/latest', 'Ver los temas en el foro'));
    box.append(p);
  }

  async function json(ruta) {
    const r = await fetch(FORO + ruta, { headers: { Accept: 'application/json' }, credentials: 'omit' });
    if (!r.ok) throw new Error(r.status);
    return r.json();
  }

  async function cargar() {
    try {
      const [latest, cats] = await Promise.all([json('/latest.json'), json('/categories.json')]);
      const categorias = new Map();
      for (const c of cats.category_list.categories) {
        categorias.set(c.id, c);
        const n = document.querySelector('[data-foro-cat="' + c.id + '"]');
        if (n) n.textContent = c.topic_count === 1 ? '1 tema' : c.topic_count + ' temas';
      }

      const temas = latest.topic_list.topics.filter((t) => t.visible !== false).slice(0, MAX);
      if (!temas.length) {
        mensaje('Todavía no hay temas. ¡Abre el primero!', true);
        return;
      }

      const lista = el('ol', 'topic-list');
      for (const t of temas) {
        const li = el('li', 'topic');
        const h = el('h3');
        h.append(enlace(FORO + '/t/' + encodeURIComponent(t.slug) + '/' + Number(t.id), t.title));
        li.append(h);
        const meta = el('p', 'topic-meta muted');
        const cat = categorias.get(t.category_id);
        if (cat) meta.append(el('span', 'tag', cat.name));
        const resp = Math.max(0, (t.posts_count || 1) - 1);
        meta.append(el('span', null, resp === 1 ? '1 respuesta' : resp + ' respuestas'));
        if (t.last_posted_at) meta.append(el('span', null, 'Última actividad: ' + fecha.format(new Date(t.last_posted_at))));
        li.append(meta);
        lista.append(li);
      }
      box.replaceChildren(lista);
    } catch (e) {
      mensaje('No pudimos cargar los temas recientes.', true);
    }
  }

  cargar();
})();
