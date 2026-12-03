// Pósters de la estación 12 ("Resúmenes de trabajos INTA 2023–2026"), para la sala virtual (posters.html).
// Imágenes: primera página de cada PDF enviado por la organización (1/12/2026), en img/posters/ (archivo y "-mini").
// 2/12/2026 (Augusto): un póster INTA más (agua y fitosanitarios, de un .pptx) y dos externos del CREAS (CONICET-UNCA)
// con el INTA, sobre nogal, que se presentan en la estación 4.
// autores: solo si figuran en el póster; si no, null. estacion: ficha del mapa relacionada (o null).
// grupo: filtro de la sala (GRUPOS_POSTERS).
window.GRUPOS_POSTERS = {
  frutales: { nombre: "Frutales", color: "#7cb342" },
  agua: { nombre: "Agua y riego", color: "#29b6f6" },
  agtech: { nombre: "AgTech", color: "#26c6da" },
  animal: { nombre: "Producción animal", color: "#ffb74d" },
  territorio: { nombre: "Desarrollo territorial", color: "#ab47bc" },
};
window.POSTERS = [
  // 3/12/2026 (Augusto): póster del proyecto PE I062, primero de la sala por ser el marco de los demás
  { id: "pe-i062", grupo: "territorio", area: "Proyecto PE I062", estacion: null,
    titulo: "Del conocimiento territorial a capacidades de innovación e impacto. Proyecto INTA PE I062: Desarrollo sostenible de los sistemas agrobioindustriales de los Valles Centrales irrigados de Catamarca y La Rioja",
    autores: null },
  { id: "aceite-oliva-defectos", grupo: "frutales", area: "Olivicultura", estacion: "e1",
    titulo: "Defectos sensoriales en el proceso de extracción del aceite de oliva virgen",
    autores: "Ing. Agr. Darío Montalván · Planta Piloto de extracción de aceite" },
  { id: "almendro-adaptacion", grupo: "frutales", area: "Almendro", estacion: "e8",
    titulo: "Adaptación del almendro en Catamarca: frío invernal, fenología y tolerancia al calor",
    autores: "J. J. Gómez, D. M. Nieto, O. Howe, A. Castillo, V. Ernst, R. Córdoba Gandini, E. Delgado, F. Fernández, D. Carabajal y N. A. Valverdi" },
  { id: "nogales-4g", grupo: "frutales", area: "Nogal · CREAS–INTA", estacion: "e4",
    titulo: "Nogales 4G: del campo al celular. Datos agroclimáticos para productoras y productores de nogal de Pomán",
    autores: "CREAS (CONICET-UNCA) · INTA · Municipalidad de Saujil, UNAJ y UNSAM" },
  { id: "nogales-criollos-concepcion", grupo: "frutales", area: "Nogal · CREAS–INTA", estacion: "e4",
    titulo: "Diversidad fenotípica y preselección de nogales criollos en Concepción, Catamarca",
    autores: "Convenio CREAS (CONICET-UNCA) e INTA" },
  { id: "necesidades-hidricas-almendro", grupo: "agua", area: "Riego", estacion: "e8",
    titulo: "Determinación de las necesidades hídricas del almendro", autores: null },
  { id: "agua-fitosanitarios-fincas", grupo: "agua", area: "Calidad de agua", estacion: null,
    titulo: "Agua superficial y análisis de fitosanitarios en sistemas hortícolas del Valle Central de Catamarca", autores: null },
  { id: "caudales-rio-del-valle", grupo: "agua", area: "Agua y riego", estacion: null,
    titulo: "Caudales del río Del Valle y uso para riego de los dos canales principales",
    autores: "Pablo E. Demin y Carlos J. Arreguez" },
  { id: "proyecto-sensor", grupo: "agtech", area: "AgTech", estacion: "e8",
    titulo: "PROYECTO SENSOR: sensores para transformar el campo en datos",
    autores: "Laboratorio AGTECH · INTA EEA Catamarca" },
  { id: "pequenos-rumiantes", grupo: "animal", area: "Producción animal", estacion: "e6",
    titulo: "Producción animal en el Campo Anexo Santa Cruz: pequeños rumiantes", autores: null },
  { id: "ovinos-manchego", grupo: "animal", area: "Producción animal", estacion: "e6",
    titulo: "Núcleo de Ovinos Manchego, Campo Anexo Santa Cruz", autores: null },
  { id: "negra-inta", grupo: "animal", area: "Avicultura", estacion: "e6",
    titulo: "La Negra INTA: genética argentina adaptada a los territorios", autores: null },
  { id: "sanidad-animal-parasitos", grupo: "animal", area: "Sanidad animal", estacion: "e6",
    titulo: "Parásitos bajo la lupa en el ganado de Catamarca",
    autores: "D. A. Cabral Ortíz y P. M. Domínguez · Laboratorio de Sanidad Animal" },
  { id: "monitoreo-distribucion-animal", grupo: "animal", area: "Ganadería de precisión", estacion: "e6",
    titulo: "Monitoreo de la distribución animal", autores: null },
];
