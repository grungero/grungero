# Bitácora del agente

## Ciclo 1 — 2026-11-17
- Investigación: comisiones de plataformas (Gumroad 10%+0.50; Payhip 5%; Lemon Squeezy 5%+0.50) y categorías que más venden en Etsy en 2026 (planners, plantillas editables, wall art, hojas de cálculo).
- Decisión: empezar con un planner 2027, aprovechando su temporada alta.
- Creado `tools/planner2027.py`: genera el planner de 100 páginas con pestañas y enlaces internos.
- Generados 3 PDF (sage, blush, mono) y 4 imágenes para la ficha de venta.
- Escrita la ficha completa en `products/planner-2027/LISTING.md` (título, 13 etiquetas, descripción y precio).

## Ciclo 2 — 2026-11-17 22:30 UTC
- Creado `tools/budget2027.py`: hoja de cálculo de presupuesto 2027 para Excel y Google Sheets. Incluye categorías editables, 12 meses con desplegables, presupuesto vs. real, dashboard con 2 gráficos, metas de ahorro y calculadora de deudas.
- Fórmulas verificadas recalculando con LibreOffice: 0 errores y totales correctos con datos de prueba.
- Creadas 4 imágenes para la ficha y `products/budget-2027/LISTING.md`.

## Ciclo 3 — 2026-11-17 23:30 UTC
- Creado `tools/wallart.py`: genera láminas boho en 5 proporciones de impresión (2:3, 3:4, 4:5, 11x14, ISO) a 300 DPI.
- 2 sets de 6 diseños originales: abstracto (arcos, arcoíris, sol, tallo botánico) y afirmaciones con frases propias.
- Corregidos 2 diseños tras revisarlos visualmente.
- Imágenes de ficha: cuadros enmarcados en una pared, cuadrícula de los 6 diseños y tabla de tamaños.
- Fichas completas en `products/wall-art/LISTING.md`.

## Ciclo extra (pedido del usuario: adelantar KDP) — 2026-11-18
- Añadido el modo `--print` a `tools/planner2027.py`: sin pestañas ni enlaces, márgenes espejo con medianil de 0.75", en escala de grises para impresión en blanco y negro (la más barata), y todas las fuentes incrustadas (KDP lo exige).
- Creado `tools/kdp_cover.py`: portada completa según la fórmula oficial de KDP (lomo = páginas × 0.002252", sangrado de 0.125"). Para 100 páginas mide 17.4752 x 11.25 in.
- Guía completa en `products/kdp-planner-2027/KDP-UPLOAD.md`: título, subtítulo, descripción, 7 palabras clave, categorías, precio y declaración de IA.

## Ciclo 4 — 2026-11-18 00:30 UTC
- Creado `tools/budgetbook2027.py`, que reutiliza el motor del planner. Genera el libro de presupuesto de 100 páginas: resumen financiero, panorama anual, control de facturas, 12 presupuestos mensuales, 48 páginas de gastos, 12 revisiones mensuales con días sin gasto, ahorro, fondos de ahorro por objetivo, deudas y notas.
- Pasé de 80 a 100 páginas para que el texto del lomo se pueda leer.
- `tools/kdp_cover.py` ahora genera portadas de distintos libros con `--book planner|budget`. Comprobé que la portada del planner sigue idéntica.
- Guía en `products/kdp-budget-2027/KDP-UPLOAD.md`.

## Ciclo 5 — 2026-11-18 01:30 UTC
- `tools/wallart.py` tiene un nuevo modo `TRANSPARENT`. `tools/pod.py` lo usa para exportar 12 PNG transparentes, recortados y centrados en un lienzo de 4500x5400.
- Guía de subida a Redbubble y Teepublic con título y 15 etiquetas por diseño, en `products/pod-redbubble/UPLOAD.md`.
- Nota: los diseños con texto oscuro solo deben venderse en colores claros.

## Ciclo 6 — 2026-11-18 02:30 UTC
- Creado `tools/site.py`: genera un sitio estático en `/docs` para GitHub Pages con SEO básico (metadatos, canonical, sitemap y robots). Tiene 5 páginas: inicio, calendario 2027 imprimible gratis (2 PDF), calculadora de presupuesto 50/30/20, calculadora de deudas (bola de nieve vs. avalancha) y calculadora de metas de ahorro.
- Cada página tiene un recuadro que enlaza a los productos; los enlaces se configuran en `SHOP`.
- Probado en navegador sin interfaz con ancho de móvil: 0 errores, sin desbordamiento horizontal, cálculos correctos.

