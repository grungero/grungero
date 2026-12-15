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
| 1 | 2027 Planner (100 pág., 3 colores, hipervinculado) | LISTO para subir | Etsy, Payhip |
| 2 | 2027 Budget Planner (Excel + Google Sheets, dashboard con gráficos) | LISTO para subir | Etsy, Payhip |
| 3 | Boho Abstract Wall Art, set de 6 (5 proporciones, 300 DPI) | LISTO para subir | Etsy, Payhip |
| 4 | Boho Affirmation Wall Art, set de 6 (5 proporciones, 300 DPI) | LISTO para subir | Etsy, Payhip |
| 5 | KDP: 2027 Weekly & Monthly Planner, paperback 8.5x11, 100 pág. | LISTO para subir | Amazon KDP |
| 6 | KDP: 2027 Budget Planner (presupuesto y gastos), paperback 8.5x11, 100 pág. | LISTO para subir | Amazon KDP |
| 7 | 12 diseños POD boho + 6 variantes para ropa oscura (PNG transparente de 4500x5400) | LISTO para subir | Redbubble, Teepublic |
| 9 | 2027 Savings Challenge Pack (12 pág., 2 colores) — idea I1 EN PRUEBA | LISTO para subir (antes de Navidad) | Etsy |
| 8 | Sitio web "Sage & Sun Tools" (/docs): calendario 2027 gratis + 12 páginas de calendarios mensuales con feriados + 3 calculadoras (17 páginas), enlaza a los productos | LISTO, falta activarlo | GitHub Pages |

## ⏸ PENDIENTE DEL USUARIO (resumen en START-HERE.md)
0. **(PRIORIDAD)** Subir los libros #5 y #6 a KDP siguiendo `products/kdp-planner-2027/KDP-UPLOAD.md` y `products/kdp-budget-2027/KDP-UPLOAD.md` (≈15 min cada uno; ya tienes cuenta).
1. **Crear cuenta de vendedor en Etsy** (etsy.com/sell) con tus datos, banco e impuestos. Nombre de tienda sugerido (sirve para planners y láminas): `SageAndSunStudio` (o el que prefieras).
2. **Crear cuenta en Payhip** (payhip.com, gratis) y conectar PayPal o Stripe.
3. Subir el producto #1 siguiendo `products/planner-2027/LISTING.md` (≈10 min).
3b. Subir el producto #2 siguiendo `products/budget-2027/LISTING.md` (≈10 min).
3c. Subir los productos #3 y #4 siguiendo `products/wall-art/LISTING.md` (≈10 min cada uno).
3d. Crear cuenta gratis en Redbubble y subir los 12 diseños siguiendo `products/pod-redbubble/UPLOAD.md` (≈3 min/diseño).
3e. Activar el sitio web: GitHub → repo grungero/grungero → Settings → Pages → Source "Deploy from a branch" → Branch `claude/passive-income-agent-7zcl3r`, carpeta `/docs` → Save. Quedará en https://grungero.github.io/grungero/
4. Avisarme el nombre de la tienda para enlazarla desde el sitio web.

## Plan de diversificación (acordado 2026-11-18: no depender solo de Etsy)
- Etsy: tope de 6 productos (4 hechos + máx. 2 más). Luego solo se mejora lo que venda.
- Redbubble / Teepublic (POD): diseños reutilizados y nuevos. Siguiente ciclo.
- Amazon KDP: el usuario YA tiene cuenta, así que es un canal inmediato. Planner 2027 y budget logbook como libros impresos low-content (sin contenido IA masivo).
- Payhip: los mismos archivos de Etsy con tienda propia (0 trabajo extra).
- Adobe Stock / Creative Market: vectores y patrones (ingreso por licencias).
- Sitio web con herramientas gratuitas (GitHub Pages) + afiliados: tráfico propio a largo plazo.

## Próximos pasos del agente
- Más sets de wall art en otros nichos (cocina, guardería, baño).
- Cuando haya enlaces de Amazon/Etsy: rellenar el diccionario SHOP de `tools/site.py` y regenerar el sitio.
- Más páginas SEO (plantillas gratuitas, calendario 2028 en 2027).
