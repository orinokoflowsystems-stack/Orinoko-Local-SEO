# Auditoría SEO — Handy Glass & Door LLC (hgdslidingdoor-repair.com)

**Fecha:** 4 de diciembre de 2026
**Alcance:** sitio web, landing pages y Google Ads
**Fuentes:** Google Search Console (propiedad `sc-domain:hgdslidingdoor-repair.com`, vía OpenSEO), inspección de URLs de Search Console, rastreo OpenSEO de 50 páginas (94 URLs descubiertas).

> **Límites de esta auditoría.** Search Console solo tiene datos desde el **22-oct-2026** (unas 6 semanas). Google Ads **no está conectado** a ninguna herramienta disponible (Supermetrics no tiene cuenta de Google Ads; Semrush sin unidades de API), así que esa sección es una lista de verificación, no un análisis de datos. Las métricas de Google Business Profile no se pudieron leer (Windsor.ai pausa las lecturas: el plan gratis permite 1 cuenta y hay 3 conectadas). Tampoco se pudo cargar el HTML del sitio directamente desde este entorno, así que el schema JSON-LD y las etiquetas de seguimiento (GA4, Google Ads, GTM) no se verificaron.

---

## 1. Resumen ejecutivo

| Área | Estado | Comentario |
|---|---|---|
| SEO técnico | 🟢 Bueno | 0 errores críticos; 200 OK, un H1 por página, canonical correctos, sitemap enviado, www → sin www redirige. |
| Contenido / landing pages | 🟡 Regular | Mucho contenido (600–1.100 palabras por página, ES/EN), pero **0 imágenes en todo el sitio** y títulos/descripciones largos. |
| Visibilidad orgánica | 🔴 Bajo rendimiento | **8.234 impresiones → 87 clics (CTR 1,06 %)** en ~6 semanas. Muchas consultas en posiciones 1–4 con **0 clics**. |
| Indexación | 🟡 Regular | Páginas de ciudad con `noindex` que aún reciben impresiones; URLs `.html` duplicadas enlazadas internamente; subdominio `book.` indexado aparte. |
| Google Ads | ⚪ Sin datos | Conectar la cuenta para auditar. |

**Las 5 acciones con más impacto:**
1. Reescribir los títulos y descripciones de las páginas que ya están en el top 5 y no reciben clics (ver §3.2).
2. Agregar fotos reales de trabajos (antes/después) a la home, a las páginas de servicio y a las de ciudad.
3. Resolver las páginas de ciudad con `noindex` (o se indexan o se eliminan del sitemap y de los enlaces).
4. Eliminar los enlaces internos a `.html` y `http://`, y decidir qué hacer con `book.hgdslidingdoor-repair.com`.
5. Conectar Google Ads (y GA4) para medir conversiones de llamadas, WhatsApp y reservas.

---

## 2. Sitio web — SEO técnico

**Rastreo OpenSEO (50 páginas):** 0 críticos, 0 advertencias de contenido; solo avisos informativos.

| Hallazgo | Detalle | Prioridad |
|---|---|---|
| Sin imágenes | `imagesTotal = 0` en las 50 páginas rastreadas (home incluida). | **Alta** |
| Títulos largos | 37 páginas > 60 caracteres (p. ej. home 67, ES home 72). El sufijo ` \| Handy Glass & Door` consume ~20 caracteres. | Media |
| Meta descripciones largas | 34 páginas > 160 caracteres (home 175). Google las corta y se pierde el teléfono/CTA. | Media |
| `noindex` en páginas de ciudad | `/tempered-glass-orlando` y `/laminated-glass-orlando` están **excluidas por noindex** y canonicalizadas a la página general, pero siguen recibiendo impresiones (163 y 133) y están enlazadas desde páginas ES. Probablemente aplica a todo el grupo `tempered-glass-*` / `laminated-glass-*`. | **Alta** |
| URLs `.html` duplicadas | Existen `/sliding-door-repair-cost.html`, `/about.html`, `/service-areas.html`, etc. Tienen canonical correcto, pero Google las sigue descubriendo por enlaces internos (`…-orlando.html`, `/es/…html`) y por enlaces `http://`. | Media |
| Subdominio de reservas | `book.hgdslidingdoor-repair.com` está indexado como sitio aparte, **sin canonical declarado**, y el perfil de Google Business apunta a él (`?utm_source=google&utm_medium=gbp`). | Media |
| Breadcrumbs sin nombre | Search Console detecta Breadcrumbs, pero los elementos aparecen como “Unnamed item”: falta la propiedad `name`. | Baja |
| www vs sin www | `www.` redirige correctamente a la versión sin www (“Page with redirect”). Las impresiones de `www.` en GSC son residuales. ✅ | — |
| Enlace de BBB | El perfil de BBB (Kissimmee) enlaza a `www.hgdslidingdoor-repair.com/about-us`, una URL que no existe en el sitio actual. | Baja |

