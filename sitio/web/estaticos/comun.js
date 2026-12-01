// Lo que comparten «Elige un tema» y la página de tema: sesión, salir y cambiar contraseña.
// Todo texto que viene del servidor se pone con textContent.
// Idiomas (P-36): español en /…, inglés en /en/…, con login o sin él.
// Museo (P-34): bajo /m/<clave>/ es la versión de solo lectura, sin cuenta ni anotaciones;
// bajo /m/<clave>/en/ la misma en inglés (P-35).

const enMuseo = location.pathname.match(/^\/m\/([^/]+)(\/en)?(?=\/|$)/);
const enIngles = !enMuseo && /^\/en(?=\/|$)/.test(location.pathname);
export const MUSEO = Boolean(enMuseo);
export const IDIOMA = (enMuseo ? enMuseo[2] : enIngles) ? 'en' : 'es';
export const BASE = enMuseo ? enMuseo[0] : (enIngles ? '/en' : '');
export const INICIO = MUSEO ? `${BASE}/temas` : (BASE || '/');
export const LOGIN = `${BASE}/login`;
export const LOCALE = IDIOMA === 'en' ? 'en-US' : 'es-MX';

// Textos fijos del sitio en inglés, por su texto en español (también los mensajes del servidor).
const EN = {
  'Elige un tema': 'Choose a topic',
  'Lecciones de Claude': 'Lessons by Claude',
  '‹ Temas': '‹ Topics',
  Temas: 'Topics',
  Tema: 'Topic',
  'Contenido del tema': 'Topic content',
  'Este tema todavía no tiene contenido.': 'This topic has no content yet.',
  'Sin contenido aún': 'No content yet',
  'Solo en español': 'Spanish only',
  'CLIC EN LA ESFERA PARA ENTRAR': 'CLICK THE SPHERE TO ENTER',
  'ARRASTRAR: MIRAR · SCROLL: AVANZAR': 'DRAG: LOOK · SCROLL: MOVE',
  'ARRASTRAR: MIRAR · FLECHAS Y + −: MOVER': 'DRAG: LOOK · ARROWS AND + −: MOVE',
  'Volver al centro': 'Back to center',
  Entrar: 'Enter',
  Cuenta: 'Account',
  'Cargando…': 'Loading…',
  // cuenta y entrada
  'Iniciar sesión': 'Sign in',
  'Ver la esfera': 'View the sphere',
  'Acercar': 'Zoom in',
  'Alejar': 'Zoom out',
  Usuario: 'Username',
  Contraseña: 'Password',
  Volver: 'Back',
  'Cambiar contraseña': 'Change password',
  Salir: 'Sign out',
  'Contraseña actual': 'Current password',
  'Contraseña nueva': 'New password',
  'Repítela': 'Repeat it',
  Cambiar: 'Change',
  Cancelar: 'Cancel',
  'Crear contraseña': 'Create password',
  'Crea tu contraseña': 'Create your password',
  'Crear y entrar': 'Create and enter',
  '12 caracteres o más, con mayúscula, minúscula, número y símbolo.':
    '12 characters or more, with an uppercase letter, a lowercase letter, a number and a symbol.',
  '12 caracteres o más, con mayúscula, minúscula, número y símbolo. Se cerrarán tus otras sesiones.':
    '12 characters or more, with an uppercase letter, a lowercase letter, a number and a symbol. Your other sessions will be closed.',
  'Escribe tu correo y tu contraseña.': 'Enter your email and your password.',
  'No se pudo iniciar sesión.': 'Could not sign in.',
  'Sin conexión con el servidor. Intenta de nuevo.': 'No connection to the server. Try again.',
  'Las contraseñas no coinciden.': 'The passwords do not match.',
  'Las contraseñas nuevas no coinciden.': 'The new passwords do not match.',
  'Listo. Tu contraseña cambió.': 'Done. Your password was changed.',
  'No se pudo cambiar.': 'Could not change it.',
  'No se pudo crear la contraseña.': 'Could not create the password.',
  // mensajes del servidor
  'Usuario o contraseña incorrectos.': 'Wrong username or password.',
  'Demasiados intentos. Espera 15 minutos.': 'Too many attempts. Wait 15 minutes.',
  'Este enlace ya se usó o venció.': 'This link was already used or has expired.',
  'Sin sesión.': 'Not signed in.',
  'La contraseña no cumple la regla.': 'The password does not meet the rule.',
  'La contraseña actual no es correcta.': 'The current password is not correct.',
  'Origen no permitido.': 'Origin not allowed.',
  'Debe tener 12 caracteres o más.': 'It must have 12 characters or more.',
  'Debe tener una mayúscula.': 'It must have an uppercase letter.',
  'Debe tener una minúscula.': 'It must have a lowercase letter.',
  'Debe tener un número.': 'It must have a number.',
  'Debe tener un símbolo.': 'It must have a symbol.',
  // anotaciones
  Anotaciones: 'Notes',
  'Todas las anotaciones': 'All notes',
  'Bajar todas': 'Download all',
  'Cerrar anotaciones': 'Close notes',
  Listo: 'Done',
  Editar: 'Edit',
  'Sin guardar': 'Not saved',
  'Guardando…': 'Saving…',
  'No guardado: sesión terminada': 'Not saved: session ended',
  'No se guardó; reintentando…': 'Not saved; retrying…',
  'Tu sesión terminó y esto no se guardó. Copia tu texto, vuelve a entrar y pégalo aquí.':
    'Your session ended and this was not saved. Copy your text, sign in again and paste it here.',
};

