// Agenda y avisos de respaldo (se usan si config.js no tiene enlaces a la planilla, o sin señal).
// Cronograma general y charlas del SUM según el programa de la jornada (1/12/2026).
window.AGENDA = {
  actividades: [
    { inicio: "08:30", fin: "09:00", titulo: "Apertura del predio", estacion: "", lugar: "Ingreso libre del público",
      descripcion: "Entrada libre y gratuita." },
    { inicio: "09:00", fin: "09:45", titulo: "Acto inaugural", estacion: "", lugar: "",
      descripcion: "Bienvenida de las autoridades del INTA y de las instituciones participantes. Presentación de la jornada y de los recorridos." },
    { inicio: "09:45", fin: "18:00", titulo: "Recorrido por estaciones y ciclo de charlas", estacion: "", lugar: "Todo el predio",
      descripcion: "Abren a la vez las estaciones a campo, los laboratorios y las charlas continuas en el SUM." },
    { inicio: "10:00", fin: "10:15", titulo: "Charla: Vid", estacion: "sum", lugar: "SUM" },
    { inicio: "10:20", fin: "10:45", titulo: "Charla: Secretaría de Relaciones Internacionales", estacion: "sum", lugar: "SUM" },
    { inicio: "11:00", fin: "11:15", titulo: "Charla: Membrillo", estacion: "sum", lugar: "SUM",
      descripcion: "Arraigo, desafíos organizacionales y económicos. Valorización y nuevos productos." },
    { inicio: "11:20", fin: "11:35", titulo: "Charla: SENASA", estacion: "sum", lugar: "SUM" },
    { inicio: "11:40", fin: "11:55", titulo: "Charla: Alfalfa", estacion: "sum", lugar: "SUM" },
    { inicio: "12:00", fin: "12:15", titulo: "Charla: Ministerio de Producción", estacion: "sum", lugar: "SUM" },
    { inicio: "18:00", fin: "18:15", titulo: "Cierre de la jornada", estacion: "", lugar: "", descripcion: "Finalizan las actividades en el predio." },
  ],
  avisos: [],
};