**Recomendaciones técnicas**
- Hacer que **todos** los enlaces internos apunten a la URL limpia `https://hgdslidingdoor-repair.com/ruta` (sin `.html`, sin `http://`) y dejar 301 desde las versiones `.html`.
- Crear un 301 de `/about-us` → `/about`.
- Agregar `name` a cada `ListItem` del `BreadcrumbList`.
- Verificar en el código (no se pudo desde aquí) que la home y las páginas de ciudad tengan JSON-LD `LocalBusiness`/`HomeAndConstructionBusiness` con el mismo NAP que el GBP: *Handy Glass & Door LLC · (407) 561-9844*.

---

## 3. Visibilidad orgánica (Search Console, 1-sep → 1-dic-2026)

| Métrica | Valor |
|---|---|
| Clics | 87 |
| Impresiones | 8.234 |
| CTR | 1,06 % |
| Móvil | 62 clics / 4.086 imp. · posición media 11,3 |
| Escritorio | 25 clics / 4.077 imp. · posición media 16,1 |
| Impresiones diarias (nov.) | ~150–280, estables |

### 3.1 Páginas con más impresiones

| Página | Clics | Imp. | Posición |
|---|---|---|---|
| `/` (home, sin www) | 19 | 2.787 | 10,8 |
| `www.` home (antes del redirect) | 36 | 1.754 | 3,9 |
| `/sliding-door-repair-cost` | 7 | 738 | 26,8 |
| `/es/costo-reparacion-puerta-corrediza` | 5 | 400 | 6,9 |
| `/office-glass-partitions-clermont` | 0 | 217 | 33,7 |
| `/foggy-glass-replacement-orlando` | 2 | 182 | 26,9 |
| `/tempered-glass-orlando` *(noindex)* | 0 | 163 | 31,0 |

### 3.2 Problema principal: buenas posiciones sin clics

Estas consultas ya están en el top 5 y **no generan clics**. Normalmente se debe a que el resultado orgánico queda debajo del Local Pack y de los anuncios, y a que el título/descripción no se distingue.

| Consulta | Página | Imp. | Pos. | Clics |
|---|---|---|---|---|
| sliding door repair orlando | `/` | 158 | 3,2 | 0 |
| window repair kissimmee | `www` home | 53 | 1,1 | 0 |
| orlando sliding glass door repair | `/` | 47 | 2,6 | 0 |
| sliding door repair in orlando | `/` | 45 | 3,6 | 0 |
| sliding glass door repair in orlando fl | `/` | 40 | 2,5 | 0 |
| patio door replacement haines city | `/sliding-glass-door-repair-haines-city` | 29 | 4,4 | 0 |
| sliding door replacement haines city | `www` home | 25 | 1,4 | 0 |
| sliding door repair near me | `www` home | 22 | 1,3 | 0 |

**Acciones**
- Títulos de 50–60 caracteres con beneficio y diferenciador, por ejemplo: `Sliding Door Repair Orlando – Same-Week, Free Estimate`.
- Descripciones de menos de 155 caracteres que terminen en CTA y teléfono: `…Rollers from $65. Call (407) 561-9844 or WhatsApp a photo.`
- Atención al dato: **“window repair kissimmee”** está en la posición 1,1 y no existe una página de reparación de ventanas. Si el servicio se ofrece, crear `/window-glass-repair-kissimmee`.

### 3.3 Oportunidades de “distancia corta” (posiciones 8–30)