export const t = (texto) => (IDIOMA === 'en' && EN[texto]) || texto;
/** Para textos con partes variables: el de español o el de inglés. */
export const dos = (es, en) => (IDIOMA === 'en' ? en : es);
/** Un campo de un tema, pestaña o sección en el idioma de la página (bloque «en» de temas.json). */
export const loc = (obj, campo) => (IDIOMA === 'en' && obj.en?.[campo]) || obj[campo];
/** La pestaña no tiene .en.html: en inglés se sirve la de español. */
export const soloEs = (p) => Boolean(p.solo_es) || (IDIOMA === 'en' && !MUSEO && !p.en?.sha256);

/** Traduce los elementos marcados con data-i18n (y su title) y pone el lang de la página. */
export function traducirPagina() {
  if (IDIOMA !== 'en') return;
  document.documentElement.lang = 'en';
  for (const nodo of document.querySelectorAll('[data-i18n]')) {
    nodo.textContent = t(nodo.textContent.trim());
    if (nodo.title) nodo.title = t(nodo.title);
  }
  for (const nodo of document.querySelectorAll('[aria-label]')) nodo.setAttribute('aria-label', t(nodo.getAttribute('aria-label')));
  for (const nodo of document.querySelectorAll('[title]:not([data-i18n])')) nodo.title = t(nodo.title);
}

const CLAVE_IDIOMA = 'idioma';
const CLAVE_VIEJA = 'museo-idioma';  // la del museo antes de P-36

/** Enlace al mismo lugar en el otro idioma; recuerda la elección en este navegador. */
export function enlaceIdioma(clase = 'boton boton-texto idioma') {
  const otro = IDIOMA === 'en' ? 'es' : 'en';
  const raiz = BASE.replace(/\/en$/, '');
  let resto = location.pathname.slice(BASE.length);
  if (resto === '/') resto = '';
  const ruta = `${raiz}${otro === 'en' ? '/en' : ''}${resto}` || '/';
  // En la barra del teléfono se ve solo «EN» / «ES» (CSS: .solo-ancho / .solo-angosto).
  const a = el('a', {
    clase, id: 'idioma', lang: otro, hreflang: otro, href: `${ruta}${location.hash}`,
    'aria-label': otro === 'en' ? 'English' : 'Español',
  },
  el('span', { clase: 'solo-ancho', texto: otro === 'en' ? 'English' : 'Español' }),
  el('span', { clase: 'solo-angosto', texto: otro.toUpperCase(), 'aria-hidden': 'true' }));
  a.addEventListener('click', () => {
    try { localStorage.setItem(CLAVE_IDIOMA, otro); } catch { /* sin almacenamiento: no pasa nada */ }
  });
  return a;
}

/** En la entrada en español (museo o login), lleva al inglés si este navegador lo eligió antes. */
export function idiomaRecordado() {
  if (IDIOMA === 'en' || location.pathname !== (MUSEO ? BASE : LOGIN)) return false;
  let pedido = null;
  try { pedido = localStorage.getItem(CLAVE_IDIOMA) ?? localStorage.getItem(CLAVE_VIEJA); } catch { /* nada */ }
  if (pedido !== 'en') return false;
  location.replace(MUSEO ? `${BASE}/en` : '/en/login');
  return true;
}

export async function api(ruta, opciones = {}) {
  const r = await fetch(ruta, {
    ...opciones,
    headers: { 'Content-Type': 'application/json', ...(opciones.headers || {}) },
  });
  if (r.status === 401 && !opciones.permitir401) {
    location.replace(LOGIN);
    throw new Error('sin sesión');
  }
  return r;
}

export function el(etiqueta, props = {}, ...hijos) {
  const nodo = document.createElement(etiqueta);
  for (const [k, v] of Object.entries(props)) {
    if (k === 'texto') nodo.textContent = v;
    else if (k === 'clase') nodo.className = v;
    else if (k.startsWith('on')) nodo.addEventListener(k.slice(2), v);
    else nodo.setAttribute(k, v);
  }
  for (const h of hijos) if (h) nodo.append(h);
  return nodo;
}

