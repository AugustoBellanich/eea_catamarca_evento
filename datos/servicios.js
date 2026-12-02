// Líneas de negocio de INTEA en la EEA Catamarca (sección "Servicios INTA" del sitio).
// Fuente: lista de líneas y contactos enviada por la organización (1/12/2026) y el Plan Operativo Anual 2026 del
// Punto de Producción y Venta EEA Catamarca. No agregar productos ni contactos que no estén en esas fuentes.
// estacion: id de la ficha relacionada (se muestra el botón "Ver en el mapa"); icono: clave de iconos.js.
window.SERVICIOS = {
  intea: {
    nombre: "Innovaciones Tecnológicas Agropecuarias (INTEA)",
    texto: "Los productos y servicios de la EEA Catamarca se contratan a través de INTEA, la empresa del INTA.",
    telefono: "3834914407",
  },
  categorias: [
    { id: "laboratorio", nombre: "Laboratorios" },
    { id: "agricultura", nombre: "Agricultura" },
    { id: "animal", nombre: "Producción animal" },
    { id: "tecnologia", nombre: "Tecnología" },
  ],
  lineas: [
    {
      id: "suelo", categoria: "laboratorio", icono: "suelo", estacion: "e3",
      nombre: "Análisis de suelo y agua",
      texto: "Análisis físico-químicos de muestras de suelo con métodos normalizados, desde la recepción de la muestra hasta el informe de resultados.",
      incluye: ["pH y conductividad eléctrica (salinidad)", "Materia orgánica y nitrógeno", "Fósforo disponible, potasio, calcio, magnesio y sodio",
        "Capacidad de intercambio catiónico (CIC)", "Otros parámetros según la solicitud"],
      contactos: ["brito.melina@inta.gob.ar", "lencina.miriam@inta.gob.ar"],
    },
    {
      id: "aceites-analisis", categoria: "laboratorio", icono: "aceite", estacion: "e1",
      nombre: "Análisis físico-químico de aceites vegetales y derivados",
      texto: "Degustación de aceites de oliva comerciales.", // pedido del grupo (Augusto, 2/12/2026)
      incluye: ["Acidez", "Índice de peróxidos", "Espectrofotometría UV", "Estabilidad oxidativa", "Ácidos grasos (ésteres metílicos por cromatografía gaseosa)"],
      contactos: ["scaltritti.maria@inta.gob.ar"],
    },
    {
      id: "bioinsumos", categoria: "laboratorio", icono: "sanidad", estacion: null,
      nombre: "Bioinsumos y diagnóstico fitopatológico",
      texto: "Detección de hongos, bacterias y pseudohongos patógenos en material vegetal y suelo, y control de calidad de bioinsumos a base de microorganismos.",
      incluye: ["Aislamiento e identificación de patógenos (semilla, raíz, madera, hoja, fruto y suelo)", "Concentración, viables y contaminantes de bioinsumos",
        "Ensayos de efectividad en laboratorio o invernadero", "Muestreo a campo, diagnóstico y recomendaciones de manejo",
        "Peletización de semillas"], // sumado por Augusto el 2/12/2026
      contactos: ["carrasco.franca@inta.gob.ar"],
    },
    {
      id: "sanidad-animal", categoria: "laboratorio", icono: "ganado", estacion: "e6",
      nombre: "Laboratorio de Sanidad Animal",
      texto: "Diagnóstico parasitológico en rumiantes y asistencia técnica sanitaria a campo.",
      incluye: ["Huevos de nematodos gastrointestinales y coccidios (McMaster modificada)", "Hemoparásitos por frotis sanguíneo (Babesia y Anaplasma)",
        "Carga de garrapatas", "Extracción de muestras y asistencia a campo"],
      contactos: ["dominguez.pablo@inta.gob.ar", "cabralortiz.daniel@inta.gob.ar"],
    },
    {
      id: "aceite", categoria: "agricultura", icono: "aceite", estacion: "e1",
      nombre: "Aceite de oliva",
      texto: "Aceite de oliva de la planta piloto de la EEA. En 2026 la planta ofrece servicio de molienda (maquila) a productores de la región.",
      incluye: ["Aceite de oliva", "Servicio de molienda para productores"],
      contactos: ["montalvan.luis@inta.gob.ar"],
    },
    {
      id: "higo", categoria: "agricultura", icono: "higo", estacion: null,
      nombre: "Higo verde, maduro y desecado · Estacas",
      texto: "Venta de higos y de estacas para plantar.",
      incluye: ["Higo verde", "Higo maduro", "Higo desecado", "Estacas"],
      contactos: ["ortiz.pacifico@inta.gob.ar", "cordoba.ramiro@inta.gob.ar"],
    },
    {
      id: "semillas", categoria: "agricultura", icono: "comino", estacion: "e5",
      nombre: "Semillas de variedades INTA",
      texto: "Semillas de anís Catamarca INTA y de comino Valle Viejo INTA, variedades obtenidas por mejoramiento genético en la EEA e inscriptas en el INASE.",
      incluye: ["Anís Catamarca INTA", "Comino Valle Viejo INTA"],
      contactos: ["sanchez.hector@inta.gob.ar", "zamboni.maximiliano@inta.gob.ar"],
    },
    {
      id: "pollitas", categoria: "animal", icono: "huevo", estacion: "e6",
      nombre: "Pollitas ponedoras: genética INTA",
      texto: "Pollitas de genética INTA y producción avícola del Campo Anexo Santa Cruz.",
      incluye: ["Pollitas bebé", "Gallinas de descarte", "Huevos de descarte aptos para consumo"],
      contactos: ["dominguez.pablo@inta.gob.ar"],
    },
    {
      id: "rumiantes", categoria: "animal", icono: "ganado", estacion: "e6",
      nombre: "Pequeños rumiantes: genética caprina y ovina", // nombre del 2/12/2026
      texto: "Venta de animales reproductores caprinos y ovinos y de pequeños rumiantes.",
      incluye: ["Reproductores caprinos", "Reproductores ovinos", "Pequeños rumiantes"],
      contactos: ["castro.ornella@inta.gob.ar"],
    },
    {
      id: "sensor", categoria: "tecnologia", icono: "riego", estacion: "e8",
      nombre: "PROYECTO SENSOR",
      texto: "Sensores de bajo costo diseñados y fabricados en el Laboratorio AGTECH de la EEA para medir humedad y temperatura del suelo y del aire, con datos en el celular y la computadora. Comercialización vía INTEA en trámite: dejá tu consulta.",
      incluye: ["Módulo de suelo B01: humedad en 3 profundidades y temperatura", "Módulo de clima C01: temperatura y humedad del aire",
        "Receptor N01: junta los datos del campo y los sube por WiFi", "Plataforma web y app para ver los datos",
        "Instalación, calibración de sondas por suelo, capacitación y soporte"],
      contactos: ["bellanich.augusto@inta.gob.ar"],
      enlace: { texto: "Página de PROYECTO SENSOR", url: "https://sensor.augustobellanich.workers.dev/" },
    },
  ],
};