| Consulta | Imp. | Pos. | Página que rankea |
|---|---|---|---|
| sliding glass door repair | 1.214 | 14,1 | `/` |
| sliding glass door repair near me | 138 | 10,7 | `/` |
| sliding glass door repair cost | 108 | 29,9 | `/sliding-door-repair-cost` |
| sliding glass door replacement cost | 99 | 43,8 | `/sliding-door-repair-cost` |
| foggy door glass replacement | 72 | 9,2 | `/foggy-glass-replacement-orlando` |
| glass partition near me | 59–43 | 13,9–32 | 3 páginas de ciudad compiten entre sí |

- **Página de costos:** tiene la versión ES en la posición 6,9 y la EN en la 26,8. Conviene ampliar la EN con una tabla de precios (rodillos $65–$89, rieles, vidrio, reemplazo de puerta), FAQ con schema `FAQPage` y una sección propia de *replacement cost*.
- **Canibalización:** `glass partition near me` reparte impresiones entre Clermont, Kissimmee y Orlando. Conviene crear una página general fuerte (`/office-glass-partitions`) y que las de ciudad la enlacen.
- **Vidrio empañado:** `/foggy-glass-replacement` y `/foggy-glass-replacement-orlando` compiten por la misma consulta. Hay que elegir una como principal.

### 3.4 Páginas de ciudad

Hay unas 15 ciudades por cada servicio, en EN y ES (más de 90 URLs). La mayoría tiene entre 1 y 90 impresiones y 0 clics. Las páginas de Davenport, Kissimmee y Orlando están bien escritas (más de 1.000 palabras con barrios reales). El riesgo es que Google las trate como contenido de plantilla.

- Priorizar 6–8 ciudades con demanda (Orlando, Kissimmee, Clermont, Davenport, Haines City, Saint Cloud, Winter Park, Winter Garden) y agregar a cada una **fotos de trabajos reales en esa ciudad**, reseñas de clientes de esa ciudad y un mapa.
- Las combinaciones servicio × ciudad con poca demanda (p. ej. `laminated-glass-winter-garden`) se pueden consolidar en la página del servicio.

---

## 4. Landing pages

| Landing | Estado | Datos |
|---|---|---|
| `/free-estimate` (EN) | Indexada · 364 palabras · 0 imágenes | 43 imp., 0 clics, posición 11,5 |
| `/es/estimado-gratis` | Indexada · 388 palabras · 0 imágenes | 1 imp. |
| `book.hgdslidingdoor-repair.com` | Indexada, sin canonical | 41 imp., 0 clics |
| `/contact` | Indexada | 2 imp., posición 40,5 |

**Hallazgos y recomendaciones**
1. **Sin elementos visuales de confianza:** no hay ninguna imagen. En una landing de servicio local, las fotos de antes/después, la del técnico o la camioneta y el logo de BBB suben la conversión de forma notable.
2. **Prueba social:** mostrar el rating y las reseñas de Google (widget o texto) arriba del primer CTA.
3. **CTA principal arriba:** botón de llamada `tel:+14075619844`, botón de WhatsApp (“Mándanos una foto”) y “Reservar visita”. Verificar que en móvil los tres se vean sin hacer scroll (el 50 % de las impresiones y el 71 % de los clics vienen de móvil).
4. **Landing para Ads separada:** si Google Ads apunta a la home o a `/free-estimate`, conviene crear landings `noindex` por grupo de anuncios (por ejemplo `/lp/sliding-door-repair`, `/lp/foggy-glass`) con un solo CTA, el teléfono con número de seguimiento y el mismo mensaje del anuncio.
5. **Subdominio de reservas:** agregarle `noindex` (o un canonical a `/free-estimate`) y medir las reservas como conversión en GA4 y en Ads mediante seguimiento entre dominios.
6. **Chatbot de WhatsApp:** este repo ya tiene el bot bilingüe (`app.py`). Enlazar el botón de WhatsApp de las landings al número del bot con un texto prellenado por servicio (`wa.me/1407…?text=Sliding%20door%20repair`) permite atribuir cada lead a su landing.

---

## 5. Google Ads

**No se pudo auditar con datos:** la cuenta de Google Ads no está conectada a Supermetrics y la API de Semrush no tiene unidades disponibles.

**Para completar esta sección**, conecta Google Ads en Supermetrics (equipo “orinokoflowsystems”) o en Windsor.ai. Con eso se puede revisar:

