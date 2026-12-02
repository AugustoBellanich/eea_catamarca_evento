// GET /api/resumen?clave=…[&dia=AAAA-MM-DD]: todo lo que pasó, para la EEA y para panel.html (en vivo).
// Protegido con la variable de entorno CLAVE_METRICAS (se carga en Cloudflare, nunca en el repo).
// dia: solo los eventos de ese día (hora argentina, según la hora del teléfono); sin dia, todo.
// Cuidado con el cupo gratuito de D1 (5 millones de filas leídas por día): cada consulta grande recorre la tabla entera,
// así que son pocas (5) y la respuesta se guarda 3 minutos en la caché de Cloudflare. El panel pide cada 5 minutos.
// (utilidades repetidas en cada archivo: en Pages Functions cada archivo de functions/ es una ruta)
const json = (datos, estado = 200, extra = {}) =>
  new Response(JSON.stringify(datos), { status: estado, headers: { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store", ...extra } });
const CACHE_SEG = 180;

export async function onRequestGet({ request, env, waitUntil }) {
  if (!env.DB || !env.CLAVE_METRICAS) return json({ error: "no configurado" }, 503);
  const url = new URL(request.url);
  if (url.searchParams.get("clave") !== env.CLAVE_METRICAS) return json({ error: "clave" }, 401);
  const dia = /^\d{4}-\d{2}-\d{2}$/.test(url.searchParams.get("dia") || "") ? url.searchParams.get("dia") : null;

  // caché compartida (la clave ya se comprobó): varias pantallas o recargas leen la base una sola vez cada 3 minutos
  const cache = caches.default, llave = new Request(`${url.origin}/api/resumen-cache?dia=${dia || "todo"}`);
  const guardado = url.searchParams.has("fresco") ? null : await cache.match(llave);
  if (guardado) return new Response(guardado.body, { headers: { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store", "X-Resumen": "cache" } });

  const W = dia ? "WHERE date(coalesce(hora, recibido), '-3 hours') = ?1" : "";
  const WE = dia ? "WHERE date(recibido, '-3 hours') = ?1" : "";
  const q = (sql) => { const s = env.DB.prepare(sql); return (dia && sql.includes("?1") ? s.bind(dia) : s).all().then((r) => r.results); };
  const [tot, porEvento, porDetalle, franjas, origenes, encuestas, sorteo] = await Promise.all([
    q(`SELECT COUNT(DISTINCT dispositivo) AS visitantes, COUNT(DISTINCT sesion) AS sesiones, COUNT(*) AS eventos_total,
         MAX(recibido) AS ultimo FROM eventos ${W}`),
    q(`SELECT evento, COUNT(*) AS veces, COUNT(DISTINCT dispositivo) AS personas FROM eventos ${W} GROUP BY evento ORDER BY veces DESC`),
    // detalle de lo que tiene detalle (estación, póster, empresa, enlace, capa…): una sola recorrida para todo
    q(`SELECT evento, detalle, COUNT(*) AS veces, COUNT(DISTINCT dispositivo) AS personas FROM eventos ${W}
         ${W ? "AND" : "WHERE"} evento NOT IN ('visita') AND detalle IS NOT NULL AND detalle <> ''
         GROUP BY evento, detalle ORDER BY evento, personas DESC`),
    // personas activas por media hora (hora argentina)
    q(`SELECT strftime('%H:', coalesce(hora, recibido), '-3 hours') ||
              CASE WHEN CAST(strftime('%M', coalesce(hora, recibido)) AS INTEGER) < 30 THEN '00' ELSE '30' END AS franja,
              COUNT(DISTINCT dispositivo) AS personas, COUNT(*) AS eventos
         FROM eventos ${W} GROUP BY franja ORDER BY franja`),
    // primera entrada de cada teléfono: por el QR de la entrada, por el QR de una estación o directo (enlace, WhatsApp…)
    q(`SELECT origen, COUNT(*) AS personas FROM (
         SELECT substr(detalle, 1, instr(detalle || '|', '|') - 1) AS origen,
                ROW_NUMBER() OVER (PARTITION BY dispositivo ORDER BY hora) AS n
         FROM eventos ${W} ${W ? "AND" : "WHERE"} evento = 'visita') WHERE n = 1 GROUP BY origen ORDER BY personas DESC`),
    q(`SELECT respuestas FROM encuestas ${WE}`),
    q(`SELECT COUNT(*) AS anotados FROM sorteo ${WE}`), // solo la cantidad: los correos no salen de sorteo-admin
  ]);

  const det = (ev) => porDetalle.filter((r) => r.evento === ev).map(({ detalle, veces, personas }) => ({ detalle, veces, personas }));
  const pers = (ev) => (porEvento.find((r) => r.evento === ev) || {}).personas || 0;
  // visita: "origen|modo|idioma|pantalla" → teléfono o computadora, modo de la app
  const encuesta = {};
  encuestas.forEach(({ respuestas }) => {
    let r; try { r = JSON.parse(respuestas); } catch (_) { return; }
    Object.entries(r).forEach(([k, v]) => (Array.isArray(v) ? v : [v]).forEach((x) => {
      encuesta[k] = encuesta[k] || {}; encuesta[k][x] = (encuesta[k][x] || 0) + 1; }));
  });
  const datos = {
    dia: dia || "todo", generado: new Date().toISOString(), ...tot[0],
    recorrido_completo: pers("recorrido_completo"), encuestas: encuestas.length, sorteo_anotados: sorteo[0].anotados,
    origenes, franjas, eventos: porEvento,
    fichas: det("ficha"), sellos: det("sello"), qr: [...det("qr").map((r) => ({ evento: "qr", ...r })), ...det("escanear").map((r) => ({ evento: "escanear", ...r }))],
    posters: det("poster"), empresas: det("sponsor"), servicios: [...det("servicio_ficha"), ...det("servicio_contacto")],
    enlaces: det("enlace"), capas: det("capa"), modos: det("modo"), como_llegar: det("como_llegar"), foto: det("foto_compartir"),
    encuesta,
  };
  const cuerpo = JSON.stringify(datos);
  waitUntil(cache.put(llave, new Response(cuerpo, { headers: { "Content-Type": "application/json", "Cache-Control": `max-age=${CACHE_SEG}` } })));
  return new Response(cuerpo, { headers: { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store", "X-Resumen": "base" } });
}
