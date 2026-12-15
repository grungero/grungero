# Estado del agente de ingresos pasivos

> Archivo de estado que el agente lee y actualiza en cada ciclo horario.

## Parámetros acordados
- Mercado: inglés (EE. UU./global) — mayor demanda y precios más altos.
- Presupuesto: USD 50 (gastado: USD 0).
- Reporte: email cada hora a la cuenta del usuario + este repo (rama `claude/passive-income-agent-7zcl3r`).
- Regla: nada de contenido masivo de baja calidad; cada producto debe ser útil y vendible.

## Estrategia (prioridad por rapidez de primer ingreso)
1. **Etsy – productos digitales** (tráfico propio de compradores; temporada alta de planners nov–ene). Costo: USD 0.20/ficha (+ posible tarifa de apertura según país).
2. **Payhip / Gumroad** – mismas descargas, gratis, como segundo canal.
3. **Redbubble / Teepublic** – diseños print-on-demand, gratis, sin atención al cliente.
4. **Sitio web de herramientas gratuitas** (GitHub Pages, gratis) con enlaces a la tienda + afiliados/AdSense – largo plazo.

## Productos
| # | Producto | Estado | Canal |
|---|----------|--------|-------|
| 1 | 2027 Planner (100 pág., 3 colores, hipervinculado) | PUBLICADO (Etsy MusaFiore) | Etsy |
| 2 | 2027 Budget Planner (Excel + Google Sheets, dashboard con gráficos) | PUBLICADO | Etsy |
| 3 | Boho Abstract Wall Art, set de 6 (5 proporciones, 300 DPI) | PUBLICADO | Etsy |
| 4 | Boho Affirmation Wall Art, set de 6 (5 proporciones, 300 DPI) | PUBLICADO | Etsy |
| 5 | KDP: 2027 Weekly & Monthly Planner, paperback 8.5x11, 100 pág. | EN REVISIÓN (republicado 15-dic) | Amazon KDP |
| 6 | KDP: 2027 Budget Planner (presupuesto y gastos), paperback 8.5x11, 100 pág. | EN REVISIÓN (republicado 15-dic) | Amazon KDP |
| 7 | 12 diseños POD boho + 6 variantes para ropa oscura | PUBLICADO (18 diseños, MusaFiore) | Redbubble |
| 8 | Sitio musafiore.com (38 páginas: 12 meses en inglés y 12 en español con feriados, registro de hábitos 2027 y hoja de presupuesto mensual gratis EN/ES, 3 calculadoras, 2 trackers de retos de ahorro en ambos idiomas, calendarios PDF, hreflang, sección Shop) | PUBLICADO | GitHub Pages |
| 9 | 2027 Savings Challenge Pack (12 pág., 2 colores). Idea I1 EN PRUEBA | PUBLICADO (Etsy 4640620124, en el Shop de musafiore.com) | Etsy |
| 11 | 73 Boho Digital Planner Stickers (PDF sticker book + 73 PNG). Idea I3 EN PRUEBA | LISTO para subir | Etsy |
| 12 | Kit Pinterest: 35 pines (5 en español) + CSV de carga masiva programado (17 dic – 3 ene). Idea I4 EN PRUEBA | LISTO para subir (imágenes ya en musafiore.com/pins) | Pinterest |
| 10 | KDP: Agenda 2027 en español, paperback 8.5x11, 100 pág. Idea I2 EN PRUEBA | LISTO para subir | Amazon KDP (.com/.mx/.es) |

## ⏸ PENDIENTE DEL USUARIO
1. Subir la agenda en español (#10) a KDP siguiendo `products/kdp-agenda-es-2027/KDP-UPLOAD.md` (≈15 min).
2. Subir los stickers (#11) a Etsy siguiendo `products/stickers-boho/LISTING.md` (≈10 min). Sería la 7.ª ficha: superas el tope de 6 que propuse en noviembre, pero la publicación cuesta solo USD 0.20 y los stickers digitales se buscan sobre todo en Etsy.
3. Pinterest: crear una cuenta Business y subir `products/pinterest/pinterest-bulk-upload.csv` siguiendo `products/pinterest/PINTEREST.md` (≈10 min). Idealmente antes del 17-dic; si no, pedirme un CSV con fechas nuevas.
4. Cuando KDP apruebe los libros #5, #6 y #10: enviarme los enlaces de Amazon para ponerlos en musafiore.com.

## Plan de diversificación (acordado 2026-11-18: no depender solo de Etsy)
- Etsy: tope de 6 productos (4 hechos + máx. 2 más). Luego solo se mejora lo que venda.
- Redbubble / Teepublic (POD): diseños reutilizados y nuevos. Siguiente ciclo.
- Amazon KDP: el usuario YA tiene cuenta, así que es un canal inmediato. Planner 2027 y budget logbook como libros impresos low-content (sin contenido IA masivo).
- Payhip: los mismos archivos de Etsy con tienda propia (0 trabajo extra).
- Adobe Stock / Creative Market: vectores y patrones (ingreso por licencias).
- Sitio web con herramientas gratuitas (GitHub Pages) + afiliados: tráfico propio a largo plazo.

## Próximos pasos del agente
- Más sets de wall art en otros nichos (cocina, guardería, baño).
- Cuando haya enlaces de Amazon/Etsy: rellenar el diccionario SHOP de `tools/site.py` (la agenda en español va en `SHOP["agenda_es_kdp"]`: activa el botón de Amazon en las 3 páginas en español) y regenerar el sitio.
- Ideas nuevas del backlog: ver `IDEAS.md` (siguiente: I6 Payhip como segunda tienda, o I8 patrones para Adobe Stock).
- Más páginas SEO (plantillas gratuitas, calendario 2028 en 2027).
