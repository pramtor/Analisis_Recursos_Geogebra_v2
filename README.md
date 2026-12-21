# Catálogo general de GeoGebra

Catálogo consultable de 8.699 recursos de GeoGebra de nueve autores (Daniel Mentrard, Javier Cayetano, Rafael Losada, Michael Borcherds, Markus Hohenwarter, Instituto GeoGebra de Cantabria, Álvaro Fernández y Pablo Triviño, Tim Brzezinski y Manuel Sada), organizados por bloque temático, nivel y sentido (LOMLOE), pensado para enlazarlos desde apuntes de Matemáticas de ESO, Bachillerato y PAU.

Es un único archivo, `index.html`, sin dependencias ni compilación. Solo usa Google Fonts como tipografía opcional: sin conexión se ve con la fuente del sistema. Puede abrirse en local o publicarse con GitHub Pages (Settings → Pages → rama `main`, carpeta raíz).

## Qué incluye

- **Resumen**: cifras por bloque y autor, mapa de calor autor × bloque, tabla de cobertura curricular (Andalucía) por bloque y nivel (en naranja, los niveles con 10 recursos o menos) y tabla «Contraste con libros de texto» (40 temas de los índices de 1.º ESO a 2.º Bachillerato; en rojo, los huecos; al pulsar una celda se abre Explorar con ese tema).
- **Explorar**: búsqueda y filtros por autor, bloque, nivel, relevancia, itinerario (Matemáticas I, Generales, CC. SS., Ciencias, 4.º ESO A/B), sentido, bloque PAU, idioma, confianza de la clasificación y marcas propias; ocultar copias; favoritos.
- **Bloques** (25): mejores recursos por autor y relevancia por nivel de cada bloque, con fichas en LaTeX (`\href`, etiquetas `#BLOQUE #NIVEL` y saberes básicos en comentarios) por bloque y por unidad didáctica (8 unidades).
- **Grafo** simplificado (9 autores, 17 bloques y 5 niveles) y **Autores**.
- Exportación a CSV y a LaTeX; marcas de uso («probado en clase», «adaptar», «descartado») guardadas en el navegador, con descarga e importación en CSV.

## Revisión con libros de texto

Se contrastó la propuesta con los índices de 1.º, 2.º y 3.º de ESO, 4.º de ESO (opciones A y B), Matemáticas Generales de 1.º de Bachillerato y Matemáticas CC. SS. II de 2.º (GENiOX), y con el temario de 2.º de Bachillerato de Ciencias de calculo.cc. Como resultado:

- Cinco bloques nuevos: Proporcionalidad y finanzas, Sucesiones y progresiones, Combinatoria, Programación lineal e inecuaciones, y Distribuciones, inferencia y regresión.
- 192 recursos cambiaron de bloque; la relevancia se modificó en 1.014 filas y las etiquetas en 1.406. Los recursos más dudosos pasaron a confianza media.
- La relevancia de cada bloque se da por nivel (por ejemplo, Aritmética es alta en ESO).
- Nuevas etiquetas `#ITIN-MATI`, `#ITIN-GEN`, `#ITIN-CCSS`, `#ITIN-CIE` e `#ITIN-4B`.
- Huecos detectados: programación lineal, Bayes y binomial en 1.º de Bachillerato, Gauss y Rouché y teoremas de continuidad en 2.º; pocos recursos de derivadas y límites en 4.º de ESO y 1.º de Bachillerato.

## Límites que conviene conocer

- Bloque, nivel, sentido y bloque PAU se asignan por palabras del título y, a veces, del libro donde aparece el recurso. Cada recurso indica su nivel de confianza. En una prueba con 229 recursos revisados a mano, el bloque coincidió en torno al 70 %.
- Los saberes básicos de Matemáticas I (1.º Bachillerato) se contrastaron con la programación de un centro que reproduce el anexo de la Orden de 30 de mayo de 2023. Los de ESO y Matemáticas II no se han contrastado con el BOJA.
- Los recuentos del contraste con libros salen de buscar palabras en el título (español, inglés y francés), así que son una cota inferior. Solo un recurso lleva la etiqueta de itinerario de CC. SS.
- Los bloques nuevos no tienen aún códigos de saberes básicos.
- El idioma de 768 títulos de Daniel Mentrard figura como «Inglés (probable)».
- Datos obtenidos de la API pública de GeoGebra el 17 de diciembre de 2026. No se han abierto los recursos uno a uno ni se valora su calidad didáctica.