- [ ] **Conversiones:** llamadas desde anuncios, llamadas al número del sitio (Google forwarding number), clics a WhatsApp, envío de formularios y reservas en `book.`. Sin esto, Smart Bidding optimiza a ciegas.
- [ ] **Términos de búsqueda:** negativos para “DIY”, “how to”, “parts”, “Home Depot”, “Lowe's”, “cleaning sliding door tracks”, “calculator”, “jobs”. En GSC ya aparecen búsquedas de bricolaje (“como cambiar rodamientos…”, “door replacement calculator”).
- [ ] **Ubicación:** “Presencia” (personas que están en la zona), no “Presencia o interés”. Radio limitado a Orange, Osceola, Lake y Polk (NE), según `SERVICE_AREA`.
- [ ] **Anuncios en español:** campaña o grupo de anuncios separado. Las páginas `/es/` rankean mejor que las EN (p. ej. costo: posición 6,9 vs 26,8), lo que sugiere menos competencia en español.
- [ ] **Local Services Ads (Google Guaranteed):** para “sliding door repair near me” suelen aparecer arriba de los anuncios de búsqueda y se cobra por lead.
- [ ] **Extensiones:** llamada, ubicación (vinculada al GBP), precios (“Rollers from $65”), textos destacados (“Bilingual”, “Free Estimate”, “Same-Week Service”).
- [ ] **Landing por grupo de anuncios:** ver §4.4.
- [ ] **Coherencia con lo orgánico:** donde ya se está en el top 3 orgánico y en el Local Pack (p. ej. “sliding door repair orlando”), evaluar bajar la puja de marca o de esas consultas y mover presupuesto a “sliding glass door repair” (1.214 imp. orgánicas, posición 14).

---

## 6. Google Business Profile

El perfil **“Handy Glass & Door LLC”** está conectado en Windsor.ai, pero las lecturas están pausadas por el límite del plan gratuito. Lo que se observa desde Search Console:

- El enlace del sitio web del GBP apunta a `book.hgdslidingdoor-repair.com/?utm_source=google&utm_medium=gbp`. La UTM está bien para medir, pero el sitio principal pierde la señal de relevancia del perfil. **Recomendación:** usar `https://hgdslidingdoor-repair.com/?utm_source=google&utm_medium=organic&utm_campaign=gbp` y poner las reservas como “Appointment link”.
- La búsqueda de marca es muy baja: “handy glass & door llc” tuvo 3 impresiones en 3 meses. Hace falta generar reseñas y menciones de marca (BBB ya existe; sumar Yelp, Angi, Nextdoor y Thumbtack con el mismo NAP).
- Para completar esta sección: desconectar 2 cuentas en Windsor (o subir de plan) y luego revisar categorías, servicios, fotos, publicaciones, reseñas sin responder, llamadas y clics de los últimos 12 meses.

---

## 7. Plan de acción

| # | Acción | Impacto | Esfuerzo |
|---|---|---|---|
| 1 | Reescribir el título y la descripción de la home y de las 10 páginas con más impresiones | Alto | Bajo |
| 2 | Agregar 3–6 fotos reales (con `alt` descriptivo y en WebP) a la home, a los servicios y a las 8 ciudades principales | Alto | Medio |
| 3 | Decidir `index` o eliminar en `tempered-glass-*` / `laminated-glass-*` y quitar los enlaces a páginas con noindex | Alto | Bajo |
| 4 | Conectar Google Ads y GA4, y configurar conversiones (llamada, WhatsApp, formulario, reserva) | Alto | Medio |
| 5 | Ampliar `/sliding-door-repair-cost` con tabla de precios y FAQ con schema | Medio | Medio |
| 6 | Limpiar enlaces internos `.html`/`http://`, 301 de `/about-us`, `noindex` en `book.` | Medio | Bajo |
| 7 | Cambiar el enlace del sitio web del GBP a la home y poner las reservas como “Appointment link” | Medio | Bajo |
| 8 | Crear una página general de *office glass partitions* y consolidar la canibalización | Medio | Medio |
| 9 | Crear una página de *window glass repair* (si se ofrece el servicio) | Medio | Medio |
| 10 | Campaña mensual de reseñas por WhatsApp después de cada trabajo (el bot puede enviar el enlace de reseña) | Alto | Bajo |

Revisar de nuevo en 4–6 semanas: CTR de la home (objetivo > 3 %), clics totales y número de páginas indexadas.
