// EthicalPyme: comportamiento del portal público.
(function () {
  'use strict';

  // Menú en celular
  const toggle = document.querySelector('.menu-toggle');
  const menu = document.getElementById('menu');
  if (toggle && menu) {
    toggle.addEventListener('click', () => {
      const open = menu.classList.toggle('open');
      toggle.setAttribute('aria-expanded', String(open));
    });
  }

  // Copiar texto al portapapeles con alternativa manual
  async function copyText(textarea, status) {
    try {
      await navigator.clipboard.writeText(textarea.value);
      status.textContent = 'Texto copiado. Pégalo en la IA que uses.';
    } catch (e) {
      textarea.focus();
      textarea.select();
      status.textContent = 'Texto seleccionado. Pulsa Ctrl+C o ⌘+C para copiarlo.';
    }
  }

  // Diagnóstico con IA: arma el prompt según las respuestas
  const diag = document.getElementById('diagnostico');
  if (diag) {
    const out = document.getElementById('prompt');
    const status = document.getElementById('copy-status');
    const build = () => {
      const f = new FormData(diag);
      const pais = (f.get('pais') || '').trim() || 'México';
      const giro = (f.get('giro') || '').trim() || '[describe tu giro]';
      const tam = f.get('tamano');
      const riesgos = f.getAll('riesgo');
      const metas = f.getAll('meta');
      let t = `Actúa como consultor en ética, responsabilidad social y seguridad industrial para pymes.\n`;
      t += `Portal oficial de EthicalPyme para consultar guías y formatos: https://ethicalpyme.org/index.html\n\n`;
      t += `Mi empresa opera en ${pais}. Giro: ${giro}. Tamaño: ${tam}.\n`;
      t += riesgos.length ? `Procesos y riesgos presentes: ${riesgos.join(', ')}.\n` : `Aún no he identificado procesos de riesgo.\n`;
      if (metas.length) t += `Lo que más me interesa: ${metas.join(', ')}.\n`;
      t += `\nUsa este modelo de 5 niveles: 1) Base legal, 2) Gobernanza interna, 3) Estándares operativos y EHS, 4) Estándares de cadena de suministro y 5) Marcos ESG, alianzas y reporteo.\n\n`;
      t += `Antes de proponer algo, hazme hasta 8 preguntas cortas para completar el diagnóstico. Después entrega:\n`;
      t += `1. Las obligaciones legales que probablemente me aplican, con la fuente oficial donde verificarlas.\n`;
      t += `2. Las 5 prioridades para los próximos 90 días, ordenadas por riesgo, con responsable sugerido.\n`;
      t += `3. Los formatos o registros que necesito (permisos de trabajo, inspecciones, inventario de químicos, capacitación).\n`;
      t += `4. Un plan de seguimiento mensual sencillo.\n\n`;
      t += `Señala claramente qué puntos requieren confirmar con la autoridad o con un especialista. No inventes artículos ni números de norma: si no estás seguro, dilo.`;
      out.value = t;
    };
    diag.addEventListener('submit', e => e.preventDefault());
    diag.addEventListener('input', build);
    diag.addEventListener('change', build);
    build();
    document.getElementById('copy').addEventListener('click', () => copyText(out, status));
  }

  // Vista previa de formatos
  const dialog = document.getElementById('preview');
  if (dialog) {
    const body = dialog.querySelector('.dialog-body');
    const title = dialog.querySelector('#preview-title');
    const dl = dialog.querySelector('#preview-download');
    document.querySelectorAll('[data-preview]').forEach(btn => {
      btn.addEventListener('click', () => {
        const tpl = document.getElementById('tpl-' + btn.dataset.preview);
        body.replaceChildren(tpl.content.cloneNode(true));
        title.textContent = btn.dataset.title;
        dl.href = btn.dataset.file;
        dl.setAttribute('download', '');
        dialog.showModal();
      });
    });
    dialog.querySelector('.close').addEventListener('click', () => dialog.close());
    dialog.addEventListener('click', e => { if (e.target === dialog) dialog.close(); });
  }
})();
