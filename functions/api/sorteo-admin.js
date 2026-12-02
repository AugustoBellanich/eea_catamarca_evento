// POST /api/sorteo-admin: para la organización, desde sorteo.html. Protegido con CLAVE_SORTEO (o CLAVE_METRICAS si no
// hay una propia), cargada en Cloudflare, nunca en el repo.
//   {clave, accion: "estado"}           cantidad de inscriptos y los que ya salieron sorteados
//   {clave, accion: "sortear"}          saca el siguiente (1 = ganador, después suplentes), al azar entre los que quedan
//   {clave, accion: "borrar", confirmar: "BORRAR"}  borra toda la lista (al entregar el premio)
const json = (datos, estado = 200) =>
  new Response(JSON.stringify(datos), { status: estado, headers: { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" } });

async function estado(DB) {
  const total = await DB.prepare("SELECT COUNT(*) AS n FROM sorteo").first();
  const salidos = await DB.prepare("SELECT orden, correo, recibido FROM sorteo WHERE orden IS NOT NULL ORDER BY orden").all();
  return { inscriptos: total.n, sorteados: salidos.results };
}

export async function onRequestPost({ request, env }) {
  const clave = env.CLAVE_SORTEO || env.CLAVE_METRICAS;
  if (!env.DB || !clave) return json({ error: "no configurado" }, 503);
  let d; try { d = JSON.parse((await request.text()).slice(0, 1000)); } catch (_) { return json({ error: "formato" }, 400); }
  if (!d || d.clave !== clave) return json({ error: "clave" }, 401);

  if (d.accion === "sortear") {
    const quedan = await env.DB.prepare("SELECT id FROM sorteo WHERE orden IS NULL").all();
    if (!quedan.results.length) return json({ error: "no quedan inscriptos" }, 409);
    // azar criptográfico, sin sesgo de módulo
    const n = quedan.results.length, lim = Math.floor(2 ** 32 / n) * n, r = new Uint32Array(1);
    do crypto.getRandomValues(r); while (r[0] >= lim);
    const elegido = quedan.results[r[0] % n].id;
    const max = await env.DB.prepare("SELECT COALESCE(MAX(orden), 0) AS m FROM sorteo").first();
    await env.DB.prepare("UPDATE sorteo SET orden = ? WHERE id = ?").bind(max.m + 1, elegido).run();
    return json(await estado(env.DB));
  }
  if (d.accion === "borrar") {
    if (d.confirmar !== "BORRAR") return json({ error: "falta confirmar" }, 400);
    await env.DB.prepare("DELETE FROM sorteo").run();
    return json(await estado(env.DB));
  }
  return json(await estado(env.DB));
}
