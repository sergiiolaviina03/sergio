/* VET MEDICAL MASTER — plataforma de estudio local (sin servidor, sin dependencias).
   Datos: window.VMM_DATA (generado por tools/build_web.py). Progreso: localStorage. */
(function () {
'use strict';
const D = window.VMM_DATA;
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const main = $('#main');
if (!D) { main.innerHTML = '<div class="card">No se encontraron los datos (<code>datos/data.js</code>). Ejecuta <code>python3 tools/build_all.py</code>.</div>'; return; }

/* ---------------- índices ---------------- */
const TOPICS = D.topics;                       // [{id,title,block,...}]
const T = Object.fromEntries(TOPICS.map(t => [t.id, t]));
const BLOCKS = D.temario.bloques;
const BLOCK_NAME = { D: 'I · Digestivo monogástricos', R: 'II · Digestivo grandes animales', P: 'III · Respiratorio', C: 'IV · Cardiovascular' };
const examBlock = tid => (T[tid] && (T[tid].block === 'E' ? 'R' : T[tid].block)) || '?';
const Q = {}; TOPICS.forEach(t => (t.questions || []).forEach(q => { q.topic = t.id; Q[q.id] = q; }));
const ALLQ = Object.values(Q);
const FC = {}; TOPICS.forEach(t => (t.flashcards || []).forEach(f => { f.topic = t.id; FC[f.id] = f; }));
const CASES = {}; TOPICS.forEach(t => (t.cases || []).forEach(c => { c.topic = t.id; CASES[c.id] = c; }));
const H = D.historical || [];
const SIMS = D.simulacros || [];

/* ---------------- estado persistente ---------------- */
const KEY = 'vmm_state_v1';
const fresh = () => ({ v: 1, topics: {}, answers: {}, attempts: [], flash: {}, recent: [], flags: {}, settings: { penalty: 0.5, theme: null }, caseDone: {} });
let S; try { S = Object.assign(fresh(), JSON.parse(localStorage.getItem(KEY) || '{}')); } catch (e) { S = fresh(); }
const save = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { console.warn(e); } };
const topicState = id => (S.topics[id] = S.topics[id] || { status: 'pend', visits: 0, last: 0 });
function recent(type, id, title) { S.recent = [{ type, id, title, t: Date.now() }, ...S.recent.filter(r => !(r.type === type && r.id === id))].slice(0, 12); save(); }
function logAnswer(qid, chosen, ok, silent) { (S.answers[qid] = S.answers[qid] || []).push({ t: Date.now(), c: chosen, ok }); gain(ok ? 10 : 2, silent ? null : (ok ? '✔ +10 XP' : '+2 XP · ¡de los errores se aprende!'), 'q'); }

/* ---------------- motivación: XP, racha, nivel, logros ---------------- */
const today = () => new Date().toISOString().slice(0, 10);
S.xp = S.xp || 0; S.days = S.days || {}; S.goal = S.goal || 30; S.badges = S.badges || {};
const LEVELS = [[0, 'Estudiante de 5º'], [300, 'Alumno interno'], [900, 'Interno de clínica'], [2000, 'Residente junior'], [3500, 'Residente senior'], [5500, 'Clínico de referencia'], [8000, 'Diplomado ECVIM'], [12000, 'Leyenda de Médica']];
function levelInfo(xp = S.xp) { let i = 0; while (i + 1 < LEVELS.length && xp >= LEVELS[i + 1][0]) i++; const a = LEVELS[i][0], b = (LEVELS[i + 1] || [a + 1])[0]; return { n: i + 1, name: LEVELS[i][1], next: LEVELS[i + 1] ? LEVELS[i + 1][1] : null, p: LEVELS[i + 1] ? Math.round(100 * (xp - a) / (b - a)) : 100, toNext: Math.max(0, b - xp) }; }
function streak() { let n = 0; const d = new Date(); if (!S.days[today()]) d.setDate(d.getDate() - 1); while (S.days[d.toISOString().slice(0, 10)]) { n++; d.setDate(d.getDate() - 1); } return n; }
const todayCount = () => (S.days[today()] || {}).q || 0;
function toast(msg) { if (!msg) return; let el = $('#toast'); if (!el) { el = document.createElement('div'); el.id = 'toast'; el.className = 'toast'; document.body.appendChild(el); } el.textContent = msg; el.classList.add('on'); clearTimeout(el._t); el._t = setTimeout(() => el.classList.remove('on'), 1600); }
function confetti() {
  const c = document.createElement('canvas'); c.className = 'confetti'; c.width = innerWidth; c.height = innerHeight; document.body.appendChild(c); const x = c.getContext('2d');
  const cols = ['#5B4BFF', '#00B3A4', '#F59E0B', '#E0344B', '#16A34A', '#8E5CFF']; const ps = Array.from({ length: 140 }, () => ({ x: innerWidth / 2, y: innerHeight / 3, vx: (Math.random() - .5) * 14, vy: Math.random() * -12 - 3, r: Math.random() * 6 + 3, c: cols[Math.random() * 6 | 0], a: Math.random() * 6 }));
  let f = 0; (function tick() { x.clearRect(0, 0, c.width, c.height); ps.forEach(p => { p.x += p.vx; p.y += p.vy; p.vy += .35; p.a += .2; x.fillStyle = p.c; x.save(); x.translate(p.x, p.y); x.rotate(p.a); x.fillRect(-p.r, -p.r / 2, p.r * 2, p.r); x.restore(); }); if (++f < 120) requestAnimationFrame(tick); else c.remove(); })();
}
const BADGES = [
  ['first', '🐣', 'Primer paso', 'Responde tu primera pregunta', () => Object.keys(S.answers).length >= 1],
  ['q50', '🎯', 'Calentando', '50 preguntas respondidas', () => Object.keys(S.answers).length >= 50],
  ['q200', '🔥', 'Imparable', '200 preguntas respondidas', () => Object.keys(S.answers).length >= 200],
  ['q500', '🧠', 'Banco devorado', '500 preguntas respondidas', () => Object.keys(S.answers).length >= 500],
  ['goal', '✅', 'Objetivo diario', 'Cumple el objetivo de un día', () => Object.values(S.days).some(d => d.q >= S.goal)],
  ['s3', '📆', 'Racha de 3', '3 días seguidos estudiando', () => streak() >= 3],
  ['s7', '🏃', 'Semana perfecta', '7 días seguidos', () => streak() >= 7],
  ['fc100', '🃏', 'Memoria de elefante', '100 repasos de flashcards', () => Object.values(S.days).reduce((s, d) => s + (d.f || 0), 0) >= 100],
  ['case', '🩺', 'Clínico', 'Completa un caso clínico', () => Object.keys(S.caseDone).length >= 1],
  ['case5', '🏥', 'Jefe de planta', '5 casos clínicos', () => Object.keys(S.caseDone).length >= 5],
  ['sim', '📝', 'Simulacro superado', 'Aprueba un examen o simulacro', () => S.attempts.some(a => a.blocksPass && a.score / a.max >= .5)],
  ['dom1', '🥇', 'Tema dominado', 'Domina tu primer tema', () => TOPICS.some(t => topicStatus(t.id) === 'dom')],
  ['domS', '👑', 'Rey de la S', 'Domina todos los temas S', () => TOPICS.filter(t => t.tier === 'S').every(t => topicStatus(t.id) === 'dom')],
  ['lvl5', '🎓', 'Residente senior', 'Alcanza el nivel 5', () => levelInfo().n >= 5],
];
function gain(xp, msg, kind) {
  const d = (S.days[today()] = S.days[today()] || {}); if (kind) d[kind] = (d[kind] || 0) + 1;
  const before = levelInfo().n; S.xp += xp; save(); toast(msg);
  if (kind === 'q' && d.q === S.goal) { toast('🎉 ¡Objetivo diario cumplido!'); confetti(); }
  if (levelInfo().n > before) { setTimeout(() => { toast(`🎓 ¡Nivel ${levelInfo().n}: ${levelInfo().name}!`); confetti(); }, 900); }
  BADGES.forEach(([id, e, n, , test]) => { if (!S.badges[id]) { let ok = false; try { ok = test(); } catch (er) {} if (ok) { S.badges[id] = Date.now(); save(); setTimeout(() => toast(`${e} Logro desbloqueado: ${n}`), 1700); } } });
  updateChip();
}
function updateChip() { const el = $('#xpChip'); if (el) el.innerHTML = `<span class="fire">🔥</span>${streak()}<span class="lbl"> días</span> · ⭐ ${S.xp}<span class="lbl"> XP</span>`; }
const QUOTES = ['Cada pregunta fallada hoy es una que aciertas el día del examen.', 'No hace falta saberlo todo: hace falta saber lo que cae. Y eso ya lo tienes priorizado.', 'Entender el porqué vale más que memorizar diez listas.', '20 minutos al día ganan a 5 horas la víspera.', 'Los bloques se aprueban por separado: ninguno se queda atrás.', 'Hoy un tema, mañana otro. Así se domina Médica.', 'Si te cuesta, vas por buen camino: así se fija la memoria.'];
const BLOCK_COLOR = { D: 'var(--bD)', R: 'var(--bR)', E: 'var(--bE)', P: 'var(--bP)', C: 'var(--bC)' };
const IMG = D.images || {}; IMG.hero = IMG.hero || IMG.block_D;
const coverCache = {};
function cover(t) { if (coverCache[t.id] != null) return coverCache[t.id]; const m = (t.html || '').match(/<svg[\s\S]*?<\/svg>/); return (coverCache[t.id] = m ? m[0].replace(/<marker[\s\S]*?<\/marker>/g, '') : ''); }
function topicCard(t) {
  const s = topicStatus(t.id), q = topicQStats(t.id), p = pct(q.ok, q.total);
  return `<a class="tcard" href="#/tema/${t.id}" style="--bc:${BLOCK_COLOR[t.block] || 'var(--brand)'}"><div class="cover">${cover(t)}<span class="tid">${t.id}</span>${tierBadge(t.tier)}</div>
  <div class="b"><div class="tt">${esc(t.title)}</div><div class="bar"><i style="width:${p}%"></i></div><div class="meta"><span>${q.done}/${q.total} preguntas · ${p}% aciertos</span><span class="status ${s}">${STATUS_LABEL[s]}</span></div></div></a>`;
}

/* ---------------- tema claro/oscuro ---------------- */
const applyTheme = th => { document.documentElement.dataset.theme = th; };
applyTheme(S.settings.theme || (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light'));
$('#themeBtn').onclick = () => { S.settings.theme = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark'; applyTheme(S.settings.theme); save(); };
$('#menuBtn').onclick = () => $('#sidebar').classList.toggle('open');

/* ---------------- utilidades ---------------- */
const shuffle = a => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const pct = (a, b) => b ? Math.round(100 * a / b) : 0;
const fmtDate = t => new Date(t).toLocaleString('es-ES', { dateStyle: 'short', timeStyle: 'short' });
const tierBadge = t => t ? `<span class="tier ${esc(t)}" title="Prioridad ${esc(t)}">${esc(t)}</span>` : '';
const LET = 'ABCDEFGH';
function qStats(qid) { const a = S.answers[qid] || []; return { n: a.length, wrong: a.filter(x => !x.ok).length, last: a[a.length - 1] }; }
function topicQStats(tid) {
  const qs = (T[tid].questions || []); let done = 0, ok = 0, wrong = 0;
  qs.forEach(q => { const a = S.answers[q.id]; if (a && a.length) { done++; if (a[a.length - 1].ok) ok++; else wrong++; } });
  return { total: qs.length, done, ok, wrong };
}
function topicStatus(tid) {
  const st = topicState(tid); const s = topicQStats(tid);
  if (st.status === 'dom' || (s.total && s.done >= Math.min(20, s.total) && s.ok / Math.max(1, s.done) >= 0.85)) return 'dom';
  if (st.status === 'est' || st.visits > 0 || s.done > 0) return 'est';
  return 'pend';
}
const STATUS_LABEL = { pend: 'Pendiente', est: 'Estudiado', dom: 'Dominado' };

/* ---------------- router ---------------- */
const routes = [];
const route = (re, fn) => routes.push([re, fn]);
let cleanup = null;
function render() {
  if (cleanup) { try { cleanup(); } catch (e) {} cleanup = null; }
  const h = location.hash.slice(1) || '/';
  $('#sidebar').classList.remove('open');
  for (const [re, fn] of routes) { const m = h.match(re); if (m) { fn(...m.slice(1).map(decodeURIComponent)); break; } }
  const sec = h.split('/')[1] || 'dash';
  const navk = ({ tema: 'estudio', caso: 'casos', examrun: 'examen' }[sec.split('?')[0]] || sec.split('?')[0] || 'dash');
  $$('.sidebar a, .bottomnav a').forEach(a => a.classList.toggle('active', a.dataset.nav === navk));
  main.focus({ preventScroll: true });
}
window.addEventListener('hashchange', () => { render(); window.scrollTo(0, 0); });
setTimeout(updateChip, 0);

/* ================= PANEL ================= */
route(/^\/$/, () => {
  const st = TOPICS.map(t => topicStatus(t.id));
  const nDom = st.filter(x => x === 'dom').length, nEst = st.filter(x => x === 'est').length;
  const answered = Object.keys(S.answers).filter(k => Q[k]).length;
  const okN = Object.entries(S.answers).filter(([k, a]) => Q[k] && a[a.length - 1].ok).length;
  const sims = S.attempts.filter(a => a.max);
  const avg = sims.length ? (sims.reduce((x, a) => x + Math.max(0, a.score) / a.max * 10, 0) / sims.length).toFixed(1) : '—';
  const order = { S: 0, A: 1, B: 2, C: 3, D: 4 };
  const reco = TOPICS.filter(t => topicStatus(t.id) !== 'dom').sort((a, b) => (order[a.tier] ?? 5) - (order[b.tier] ?? 5) || topicQStats(b.id).wrong - topicQStats(a.id).wrong);
  const next = reco[0];
  const dueFC = Object.values(FC).filter(f => S.flash[f.id] && S.flash[f.id].due <= Date.now()).length;
  const newFC = Object.values(FC).filter(f => !S.flash[f.id]).length;
  const wrongN = Object.entries(S.answers).filter(([k, a]) => Q[k] && !a[a.length - 1].ok).length;
  const L = levelInfo(), tq = todayCount(), prog = pct(nDom + nEst * 0.5, TOPICS.length);
  const h = new Date().getHours(), hi = h < 7 ? 'Buenas noches' : h < 14 ? 'Buenos días' : h < 21 ? 'Buenas tardes' : 'Buenas noches';
  const quote = QUOTES[new Date().getDate() % QUOTES.length];
  const last = S.recent[0];
  const blocks = ['D', 'R', 'P', 'C'].map(b => { const ts = TOPICS.filter(t => examBlock(t.id) === b); const done = ts.reduce((x, t) => x + topicQStats(t.id).ok, 0), tot = ts.reduce((x, t) => x + topicQStats(t.id).total, 0); return { b, ts, p: pct(done, tot) }; });
  const bimg = { D: IMG.block_D, R: IMG.block_R, P: IMG.block_P, C: IMG.block_C };
  main.innerHTML = `
  <section class="hero ${IMG.hero ? 'has-img' : ''}" ${IMG.hero ? `style="--img:url('${IMG.hero}')"` : ''}>
    <h1>${hi} 👋</h1>
    <p><b>Clínica Médica Veterinaria II · USC</b> — ${prog}% de la asignatura en marcha. Nivel ${L.n}: <b>${esc(L.name)}</b>${L.next ? ` · te faltan ${L.toNext} XP para «${esc(L.next)}»` : ''}.</p>
    <p class="quote">«${esc(quote)}»</p>
    <div class="row">${next ? `<a class="btn big" href="#/tema/${next.id}">▶ Seguir con ${next.id}</a>` : ''}<a class="btn big ghost" href="#/examen">⏱ Test rápido</a>${last ? `<a class="btn ghost" href="${last.type === 'tema' ? '#/tema/' + last.id : last.type === 'caso' ? '#/caso/' + last.id : '#/' + last.type}">↩ ${esc(last.title.slice(0, 40))}</a>` : ''}</div>
  </section>
  <div class="stats">
    <div class="stat"><div class="ic" style="background:#FFF1E6">🔥</div><div><div class="v">${streak()} días</div><div class="l">Racha de estudio</div></div></div>
    <div class="stat"><div class="ic" style="background:#EEEBFF">⭐</div><div><div class="v">${S.xp} XP</div><div class="l">Nivel ${L.n} · ${esc(L.name)}</div><div class="bar" style="margin-top:6px;width:120px"><i style="width:${L.p}%"></i></div></div></div>
    <div class="stat"><div class="ic" style="background:#E6FBF4">🎯</div><div><div class="v">${answered}<small style="font-size:.55em;color:var(--text2)"> / ${ALLQ.length}</small></div><div class="l">Preguntas hechas · ${pct(okN, answered)}% aciertos</div></div></div>
    <div class="stat"><div class="ic" style="background:#E6F3FF">📝</div><div><div class="v">${avg}</div><div class="l">Nota media simulacros (${sims.length})</div></div></div>
  </div>
  <div class="grid g2">
    <div class="card"><h3>📋 Tu plan de hoy</h3>
      <div class="row" style="gap:18px;align-items:center;margin-bottom:12px"><div class="ring" style="--p:${Math.min(100, pct(tq, S.goal))}"><div><b>${tq}/${S.goal}</b><small>preguntas</small></div></div>
      <div><b>${tq >= S.goal ? '¡Objetivo cumplido! 🎉' : `Te faltan ${S.goal - tq} preguntas`}</b><p class="hint">Objetivo diario: <select id="goalSel">${[15, 30, 50, 80, 120].map(n => `<option ${n === S.goal ? 'selected' : ''}>${n}</option>`).join('')}</select> preguntas</p></div></div>
      <div class="plan">
        ${next ? `<a href="#/tema/${next.id}"><span class="ic">📖</span><span><div class="t">Estudia ${next.id} · ${esc(next.title.slice(0, 48))}</div><div class="d">Prioridad ${next.tier} · lo que más cae primero</div></span></a>` : ''}
        ${next ? `<a href="#/tema/${next.id}?tab=preguntas"><span class="ic">❓</span><span><div class="t">Test del tema ${next.id}</div><div class="d">${topicQStats(next.id).total} preguntas con explicación</div></span></a>` : ''}
        <a href="#/flashcards" class="${dueFC ? '' : 'done'}"><span class="ic">🃏</span><span><div class="t">${dueFC ? `${dueFC} flashcards para repasar` : 'Flashcards al día'}</div><div class="d">${newFC} nuevas disponibles · repetición espaciada</div></span></a>
        ${wrongN ? `<a href="#/errores"><span class="ic">🔁</span><span><div class="t">Recupera ${wrongN} fallos</div><div class="d">Lo que fallas es lo que más rinde repasar</div></span></a>` : ''}
        <a href="#/videos"><span class="ic">🎬</span><span><div class="t">Vídeo del tema</div><div class="d">Lo esencial en ~7 minutos, con subtítulos</div></span></a>
      </div></div>
    <div class="card"><h3>🏅 Logros</h3><div class="badges">${BADGES.slice(0, 8).map(([id, e, n, d]) => `<div class="badge ${S.badges[id] ? '' : 'locked'}"><div class="e">${e}</div><div class="n">${n}</div><div class="d">${d}</div></div>`).join('')}</div><p><a class="btn small" href="#/logros">Ver todos</a></p></div>
  </div>
  <h2 style="border:0;margin:8px 0 12px">Bloques del examen <span class="hint">· cada uno se aprueba por separado (≥ 50%)</span></h2>
  <div class="blocks">${blocks.map(x => `<a class="block-card" href="#/estudio?b=${x.b}" style="--bc:${BLOCK_COLOR[x.b]};${bimg[x.b] ? `--img:url('${bimg[x.b]}')` : ''}"><h3>${esc(BLOCK_NAME[x.b])}</h3><div class="m">${x.ts.length} temas · ${x.p}% de aciertos</div><div class="bar"><i style="width:${x.p}%"></i></div></a>`).join('')}</div>
  <h2 style="border:0;margin:8px 0 12px">Lo siguiente que más rinde</h2>
  <div class="tcards">${reco.slice(0, 6).map(topicCard).join('') || '<p class="empty">¡Todo dominado! 👑</p>'}</div>
  ${IMG._credits ? `<p class="credit" style="margin-top:20px">Fotos: ${IMG._credits}</p>` : ''}`;
  $('#goalSel').onchange = e => { S.goal = +e.target.value; save(); render(); };
});
function topicRow(t) {
  const s = topicStatus(t.id), q = topicQStats(t.id);
  return `<a class="topic-item" href="#/tema/${t.id}"><span class="tid">${t.id}</span>${tierBadge(t.tier)}<span class="tt">${esc(t.title)}</span>
  <span class="hint">${q.done}/${q.total} preg.</span><span class="status ${s}">${STATUS_LABEL[s]}</span></a>`;
}

/* ================= BIBLIOTECA ================= */
route(/^\/biblioteca$/, () => {
  main.innerHTML = `<h1 class="page">Biblioteca</h1>
  <div class="grid g3">
    ${[['#/biblioteca/temario', '📖 Temario completo', 'Apuntes por tema (3 niveles)'], ['#/biblioteca/resumenes', '⚡ Resúmenes', 'Nivel 1 · Supervivencia de cada tema'],
       ['#/biblioteca/atlas', '🖼 Atlas visual', 'Todas las ilustraciones y esquemas'], ['#/biblioteca/tablas', '⚖ Tablas comparativas', 'Con la pista para distinguirlas'],
       ['#/biblioteca/postits', '🟨 Post-its', 'Fichas de memoria < 1 min'], ['#/videos', '🎬 Vídeos', 'Explicaciones animadas'],
       ['#/glosario', '🔤 Glosario', 'Términos técnicos'], ['#/biblioteca/fuentes', '📚 Fuentes y referencias', 'Bibliografía y documentos'],
       ['#/biblioteca/pdf', '🖨 PDF descargables', 'Libro, atlas, repaso…']].map(([h, t, d]) => `<a class="card" style="text-decoration:none;color:inherit" href="${h}"><h3 style="margin:0">${t}</h3><p class="hint">${d}</p></a>`).join('')}
  </div>`;
});
route(/^\/biblioteca\/temario$/, () => {
  main.innerHTML = `<h1 class="page">Temario completo</h1>${BLOCKS.map(b => `<div class="card"><h3>${esc(b.nombre)}</h3><div class="topic-list">${b.temas.map(tt => T[tt.id] ? topicRow(T[tt.id]) : '').join('')}</div></div>`).join('')}`;
});
route(/^\/biblioteca\/resumenes$/, () => {
  main.innerHTML = `<h1 class="page">Resúmenes (Nivel 1 · Supervivencia)</h1>` + TOPICS.map(t => {
    const div = document.createElement('div'); div.innerHTML = t.html || ''; const l1 = div.querySelector('.level.l1');
    return `<details class="card"><summary><b>${t.id}</b> ${tierBadge(t.tier)} ${esc(t.title)}</summary><div class="chapter-wrap">${l1 ? l1.outerHTML : '<p class="empty">Sin resumen.</p>'}</div></details>`;
  }).join('');
});
function allFigures() {
  const out = []; TOPICS.forEach(t => { const div = document.createElement('div'); div.innerHTML = t.html || ''; div.querySelectorAll('figure.fig').forEach(f => out.push({ topic: t.id, html: f.outerHTML, cap: f.querySelector('figcaption')?.textContent || '' })); });
  return out;
}
route(/^\/biblioteca\/atlas$/, () => {
  const figs = allFigures();
  main.innerHTML = `<h1 class="page">Atlas visual</h1><div class="row"><select id="atT"><option value="">Todos los temas</option>${TOPICS.map(t => `<option value="${t.id}">${t.id} · ${esc(t.title)}</option>`).join('')}</select><input id="atQ" type="text" placeholder="Filtrar por texto del pie…"><span class="hint">${figs.length} ilustraciones</span></div><div id="atG" class="figgrid" style="margin-top:12px"></div>`;
  const draw = () => { const tq = $('#atT').value, qq = $('#atQ').value.toLowerCase(); $('#atG').innerHTML = figs.filter(f => (!tq || f.topic === tq) && (!qq || f.cap.toLowerCase().includes(qq))).map(f => f.html).join('') || '<p class="empty">Sin resultados.</p>'; };
  $('#atT').onchange = draw; $('#atQ').oninput = draw; draw();
});
route(/^\/biblioteca\/tablas$/, () => {
  main.innerHTML = `<h1 class="page">Tablas comparativas</h1>` + TOPICS.map(t => (t.comparisons || []).map(c => compTable(c, t.id)).join('')).join('');
});
function compTable(c, tid) {
  return `<div class="card"><h3>${esc(c.title)} <span class="pill">${tid}</span></h3><div style="overflow:auto"><table class="cmp"><thead><tr>${c.columns.map((h, i) => `<th${i === c.columns.length - 1 && /pista/i.test(h) ? ' class="pista"' : ''}>${esc(h)}</th>`).join('')}</tr></thead><tbody>${c.rows.map(r => `<tr>${r.map((x, i) => `<td${i === r.length - 1 && /pista/i.test(c.columns[c.columns.length - 1]) ? ' class="pista"' : ''}>${esc(x)}</td>`).join('')}</tr>`).join('')}</tbody></table></div></div>`;
}
route(/^\/biblioteca\/postits$/, () => {
  main.innerHTML = `<h1 class="page">Post-its de memoria</h1><div class="row"><select id="piT"><option value="">Todos</option>${TOPICS.map(t => `<option>${t.id}</option>`).join('')}</select><select id="piTier"><option value="">Cualquier prioridad</option>${'SABCD'.split('').map(x => `<option>${x}</option>`).join('')}</select></div><div id="piG" class="postits"></div>`;
  const draw = () => { const a = $('#piT').value, b = $('#piTier').value; $('#piG').innerHTML = TOPICS.filter(t => !a || t.id === a).flatMap(t => (t.postits || []).filter(p => !b || p.tier === b).map(p => `<div class="postit"><h4>${esc(p.title)}</h4>${esc(p.body)}<div><small class="muted">${t.id} ${p.tier ? '· ' + p.tier : ''}</small></div></div>`)).join(''); };
  $('#piT').onchange = draw; $('#piTier').onchange = draw; draw();
});
route(/^\/biblioteca\/fuentes$/, () => {
  main.innerHTML = `<h1 class="page">Fuentes y referencias</h1><div class="card">${D.sources_html || '<p class="empty">Sin datos.</p>'}</div>`;
});
route(/^\/biblioteca\/pdf$/, () => {
  main.innerHTML = `<h1 class="page">Documentos PDF</h1><div class="card"><ul>${(D.pdfs || []).map(p => `<li><a href="${esc(p.href)}" target="_blank" rel="noopener">${esc(p.title)}</a> <small class="muted">${esc(p.note || '')}</small></li>`).join('') || '<li class="empty">Aún no generados.</li>'}</ul><p class="hint">Los enlaces apuntan a la carpeta del proyecto (funcionan abriendo la plataforma desde la carpeta VET_MEDICAL_MASTER).</p></div>`;
});

/* ================= TEMA (modo estudio) ================= */
route(/^\/estudio(?:\?b=([A-Z]))?$/, (fb) => {
  main.innerHTML = `<h1 class="page">Modo estudio</h1><p class="hint">Elige un tema: lectura en 3 niveles, esquemas, resumen, flashcards, test, casos y vídeo.</p>${BLOCKS.map(b => { const ts = b.temas.map(tt => T[tt.id]).filter(Boolean); if (fb && !ts.some(t => examBlock(t.id) === fb)) return ''; return `<h2 style="border:0;margin:18px 0 12px">${esc(b.nombre)}</h2><div class="tcards">${ts.map(topicCard).join('')}</div>`; }).join('')}`;
});
route(/^\/tema\/([A-Z]\d\d)(?:\?(.*))?$/, (id, qs) => {
  const t = T[id]; if (!t) { main.innerHTML = '<p>Tema no encontrado.</p>'; return; }
  const st = topicState(id); st.visits++; st.last = Date.now(); if (st.status === 'pend') st.status = 'est'; save(); recent('tema', id, `${id} · ${t.title}`);
  const params = new URLSearchParams(qs || ''); const tab = params.get('tab') || 'lectura';
  const tabs = [['lectura', '📖 Lectura'], ['resumen', '⚡ Resumen'], ['esquemas', '🖼 Esquemas y dibujos'], ['tablas', '⚖ Tablas'], ['postits', '🟨 Post-its'], ['flash', '🃏 Flashcards'], ['preguntas', '❓ Preguntas'], ['multi', '✅ Multirrespuesta'], ['cortas', '✍ Razonamiento clínico'], ['casos', '🩺 Casos'], ['historico', '🗂 Histórico'], ['videos', '🎬 Vídeo'], ['fotos', '📷 Imágenes reales']];
  const s = topicQStats(id);
  const hasVid = (D.videos || []).some(v => v.topic === id);
  main.innerHTML = `<section class="thero" style="--bc:${BLOCK_COLOR[t.block] || 'var(--brand)'}"><div class="ring" style="--p:${pct(s.ok, s.total)}"><div><b>${pct(s.ok, s.total)}%</b><small>aciertos</small></div></div>
    <div><span class="pill">${t.id} · ${BLOCK_NAME[examBlock(id)]}</span> ${tierBadge(t.tier)}</div><h1>${esc(t.title)}</h1><p style="margin:0;opacity:.9;max-width:640px;font-size:.9em">${esc(t.tier_reason || '')}</p>
    <div class="row">${hasVid ? `<a class="btn" href="#/tema/${id}?tab=videos">🎬 Ver vídeo</a>` : ''}<a class="btn ghost" href="#/tema/${id}?tab=preguntas">❓ Test (${s.total})</a><a class="btn ghost" href="#/tema/${id}?tab=flash">🃏 Flashcards</a>
    <label class="hint" style="color:#fff">Estado <select id="stSel">${Object.entries(STATUS_LABEL).map(([k, v]) => `<option value="${k}" ${topicStatus(id) === k ? 'selected' : ''}>${v}</option>`).join('')}</select></label></div></section>
    <div class="tabs" role="tablist">${tabs.map(([k, l]) => `<button role="tab" class="${k === tab ? 'on' : ''}" data-tab="${k}">${l}</button>`).join('')}</div><div id="tabBody"></div>`;
  $('#stSel').onchange = e => { topicState(id).status = e.target.value; save(); if (e.target.value === 'dom') { confetti(); gain(50, '🥇 Tema dominado · +50 XP', 'd'); } };
  $$('.tabs button').forEach(b => b.onclick = () => { location.hash = `#/tema/${id}?tab=${b.dataset.tab}`; });
  const body = $('#tabBody');
  const div = document.createElement('div'); div.innerHTML = t.html || '';
  if (tab === 'lectura') {
    body.innerHTML = `<div class="row lvl-toggle card"><b>Niveles:</b>${[['l1', 'Supervivencia'], ['l2', 'Dominio del examen'], ['l3', 'Comprensión profunda'], ['cierre', 'Cierre del tema']].map(([k, l]) => `<label><input type="checkbox" data-l="${k}" checked> ${l}</label>`).join('')}
      <span class="hint">Índice:</span><select id="toc"><option value="">— ir a sección —</option></select></div><div class="chapter-wrap" id="chap">${t.html || '<p class="empty">Capítulo en preparación.</p>'}</div>`;
    const chap = $('#chap');
    $$('.lvl-toggle input', body).forEach(cb => cb.onchange = () => { $$(`.level.${cb.dataset.l}`, chap).forEach(s => s.style.display = cb.checked ? '' : 'none'); });
    const toc = $('#toc'); $$('h2', chap).forEach((h, i) => { if (!h.id) h.id = `${id}-h${i}`; toc.insertAdjacentHTML('beforeend', `<option value="${h.id}">${esc(h.textContent.slice(0, 70))}</option>`); });
    toc.onchange = () => { const el = document.getElementById(toc.value); if (el) el.scrollIntoView({ behavior: 'smooth' }); };
    const sec = params.get('sec'); if (sec) setTimeout(() => { const el = document.getElementById(sec); if (el) el.scrollIntoView(); }, 50);
  } else if (tab === 'resumen') {
    const l1 = div.querySelector('.level.l1'), cierre = div.querySelector('.level.cierre');
    body.innerHTML = `<div class="chapter-wrap">${l1 ? l1.outerHTML : ''}${cierre ? cierre.outerHTML : ''}</div>`;
  } else if (tab === 'esquemas') {
    const figs = [...div.querySelectorAll('figure.fig, .flow, .mindmap')];
    body.innerHTML = figs.length ? `<div class="figgrid chapter-wrap">${figs.map(f => f.tagName === 'FIGURE' ? f.outerHTML : `<figure>${f.outerHTML}</figure>`).join('')}</div>` : '<p class="empty">Sin esquemas.</p>';
  } else if (tab === 'tablas') {
    const tabsHtml = [...div.querySelectorAll('table.cmp')].map(x => `<div class="card" style="overflow:auto">${x.outerHTML}</div>`).join('');
    body.innerHTML = (t.comparisons || []).map(c => compTable(c, id)).join('') + tabsHtml || '<p class="empty">Sin tablas.</p>';
  } else if (tab === 'postits') {
    body.innerHTML = `<div class="postits">${(t.postits || []).map(p => `<div class="postit"><h4>${esc(p.title)}</h4>${esc(p.body)}</div>`).join('')}</div>`;
  } else if (tab === 'flash') {
    flashSession(body, (t.flashcards || []).map(f => f.id), true);
  } else if (tab === 'preguntas') {
    practiceList(body, (t.questions || []));
  } else if (tab === 'multi') {
    const mq = ALLMQ.filter(q => q.topic === id);
    body.innerHTML = mq.length ? `<p class="row"><button class="btn primary" id="mtGo">▶ Practicar las ${mq.length} de este tema</button><span class="hint">Incluye preguntas reales de examen y nuevas al estilo del profesor.</span></p>` : '<p class="empty">Aún no hay multirrespuesta para este tema.</p>';
    if (mq.length) $('#mtGo').onclick = () => runMulti({ qs: shuffle(mq), minutes: 0, mode: 'todo', pen: 0.33, instant: true });
  } else if (tab === 'cortas') {
    body.innerHTML = (t.short_questions || []).map((q, i) => `<div class="card"><p><b>${i + 1}.</b> ${esc(q.q)}</p><textarea rows="4" style="width:100%;box-sizing:border-box" placeholder="Escribe tu respuesta antes de ver el modelo…"></textarea><details><summary class="btn small">Ver respuesta modelo y rúbrica</summary><div class="expl"><p style="white-space:pre-wrap">${esc(q.model_answer)}</p>${q.rubric ? `<ul>${q.rubric.map(r => `<li>${esc(r)}</li>`).join('')}</ul>` : ''}</div></details></div>`).join('') || '<p class="empty">Sin preguntas cortas.</p>';
  } else if (tab === 'casos') {
    body.innerHTML = (t.cases || []).map(c => `<a class="topic-item" href="#/caso/${c.id}"><span class="tt">🩺 ${esc(c.title)}</span><span class="pill">${esc(c.species)}</span><span class="pill">dificultad ${c.difficulty}</span>${S.caseDone[c.id] ? '<span class="status dom">hecho</span>' : ''}</a>`).join('') || '<p class="empty">Sin casos.</p>';
  } else if (tab === 'historico') {
    body.innerHTML = histList(H.filter(h => h.topic === id));
  } else if (tab === 'fotos') {
    const ims = ((IMG._topic || {})[id] || []);
    body.innerHTML = ims.length ? `<p class="hint">Fotografías y radiografías reales con licencia libre (Wikimedia Commons) para poner cara a lo que estudias. Los esquemas originales del tema están en «Esquemas y dibujos».</p><div class="figgrid">${ims.map(m => `<figure class="card" style="padding:10px"><img src="${esc(m.src)}" alt="${esc(m.title)}" loading="lazy" style="width:100%;border-radius:12px;max-height:340px;object-fit:contain;background:#000"><figcaption><b>${esc(m.title)}</b>${m.desc ? `<br><span class="hint">${esc(m.desc.slice(0, 220))}</span>` : ''}<br><span class="credit"><a href="${esc(m.page)}" target="_blank" rel="noopener">${esc(m.credit)}</a></span></figcaption></figure>`).join('')}</div>` : '<p class="empty">Sin imágenes reales para este tema.</p>';
  } else if (tab === 'videos') {
    body.innerHTML = videoList((D.videos || []).filter(v => v.topic === id));
  }
});

/* ---------------- práctica de preguntas (feedback inmediato) ---------------- */
function qHtml(q, idx, opts = {}) {
  return `<div class="qcard" data-q="${q.id}">
    <div class="row" style="justify-content:space-between"><span class="hint">${idx != null ? `<b>${idx + 1}.</b> ` : ''}${q.id} · ${esc(q.competence || '')} · dif. ${q.difficulty || '?'} ${q.species ? '· ' + esc(q.species) : ''}</span>${tierBadge(q.priority)}</div>
    <div class="qstem">${esc(q.stem)}</div>
    ${q.options.map((o, i) => `<button class="opt" data-i="${i}"><span class="lt">${LET[i]}</span>${esc(o)}</button>`).join('')}
    <div class="fb"></div></div>`;
}
function feedbackHtml(q, chosen) {
  const ok = chosen === q.answer;
  return `<div class="expl"><b>${chosen == null ? 'En blanco' : ok ? '✔ Correcto' : '✘ Incorrecto'}</b> — respuesta correcta: <b>${LET[q.answer]}</b><p>${esc(q.explanation)}</p>
  ${q.why_wrong && q.why_wrong.length ? `<details><summary>Por qué las demás no</summary><ul>${q.why_wrong.map(w => `<li>${esc(w)}</li>`).join('')}</ul></details>` : ''}
  <p class="hint">${q.ref ? 'Fuente: ' + esc(q.ref) : ''}${q.historical && q.historical.length ? ' · Relacionada con preguntas históricas: ' + q.historical.map(esc).join(', ') : ''}
  · <a href="#/tema/${q.topic}?sec=${encodeURIComponent(q.subtopic || '')}">Repasar en el tema</a></p></div>`;
}
function practiceList(container, qs) {
  let filt = { diff: '', comp: '', only: '' };
  container.innerHTML = `<div class="row card"><select id="pD"><option value="">Dificultad</option><option>1</option><option>2</option><option>3</option></select>
    <select id="pC"><option value="">Competencia</option>${[...new Set(qs.map(q => q.competence))].map(c => `<option>${esc(c)}</option>`).join('')}</select>
    <select id="pO"><option value="">Todas</option><option value="new">No respondidas</option><option value="wrong">Falladas</option></select>
    <button class="btn small" id="pS">🔀 Mezclar</button><span class="hint" id="pN"></span></div><div id="pL" class="grid"></div>`;
  let order = qs;
  const draw = () => {
    const list = order.filter(q => (!filt.diff || String(q.difficulty) === filt.diff) && (!filt.comp || q.competence === filt.comp) &&
      (!filt.only || (filt.only === 'new' ? !qStats(q.id).n : qStats(q.id).wrong)));
    $('#pN').textContent = `${list.length} preguntas`;
    $('#pL').innerHTML = list.map((q, i) => qHtml(q, i)).join('') || '<p class="empty">Sin preguntas con ese filtro.</p>';
    $$('#pL .qcard').forEach(card => {
      const q = Q[card.dataset.q];
      $$('.opt', card).forEach(b => b.onclick = () => {
        if (card.dataset.done) return; card.dataset.done = 1;
        const c = +b.dataset.i; const ok = c === q.answer; logAnswer(q.id, c, ok); save();
        $$('.opt', card).forEach(x => { const i = +x.dataset.i; if (i === q.answer) x.classList.add('ok'); else if (i === c) x.classList.add('bad'); });
        $('.fb', card).innerHTML = feedbackHtml(q, c);
      });
    });
  };
  $('#pD').onchange = e => { filt.diff = e.target.value; draw(); }; $('#pC').onchange = e => { filt.comp = e.target.value; draw(); };
  $('#pO').onchange = e => { filt.only = e.target.value; draw(); }; $('#pS').onclick = () => { order = shuffle(order); draw(); };
  draw();
}

/* ================= MODO EXAMEN ================= */
route(/^\/examen$/, () => {
  const blocks = ['D', 'R', 'P', 'C'];
  main.innerHTML = `<h1 class="page">Modo examen</h1>
  <div class="warn-banner">Formato de la guía docente 2025/26: test de <b>respuesta única</b>, acierto +1, error −0,50, blanco 0; cada bloque debe superarse por separado (≥50% de aciertos) y ≥50% de la puntuación total. El nº de preguntas y la duración oficiales no están publicados: elige los tuyos.</div>
  <div class="card grid g2">
    <div><h3>Temas</h3><div class="chips">${blocks.map(b => `<div><b>${BLOCK_NAME[b]}</b> <button class="btn small" data-allb="${b}">todos</button><br>${TOPICS.filter(t => examBlock(t.id) === b).map(t => `<label><input type="checkbox" class="exT" value="${t.id}" checked> ${t.id}</label>`).join('')}</div>`).join('')}</div></div>
    <div><h3>Configuración</h3>
      <p><label>Nº de preguntas <input type="number" id="exN" min="5" max="200" value="60"></label></p>
      <p><label>Tiempo (min, 0 = sin límite) <input type="number" id="exM" min="0" max="300" value="90"></label></p>
      <p><label>Penalización por error <input type="number" id="exP" min="0" max="1" step="0.05" value="${S.settings.penalty}"></label></p>
      <p><label>Dificultad <select id="exD"><option value="">Mezcla</option><option value="1">Fácil</option><option value="2">Media</option><option value="3">Difícil</option></select></label></p>
      <p><label>Origen <select id="exO"><option value="all">Todas</option><option value="new">Solo no respondidas</option><option value="wrong">Solo falladas</option><option value="prio">Solo prioridad S y A</option></select></label></p>
      <p><label><input type="checkbox" id="exBal" checked> Repartir por bloques (como el examen real)</label></p>
      <p><label><input type="checkbox" id="exFb"> Corrección inmediata (modo práctica; sin respuestas visibles si está desmarcado)</label></p>
      <button class="btn primary" id="exGo">▶ Empezar</button></div></div>
  <div class="card"><h3>Historial de intentos</h3>${attemptsTable()}</div>`;
  $$('[data-allb]').forEach(b => b.onclick = () => { const cbs = $$('.exT').filter(c => examBlock(c.value) === b.dataset.allb); const all = cbs.every(c => c.checked); cbs.forEach(c => c.checked = !all); });
  $('#exGo').onclick = () => {
    const topics = $$('.exT').filter(c => c.checked).map(c => c.value);
    const n = +$('#exN').value, diff = $('#exD').value, orig = $('#exO').value, bal = $('#exBal').checked;
    let pool = ALLQ.filter(q => topics.includes(q.topic) && (!diff || String(q.difficulty) === diff));
    if (orig === 'new') pool = pool.filter(q => !qStats(q.id).n); if (orig === 'wrong') pool = pool.filter(q => qStats(q.id).wrong);
    if (orig === 'prio') pool = pool.filter(q => ['S', 'A'].includes(q.priority || T[q.topic].tier));
    if (!pool.length) { alert('No hay preguntas con esa configuración.'); return; }
    let sel;
    if (bal) { const bs = [...new Set(pool.map(q => examBlock(q.topic)))]; const per = Math.ceil(n / bs.length); sel = bs.flatMap(b => shuffle(pool.filter(q => examBlock(q.topic) === b)).slice(0, per)).slice(0, n); }
    else sel = shuffle(pool).slice(0, n);
    S.settings.penalty = +$('#exP').value; save();
    runExam({ title: 'Examen personalizado', qids: sel.map(q => q.id), minutes: +$('#exM').value, penalty: +$('#exP').value, feedback: $('#exFb').checked, mode: 'examen' });
  };
});
function attemptsTable() {
  if (!S.attempts.length) return '<p class="empty">Sin intentos.</p>';
  return `<table class="simple"><tr><th>Fecha</th><th>Prueba</th><th>Nota /10</th><th>Aciertos</th><th>Errores</th><th>Blanco</th><th>Bloques</th></tr>${S.attempts.slice().reverse().slice(0, 30).map(a => `<tr><td>${fmtDate(a.date)}</td><td>${esc(a.title)}</td><td><b>${(Math.max(0, a.score) / a.max * 10).toFixed(2)}</b></td><td>${a.correct}</td><td>${a.wrong}</td><td>${a.blank}</td><td>${a.blocksPass ? '✔ todos ≥50%' : '✘ algún bloque <50%'}</td></tr>`).join('')}</table>`;
}
function runExam(cfg) {
  const qs = cfg.qids.map(id => Q[id]).filter(Boolean);
  const ans = new Array(qs.length).fill(null), flags = new Array(qs.length).fill(false);
  let cur = 0, finished = false; const t0 = Date.now();
  let timer = null;
  main.innerHTML = `<div class="row" style="justify-content:space-between"><h2 style="margin:0">${esc(cfg.title)}</h2><div class="row"><span class="timer" id="tm"></span><button class="btn danger" id="fin">Entregar</button></div></div>
    <div class="qnav" id="nav"></div><div id="qa"></div><div class="row" style="margin-top:12px"><button class="btn" id="prev">◀ Anterior</button><button class="btn" id="blank">Dejar en blanco</button><button class="btn" id="flag">⚑ Marcar</button><button class="btn primary" id="next">Siguiente ▶</button></div>`;
  const nav = () => { $('#nav').innerHTML = qs.map((q, i) => `<button class="${i === cur ? 'cur' : ''} ${ans[i] != null ? 'ans' : ''} ${flags[i] ? 'flag' : ''} ${finished ? (ans[i] == null ? '' : ans[i] === q.answer ? 'ok' : 'bad') : ''}" data-i="${i}" aria-label="Pregunta ${i + 1}">${i + 1}</button>`).join(''); $$('#nav button').forEach(b => b.onclick = () => { cur = +b.dataset.i; show(); }); };
  const show = () => {
    const q = qs[cur]; $('#qa').innerHTML = qHtml(q, cur);
    $$('#qa .opt').forEach(b => { const i = +b.dataset.i; if (ans[cur] === i) b.classList.add('sel');
      if (finished || (cfg.feedback && ans[cur] != null)) { if (i === q.answer) b.classList.add('ok'); else if (i === ans[cur]) b.classList.add('bad'); }
      b.onclick = () => { if (finished || (cfg.feedback && ans[cur] != null)) return; ans[cur] = i; show(); }; });
    if (finished || (cfg.feedback && ans[cur] != null)) $('#qa .fb').innerHTML = feedbackHtml(q, ans[cur]);
    $('#flag').textContent = flags[cur] ? '⚑ Desmarcar' : '⚑ Marcar'; nav();
  };
  $('#prev').onclick = () => { if (cur > 0) { cur--; show(); } };
  $('#next').onclick = () => { if (cur < qs.length - 1) { cur++; show(); } };
  $('#blank').onclick = () => { if (!finished && !(cfg.feedback && ans[cur] != null)) { ans[cur] = null; show(); } };
  $('#flag').onclick = () => { flags[cur] = !flags[cur]; show(); };
  const finish = () => {
    if (finished) return; finished = true; clearInterval(timer);
    let correct = 0, wrong = 0, blank = 0; const byB = {};
    qs.forEach((q, i) => { const b = examBlock(q.topic); byB[b] = byB[b] || { n: 0, ok: 0, wrong: 0 }; byB[b].n++;
      if (ans[i] == null) blank++; else { const ok = ans[i] === q.answer; logAnswer(q.id, ans[i], ok, true); if (ok) { correct++; byB[b].ok++; } else { wrong++; byB[b].wrong++; } } });
    const score = correct - wrong * cfg.penalty; const max = qs.length;
    const blocksPass = Object.values(byB).every(b => b.ok / b.n >= 0.5);
    const passed = blocksPass && score / max >= 0.5;
    gain(20, "📝 Examen entregado · +20 XP", "e"); S.attempts.push({ date: Date.now(), title: cfg.title, mode: cfg.mode, simId: cfg.simId || null, score, max, correct, wrong, blank, blocksPass, dur: Math.round((Date.now() - t0) / 1000), items: qs.map((q, i) => ({ q: q.id, c: ans[i] })) });
    save();
    $('#tm').textContent = '';
    $('#qa').insertAdjacentHTML('beforebegin', `<div class="card" id="res"><h3>${passed ? '✔ Aprobado' : '✘ No aprobado'} — ${(Math.max(0, score) / max * 10).toFixed(2)} / 10</h3>
      <p>Puntuación: <b>${score.toFixed(2)}</b> de ${max} (aciertos ${correct}, errores ${wrong} × −${cfg.penalty}, en blanco ${blank}). Tiempo: ${Math.round((Date.now() - t0) / 60000)} min.</p>
      <table class="simple"><tr><th>Bloque</th><th>Preguntas</th><th>Aciertos</th><th>% aciertos</th><th>≥50%</th></tr>${Object.entries(byB).map(([b, v]) => `<tr><td>${BLOCK_NAME[b] || b}</td><td>${v.n}</td><td>${v.ok}</td><td>${pct(v.ok, v.n)}%</td><td>${v.ok / v.n >= .5 ? '✔' : '✘'}</td></tr>`).join('')}</table>
      <p class="hint">Revisa cada pregunta con los números de arriba (verde = acierto, rojo = error). Las falladas ya están en <a href="#/errores">Modo errores</a>.</p></div>`);
    $('#fin').disabled = true; show();
  };
  $('#fin').onclick = () => { const nb = ans.filter(a => a == null).length; if (confirm(`¿Entregar? ${nb} preguntas sin responder.`)) finish(); };
  if (cfg.minutes > 0) { const end = t0 + cfg.minutes * 60000; const tick = () => { const r = Math.max(0, end - Date.now()); $('#tm').textContent = `${String(Math.floor(r / 60000)).padStart(2, '0')}:${String(Math.floor(r / 1000) % 60).padStart(2, '0')}`; if (r <= 0) { finish(); alert('Tiempo agotado: examen entregado.'); } }; tick(); timer = setInterval(tick, 1000); }
  cleanup = () => clearInterval(timer);
  show();
}

/* ================= SIMULACROS ================= */
route(/^\/simulacros$/, () => {
  const groups = {}; SIMS.forEach(s => (groups[s.kind] = groups[s.kind] || []).push(s));
  main.innerHTML = `<h1 class="page">Simulacros</h1><div class="warn-banner">${esc(D.sim_notice || '')}</div>` + (Object.entries(groups).map(([k, l]) => `<div class="card"><h3>${esc(k)}</h3><div class="topic-list">${l.map(s => { const tries = S.attempts.filter(a => a.simId === s.id); const best = tries.length ? Math.max(...tries.map(a => Math.max(0, a.score) / a.max * 10)).toFixed(2) : null;
    return `<div class="topic-item"><span class="tt"><b>${esc(s.name)}</b><br><small class="muted">${s.qids.length} preguntas · ${s.minutes} min · ${esc(s.description || '')}</small></span>${best ? `<span class="pill">mejor ${best}</span>` : ''}<button class="btn small primary" data-sim="${s.id}">Hacer</button>${s.pdf ? `<a class="btn small" href="${esc(s.pdf)}" target="_blank">PDF</a>` : ''}</div>`; }).join('')}</div></div>`).join('') || '<p class="empty">Sin simulacros.</p>');
  $$('[data-sim]').forEach(b => b.onclick = () => { const s = SIMS.find(x => x.id === b.dataset.sim); runExam({ title: s.name, qids: s.qids, minutes: s.minutes, penalty: S.settings.penalty, feedback: false, mode: 'simulacro', simId: s.id }); });
});

/* ================= MODO ERRORES ================= */
route(/^\/errores(?:\?t=([A-Z]\d\d))?$/, (tf) => {
  const wrongQ = ALLQ.filter(q => qStats(q.id).wrong > 0 && (!tf || q.topic === tf));
  const groupBy = (S.settings.errGroup || 'topic');
  const keyOf = q => groupBy === 'topic' ? `${q.topic} · ${T[q.topic].title}` : groupBy === 'sub' ? `${q.topic} · ${q.subtopic || '—'}` : groupBy === 'comp' ? (q.competence || '—') : groupBy === 'type' ? (q.type || '—') : `${qStats(q.id).wrong} fallo(s)`;
  const groups = {}; wrongQ.forEach(q => (groups[keyOf(q)] = groups[keyOf(q)] || []).push(q));
  main.innerHTML = `<h1 class="page">Modo errores</h1><div class="row card"><span>Agrupar por:</span><select id="eg">${[['topic', 'Tema'], ['sub', 'Enfermedad / subtema'], ['comp', 'Concepto (competencia)'], ['type', 'Tipo de pregunta'], ['n', 'Nº de fallos']].map(([k, l]) => `<option value="${k}" ${k === groupBy ? 'selected' : ''}>${l}</option>`).join('')}</select>
   <button class="btn primary" id="eRe" ${wrongQ.length ? '' : 'disabled'}>🔁 Repetir falladas (${wrongQ.length})</button>${tf ? `<a class="btn small" href="#/errores">quitar filtro ${tf}</a>` : ''}</div>
   ${wrongQ.length ? Object.entries(groups).sort((a, b) => b[1].length - a[1].length).map(([k, l]) => `<div class="card"><h3>${esc(k)} <span class="pill">${l.length}</span></h3><table class="simple"><tr><th>Pregunta</th><th>Fallos</th><th>Último intento</th><th>Qué estudiar</th></tr>${l.sort((a, b) => qStats(b.id).wrong - qStats(a.id).wrong).map(q => { const s = qStats(q.id); return `<tr><td><small class="muted">${q.id}</small> ${esc(q.stem.slice(0, 160))}${q.stem.length > 160 ? '…' : ''}</td><td>${s.wrong}/${s.n}</td><td>${s.last ? (s.last.ok ? '✔ ' : '✘ ') + fmtDate(s.last.t) : ''}</td><td><a href="#/tema/${q.topic}?sec=${encodeURIComponent(q.subtopic || '')}">${esc(q.subtopic || q.topic)}</a></td></tr>`; }).join('')}</table></div>`).join('') : '<p class="empty">No hay preguntas falladas. Haz un examen o practica preguntas.</p>'}`;
  $('#eg').onchange = e => { S.settings.errGroup = e.target.value; save(); render(); };
  const re = $('#eRe'); if (re) re.onclick = () => runExam({ title: 'Repaso de errores', qids: shuffle(wrongQ).slice(0, 60).map(q => q.id), minutes: 0, penalty: S.settings.penalty, feedback: true, mode: 'errores' });
});

/* ================= FLASHCARDS (SM-2 simplificado) ================= */
route(/^\/flashcards$/, () => {
  main.innerHTML = `<h1 class="page">Flashcards (repetición espaciada)</h1><div class="row card"><select id="fT"><option value="">Todos los temas</option>${TOPICS.map(t => `<option value="${t.id}">${t.id} · ${esc(t.title.slice(0, 50))}</option>`).join('')}</select>
   <select id="fM"><option value="due">Vencidas + nuevas</option><option value="all">Todas (orden aleatorio)</option></select><button class="btn primary" id="fGo">Empezar</button><span class="hint">${Object.keys(FC).length} tarjetas · ${Object.values(FC).filter(f => S.flash[f.id] && S.flash[f.id].due <= Date.now()).length} vencidas hoy</span></div><div id="fB"></div>`;
  $('#fGo').onclick = () => { const t = $('#fT').value; let ids = Object.values(FC).filter(f => !t || f.topic === t).map(f => f.id);
    if ($('#fM').value === 'due') { const due = ids.filter(id => S.flash[id] && S.flash[id].due <= Date.now()); const nw = ids.filter(id => !S.flash[id]).slice(0, 30); ids = [...shuffle(due), ...nw]; } else ids = shuffle(ids);
    flashSession($('#fB'), ids, false); };
});
function clozeFront(s) { return esc(s).replace(/\{\{c\d+::(.*?)(::.*?)?\}\}/g, '<span class="cloze">[ … ]</span>'); }
function clozeBack(s) { return esc(s).replace(/\{\{c\d+::(.*?)(::.*?)?\}\}/g, '<span class="cloze">$1</span>'); }
function flashSession(container, ids, simple) {
  let i = 0, flipped = false;
  const show = () => {
    if (i >= ids.length) { container.innerHTML = `<div class="card"><h3>Sesión terminada ✔</h3><p>${ids.length} tarjetas.</p></div>`; return; }
    const f = FC[ids[i]]; const isCloze = /\{\{c\d+::/.test(f.front);
    container.innerHTML = `<p class="hint">${i + 1} / ${ids.length} · ${f.topic} · ${esc(f.type || '')}</p><div class="flashcard" id="fc" tabindex="0" role="button" aria-label="Voltear tarjeta"><div class="fc-inner ${flipped ? 'fc-back' : ''}">${flipped ? (isCloze ? clozeBack(f.front) + (f.back ? '<hr>' + esc(f.back) : '') : esc(f.back)) : (isCloze ? clozeFront(f.front) : esc(f.front))}</div></div>
      <div class="row" style="margin-top:10px;justify-content:center">${flipped ? [['again', 'Otra vez', 'danger'], ['hard', 'Difícil', ''], ['good', 'Bien', 'primary'], ['easy', 'Fácil', '']].map(([k, l, c]) => `<button class="btn ${c}" data-g="${k}">${l}</button>`).join('') : '<button class="btn primary" id="flip">Mostrar respuesta (espacio)</button>'}</div>`;
    $('#fc').onclick = () => { flipped = !flipped; show(); };
    const fl = $('#flip'); if (fl) fl.onclick = () => { flipped = true; show(); };
    $$('[data-g]', container).forEach(b => b.onclick = () => grade(f.id, b.dataset.g));
  };
  const grade = (id, g) => {
    const c = S.flash[id] || { ef: 2.5, int: 0, rep: 0, due: 0, lapses: 0 }; const day = 86400000;
    if (g === 'again') { c.rep = 0; c.int = 0; c.lapses++; c.ef = Math.max(1.3, c.ef - .2); c.due = Date.now() + 10 * 60000; ids.push(id); }
    else { const q = { hard: 3, good: 4, easy: 5 }[g]; c.ef = Math.max(1.3, c.ef + (0.1 - (5 - q) * (0.08 + (5 - q) * 0.02))); c.rep++;
      c.int = c.rep === 1 ? (g === 'easy' ? 3 : 1) : c.rep === 2 ? (g === 'hard' ? 3 : 6) : Math.round(c.int * (g === 'hard' ? 1.2 : c.ef) * (g === 'easy' ? 1.3 : 1)); c.due = Date.now() + c.int * day; }
    S.flash[id] = c; gain(3, null, 'f'); i++; flipped = false; show();
  };
  const key = e => { if (!container.isConnected) { document.removeEventListener('keydown', key); return; } if (e.target.tagName === 'INPUT' || e.target.tagName === 'TEXTAREA') return;
    if (e.code === 'Space') { e.preventDefault(); flipped = !flipped; show(); } else if (flipped && '1234'.includes(e.key)) { const b = $$('[data-g]', container)[+e.key - 1]; if (b) b.click(); } };
  document.addEventListener('keydown', key); cleanup = () => document.removeEventListener('keydown', key);
  if (!ids.length) { container.innerHTML = '<p class="empty">No hay tarjetas para esta selección.</p>'; return; }
  show();
}

/* ================= CASOS CLÍNICOS ================= */
route(/^\/casos$/, () => {
  main.innerHTML = `<h1 class="page">Casos clínicos interactivos</h1><p class="warn-banner">Todos los casos son <b>simulados</b> con fines educativos.</p>` + BLOCKS.map(b => `<div class="card"><h3>${esc(b.nombre)}</h3><div class="topic-list">${b.temas.flatMap(tt => (T[tt.id]?.cases || []).map(c => `<a class="topic-item" href="#/caso/${c.id}"><span class="tid">${tt.id}</span><span class="tt">${esc(c.title)}</span><span class="pill">${esc(c.species)}</span><span class="pill">dif. ${c.difficulty}</span>${S.caseDone[c.id] ? '<span class="status dom">hecho</span>' : ''}</a>`)).join('')}</div></div>`).join('');
});
route(/^\/caso\/(.+)$/, (cid) => {
  const c = CASES[cid]; if (!c) { main.innerHTML = '<p>Caso no encontrado.</p>'; return; }
  recent('caso', cid, c.title);
  let k = 0; let score = 0, asked = 0;
  main.innerHTML = `<p><a href="#/casos">← Casos</a> · <a href="#/tema/${c.topic}">${c.topic}</a></p><h1 class="page">🩺 ${esc(c.title)} <span class="sim-badge">simulado</span></h1><div id="cs"></div><div class="row"><button class="btn primary" id="cNext">Continuar ▶</button></div>`;
  const cs = $('#cs');
  const step = () => {
    const s = c.steps[k]; const el = document.createElement('div'); el.className = 'case-step';
    el.innerHTML = `<h3>${k + 1}. ${esc(s.title)}</h3>${s.text ? `<p style="white-space:pre-wrap">${esc(s.text)}</p>` : ''}
      ${s.lab ? `<table class="simple case-lab">${s.lab.map((r, i) => `<tr>${r.map(x => i === 0 ? `<th>${esc(x)}</th>` : `<td>${esc(x)}</td>`).join('')}</tr>`).join('')}</table>` : ''}
      ${s.question ? `<p><b>${esc(s.question)}</b> <small class="muted">${s.answer && s.answer.length > 1 ? '(varias correctas)' : ''}</small></p>${s.options.map((o, i) => `<label style="display:block;margin:4px 0"><input type="${s.answer && s.answer.length > 1 ? 'checkbox' : 'radio'}" name="cs${k}" value="${i}"> ${esc(o)}</label>`).join('')}<button class="btn small" data-chk>Comprobar</button><div class="cfb"></div>` : ''}`;
    cs.appendChild(el);
    const chk = $('[data-chk]', el);
    if (chk) { $('#cNext').disabled = true; chk.onclick = () => {
      const sel = $$('input', el).filter(x => x.checked).map(x => +x.value); if (!sel.length) return;
      const ok = sel.length === s.answer.length && sel.every(x => s.answer.includes(x)); asked++; if (ok) score++;
      $$('input', el).forEach(x => { x.disabled = true; const lab = x.parentElement; if (s.answer.includes(+x.value)) lab.style.color = '#22885A'; else if (x.checked) lab.style.color = '#C8243A'; });
      $('.cfb', el).innerHTML = `<div class="expl"><b>${ok ? '✔ Bien razonado' : '✘ Revisa'}</b><p style="white-space:pre-wrap">${esc(s.explanation || '')}</p></div>`; chk.remove(); $('#cNext').disabled = false; }; }
    el.scrollIntoView({ behavior: 'smooth', block: 'start' });
  };
  $('#cNext').onclick = () => { k++; if (k < c.steps.length) step(); else { S.caseDone[cid] = { t: Date.now(), score, asked }; gain(30, '🩺 Caso completado · +30 XP', 'c'); confetti(); cs.insertAdjacentHTML('beforeend', `<div class="card"><h3>Caso completado: ${score}/${asked} decisiones correctas</h3><div class="box exam"><h4>Mensaje para el examen</h4><p>${esc(c.take_home || '')}</p></div></div>`); $('#cNext').remove(); } };
  step();
});

/* ================= NO ENTIENDO NADA ================= */
route(/^\/noentiendo(?:\/(.+))?$/, (hid) => {
  const HC = D.hard || [];
  if (!hid) {
    main.innerHTML = `<h1 class="page">🆘 No entiendo nada</h1><p class="hint">Los conceptos que más cuestan, explicados en tres niveles: desde cero, con dibujos y al nivel del examen.</p>${HC.length ? BLOCKS.map(b => { const l = HC.filter(h => T[h.topic] && b.temas.some(x => x.id === h.topic)); return l.length ? `<div class="card"><h3>${esc(b.nombre)}</h3><div class="topic-list">${l.map(h => `<a class="topic-item" href="#/noentiendo/${h.id}"><span class="tid">${h.topic}</span><span class="tt">${esc(h.title)}</span></a>`).join('')}</div></div>` : ''; }).join('') : '<p class="empty">Contenido en preparación.</p>'}`;
    return;
  }
  const h = HC.find(x => x.id === hid); if (!h) { main.innerHTML = 'No encontrado'; return; }
  const figs = allFigures().filter(f => (h.figures || []).some(id => f.html.includes(`id="${id}"`)));
  main.innerHTML = `<p><a href="#/noentiendo">← Conceptos</a></p><h1 class="page">${esc(h.title)}</h1>
   <div class="tabs"><button class="on" data-l="1">1 · Explícamelo desde cero</button><button data-l="2">2 · Explícamelo con dibujos</button><button data-l="3">3 · Al nivel del examen</button></div><div id="hb"></div>`;
  const lv = { 1: `<div class="card">${h.from_zero || ''}${h.analogy ? `<div class="box memo"><h4>Analogía</h4><p>${h.analogy}</p></div>` : ''}</div>`,
    2: `<div class="card">${h.with_drawings || ''}</div><div class="figgrid">${figs.map(f => f.html).join('')}</div>`,
    3: `<div class="card">${h.exam_level || ''}</div>${(h.related || []).length ? `<p class="hint">Relacionado: ${h.related.map(esc).join(' · ')}</p>` : ''}<p><a class="btn" href="#/tema/${h.topic}">Ir al tema ${h.topic}</a></p>` };
  const show = l => { $('#hb').innerHTML = lv[l]; $$('.tabs button').forEach(b => b.classList.toggle('on', b.dataset.l === String(l))); };
  $$('.tabs button').forEach(b => b.onclick = () => show(b.dataset.l)); show(1);
});

/* ================= HISTÓRICO ================= */
function histList(items) {
  if (!items.length) return '<p class="empty">Sin preguntas históricas para este tema.</p>';
  return `<div class="warn-banner">Preguntas procedentes de recopilatorios de estudiantes (Wuolah). La opción marcada ✓ es la que marcó el/la autor/a del documento, <b>no un solucionario oficial</b>. La auditoría indica si coincide con la bibliografía. Uso exclusivamente personal.</div>` +
    items.map(h => `<div class="qcard" style="margin-bottom:10px"><div class="hint">${h.id} · documento ${h.src} pág. ${h.page} · ${esc(h.type || '')} ${h.cluster_n > 1 ? `· aparece ${h.cluster_n} veces` : ''}</div><div class="qstem">${esc(h.stem)}</div>
      <ul style="list-style:none;padding:0">${h.opts.map(o => `<li style="margin:4px 0">${o.ok ? '✓' : '○'} <b>${o.k})</b> ${esc(o.t)}${o.note ? ` <small class="muted">[nota del autor: ${esc(o.note)}]</small>` : ''}</li>`).join('')}</ul>
      ${h.audit ? `<div class="expl"><b>Auditoría:</b> ${h.audit.marked_answer_ok === false ? '⚠ discrepa de la respuesta marcada' : h.audit.marked_answer_ok ? 'coincide con la respuesta marcada' : 'sin veredicto'}${h.audit.correct_options && h.audit.correct_options.length ? ' · correctas según auditoría: ' + h.audit.correct_options.join(', ') : ''}. ${esc(h.audit.comment || '')}</div>` : ''}</div>`).join('');
}
route(/^\/historico$/, () => {
  main.innerHTML = `<h1 class="page">Preguntas históricas</h1><div class="row card"><select id="hT"><option value="">Todos los temas</option>${TOPICS.map(t => `<option value="${t.id}">${t.id} · ${esc(t.title.slice(0, 50))}</option>`).join('')}</select><select id="hS"><option value="">Ambos documentos</option><option value="A">A · Recopilatorio exámenes y evaluaciones</option><option value="B">B · Evaluaciones</option></select><select id="hA"><option value="">Cualquier auditoría</option><option value="bad">Solo discrepancias</option></select><span class="hint" id="hN"></span></div><div id="hL"></div>`;
  const draw = () => { const t = $('#hT').value, s = $('#hS').value, a = $('#hA').value; const l = H.filter(h => (!t || h.topic === t) && (!s || h.src === s) && (!a || (h.audit && h.audit.marked_answer_ok === false))); $('#hN').textContent = `${l.length} preguntas`; $('#hL').innerHTML = histList(l.slice(0, 150)) + (l.length > 150 ? '<p class="hint">Mostrando 150; filtra por tema para ver el resto.</p>' : ''); };
  ['#hT', '#hS', '#hA'].forEach(s => $(s).onchange = draw); draw();
});

/* ================= INTELIGENCIA ================= */
route(/^\/inteligencia$/, () => {
  const st = D.stats || {};
  main.innerHTML = `<h1 class="page">Inteligencia de examen</h1>
  <div class="grid g4"><div class="card"><div class="kpi">${st.total_items || 0}</div><div class="kpi-l">ítems históricos analizados</div></div><div class="card"><div class="kpi">${st.conceptos_unicos || 0}</div><div class="kpi-l">preguntas únicas (duplicados fusionados)</div></div><div class="card"><div class="kpi">${st.clusters_repetidos || 0}</div><div class="kpi-l">preguntas que se repiten</div></div><div class="card"><div class="kpi">2</div><div class="kpi-l">documentos fuente (evidencia limitada)</div></div></div>
  <div class="card"><h3>Ranking de prioridad por tema</h3><table class="simple"><tr><th>Tema</th><th>Prioridad</th><th>Únicas</th><th>Ítems</th><th>Motivo</th></tr>${TOPICS.map(t => { const p = (st.por_tema || {})[t.id] || {}; return `<tr><td><a href="#/tema/${t.id}">${t.id} · ${esc(t.title)}</a></td><td>${tierBadge(t.tier)}</td><td>${p.unicos ?? ''}</td><td>${p.items ?? ''}</td><td class="hint">${esc(t.tier_reason || '')}</td></tr>`; }).join('')}</table></div>
  ${(D.intel_images || []).map(i => `<div class="card"><img src="${esc(i)}" alt="Gráfico de inteligencia de examen" style="max-width:100%"></div>`).join('')}
  <div class="card"><h3>Preguntas que más se repiten</h3><ol>${(st.repetidas_mas_veces || []).slice(0, 25).map(r => `<li>${esc(r.enunciado)} <span class="pill">${r.tema}</span> <span class="pill">×${r.n}</span></li>`).join('')}</ol></div>`;
});

/* ================= GLOSARIO ================= */
const GLOSS = TOPICS.flatMap(t => (t.glossary || []).map(g => ({ ...g, topic: t.id }))).sort((a, b) => a.term.localeCompare(b.term, 'es'));
route(/^\/glosario(?:\/(.+))?$/, (term) => {
  main.innerHTML = `<h1 class="page">Glosario</h1><div class="row card"><input id="gQ" type="text" placeholder="Filtrar términos…" value="${esc(term || '')}"><span class="hint">${GLOSS.length} términos</span></div><div id="gL"></div>`;
  const draw = () => { const q = $('#gQ').value.toLowerCase(); $('#gL').innerHTML = GLOSS.filter(g => !q || g.term.toLowerCase().includes(q) || (g.simple || '').toLowerCase().includes(q)).map(g => `<div class="card"><h3 style="margin:0">${esc(g.term)} <span class="pill">${g.topic}</span></h3><p><b>En sencillo:</b> ${esc(g.simple)}</p><p><b>Definición académica:</b> ${esc(g.academic)}</p><p><b>Contexto clínico:</b> ${esc(g.context)}</p><p><b>Ejemplo:</b> ${esc(g.example)}</p>${(g.related || []).length ? `<p class="hint">Relacionado: ${g.related.map(esc).join(' · ')}</p>` : ''}</div>`).join(''); };
  $('#gQ').oninput = draw; draw();
});

/* ================= VÍDEOS ================= */
function videoList(vs) {
  if (!vs.length) return '<p class="empty">Vídeo en preparación para este tema.</p>';
  return `<div class="grid g2">${vs.map(v => `<div class="vcard"><video controls preload="none" playsinline ${v.poster ? `poster="${esc(v.poster)}"` : ''}><source src="${esc(v.file)}" type="video/mp4">${v.vtt ? `<track kind="subtitles" srclang="es" label="Español" src="${esc(v.vtt)}">` : ''}</video><div class="b"><h3>${v.topic} · ${esc(v.title)}</h3><span class="pill">⏱ ${esc(v.duration || '')}</span><span class="pill">💬 subtítulos</span><a class="pill" href="#/tema/${v.topic}">abrir tema →</a></div></div>`).join('')}</div>
  <p class="hint">Voz sintética y diapositivas generadas a partir de los apuntes del tema. Los subtítulos van incrustados.</p>`;
}
route(/^\/videos$/, () => { main.innerHTML = `<h1 class="page">🎬 Vídeos por tema</h1>${videoList(D.videos || [])}`; });
route(/^\/podcast$/, () => {
  const ps = D.podcast || [];
  main.innerHTML = `<h1 class="page">🎧 Podcast · Médica sin dramas</h1><p class="hint">Lucía y Dani repasan lo más importante de cada bloque, con el porqué y las trampas de examen. Voces sintéticas. Escúchalo andando, en el bus o antes de dormir.</p>
  ${ps.length ? ps.map(p => `<div class="card"><h3>Episodio ${p.n} · ${esc(p.title)}</h3><audio controls preload="none" style="width:100%" src="${esc(p.file)}"></audio><div class="row" style="margin-top:8px"><span class="pill">⏱ ${p.minutes} min</span><span class="pill">${esc(BLOCK_NAME[p.block] || '')}</span><label class="hint">Velocidad <select class="spd">${[1, 1.15, 1.25, 1.5, 1.75, 2].map(v => `<option ${v === 1 ? 'selected' : ''}>${v}</option>`).join('')}</select></label></div><details><summary class="btn small" style="margin-top:8px">📄 Transcripción</summary><div class="expl" style="white-space:pre-wrap">${esc(p.text.replace(/\*\*/g, ''))}</div></details></div>`).join('') : '<p class="empty">Episodios en preparación.</p>'}`;
  $$('.spd').forEach(sel => sel.onchange = () => { sel.closest('.card').querySelector('audio').playbackRate = +sel.value; });
});
route(/^\/logros$/, () => {
  const L = levelInfo();
  main.innerHTML = `<h1 class="page">🏅 Logros y progreso</h1>
  <div class="card"><h3>Nivel ${L.n} · ${esc(L.name)}</h3><div class="bar"><i style="width:${L.p}%"></i></div><p class="hint">${S.xp} XP${L.next ? ` · ${L.toNext} XP para «${esc(L.next)}»` : ' · nivel máximo'}. Acierto +10 XP · fallo +2 · flashcard +3 · caso +30 · tema dominado +50.</p>
  <div class="row">${LEVELS.map(([x, n], i) => `<span class="pill" style="${i + 1 <= L.n ? 'background:var(--sel);color:var(--brand)' : ''}">${i + 1}. ${esc(n)} (${x})</span>`).join('')}</div></div>
  <div class="card"><h3>Insignias</h3><div class="badges">${BADGES.map(([id, e, n, d]) => `<div class="badge ${S.badges[id] ? '' : 'locked'}"><div class="e">${e}</div><div class="n">${n}</div><div class="d">${d}</div></div>`).join('')}</div></div>
  <div class="card"><h3>Últimos 14 días</h3><div class="row" style="align-items:flex-end;gap:6px;height:120px">${Array.from({ length: 14 }, (_, i) => { const d = new Date(); d.setDate(d.getDate() - 13 + i); const k = d.toISOString().slice(0, 10); const q = (S.days[k] || {}).q || 0; return `<div title="${k}: ${q} preguntas" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:4px"><div style="width:100%;border-radius:8px 8px 3px 3px;background:var(--grad);height:${Math.min(100, q / Math.max(1, S.goal) * 100)}px;min-height:3px"></div><small class="hint">${d.getDate()}</small></div>`; }).join('')}</div></div>`;
});

/* ================= MULTIRRESPUESTA ================= */
const MQ = {}; TOPICS.forEach(t => (t.multi_questions || []).forEach(q => { q.topic = t.id; q.src = 'nueva'; MQ[q.id] = q; }));
// históricas multirrespuesta reales (respuesta: corrección de la auditoría si existe; si no, la marcada en el recopilatorio)
H.filter(h => h.type === 'multirrespuesta' && h.opts.length >= 4 && !/imagen|figura|foto|radiograf[ií]a adjunta/i.test(h.stem)).forEach(h => {
  const aud = h.audit || {}; let ans = h.opts.map((o, i) => o.ok ? i : -1).filter(i => i >= 0);
  if (aud.correct_options && aud.correct_options.length > 1) { const ix = aud.correct_options.map(k => h.opts.findIndex(o => o.k === k)).filter(i => i >= 0); if (ix.length) ans = ix; }
  MQ['H-' + h.id] = { id: 'H-' + h.id, topic: h.topic, src: 'histórica', stem: h.stem, options: h.opts.map(o => o.t), answers: ans, explanation: aud.comment ? `Revisión: ${aud.comment}` : 'Pregunta real de los recopilatorios; respuesta según lo marcado.', why: [], historical: [h.id], difficulty: 2, audit_flag: aud.marked_answer_ok === false };
});
const ALLMQ = Object.values(MQ);
function scoreMulti(q, sel, mode, pen) {
  const A = new Set(q.answers), n = A.size; const hit = sel.filter(i => A.has(i)).length, bad = sel.filter(i => !A.has(i)).length;
  const exact = hit === n && bad === 0;
  if (!sel.length) return { pts: 0, exact: false, blank: true };
  if (mode === 'todo') return { pts: exact ? 1 : -pen, exact };
  if (mode === 'parcial0') return { pts: Math.max(0, (hit - bad) / n), exact };
  return { pts: (hit - bad) / n, exact };   // parcial con negativos
}
const MODE_TXT = { todo: 'Todo o nada (+1 si marcas exactamente las correctas; si no, −penalización)', parcial0: 'Parcial: +1/n por cada correcta marcada, −1/n por cada incorrecta (mínimo 0 por pregunta)', parcial: 'Parcial con negativos: +1/n por correcta, −1/n por incorrecta (puede restar)' };
function mqHtml(q, i) {
  return `<div class="qcard" data-mq="${q.id}"><div class="row" style="justify-content:space-between"><span class="hint"><b>${i + 1}.</b> ${q.topic} · ${q.src === 'histórica' ? '🗂 pregunta real de examen' : '✨ estilo profesor'}${q.style ? ' · ' + esc(q.style) : ''}</span><span class="pill">${q.answers.length > 1 ? 'Varias correctas' : 'Marca las correctas'}</span></div>
  <div class="qstem">${esc(q.stem)}</div>${q.options.map((o, k) => `<label class="opt mopt" data-i="${k}"><input type="checkbox" style="margin-top:4px"> <span class="lt">${'abcdefghijklmnop'[k]}</span><span>${esc(o)}</span></label>`).join('')}<div class="fb"></div></div>`;
}
function mqCorrect(card, q, mode, pen) {
  const sel = $$('.mopt', card).filter(l => $('input', l).checked).map(l => +l.dataset.i); const A = new Set(q.answers);
  $$('.mopt', card).forEach(l => { const i = +l.dataset.i; $('input', l).disabled = true; if (A.has(i)) l.classList.add('ok'); else if (sel.includes(i)) l.classList.add('bad'); });
  const r = scoreMulti(q, sel, mode, pen);
  $('.fb', card).innerHTML = `<div class="expl"><b>${r.blank ? 'En blanco' : r.exact ? '✔ Perfecta' : '✘ No exacta'}</b> · puntos: <b>${r.pts.toFixed(2)}</b> · correctas: <b>${q.answers.map(i => 'abcdefghijklmnop'[i]).join(', ')}</b>${q.audit_flag ? ' <span class="pill" style="background:#FFE4E6;color:#BE123C">la respuesta marcada en el recopilatorio era dudosa; se usa la revisada</span>' : ''}
   <p>${esc(q.explanation || '')}</p>${(q.why || []).length ? `<details open><summary>Opción por opción</summary><ul>${q.why.map((w, k) => `<li><b>${'abcdefghijklmnop'[k]}</b> ${A.has(k) ? '✔' : '✘'} ${esc(w)}</li>`).join('')}</ul></details>` : ''}
   <p class="hint"><a href="#/tema/${q.topic}">Repasar el tema ${q.topic}</a></p></div>`;
  return { sel, ...r };
}
route(/^\/multi$/, () => {
  const nNew = ALLMQ.filter(q => q.src === 'nueva').length, nH = ALLMQ.length - nNew;
  main.innerHTML = `<h1 class="page">✅ Multirrespuesta</h1>
  <div class="warn-banner">La guía 2025/26 describe un test de respuesta única. Si este año el examen es <b>multirrespuesta</b>, practica aquí: ${nNew} preguntas nuevas al estilo del profesor y ${nH} preguntas reales de los recopilatorios. El sistema de puntuación oficial no está publicado: elige uno.</div>
  <div class="card grid g2"><div><h3>Qué preguntas</h3>
    <p><label>Origen <select id="mO"><option value="all">Todas</option><option value="nueva">Solo nuevas (estilo profesor)</option><option value="histórica">Solo reales de examen</option></select></label></p>
    <div class="chips">${['D', 'R', 'P', 'C'].map(b => `<label><input type="checkbox" class="mB" value="${b}" checked> ${BLOCK_NAME[b]}</label>`).join('<br>')}</div>
    <p><label>Tema concreto <select id="mT"><option value="">Todos</option>${TOPICS.map(t => `<option value="${t.id}">${t.id} · ${esc(t.title.slice(0, 50))}</option>`).join('')}</select></label></p></div>
   <div><h3>Cómo</h3><p><label>Nº de preguntas <input type="number" id="mN" value="20" min="5" max="150"></label></p>
    <p><label>Tiempo (min, 0 = sin límite) <input type="number" id="mM" value="30" min="0"></label></p>
    <p><label>Puntuación <select id="mS">${Object.entries(MODE_TXT).map(([k, v]) => `<option value="${k}">${v}</option>`).join('')}</select></label></p>
    <p><label>Penalización (todo o nada) <input type="number" id="mP" value="0.33" step="0.05" min="0" max="1"></label></p>
    <p><label><input type="checkbox" id="mF" checked> Corregir cada pregunta al momento (si no, al entregar)</label></p>
    <button class="btn primary big" id="mGo">▶ Empezar</button></div></div>`;
  $('#mGo').onclick = () => {
    const bs = $$('.mB').filter(c => c.checked).map(c => c.value), o = $('#mO').value, tt = $('#mT').value;
    let pool = ALLMQ.filter(q => T[q.topic] && (tt ? q.topic === tt : bs.includes(examBlock(q.topic))) && (o === 'all' || q.src === o));
    if (!pool.length) { alert('No hay preguntas con esa selección.'); return; }
    runMulti({ qs: shuffle(pool).slice(0, +$('#mN').value), minutes: +$('#mM').value, mode: $('#mS').value, pen: +$('#mP').value, instant: $('#mF').checked });
  };
});
function runMulti(cfg) {
  const t0 = Date.now(); let done = false, tm = null;
  main.innerHTML = `<div class="row" style="justify-content:space-between"><h2 style="margin:0;border:0">✅ Multirrespuesta · ${cfg.qs.length} preguntas</h2><div class="row"><span class="timer" id="mTm"></span><button class="btn primary" id="mEnd">Entregar</button></div></div><p class="hint">${MODE_TXT[cfg.mode]}</p>
   <div class="grid" id="mL">${cfg.qs.map(mqHtml).join('')}</div><p><button class="btn primary big" id="mEnd2">Entregar y ver nota</button></p>`;
  const res = {};
  $$('#mL .qcard').forEach(card => { const q = MQ[card.dataset.mq];
    if (cfg.instant) card.insertAdjacentHTML('beforeend', '<button class="btn small mchk" style="margin-top:8px">Corregir</button>');
    const b = $('.mchk', card); if (b) b.onclick = () => { if (res[q.id]) return; res[q.id] = mqCorrect(card, q, cfg.mode, cfg.pen); b.remove(); logAnswer(q.id, res[q.id].sel, res[q.id].exact); }; });
  const finish = () => { if (done) return; done = true; clearInterval(tm);
    $$('#mL .qcard').forEach(card => { const q = MQ[card.dataset.mq]; if (!res[q.id]) { res[q.id] = mqCorrect(card, q, cfg.mode, cfg.pen); logAnswer(q.id, res[q.id].sel, res[q.id].exact, true); } $$('.mchk', card).forEach(x => x.remove()); });
    const pts = Object.values(res).reduce((s, r) => s + r.pts, 0), ex = Object.values(res).filter(r => r.exact).length, nota = Math.max(0, pts / cfg.qs.length * 10);
    S.attempts.push({ date: Date.now(), title: 'Multirrespuesta', mode: 'multi', score: Math.max(0, pts), max: cfg.qs.length, correct: ex, wrong: cfg.qs.length - ex, blank: Object.values(res).filter(r => r.blank).length, blocksPass: nota >= 5 });
    gain(20, null, 'e'); save(); if (nota >= 5) confetti();
    main.insertAdjacentHTML('afterbegin', `<div class="hero" style="min-height:0"><h1>Nota: ${nota.toFixed(2)} / 10</h1><p>${ex} de ${cfg.qs.length} preguntas perfectas · ${pts.toFixed(2)} puntos · ${nota >= 5 ? '¡Aprobado! 🎉' : 'Repasa las explicaciones de abajo: así se sube nota.'}</p><div class="row"><a class="btn" href="#/multi">Otra ronda</a></div></div>`); window.scrollTo(0, 0); };
  $('#mEnd').onclick = $('#mEnd2').onclick = () => { if (confirm('¿Entregar?')) finish(); };
  if (cfg.minutes) { const end = t0 + cfg.minutes * 60000; const tick = () => { const r = Math.max(0, end - Date.now()); const el = $('#mTm'); if (!el) { clearInterval(tm); return; } el.textContent = `${Math.floor(r / 60000)}:${String(Math.floor(r / 1000) % 60).padStart(2, '0')}`; if (!r) finish(); }; tick(); tm = setInterval(tick, 1000); cleanup = () => clearInterval(tm); }
}

/* ================= AJUSTES / DATOS ================= */
route(/^\/ajustes$/, () => {
  main.innerHTML = `<h1 class="page">Datos y ajustes</h1>
  <div class="card"><h3>Apariencia</h3><button class="btn" id="thm2">◐ Cambiar modo claro / oscuro</button></div>
  <div class="card"><h3>Exportar / importar progreso</h3><p class="hint">Tu progreso se guarda solo en este navegador (localStorage). Exporta un archivo para copiarlo a otro dispositivo.</p>
   <div class="row"><button class="btn primary" id="exp">⬇ Exportar progreso (JSON)</button><label class="btn">⬆ Importar <input type="file" id="imp" accept="application/json" hidden></label><button class="btn danger" id="rst">Borrar todo el progreso</button></div></div>
  <div class="card"><h3>Contenido</h3><p>Generado: ${esc(D.generated || '')}. ${TOPICS.length} temas · ${ALLQ.length} preguntas · ${Object.keys(FC).length} flashcards · ${Object.keys(CASES).length} casos · ${H.length} preguntas históricas · ${GLOSS.length} términos.</p></div>
  <div class="card"><h3>Atajos</h3><p><span class="kbd">/</span> buscar · <span class="kbd">Espacio</span> voltear flashcard · <span class="kbd">1–4</span> calificar flashcard</p></div>`;
  $('#thm2').onclick = () => $('#themeBtn').click();
  $('#exp').onclick = () => { const b = new Blob([JSON.stringify(S, null, 1)], { type: 'application/json' }); const a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = `vmm_progreso_${new Date().toISOString().slice(0, 10)}.json`; a.click(); };
  $('#imp').onchange = e => { const f = e.target.files[0]; if (!f) return; f.text().then(t => { try { const o = JSON.parse(t); if (!o || o.v !== 1) throw new Error('formato'); S = Object.assign(fresh(), o); save(); alert('Progreso importado.'); render(); } catch (err) { alert('Archivo no válido.'); } }); };
  $('#rst').onclick = () => { if (confirm('¿Borrar todo el progreso de este navegador? No se puede deshacer.')) { S = fresh(); save(); render(); } };
});

/* ================= BUSCADOR GLOBAL ================= */
let IDX = null;
function buildIndex() {
  IDX = [];
  TOPICS.forEach(t => {
    IDX.push({ k: 'Tema', title: `${t.id} · ${t.title}`, href: `#/tema/${t.id}`, text: t.title });
    const div = document.createElement('div'); div.innerHTML = t.html || '';
    div.querySelectorAll('h2,h3').forEach((h, i) => { if (!h.id) h.id = `${t.id}-s${i}`; let txt = h.textContent; let n = h.nextElementSibling, c = 0; while (n && c < 4 && !/^H[23]$/.test(n.tagName)) { txt += ' ' + n.textContent; n = n.nextElementSibling; c++; }
      IDX.push({ k: 'Apuntes', title: `${t.id} · ${h.textContent}`, href: `#/tema/${t.id}?sec=${encodeURIComponent(h.id)}`, text: txt }); });
    (t.postits || []).forEach(p => IDX.push({ k: 'Post-it', title: p.title, href: `#/tema/${t.id}?tab=postits`, text: p.title + ' ' + p.body }));
    (t.cases || []).forEach(c => IDX.push({ k: 'Caso', title: c.title, href: `#/caso/${c.id}`, text: c.title }));
  });
  ALLQ.forEach(q => IDX.push({ k: 'Pregunta', title: q.stem.slice(0, 110), href: `#/tema/${q.topic}?tab=preguntas`, text: q.stem + ' ' + q.options.join(' ') }));
  GLOSS.forEach(g => IDX.push({ k: 'Glosario', title: `${g.term} — ${g.simple}`, href: `#/glosario/${encodeURIComponent(g.term)}`, text: g.term + ' ' + g.simple + ' ' + g.academic }));
  const norm = s => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
  IDX.forEach(x => { x.n = norm(x.text + ' ' + x.title); x.nt = norm(x.title); });
  IDX.norm = norm;
}
const sIn = $('#globalSearch'), sOut = $('#searchResults');
sIn.addEventListener('input', () => {
  const q = sIn.value.trim(); if (q.length < 2) { sOut.hidden = true; return; }
  if (!IDX) buildIndex(); const terms = IDX.norm(q).split(/\s+/);
  const res = IDX.map(x => ({ x, s: terms.every(t => x.n.includes(t)) ? (terms.every(t => x.nt.includes(t)) ? 3 : 1) + (x.k === 'Glosario' || x.k === 'Tema' ? 1 : 0) : 0 })).filter(r => r.s).sort((a, b) => b.s - a.s).slice(0, 40);
  sOut.innerHTML = res.map(r => `<a href="${r.x.href}" role="option"><span class="kind">${r.x.k}</span>${esc(r.x.title)}</a>`).join('') || '<div style="padding:10px" class="empty">Sin resultados</div>';
  sOut.hidden = false;
});
sOut.addEventListener('click', () => { sOut.hidden = true; sIn.value = ''; });
document.addEventListener('click', e => { if (!e.target.closest('.search')) sOut.hidden = true; });
document.addEventListener('keydown', e => { if (e.key === '/' && !/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)) { e.preventDefault(); sIn.focus(); } if (e.key === 'Escape') sOut.hidden = true; });

render();
})();
