// Configuración del sitio. Lo que dice "A COMPLETAR" se reemplaza antes de la jornada.
window.CONFIG = {
  titulo: "INTA a Puertas Abiertas",
  tituloCorto: "Puertas Abiertas",          // encabezado, al lado del logo
  subtituloCorto: "EEA Catamarca · Sumalao",
  // Logos oficiales del aniversario 70 (archivos de Comunicación, sin modificar): color y blanco (negativo).
  logo: "img/logo-inta70-blanco-izquierda.png",        // sobre fondo azul: bienvenida y encabezado
  logoColor: "img/logo-inta70-color-izquierda.png",    // sobre fondo blanco: pin lejano y marco de la foto
  subtitulo: "70 años · EEA Catamarca · Sumalao",
  fecha: "3 de diciembre de 2026",
  fechaISO: "2026-12-03",
  // Dirección pública del sitio: la usan los QR impresos (herramientas/qr_imprimibles.py) y el escáner del pasaporte.
  sitioPublico: "https://inta70-catamarca.pages.dev/",
  anioInicio: 1956, anioActual: 2026,       // el sello de la bienvenida cuenta los años (INTA se creó en 1956) // día de la jornada: la agenda marca "Ahora" y "Próximo" solo ese día

  // Centro del predio (del KML de Augusto, 19/11/2026). Al cargar, el mapa se ajusta al límite del predio.
  centro: [-28.4686, -65.7277],
  zoom: 16,

  // Imagen base. Esri World Imagery con atribución; revisar sus términos antes de publicar.
  // Cuando esté el ortomosaico del dron: teselas en /teselas/{z}/{x}/{y}.png y cambiar acá.
  teselas: {
    url: "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}",
    atribucion: "Imagen: Esri, Maxar, Earthstar Geographics",
    zoomMax: 17,      // zoom con foto real asegurado en la zona (al cargar se consulta si hay más detalle)
    zoomTope: 19.5,   // hasta dónde se deja acercar en modo satelital (se amplía la mejor foto disponible)
    // Consulta de disponibilidad de Esri: dice en qué zoom hay foto para un punto. Vacío para no consultar.
    disponibilidad: "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tilemap/{z}/{y}/{x}/1/1",
  },

  // Zonas del recorrido (propuesta para revisar con la organización). El color va en el disco de cada estación.
  // Cronograma del 1/12/2026: laboratorios 1-3, frutales 4, 7 y 8, cultivos 5 y 10, producción animal 6 y 11,
  // encuentro 9, 12 (pósters) y SUM.
  zonas: {
    frutales:     { nombre: "Frutales",            color: "#2e7d32" },
    laboratorios: { nombre: "Laboratorios",        color: "#00838f" },
    cultivos:     { nombre: "Cultivos",            color: "#e65100" },
    ganaderia:    { nombre: "Producción animal",   color: "#6d4c41" },
    encuentro:    { nombre: "Encuentro y charlas", color: "#8e24aa" },
  },

  // Niveles de detalle del mapa (zoom de Leaflet):
  //   menos de "paradas": solo el pin de INTA · desde "paradas": ingresos y paradas · desde "lotes": frutitas y nombres
  // Vista al entrar (después de la portada): cerca del ingreso principal, donde la gente lee el QR, con el ingreso abajo
  // en la pantalla (abajo: fracción del alto) para que se vea hacia dónde se camina. Augusto, 3/12/2026.
  vistaInicial: { centro: [-28.4726797, -65.728587], zoom: 17.5, abajo: 0.72 },
  zoomParadas: 15,
  zoomLotes: 17,

  // Agenda y avisos: enlaces CSV de una planilla de Google publicada en la web (Archivo → Compartir → Publicar en la web,
  // una hoja por enlace, formato CSV). Vacíos: se usa datos/agenda.js. Se consultan cada minuto mientras haya señal.
  agendaCSV: "",
  avisosCSV: "",

  // Sectores con un solo ingreso abierto el día del evento: "Cómo llegar" entra y sale solo por ahí.
  accesos: { "Sector 2": "Ingreso sector 2" },

  // Estación donde se dibujan las podadoras trabajando (su ficha: poda mecánica): van en el lote donde está su marcador.
  // Vacío: el cronograma del 1/12/2026 ya no tiene estación de poda de olivo.
  podaMecanica: "",

  // Empresas presentes en la jornada: cada una es un marcador del KML ("Empresa. …", ver kml_a_geojson.py) que abre su
  // tarjeta. servicio: símbolo del mapa de la empresa (Chelala: el tractor); las demás usan "empresa" con su id.
  // icono: dibujo de iconos.js según su actividad (no es el logo de la empresa). Capa propia: "Empresas y productores".
  // logo: archivo en img/sponsors/ (null: se muestra el nombre). texto y relación con el INTA: solo lo chequeable
  // (nota publicada por el INTA o lo que dice la propia empresa); sin fuente, no se menciona relación.
  empresas: [
    {
      id: "chelala", servicio: "maquinaria", corto: "Chelala",
      nombre: "Roberto Chelala",
      titulo: "Parque de maquinarias",
      texto: "Roberto Chelala acompaña la jornada con su parque de maquinarias.",
      logo: "img/sponsors/chelala.svg",
      url: "https://www.robertochelala.com.ar/",
    },
    {
      id: "schlab", icono: "clima", corto: "Schlab",
      nombre: "Schlab",
      titulo: "Schlab",
      texto: "Schlab acompaña la jornada. Los datos de sus estaciones se pueden consultar en línea, en su mapa.",
      logo: "img/sponsors/schlab.png", // enviado por Augusto (2/12/2026)
      url: "https://web.schlab.com.ar/",
      enlaces: [{ texto: "Ver el mapa de sus estaciones", url: "https://www.schlab.com.ar/fullmapa/" }],
    },
    {
      id: "alltecbio", icono: "biotecnologia", corto: "AllTecBio",
      nombre: "AllTecBio",
      titulo: "Soluciones biotecnológicas",
      // Nota del INTA (argentina.gob.ar/node/504843, julio de 2026): trabajo conjunto con el Laboratorio de Fitopatología.
      texto: "AllTecBio acompaña la jornada. Junto al INTA Catamarca trabaja en una solución biotecnológica para frutales de la región: el Laboratorio de Fitopatología evalúa una formulación a base de hongos benéficos.",
      logo: "img/sponsors/alltecbio.png", // enviado por Augusto (2/12/2026)
      url: "https://alltecbio.com/",
      enlaces: [{ texto: "Nota del INTA sobre el trabajo conjunto", url: "https://www.argentina.gob.ar/node/504843" }],
    },
    {
      id: "agritec", icono: "fertilizante", corto: "Agritec",
      nombre: "Agritec Global",
      titulo: "Nutrición de cultivos",
      texto: "Agritec Global, empresa de fertilizantes líquidos para la nutrición de cultivos, acompaña la jornada.",
      logo: "img/sponsors/agritec.png", // enviado por Augusto (2/12/2026)
      url: "https://agritecglobal.com/es",
    },
    {
      id: "elcardon", icono: "fotocabina", corto: "El Cardón",
      nombre: "El Cardón",
      titulo: "Servicios interactivos para eventos",
      texto: "El Cardón, empresa de fotocabinas, pantallas interactivas y otros servicios para eventos, acompaña la jornada.",
      logo: "img/sponsors/elcardon.png", logoOscuro: true, // logo enviado por Augusto (2/12/2026), sobre fondo negro
      url: "https://www.instagram.com/elcardoninteractivo/",
      textoUrl: "Ver su Instagram",
    },
  ],

  // Fichas de servicios del predio: se abren al tocar su símbolo en el mapa.
  fichasServicio: {
    // Espacio de productores (punto que marcó Augusto el 2/12/2026): genérico, sin nombres hasta tener la lista.
    productores: {
      rotulo: "Espacio de productores",
      titulo: "Productoras y productores de la región",
      texto: "Productoras y productores acompañan la jornada en este espacio. Acercate a conocer lo que hacen y producen.",
    },
    // Sensorización del campo (capa "Sensores del campo", datos/sensores.js). Texto según sensor-central (estado.md).
    sensores: {
      rotulo: "Sensorización del campo",
      titulo: "Sensores de PROYECTO SENSOR",
      subtitulo: "Laboratorio AGTECH · INTA EEA Catamarca",
      texto: "Equipos modulares y de bajo costo desarrollados en la EEA. Los módulos de suelo miden la humedad a tres profundidades y la temperatura del suelo; el de clima, la temperatura y la humedad del aire. Mandan los datos por radio (LoRa) a un receptor, que los sube a internet por WiFi para verlos en el celular o la computadora.",
      enlaces: [{ texto: "Conocé PROYECTO SENSOR", url: "https://sensor.augustobellanich.workers.dev/" }],
    },
    clima: {
      rotulo: "Servicio del predio",
      titulo: "Estación meteorológica automática",
      subtitulo: "NIMBUS THP · INTA EEA Catamarca",
      datos: [["Ubicación", "Sumalao, departamento Valle Viejo, Catamarca"]],
      texto: "Sus registros meteorológicos se pueden consultar en línea en SIGA, del INTA: entrá y elegí la estación «Sumalao – EEA Catamarca».",
      // bloques: título y texto debajo del texto principal (Augusto, 2/12/2026)
      bloques: [{
        titulo: "Conocé el clima de Catamarca",
        texto: "Descubrí las características y particularidades climáticas de nuestra provincia a través del SIGA del INTA y de las publicaciones agroclimáticas mensuales elaboradas por la EEA Catamarca. Accedé a información actualizada y generada en nuestro territorio para conocer mejor las condiciones locales, anticipar riesgos y tomar mejores decisiones productivas.",
      }],
      enlaces: [
        { texto: "Consultar los registros en SIGA", url: "https://siga.inta.gob.ar/#/" },
        { texto: "Publicaciones agroclimáticas de la EEA", url: "https://www.instagram.com/p/DfaEykUB--C/" },
      ],
    },
  },

  // Pasaporte: la estación se sella al abrir su QR o al pasar a menos de esta distancia (m).
  radioSello: 60,

  // Contacto institucional (dirección oficial de la EEA).
  contacto: "eeacatamarca@inta.gob.ar",

  // Instagram: cuenta oficial de la EEA. A COMPLETAR con Comunicación: el hashtag.
  instagram: "@intacatamarca",          // cuenta oficial de la EEA Catamarca (Augusto, 24/11/2026)
  hashtag: "#INTA70Catamarca",

  // Métricas de uso anónimas (metricas.js → functions/api/eventos.js). Sin nombre, contacto ni ubicación.
  metricas: { activo: true },

  // Sorteo entre quienes completan el pasaporte: dejan un correo (con consentimiento) y se sortea después de la jornada
  // desde sorteo.html. El correo no se cruza con las métricas ni con la encuesta y se borra al entregar el premio.
  // sellosMinimos y el cierre también están en functions/api/sorteo.js (SELLOS_MINIMOS, CIERRE): cambiarlos juntos.
  sorteo: {
    activo: true,
    sellosMinimos: 13,
    premio: "un producto INTA",
    cuando: "después de la jornada",
    cierre: "2026-12-03T23:59:59-03:00",
    responsable: "INTA EEA Catamarca",
  },

  // Encuesta breve, voluntaria y anónima (functions/api/encuesta.js). Se ofrece en el pasaporte y, una vez, al llegar
  // a "ofrecerConSellos" estaciones selladas. "id" de pregunta y de opción: minúsculas y guion bajo (así se guardan).
  // "varias": se pueden marcar varias opciones. Todas las preguntas son optativas.
  encuesta: {
    activa: true,
    ofrecerConSellos: 4,
    preguntas: [
      { id: "procedencia", texto: "¿Desde dónde venís?", opciones: [
        ["valle_viejo", "Valle Viejo"], ["capital", "San Fernando del V. de Catamarca"], ["otro_depto", "Otro departamento de Catamarca"],
        ["otra_provincia", "Otra provincia"] ] },
      { id: "perfil", texto: "¿Cómo te describís?", opciones: [
        ["productor", "Productor/a agropecuario/a"], ["estudiante_secundario", "Estudiante secundario/a"],
        ["estudiante_superior", "Estudiante terciario/universitario"], ["docente", "Docente"],
        ["tecnico", "Técnico/a o profesional del agro"], ["empresa", "Empresa o cooperativa"],
        ["organismo", "Organismo público o institución"], ["publico", "Público en general"] ] },
      { id: "edad", texto: "Edad", opciones: [
        ["menos_18", "Menos de 18"], ["18_29", "18 a 29"], ["30_44", "30 a 44"], ["45_59", "45 a 59"], ["60_mas", "60 o más"] ] },
      { id: "primera_vez", texto: "¿Es tu primera visita a la EEA Catamarca?", opciones: [["si", "Sí"], ["no", "No, ya vine antes"]] },
      { id: "como_se_entero", texto: "¿Cómo te enteraste de la jornada?", varias: true, opciones: [
        ["redes_inta", "Redes de INTA"], ["escuela", "Escuela o institución"], ["medios", "Radio, TV o diario"],
        ["conocidos", "Por conocidos"], ["trabajo", "Por mi trabajo"], ["otro", "Otro"] ] },
      { id: "interes", texto: "¿Qué te interesó más?", varias: true, opciones: [
        ["frutales", "Frutales"], ["laboratorios", "Laboratorios"], ["cultivos", "Cultivos y aromáticas"],
        ["ganaderia", "Producción animal"], ["charlas", "Charlas"], ["riego", "Riego y agua"] ] },
      { id: "vinculo", texto: "¿Te interesa que INTA te acompañe con capacitación o asistencia técnica?", opciones: [
        ["si", "Sí"], ["ya_trabajo", "Ya trabajo con INTA"], ["no", "Por ahora no"] ] },
      { id: "valoracion", texto: "¿Qué te pareció la jornada?", opciones: [
        ["5", "Excelente"], ["4", "Muy buena"], ["3", "Buena"], ["2", "Regular"], ["1", "Mala"] ] },
      { id: "mapa", texto: "¿Te sirvió este mapa?", opciones: [["mucho", "Sí, mucho"], ["algo", "Algo"], ["poco", "Poco"]] },
    ],
  },

  // Concurso de fotos: queda apagado hasta que la organización apruebe las bases.
  concurso: {
    activo: false,
    texto: "Publicá tu foto en Instagram con el hashtag y etiquetando a la cuenta de la EEA. Participan las fotos publicadas hasta el 4/12 a las 23:59.",
    bases: "", // enlace a las bases y condiciones
  },
};
