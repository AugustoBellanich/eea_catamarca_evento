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
    // Charlas continuas del SUM (Estación 13): programa actualizado el 3/12/2026 (Augusto)
    { inicio: "10:00", fin: "10:15", titulo: "Charla: Producción vitícola", estacion: "sum", lugar: "SUM", descripcion: "Situación actual y potenciales destinos de la producción vitícola." },
    { inicio: "10:20", fin: "10:45", titulo: "Charla: Producción caprina", estacion: "sum", lugar: "SUM", descripcion: "Del manejo del campo al cabrito lechal." },
    { inicio: "11:00", fin: "11:15", titulo: "Charla: Membrillo", estacion: "sum", lugar: "SUM", descripcion: "Arraigo, desafíos organizacionales y económicos. Valorización y nuevos productos." },
    { inicio: "11:20", fin: "11:35", titulo: "Charla: Calidad de aplicación (All Tec)", estacion: "sum", lugar: "SUM", descripcion: "Cada gota cuenta: ¿estamos aplicando realmente bien?" },
    { inicio: "11:40", fin: "11:55", titulo: "Charla: Producción de alfalfa en Catamarca", estacion: "sum", lugar: "SUM", descripcion: "Mapa productivo y potencialidades." },
    { inicio: "12:00", fin: "12:15", titulo: "Charla: La apicultura de Catamarca (Minist. Prod. y Desarrollo)", estacion: "sum", lugar: "SUM" },
    { inicio: "14:00", fin: "14:15", titulo: "Charla: Producción vitícola", estacion: "sum", lugar: "SUM", descripcion: "Situación actual y potenciales destinos de la producción vitícola." },
    { inicio: "14:20", fin: "14:35", titulo: "Charla: Producción caprina", estacion: "sum", lugar: "SUM", descripcion: "Del manejo del campo al cabrito lechal." },
    { inicio: "14:40", fin: "14:55", titulo: "Espacio libre (por confirmar)", estacion: "", lugar: "SUM" },
    { inicio: "15:00", fin: "15:15", titulo: "Charla: La apicultura de Catamarca (Minist. Prod. y Desarrollo)", estacion: "sum", lugar: "SUM" },
    { inicio: "15:30", fin: "15:45", titulo: "Charla: Membrillo", estacion: "sum", lugar: "SUM", descripcion: "Arraigo, desafíos organizacionales y económicos. Valorización y nuevos productos." },
    { inicio: "16:00", fin: "16:15", titulo: "Charla: Producción vitícola", estacion: "sum", lugar: "SUM", descripcion: "Situación actual y potenciales destinos de la producción vitícola." },
    { inicio: "16:30", fin: "16:45", titulo: "Charla: Producción de alfalfa en Catamarca", estacion: "sum", lugar: "SUM", descripcion: "Mapa productivo y potencialidades." },
    { inicio: "18:00", fin: "18:15", titulo: "Cierre de la jornada", estacion: "", lugar: "", descripcion: "Finalizan las actividades en el predio." },
  ],
  avisos: [],
};
