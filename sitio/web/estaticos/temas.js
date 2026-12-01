// «Elige un tema»: una tarjeta por tema, en el orden de temas.json (vía /api/sesion).
// Los temas con grupo «claude» van aparte, en «Lecciones de Claude» (una por fase).
import { cargarSesion, iniciarCuenta, el, t, loc, soloEs, BASE } from '/estaticos/comun.js';

iniciarCuenta();
document.getElementById('ir-esfera').href = `${BASE}/esfera`;
const sesion = await cargarSesion();
document.title = `chomsky-godel · ${t('Temas')}`;
const lista = document.getElementById('temas');
const lecciones = document.getElementById('lecciones');

for (const tema of sesion.temas) {
  const deClaude = tema.grupo === 'claude';
  const versiones = tema.pestanas
    .map((p) => `${loc(p, 'etiqueta')} ${p.version}${p.aviso ? `, ${loc(p, 'aviso').toLowerCase()}` : ''}${soloEs(p) ? ` (${t('Solo en español')})` : ''}`)
    .join(' · ');
  (deClaude ? lecciones : lista).append(el('li', {},
    el('a', { clase: deClaude ? 'tema-tarjeta leccion-tarjeta' : 'tema-tarjeta', href: `${BASE}/t/${encodeURIComponent(tema.id)}` },
      el('span', { clase: 'tema-corto', texto: loc(tema, 'corto') }),
      el('span', { clase: 'tema-nombre', texto: loc(tema, 'nombre') }),
      el('span', { clase: 'tema-versiones', texto: versiones || t('Sin contenido aún') }))));
}
document.getElementById('bloque-lecciones').hidden = !lecciones.children.length;