export async function cargarSesion() {
  if (MUSEO) {
    const r = await fetch(`${BASE}/api/temas`);
    if (!r.ok) { location.replace(BASE); throw new Error('museo cerrado'); }
    return { correo: '', rol: 'lector', temas: (await r.json()).temas };
  }
  const r = await api('/api/sesion');
  const sesion = await r.json();
  document.getElementById('cuenta-correo').textContent = sesion.correo;
  return sesion;
}

async function salir() {
  try {
    await fetch('/api/logout', { method: 'POST' });
  } finally {
    location.replace(LOGIN);
  }
}

function dialogoContrasena() {
  const mensaje = el('p', { clase: 'mensaje', role: 'alert' });
  const campo = (id, texto, auto) => {
    const input = el('input', { id, type: 'password', autocomplete: auto, required: '', maxlength: '256' });
    return [el('label', { clase: 'campo' }, el('span', { texto }), input), input];
  };
  const [lActual, actual] = campo('cc-actual', t('Contraseña actual'), 'current-password');
  const [lNueva, nueva] = campo('cc-nueva', t('Contraseña nueva'), 'new-password');
  const [lRepetir, repetir] = campo('cc-repetir', t('Repítela'), 'new-password');
  const enviar = el('button', { type: 'submit', clase: 'boton boton-principal', texto: t('Cambiar') });
  const dialogo = el('dialog', { clase: 'tarjeta', 'aria-labelledby': 'cc-titulo' });
  const form = el('form', { novalidate: '' },
    el('h2', { id: 'cc-titulo', texto: t('Cambiar contraseña') }),
    lActual, lNueva, lRepetir,
    el('p', { clase: 'regla', texto: t('12 caracteres o más, con mayúscula, minúscula, número y símbolo. Se cerrarán tus otras sesiones.') }),
    mensaje,
    el('div', { clase: 'acciones' },
      el('button', { type: 'button', clase: 'boton boton-texto', texto: t('Cancelar'), onclick: () => dialogo.close() }),
      enviar));
  dialogo.append(form);
  document.body.append(dialogo);

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    mensaje.className = 'mensaje';
    if (nueva.value !== repetir.value) { mensaje.textContent = t('Las contraseñas nuevas no coinciden.'); return; }
    enviar.disabled = true;
    try {
      const r = await api('/api/contrasena', {
        method: 'POST', body: JSON.stringify({ actual: actual.value, nueva: nueva.value }),
      });
      const datos = await r.json().catch(() => ({}));
      if (r.ok) {
        mensaje.className = 'mensaje ok';
        mensaje.textContent = t('Listo. Tu contraseña cambió.');
        form.reset();
        setTimeout(() => dialogo.close(), 1200);
      } else {
        mensaje.textContent = mensajeServidor(datos, 'No se pudo cambiar.');
      }
    } finally {
      enviar.disabled = false;
    }
  });

  return () => {
    form.reset();
    mensaje.textContent = '';
    dialogo.showModal();
    actual.focus();
  };
}

/** El texto de error que mandó el servidor, en el idioma de la página. */
export function mensajeServidor(datos, respaldo) {
  const errores = (datos.errores || []).map(t).join(' ');
  return errores || (typeof datos.detalle === 'string' ? t(datos.detalle) : '') || t(respaldo);
}

export function iniciarCuenta() {
  document.querySelectorAll('a.marca, a.volver').forEach((a) => { a.href = INICIO; });
  traducirPagina();
  if (MUSEO) {
    document.querySelector('.cuenta')?.replaceChildren(enlaceIdioma());
    return;
  }
  document.querySelector('.cuenta')?.prepend(enlaceIdioma());
  const abrir = dialogoContrasena();
  // En teléfono, «Cambiar contraseña» y «Salir» van en un menú «⋯» (en escritorio se ven siempre).
  const cuenta = document.querySelector('.cuenta');
  const menu = document.getElementById('cuenta-menu');
  const cerrarMenu = () => { cuenta.classList.remove('abierta'); menu.setAttribute('aria-expanded', 'false'); };
  menu.addEventListener('click', (e) => {
    e.stopPropagation();
    menu.setAttribute('aria-expanded', String(cuenta.classList.toggle('abierta')));
  });
  document.addEventListener('click', (e) => { if (!cuenta.contains(e.target)) cerrarMenu(); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') cerrarMenu(); });
  // Un toque dentro de la lección (iframe) no llega como clic aquí: la página de tema avisa con este evento.
  addEventListener('blur', cerrarMenu);
  document.addEventListener('toque-contenido', cerrarMenu);
  document.getElementById('cuenta-contrasena').addEventListener('click', () => { cerrarMenu(); abrir(); });
  document.getElementById('cuenta-salir').addEventListener('click', salir);
}