## Ciclo 7 — 2026-11-18 03:30 UTC
- Sin acciones del usuario todavía, así que prioricé el tráfico del sitio. Añadí 12 páginas "<Mes> 2027 Calendar" con un PDF por mes, una tabla del calendario en la página y los feriados de EE. UU. calculados por reglas (Pascua con el algoritmo de Gauss). Verificadas contra las fechas reales.
- Probadas en tamaño de celular: 0 errores y sin desbordamiento. El sitio pasa a tener 17 páginas en el sitemap.

## Ciclo 8 — 2026-11-18 04:30 UTC
- No se puede verificar desde aquí si GitHub Pages está activo: el proxy de la sesión bloquea github.io.
- Añadí `dark_variants()` en `tools/pod.py`: 6 versiones de las frases con texto crema para ropa oscura. Instrucciones añadidas en `UPLOAD.md` (obras separadas, solo ropa oscura).

## Ciclo 9 — 2026-11-18 05:30 UTC
- Sin respuesta del usuario desde hace unas 5 horas. El cuello de botella ahora es publicar, no crear más productos.
- Creé `START-HERE.md`: una única checklist ordenada por impacto, con tiempos estimados y rutas de archivos (KDP, Pages, Redbubble y Etsy).

## Ciclo 10 — 2026-11-18 06:30 UTC
- Ficha de paquete para Etsy: planner + hoja de presupuesto por USD 10.99 (ahorro del 25%). Kit en `products/bundle-2027/`, con imagen principal.

## Ciclo 11 — 2026-11-18 07:30 UTC
- Sin acciones del usuario (unas 7 horas). No creé productos nuevos: hacer más sin publicar nada aporta poco. Solo correo breve.

## Pausa — 2026-11-18 10:08 UTC
- El usuario pidió pausar. Ciclo horario desactivado (trigger_01Dvqdq5rnyoRRXXequcdEaw, enabled=false). Se reanuda cuando el usuario lo indique.

## Reanudación + ciclo 14 — 2026-12-15 05:30 UTC
- Mensaje del usuario (vía otra sesión): continuar y además generar y probar ideas nuevas.
- Contexto nuevo: Etsy publicado (tienda MusaFiore, 5 fichas); Redbubble con 18 diseños; los 2 libros de KDP republicados el 15-dic con subtítulos más cortos (en revisión); sitio en musafiore.com; registrado musafiore.cl (futura tienda de pantalones para Chile).
- Sincronicé `tools/site.py` con el sitio publicado (MusaFiore, enlaces de Etsy y Redbubble, musafiore.com). La salida es idéntica byte a byte al sitio en vivo. Desde ahora el sitio solo se cambia vía `site.py`.
- Reactivé el ciclo horario con un prompt actualizado (ideas nuevas + `IDEAS.md`).
- Creé `IDEAS.md`: backlog de 9 ideas con métrica, plazo y criterio para descartarlas.
- Idea I1: pack de retos de ahorro 2027 (`tools/savings2027.py`), 12 páginas en 2 colores, totales verificados, más 4 imágenes de ficha y `LISTING.md`.

