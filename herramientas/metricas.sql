-- Base D1 de métricas anónimas del mapa (Cloudflare). Se ejecuta una vez en la consola de la base.
-- Sin datos personales: "dispositivo" es un número al azar generado en el teléfono; no se guarda la IP.
CREATE TABLE IF NOT EXISTS eventos (
  id          INTEGER PRIMARY KEY AUTOINCREMENT,
  recibido    TEXT NOT NULL,          -- hora del servidor (UTC)
  dispositivo TEXT NOT NULL,          -- número al azar por teléfono
  sesion      TEXT,                   -- número al azar por apertura del sitio
  hora        TEXT,                   -- hora del teléfono (UTC)
  evento      TEXT NOT NULL,          -- ficha, sello, como_llegar, foto_compartir… (functions/api/eventos.js)
  detalle     TEXT                    -- estación, modo (qr/gps), capa…
);
-- Sin índices a propósito (2/12/2026): cada índice suma una fila escrita por evento y el plan gratuito de D1 permite
-- 100.000 filas escritas por día. Con pocos miles de filas, las consultas del resumen andan bien sin ellos.

CREATE TABLE IF NOT EXISTS encuestas (
  dispositivo TEXT PRIMARY KEY,       -- una respuesta por teléfono (la última vale)
  recibido    TEXT NOT NULL,
  respuestas  TEXT NOT NULL           -- JSON: {"procedencia": "valle_viejo", "interes": ["frutales", "charlas"], …}
);

-- Sorteo del pasaporte (único dato personal del sitio: el correo, con consentimiento, solo para avisar al ganador).
-- No se cruza con las métricas ni con la encuesta: "equipo" es otro número al azar, propio del sorteo.
-- Después de entregar el premio se borra todo desde sorteo.html ("Borrar la lista").
CREATE TABLE IF NOT EXISTS sorteo (
  id       INTEGER PRIMARY KEY AUTOINCREMENT,
  correo   TEXT NOT NULL UNIQUE,      -- en minúsculas
  equipo   TEXT NOT NULL UNIQUE,      -- un correo por teléfono
  recibido TEXT NOT NULL,
  sellos   INTEGER,
  orden    INTEGER                    -- 1 = ganador, 2 y 3 = suplentes; null = no salió
);

-- Consultas útiles (pegar en la consola de D1):
-- Visitantes distintos:          SELECT COUNT(DISTINCT dispositivo) FROM eventos;
-- Fichas más vistas:             SELECT detalle, COUNT(DISTINCT dispositivo) p FROM eventos WHERE evento='ficha' GROUP BY detalle ORDER BY p DESC;
-- Sellos por QR o GPS:           SELECT detalle, COUNT(*) FROM eventos WHERE evento='sello' GROUP BY detalle;
-- Entradas por el QR general:    SELECT COUNT(DISTINCT dispositivo) FROM eventos WHERE evento='qr' AND detalle='entrada';
-- QR leídos por estación:        SELECT detalle, COUNT(DISTINCT dispositivo) FROM eventos WHERE evento='qr' GROUP BY detalle;
-- Escáner del pasaporte:         SELECT detalle, COUNT(*) FROM eventos WHERE evento='escanear' GROUP BY detalle;
-- Visitantes por hora (Arg.):    SELECT strftime('%H', hora, '-3 hours') h, COUNT(DISTINCT dispositivo) FROM eventos GROUP BY h;
-- Respuestas por procedencia:    SELECT json_extract(respuestas,'$.procedencia') v, COUNT(*) FROM encuestas GROUP BY v;
