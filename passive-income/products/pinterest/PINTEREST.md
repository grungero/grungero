# Pinterest: 26 pines programados (idea I4). Guía de una sola vez

**Qué es:** Pinterest funciona como un buscador. Un pin puede traer visitas gratis durante meses. Este kit programa 35 pines (2 por día, del 17 de diciembre de 2026 al 3 de enero de 2027; 5 en español) que enlazan a tus 6 fichas de Etsy y a las herramientas gratis de musafiore.com. Los subes una vez y se publican solos.

**Archivos:**
- `pinterest-bulk-upload.csv`: el archivo que subes a Pinterest.
- `pins/pin-01.jpg` … `pin-35.jpg`: las imágenes (1000x1500). Ya están publicadas en `https://musafiore.com/pins/`, que es desde donde Pinterest las descarga.

## Pasos (≈10 minutos, en computador; la carga masiva no funciona en el celular)
1. Crea una cuenta **Pinterest Business** gratis en business.pinterest.com, o convierte una cuenta personal en "Business" desde la configuración. Nombre: **MusaFiore**.
2. (Opcional, recomendado) Reclama tu sitio: Configuración → Cuentas reclamadas → Sitio web → `musafiore.com`. Elige el método de la etiqueta `<meta>` y envíame el código: lo agrego al sitio en un minuto. También puedes reclamar tu tienda de Etsy ahí mismo.
3. Ve a **Crear → Crear pines en bloque** ("Bulk create Pins"; también se encuentra en business.pinterest.com/pin-builder → "Upload in bulk").
4. Sube `pinterest-bulk-upload.csv`. Los 4 tableros (*2027 Planners & Organization*, *Budget & Saving Money*, *Boho Wall Art & Decor*, *Organización y ahorro 2027*) se crean solos.
5. Listo. Pinterest publicará cada pin en su fecha y hora (15:00 y 23:00 UTC, es decir, la tarde y la noche en EE. UU.).

**Si lo subes después del 17-dic**, avísame la fecha y regenero el CSV con fechas nuevas (`python3 tools/pins.py AAAA-MM-DD`). Las fechas pasadas se publicarían de inmediato o darían error.

## Métrica de la prueba (I4)
- Objetivo: **≥ 300 clics salientes en 60 días** (Pinterest Analytics) y visitas con referencia "pinterest" en las estadísticas de Etsy.
- Si funciona: 20 a 30 pines nuevos al mes desde aquí, con un CSV nuevo cada vez (10 minutos tuyos al mes).
- Si al día 60 hay menos de 50 clics, se abandona Pinterest.
