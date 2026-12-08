// Autoevaluaciones. Las respuestas se quedan en el navegador: no se envían ni se guardan.
(function () {
  'use strict';

  const B = 'biblioteca/';
  const QUIZZES = {
    gobernanza: {
      title: 'Gobernanza interna',
      intro: 'Revisa si tu empresa tiene reglas, responsables y canales para prevenir faltas éticas.',
      questions: [
        ['¿Tienen un Código de Ética y Conducta por escrito, conocido por todo el personal?', 'Debe cubrir trato digno, integridad, respeto a la ley y cuidado ambiental.', 'Redacta un código breve y haz que cada colaborador firme que lo recibió.', B + 'gobernanza-interna.html'],
        ['¿Hay una persona o comité responsable de ética y cumplimiento?', 'En una pyme puede ser el dueño con apoyo de RH o un asesor externo.', 'Nombra un responsable de cumplimiento con acceso directo a la dirección.', B + 'gobernanza-interna.html'],
        ['¿Existe un canal de denuncia confidencial, con la opción de reportar de forma anónima?', 'Buzón, correo o formulario. La NOM-035 pide un mecanismo para quejas de violencia laboral.', 'Habilita un buzón o correo confidencial y comunica la política de cero represalias.', B + 'gobernanza-interna.html'],
        ['¿Tienen una política contra sobornos y para el trato con funcionarios públicos?', 'El Art. 25 de la LGRA describe los elementos de una política de integridad.', 'Escribe una política anticorrupción con reglas sobre pagos, regalos y trámites.', B + 'base-legal.html'],
        ['¿Las personas declaran sus conflictos de interés (familiares, socios, proveedores)?', '', 'Pide una declaración anual de conflictos de interés a quienes compran, contratan o aprueban pagos.', B + 'gobernanza-interna.html'],
        ['¿Hay topes y reglas claras para regalos y atenciones a clientes o proveedores?', '', 'Fija un monto máximo y una regla de registro para regalos dados o recibidos.', B + 'gobernanza-interna.html'],
        ['¿La misma persona no puede autorizar una compra, recibir la mercancía y liberar el pago?', 'A esto se le llama segregación de funciones.', 'Separa la autorización, la recepción y el pago entre al menos dos personas.', B + 'gobernanza-interna.html'],
        ['¿Tienen un protocolo contra el acoso laboral y sexual?', '', 'Adopta un protocolo de prevención de violencia laboral con pasos para atender casos.', B + 'gobernanza-interna.html'],
        ['¿Capacitan al personal en el código al menos una vez al año y guardan evidencia?', 'Listas de asistencia, constancias o actas.', 'Programa una capacitación anual y conserva las listas firmadas: la evidencia es lo que cuenta en una auditoría.', B + 'gobernanza-interna.html']
      ]
    },
    seguridad: {
      title: 'Seguridad industrial (EHS)',
      intro: 'Revisa lo básico de seguridad, salud y medio ambiente en tu centro de trabajo.',
      questions: [
        ['¿Está integrada la Comisión de Seguridad e Higiene y hace recorridos de verificación?', 'NOM-019-STPS.', 'Integra la comisión, programa sus recorridos y guarda las actas.', B + 'base-legal.html'],
        ['¿Tienen identificados los peligros y riesgos de cada puesto o área?', 'Un análisis de riesgos por puesto o un mapa de riesgos.', 'Haz un recorrido por áreas y anota peligros, controles y responsables.', B + 'estandares-operativos-ehs.html'],
        ['¿Usan permisos de trabajo para alturas, corte y soldadura u otros trabajos peligrosos?', '', 'Empieza a usar los permisos de trabajo de la sección Formatos antes de cada tarea peligrosa.', 'formatos.html'],
        ['¿Tienen un inventario de químicos con la hoja de datos de seguridad de cada producto?', 'La hoja la entrega el fabricante o proveedor.', 'Descarga el inventario de químicos y pide a tus proveedores las hojas de datos de seguridad.', 'formatos.html'],
        ['¿Los extintores, salidas y rutas de evacuación están señalizados, vigentes y despejados?', 'NOM-002-STPS. Un extintor bloqueado es un hallazgo grave en auditorías de clientes.', 'Haz una inspección mensual con la lista de verificación y corrige lo bloqueado de inmediato.', 'formatos.html'],
        ['¿Entregan y reponen el equipo de protección personal según el riesgo?', '', 'Define el equipo por puesto y registra su entrega con firma.', B + 'estandares-operativos-ehs.html'],
        ['¿Investigan los accidentes y casi accidentes para encontrar la causa raíz?', 'Y avisan a la autoridad cuando corresponde (SIAAT de la STPS).', 'Registra cada incidente, analiza la causa raíz y da seguimiento a las acciones correctivas.', B + 'fuentes-de-informacion.html'],
        ['¿Aplicaron la NOM-035 (factores de riesgo psicosocial)?', 'Política, identificación de trabajadores expuestos y medidas de prevención.', 'Publica la política de prevención de riesgos psicosociales y aplica el cuestionario de la NOM-035.', B + 'base-legal.html'],
        ['¿Separan y entregan los residuos peligrosos a un gestor autorizado, con manifiesto?', 'LGPGIR y NOM-052-SEMARNAT.', 'Identifica tus residuos peligrosos y contrata un gestor autorizado que entregue manifiestos.', B + 'base-legal.html'],
        ['¿Miden su consumo de energía, agua y residuos?', '', 'Lleva la hoja de indicadores mensual: es el primer paso hacia ISO 14001 o un reporte ESG.', 'formatos.html']
      ]
    },
    clientes: {
      title: 'Preparación para clientes y auditorías',
      intro: 'Revisa si estás listo para una auditoría social de un cliente (RBA, SMETA, EcoVadis).',
      questions: [
        ['¿Las horas extra están dentro del límite legal y se pagan correctamente?', 'Exceder horas es uno de los hallazgos más comunes en México.', 'Revisa los registros de asistencia y corrige turnos que excedan el límite.', B + 'estandares-de-cadena-de-suministro.html'],
        ['¿Nadie cobra cuotas de reclutamiento a los trabajadores?', 'Ni la empresa ni las agencias.', 'Pide a tus agencias una carta de que no cobran cuotas al trabajador.', B + 'estandares-de-cadena-de-suministro.html'],
        ['¿La empresa nunca retiene documentos originales (INE, actas, pasaportes)?', '', 'Conserva solo copias y devuelve cualquier original.', B + 'estandares-de-cadena-de-suministro.html'],
        ['¿Los servicios subcontratados (limpieza, vigilancia, comedor) cuentan con REPSE vigente?', '', 'Solicita el registro REPSE y los comprobantes de pago de seguridad social de tus contratistas.', B + 'estandares-de-cadena-de-suministro.html'],
        ['¿Tienen un código de conducta para proveedores?', '', 'Comparte un código de conducta para proveedores y pide su firma.', B + 'gobernanza-interna.html'],
        ['¿Tienen organizada la evidencia (políticas, permisos, capacitaciones) en un solo lugar?', '', 'Usa la lista de evidencias de la sección Formatos para preparar la carpeta de auditoría.', 'formatos.html'],
        ['¿Saben qué estándar o plataforma usan sus clientes principales?', 'RBA, SMETA, EcoVadis, NQC u otro.', 'Pregunta a tus clientes qué evaluación exigen y con qué plazo.', B + 'estandares-de-cadena-de-suministro.html'],
        ['¿Tienen permisos y licencias ambientales vigentes?', '', 'Haz una lista de permisos con su fecha de vencimiento y un responsable de renovarlos.', B + 'base-legal.html']
      ]
    }
  };

  const OPTS = [['si', 'Sí', 2], ['parcial', 'En parte', 1], ['no', 'No', 0]];
  const root = document.getElementById('quiz-root');
  const tabs = document.getElementById('quiz-tabs');
  if (!root || !tabs) return;

  function esc(s) { const d = document.createElement('div'); d.textContent = s; return d.innerHTML; }

  function render(key) {
    const q = QUIZZES[key];
    tabs.querySelectorAll('button').forEach(b => b.setAttribute('aria-selected', String(b.dataset.quiz === key)));
    let h = `<h2>${esc(q.title)}</h2><p class="muted">${esc(q.intro)}</p><form class="quiz" id="quiz-form">`;
    q.questions.forEach((item, i) => {
      h += `<fieldset><legend>${i + 1}. ${esc(item[0])}</legend>`;
      if (item[1]) h += `<p class="help">${esc(item[1])}</p>`;
      h += '<div class="opts">';
      OPTS.forEach(o => { h += `<label><input type="radio" name="q${i}" value="${o[2]}" required> ${o[1]}</label>`; });
      h += '</div></fieldset>';
    });
    h += `<div class="actions"><button type="submit">Ver resultado</button><button type="reset" class="secondary">Borrar respuestas</button></div></form><div id="quiz-result" aria-live="polite"></div>`;
    root.innerHTML = h;

    const form = document.getElementById('quiz-form');
    const res = document.getElementById('quiz-result');
    form.addEventListener('reset', () => { res.innerHTML = ''; });
    form.addEventListener('submit', e => {
      e.preventDefault();
      let score = 0; const gaps = [];
      q.questions.forEach((item, i) => {
        const v = Number(form.querySelector(`input[name=q${i}]:checked`).value);
        score += v;
        if (v < 2) gaps.push({ v, rec: item[2], link: item[3] });
      });
      const max = q.questions.length * 2;
      const pct = Math.round(score / max * 100);
      let level, msg;
      if (pct >= 80) { level = 'Avanzado'; msg = 'Tienes una base sólida. Enfócate en conservar la evidencia y en la mejora continua.'; }
      else if (pct >= 50) { level = 'En desarrollo'; msg = 'Tienes elementos importantes, pero hay huecos que un cliente o una autoridad podría detectar.'; }
      else { level = 'Inicial'; msg = 'Conviene empezar por lo básico. Atiende primero los puntos marcados con "No".'; }
      gaps.sort((a, b) => a.v - b.v);
      let r = `<div class="result"><span class="eyebrow">Resultado</span><h3>${pct}% · ${level}</h3>`;
      r += `<div class="meter" role="img" aria-label="${pct} por ciento"><span style="width:${pct}%"></span></div><p>${msg}</p>`;
      if (gaps.length) {
        r += '<h4>Próximos pasos</h4><ul>';
        gaps.forEach(g => { r += `<li><strong>${g.v === 0 ? 'Prioridad' : 'Mejorar'}:</strong> ${esc(g.rec)} <a href="${g.link}">Ver guía</a></li>`; });
        r += '</ul>';
      }
      r += '<p class="small muted">Este resultado es orientativo y no sustituye una auditoría ni asesoría legal.</p>';
      r += '<div class="actions no-print"><button type="button" class="secondary" id="print-result">Imprimir o guardar en PDF</button></div></div>';
      res.innerHTML = r;
      document.getElementById('print-result').addEventListener('click', () => window.print());
      res.scrollIntoView({ behavior: 'smooth', block: 'start' });
    });
  }

  tabs.addEventListener('click', e => {
    const b = e.target.closest('button[data-quiz]');
    if (b) { render(b.dataset.quiz); history.replaceState(null, '', '#' + b.dataset.quiz); }
  });
  const start = location.hash.slice(1);
  render(QUIZZES[start] ? start : 'gobernanza');
})();
