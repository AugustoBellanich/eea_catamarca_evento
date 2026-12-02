// Sensorización del campo: equipos de PROYECTO SENSOR instalados en la EEA (capa "Sensores del campo").
// Fuente: sitios del campo "INTA EEA Catamarca" en SensorDB, con su equipo asignado, leídos el 2/12/2026
// (solo lectura). Sin ids de equipo: el mapa muestra el tipo y el nombre del sitio.
// tipo: "suelo" (B01: humedad a tres profundidades y temperatura del suelo), "clima" (C01: temperatura y humedad
// del aire) o "receptor" (N01: recibe por LoRa y sube por WiFi). Los módulos se unen al receptor con una línea suave.
window.SENSORES = [
  { tipo: "receptor", nombre: "Receptor LoRa (antena de la Dirección)", lat: -28.4689374, lng: -65.7280070 },
  { tipo: "suelo", nombre: "Humedad de suelo · almendros, inicio del riego", lat: -28.4670148, lng: -65.7286633 },
  { tipo: "suelo", nombre: "Humedad de suelo · almendros, fin del riego", lat: -28.4676114, lng: -65.7284621 },
  { tipo: "suelo", nombre: "Humedad de suelo · girasol", lat: -28.4684131, lng: -65.7287925 },
  { tipo: "suelo", nombre: "Humedad de suelo · pecán", lat: -28.4698066, lng: -65.7295135 },
  { tipo: "clima", nombre: "Módulo de clima · pecán", lat: -28.4705472, lng: -65.7287936 },
];