## Ciclo 15 — 2026-12-15 06:30 UTC
- Idea I2: Agenda 2027 en español para KDP. `tools/agenda_es.py` reutiliza el motor del planner con una capa que traduce todo el texto (meses, días, semanas "S1…S53", fechas "4 ene – 10 ene 2027" y marcadores). Un detector de texto sin traducir y de desbordes reportó 0 y 0.
- Interior de 100 páginas con fuentes incrustadas y portada completa (rosa, lomo de 0.2252 in, 17.475 x 11.25 in). Añadí el libro `agenda_es` a `kdp_cover.py`; la portada del libro de presupuesto no cambió.
- Guía `products/kdp-agenda-es-2027/KDP-UPLOAD.md` en español, con subtítulo corto, 7 keywords, precio USD 10.99 (≈USD 4.40 por venta) y la métrica de la prueba.
- STATUS.md puesto al día (ya figura lo publicado en Etsy, Redbubble y el sitio).
- Integré un commit remoto que añade el pack de ahorro (#9) publicado en Etsy (4640620124) a la sección Shop del sitio. Regenerar desde site.py no produjo cambios. La prueba de I1 ya está en marcha.

## Ciclo 16 — 2026-12-15 07:30 UTC
- Idea I3: stickers digitales boho para GoodNotes. `tools/stickers.py` genera 73 stickers PNG transparentes con borde blanco tipo troquel, reutilizando las formas de `wallart.py`: 24 formas boho, 20 etiquetas funcionales, 7 días, 12 meses, 3 checklists, 3 notas y 4 cintas washi.
- Libro de stickers en PDF de 4 páginas (cada grupo se escala para ocupar una página), ZIP con los PNG, imagen principal de 2000x1600 y 2 imágenes de detalle. `products/stickers-boho/LISTING.md` lleva precio USD 3.49, 13 tags y la métrica (≥2 ventas en 30 días).
- Bug corregido: el filtro de PIL con tamaño 1 hacía fallar el proceso (las cintas washi no llevan borde).

## Ciclo 17 — 2026-12-15 08:30 UTC
- Idea I4: Pinterest. `tools/pins.py` genera 26 pines de 1000x1500 a partir de las imágenes de los productos (planner, presupuesto, pack de ahorro, bundle, 2 sets de láminas y herramientas gratis del sitio) y un CSV de carga masiva con título, descripción, keywords, tablero, enlace y fecha programada (2 por día, 16–28 dic).
- Las imágenes se copian a `docs/pins/` para que Pinterest las descargue desde musafiore.com/pins/. No cambia ninguna página HTML del sitio.
- Verifiqué el formato del CSV con la ayuda de Pinterest: Title, Media URL y Pinterest board son obligatorios; los tableros se crean solos; máximo 200 por archivo; la carga masiva solo funciona en computador.
- Guía `products/pinterest/PINTEREST.md` con la métrica (≥300 clics salientes en 60 días).

## Ciclo 18 — 2026-12-15 09:30 UTC
- Hay 3 entregas esperando al usuario (agenda KDP, stickers, Pinterest), así que esta vez elegí trabajo que no depende de él: tráfico SEO hacia el pack de ahorro, ya publicado, aprovechando el pico de búsquedas de enero.
- 2 páginas interactivas nuevas en musafiore.com vía `site.py`:
  - `52-week-money-challenge`: versiones $1, reversa, $5 y $10, con fechas reales de 2027 y casillas que se guardan en el navegador.
  - `100-envelope-challenge`: cuadrícula de 100 sobres, botón para elegir uno al azar y total ahorrado.
  - Ambas llevan un bloque nuevo `promo("savings")` que enlaza al pack en Etsy. Enlazadas desde el índice y desde la calculadora de ahorro. Sitemap: 19 páginas.
- Probado en Playwright a 390px: 0 errores de JS y sin desbordamiento. Totales correctos ($1,378, $13,780, $5,050), la versión reversa empieza en $52 y el progreso persiste al recargar.
- Kit Pinterest ampliado a 28 pines (2 nuevos para estas páginas), del 16 al 29 de diciembre.
- IDEAS: nueva I10, versión en español del sitio.

## Ciclo 19 — 2026-12-15 10:30 UTC
- Idea I10, la versión en español de musafiore.com. Es trabajo autónomo y prepara tráfico para la agenda KDP en español.
- `tools/calendar_es.py` (reutiliza la clase Agenda) genera el calendario 2027 gratis en español: 13 páginas, en verde y gris, con fuentes incrustadas. Va en `docs/downloads/calendario-2027-*.pdf`.
- `site.py`: `page()` acepta `lang` con nav y footer en español, y enlaces `hreflang` en ambos sentidos vía `ALT`. El footer en inglés enlaza a "En español". 3 páginas nuevas:
  - `calendario-2027-para-imprimir`
  - `reto-52-semanas`: bases 1/5/10/20/50/100, orden normal o inverso, fechas en español.
  - `reto-100-sobres`: base 1/5/10/20 y sobre al azar con su monto.
- `promo_es()` muestra el botón de Amazon cuando se llene `SHOP["agenda_es_kdp"]`; mientras tanto, dice "Muy pronto en Amazon". Sitemap: 22 páginas.
- Probado en Playwright a 390px: 0 errores y sin desbordamiento. Las metas dan $13,780 (base 10) y $137,800 (base 100); la versión inversa empieza en $5,200; el progreso persiste y los PDF responden 200. Números en formato es-MX (coma de miles), coherente entre el texto y el JS.
- Pinterest: 3 pines en español (tablero "Organización y ahorro 2027") con capturas de las páginas en español. El kit sube a 31 pines, del 16 al 31 de diciembre.

## Ciclo 20 — 2026-12-15 11:30 UTC
- Sin acciones del usuario: hay 3 subidas pendientes (Pinterest, agenda KDP, stickers). Ciclo corto y autónomo, sin productos nuevos.
- Sitio vía `site.py`:
  - og:image (`og.jpg`, tarjeta de marca de 1200x630), og:url, og:site_name y twitter card en las 22 páginas. Sirve para compartir y para los pines enriquecidos de Pinterest.
  - favicon.svg.
  - `404.html` con `<base href>` (Pages la sirve en cualquier ruta) y noindex. Enlaza a las herramientas y al Shop.
- Repetí las pruebas de Playwright de las páginas en inglés y en español: 0 errores.

## Ciclo 21 — 2026-12-15 12:30 UTC
- Sigue sin haber acciones del usuario. Trabajo autónomo de tráfico a largo plazo (I10): 12 páginas "calendario <mes> 2027" en español, cada una con su PDF (`calendar_es.py` ahora genera también `calendario-<mes>-2027.pdf`).
- Las páginas tienen la semana de lunes a domingo y feriados de México, España y Chile, más fechas comunes, calculados por regla. Verifiqué Pascua (28-mar), Semana Santa y los lunes móviles de México (1-feb, 15-mar, 15-nov).
- Cada mes en inglés queda enlazado con su par en español (hreflang en ambos sentidos), y la página del calendario completo en español enlaza los 12 meses. El sitio pasa a 34 páginas.
- En celular (menos de 520px) el nombre del feriado se oculta dentro de la celda (queda el sombreado y la lista abajo), porque los nombres largos se cortaban. Aplica también a las páginas en inglés.
- Playwright con los 12 meses: 0 errores, sin desbordamiento, todos los PDF y enlaces responden 200.

## Ciclo 22 — 2026-12-15 13:30 UTC
- Sin acciones del usuario. Paso autónomo de SEO con un imán de tráfico para el planner: registro de hábitos 2027 gratis.
- `tools/habits_free.py` genera, con el motor del planner y de la agenda, 2 PDF de 12 páginas: `2027-habit-tracker.pdf` en inglés y `registro-de-habitos-2027.pdf` en español, ambos con fuentes incrustadas.
- 2 páginas nuevas enlazadas por hreflang: `habit-tracker-2027` (con promo del planner) y `registro-de-habitos-2027` (con promo de la agenda en español). Enlazadas desde el índice y desde los meses en español. El sitio pasa a 36 páginas.
- Playwright: 0 errores, sin desbordamiento y todos los enlaces y PDF internos responden 200.

## Ciclo 23 — 2026-12-15 14:30 UTC
- Sin acciones del usuario. Otro imán de tráfico autónomo: hoja de presupuesto mensual gratis, sin fecha, con 3 páginas (presupuesto, registro de gastos y revisión del mes).
- `tools/budget_free.py` toma esas páginas del libro de presupuesto (BudgetBook) y las recorta con pypdf. En español combina BudgetBook con Agenda y agrega unas 35 traducciones.
- 2 páginas nuevas enlazadas por hreflang: `monthly-budget-worksheet` (promo de la planilla de presupuesto en Etsy) y `presupuesto-mensual-para-imprimir` (promo de la agenda). Enlazadas desde el índice y desde los meses en español. El sitio pasa a 38 páginas.
- Playwright: 0 errores y todos los enlaces y PDF responden 200. Fuentes incrustadas en los PDF.

## Ciclo 24 — 2026-12-15 15:30 UTC
- Sin acciones del usuario. Mejoré el kit de Pinterest sin pedirle nada: 4 pines nuevos para los recursos gratis (registro de hábitos y hoja de presupuesto, en inglés y en español). Ahora son 35 pines.
- Moví el inicio al 17-dic para darle un día más de margen al usuario. La programación llega al 3-ene, en plena temporada de enero.

## Ciclo 25 — 2026-12-15 16:30 UTC
- Sin acciones del usuario (unas 11 horas). Ciclo de control de calidad, sin contenido nuevo:
  - Revisé las 39 páginas del sitio: 0 enlaces internos rotos, 0 títulos o descripciones duplicados, todos los hreflang con su par, sitemap completo y sin URLs faltantes.
  - El CSV de Pinterest (35 filas) tiene todas sus imágenes y enlaces internos presentes, y ningún título pasa de 100 caracteres.

## Ciclo 26 — 2026-12-15 17:30 UTC
- Sin acciones del usuario (unas 12 horas). No hice trabajo nuevo: todo lo de alto impacto depende de sus 3 subidas. Envié un correo de una línea.
- Ciclo 27 (18:30 UTC): sin acciones del usuario ni trabajo nuevo. Correo de una línea.
- Ciclo 28 (19:30 UTC): sin acciones del usuario ni trabajo nuevo. Correo de una línea.
- Ciclo 29 (20:30 UTC): sin acciones del usuario ni trabajo nuevo. Correo de una línea.
- Ciclo 30 (21:30 UTC): sin acciones del usuario ni trabajo nuevo. Correo de una línea.
- Ciclo 31 (22:30 UTC): sin acciones del usuario ni trabajo nuevo. Correo de una línea.
- Ciclo 32 (23:30 UTC): sin acciones del usuario ni trabajo nuevo. Correo de una línea.
- Ciclo 33 (16-dic 00:30 UTC): sin acciones del usuario ni trabajo nuevo. Correo de una línea.
- Ciclo 34 (16-dic 01:30 UTC): sin acciones del usuario ni trabajo nuevo. Correo de una línea.
- Ciclo 35 (16-dic 02:30 UTC): sin acciones del usuario ni trabajo nuevo. Correo de una línea.
