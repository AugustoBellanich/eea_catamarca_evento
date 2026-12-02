// POST /api/sorteo: anota un correo en el sorteo del pasaporte (config.js, "sorteo").
// Único dato personal del sitio: el correo, con consentimiento, solo para avisar al ganador; no se cruza con las métricas
// ni con la encuesta. Un correo por teléfono ("equipo": número al azar propio del sorteo); se cierra en SORTEO_CIERRE.
// (utilidades repetidas en cada archivo: en Pages Functions cada archivo de functions/ es una ruta)
const json = (datos, estado = 200) =>
  new Response(JSON.stringify(datos), { status: estado, headers: { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" } });

function mismoSitio(request) {
  const origen = request.headers.get("Origin");
  return !origen || origen === new URL(request.url).origin;
}
async function cuerpo(request, tope = 2000) {
  const txt = await request.text();
  if (txt.length > tope) return null;
  try { return JSON.parse(txt); } catch (_) { return null; }
}

// Fin de la inscripción (hora argentina): fin del 3/12/2026, salvo que se fije SORTEO_CIERRE en Cloudflare.
const CIERRE = "2026-12-04T03:00:00Z";
const SELLOS_MINIMOS = 13; // pasaporte completo (igual que config.js)
const correoValido = (c) => typeof c === "string" && c.length <= 120 && /^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i.test(c);
const idValido = (v) => typeof v === "string" && /^[A-Za-z0-9-]{8,40}$/.test(v);

export async function onRequestPost({ request, env }) {
  if (!env.DB) return json({ error: "base no configurada" }, 503);
  if (!mismoSitio(request)) return json({ error: "origen" }, 403);
  if (Date.now() > Date.parse(env.SORTEO_CIERRE || CIERRE)) return json({ error: "cerrado" }, 410);
  const d = await cuerpo(request);
  if (!d || !idValido(d.equipo) || d.acepto !== true) return json({ error: "formato" }, 400);
  const correo = String(d.correo || "").trim().toLowerCase();
  if (!correoValido(correo)) return json({ error: "correo" }, 400);
  const sellos = Number.isInteger(d.sellos) ? d.sellos : 0;
  if (sellos < SELLOS_MINIMOS) return json({ error: "pasaporte incompleto" }, 400);
  const yaEsta = await env.DB.prepare("SELECT equipo FROM sorteo WHERE correo = ?").bind(correo).first();
  if (yaEsta && yaEsta.equipo !== d.equipo) return json({ ok: true, repetido: true }); // ese correo ya participa
  // el mismo teléfono puede corregir su correo: se reemplaza el anterior
  await env.DB.batch([
    env.DB.prepare("DELETE FROM sorteo WHERE equipo = ? AND orden IS NULL").bind(d.equipo),
    env.DB.prepare("INSERT INTO sorteo (correo, equipo, recibido, sellos) VALUES (?, ?, ?, ?) ON CONFLICT DO NOTHING")
      .bind(correo, d.equipo, new Date().toISOString(), sellos),
  ]);
  return json({ ok: true });
}
