# Auditoría editorial y técnica: `08 - Entendimientos/definiciones/`

Fecha: 2026-12-11 · Estado: pendiente de revisión y decisiones del usuario (sin cambios aplicados en los HTML).

Revisión exigente sobre [`Pauta.md`](./Pauta.md), [`estilo.css`](./estilo.css), [`00 - Inicio.html`](./00%20-%20Inicio.html) y las ocho páginas de función ([`01 - Te.html`](./01%20-%20Te.html) a [`08 - Ni.html`](./08%20-%20Ni.html)).

---

## 1. Diagnóstico global (7 hallazgos clave por impacto)

1. **[CRÍTICO] Desborde sistemático de extensión (+33 % a +48 % sobre la pauta) y promesa desajustada en la portada.**
   [`Pauta.md`](./Pauta.md) fija **1.200–1.800 palabras** (5–7 min) y [`00 - Inicio.html`](./00%20-%20Inicio.html) promete *«2 minutos esta portada; entre 5 y 7 minutos cada función»*. En la práctica, `00 - Inicio.html` mide **1.094 palabras** (~4–5 min) y las 8 guías de función oscilan entre **2.386 (`Si`) y 2.668 (`Te`) palabras** (~10–12 min). El exceso de ~600–870 palabras por guía viene de acumular 7 secciones + cabecera densa sin podar solapamientos al sumar la Sección 5 (Quejas) en v1.2.
2. **[CRÍTICO] Redundancia de 5 a 7 capas dentro de cada página y duplicación en espejo entre parejas opuestas (`Te↔Fi`, `Ti↔Fe`, `Se↔Ni`, `Si↔Ne`).**
   Una misma idea se repite hasta 7 veces en la misma página (ficha → barra 90/10 → Sec 1/2 → SVG + pie → Sec 4 → Sec 5 → Sec 6 → Sec 7). Además, las páginas opuestas reciclan literalmente las mismas anécdotas (gota/fuegos artificiales/conductor errático en `Si↔Ne`; mano en la puerta/olvidar comer/atracones/plan a 5–10 años en `Se↔Ni`; reseñas al comprar/modo dictador/facturas en `Te↔Fi`; arreglar cosas como afecto/bromas/sentencia fría en `Ti↔Fe`).
3. **[CRÍTICO] Giro conceptual poco señalizado entre Sección 2 («su opuesta al 10 %») y Sección 3 («esa misma función como inferior al 10 %»).**
   En la cabecera y Sec 2 se llama «punto ciego (10 %)» a la función opuesta `Y`; en Sec 3–6 se llama exactamente igual («punto ciego (10 %)») a `X` en **otra persona distinta** (quien tiene `Y` de base). Para alguien que no conoce el modelo, el cambio de sujeto con una sola línea de transición desorienta.
4. **[ALTO] Sección 6 (Tabla comparativa rápida) puramente repetitiva.**
   Consume ~180–206 palabras por archivo (~1.530 palabras en total) reformulando lo ya desarrollado en Sec 3 (incluido «Autoengaño frecuente», que duplica el bloque destacado de Sec 3), Sec 4 y Sec 5.
5. **[ALTO] Diagramas SVG sobrecargados de texto, con riesgo de recorte horizontal y 4 gráficos demasiado abstractos sin leer el `<figcaption>`.**
   Los 6 pies internos (`.pie`) ocupan más del 20 % del lienzo, duplican el `<figcaption>` y llegan a 48–50 caracteres en la columna derecha (`Te`, `Fe`, `Se`, `Ni`), rozando `x=340` y `x=680`. En móvil, `min-width: 30rem` en [`estilo.css`](./estilo.css) fuerza scroll horizontal y reduce `.sub` a ~8,4 px efectivos. Visualmente, `Ti`, `Fi`, `Si` (izq.) y `Ni` (der.) no se entienden sin el pie.
6. **[ALTO] Sesgo gramatical femenino generalizado e incoherente en citas en primera persona.**
   Al pasar a tercera persona («la persona»), se feminizó el 100 % de las citas con marca de género en primera persona de Sec 5 y Sec 6 (*«soy fría»*, *«modo mandona»*, *«tonta o ingenua»*, *«me quedo muda»*, *«me comen viva»*, *«muy estructurada / previsora / empática / intuitiva / visionaria»*), generando discordancias (*«alguien cuando está cansado»* junto a *«me quedo sola»* en `Ti`).
7. **[MEDIO] Jerga encubierta, muletilla mecánica de «90 % / 10 %» y metáforas de entrevista mal aterrizadas.**
   «90 %» y «10 %» aparecen **223 veces** (~27 por guía) y «punto ciego» **84 veces**. Persisten términos opacos o calcos del inglés: «opuesta polar» (×8), «eje» con dos sentidos distintos (`Inicio` vs. `Ni`), «métricas», «ancho de banda», «grandes cubos» (*big buckets*), «llave inglesa en medio del engranaje» (*wrench in the works*), «ciudadanos sin papeles», «estalactita», «barco en llamas» y una «gota» huérfana en el SVG de `07 - Ne.html`.

---

## 2. Hallazgos transversales por eje

### Eje 1 · Redundancias, texto de sobra y densidad

#### Conteo real de palabras vs. `Pauta.md` (1.200–1.800)

| Archivo | Total | Portada | Sec 1 | Sec 2 | Sec 3 | Sec 4 (Escenas) | Sec 5 (Quejas) | Sec 6 (Tabla) | Sec 7 (Desempate) | Exceso sobre 1.800 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| [`00 - Inicio.html`](./00%20-%20Inicio.html) | 1.094 | 165 | 288 | 214 | 300 | 127 | — | — | — | Promete «2 min» |
| [`01 - Te.html`](./01%20-%20Te.html) | **2.668** | 172 | 405 | 241 | 366 | 611 | 326 | 192 | 355 | **+868 (+48 %)** |
| [`02 - Ti.html`](./02%20-%20Ti.html) | **2.594** | 174 | 383 | 231 | 376 | 573 | 336 | 191 | 330 | **+794 (+44 %)** |
| [`03 - Fe.html`](./03%20-%20Fe.html) | **2.619** | 183 | 389 | 218 | 360 | 601 | 326 | 194 | 348 | **+819 (+45 %)** |
| [`04 - Fi.html`](./04%20-%20Fi.html) | **2.559** | 192 | 417 | 197 | 334 | 560 | 331 | 196 | 332 | **+759 (+42 %)** |
| [`05 - Se.html`](./05%20-%20Se.html) | **2.511** | 182 | 407 | 199 | 344 | 544 | 318 | 181 | 336 | **+711 (+40 %)** |
| [`06 - Si.html`](./06%20-%20Si.html) | **2.386** | 188 | 340 | 185 | 326 | 513 | 320 | 206 | 308 | **+586 (+33 %)** |
| [`07 - Ne.html`](./07%20-%20Ne.html) | **2.411** | 183 | 367 | 195 | 317 | 509 | 348 | 179 | 313 | **+611 (+34 %)** |
| [`08 - Ni.html`](./08%20-%20Ni.html) | **2.508** | 184 | 366 | 185 | 350 | 548 | 359 | 191 | 325 | **+708 (+39 %)** |

#### Redundancias intra-página
- **Cabecera triple:** en cada página el lema, el primer dato de la ficha («Qué hace como base») y `.eje-pie` dicen casi exactamente lo mismo antes de empezar la Sec 1 (ej.: `01 - Te.html:L36-L62`).
- **Sec 5 (Quejas) clona Escenas de Sec 4 y párrafos de Sec 1–2:**
  - `Te`: Escena 4 (culpa al descansar en domingo) = Queja base 3; Escena 1 (dar pasos a un amigo) = Queja base 4 = Sec 1 = Desempate 1.
  - `Ti`: Escena 3 (quedarse en blanco cuando miran) = Queja inf 1.
  - `Fe`: Escena 3 (no saber decir que no) = Queja base 3; Escena 2 (consolar llanto) = Queja inf 3.
  - `Se`: «cambiar un plan físico a último minuto» aparece 4 veces (Sec 3, Escena 2, Queja inf 1, Desempate 1).
  - `Ne`: «relatos lentos llenos de detalles» aparece 3 veces (Sec 1, Escena 1, Queja base 4).
- **Sec 7 (Desempate):** reformula como pregunta las mismas escenas de Sec 4.
- **Propuesta:** bajar Escenas de 4 a **3** (sin repetir lo ya dicho en Sec 1–3), ajustar Quejas de 4+3 a **3+2** con ángulos nuevos y notas de 1 sola línea, y condensar las preguntas de desempate.

#### Duplicación en espejo entre parejas opuestas
- **`Te` ↔ `Fi`:** reseñas para autorizarse un gusto (`Te:L103` ↔ `Fi:L189-193, L276`), explotar mandando bajo presión (`Te:L182, L288` ↔ `Fi:L107`), trámites/facturas (`Te:L213, L280` ↔ `Fi:L262`), aguantar semanas y estallar (`Te:L107` ↔ `Fi:L280, L322`).
- **`Ti` ↔ `Fe`:** sentencia fría de «la persona más cálida de la sala» —calco casi literal— (`Ti:L177` ↔ `Fe:L107`), afecto arreglando cosas útiles (5 veces entre ambas), broma nerviosa que falla (`Ti:L107` ↔ `Fe:L164, L173, L189`), pantalla en blanco ante «qué opinas/quieres» (`Ti:L279` ↔ `Fe:L103, L261`).
- **`Se` ↔ `Ni`:** olvidar comer y ensayar «la charla de mañana» (`Se:L249, L294` ↔ `Ni:L88, L102`), imprevisto físico que rompe el guion (`Se:L184, L211-223, L286` ↔ `Ni:L102, L260`), atracones (`Se:L188, L336` ↔ `Ni:L106`), plan a 5–10 años (8 apariciones entre ambas), motor pesado y sospechas (`Se:L107` ↔ `Ni:L167, L172, L282`).
- **`Si` ↔ `Ne`:** los **tres** ejemplos de `Ne` inferior en `06 - Si.html:L102, L106` (gota, fuegos artificiales, conductor errático) son los mismos que ocupa `07 - Ne.html` en su SVG y Escenas 2 y 4; llaves perdidas + burocracia (`Si:L210, L292-301` ↔ `Ne:L103, L265`); hipervigilancia física bajo estrés (`Si:L194, L240, L342` ↔ `Ne:L107`).
- **Propuesta:** asignar **ejemplos exclusivos a cada página del par** y acortar Sec 2 a 1 párrafo + recuadro sombra compacto que remita al enlace de la página opuesta.

---

### Eje 2 · Claridad para lectores sin contexto previo

1. **Ruptura de sujeto entre Sec 2 y Sec 3:** en Sec 2 «punto ciego (10 %)» es `Y` dentro de la misma persona; en Sec 3–6 pasa a ser `X` en **otra persona** (cuya base es `Y`).
   - **Propuesta:** ejemplo concreto **Persona A vs. Persona B** en `00 - Inicio.html:L75-L78`, transición explícita al abrir Sec 3 (*«Hasta aquí miramos a una sola persona; ahora comparamos a dos personas distintas...»*) y etiquetas en Sec 4 que nombren la base opuesta (ej.: *«Cuando `[Te]` es el punto débil (base `[Fi]`)»*).
2. **Jerga encubierta y muletillas:** quitar «opuesta polar» (→ «Su opuesta»), desambiguar «eje» (`Inicio` vs. `Ni`), recortar a la mitad la repetición mecánica de «90 % / 10 %» (223 veces) y «punto ciego» (84 veces), y reemplazar «métricas», «ancho de banda», «soberanía intelectual», «economía verbal» y «cueva».
3. **Metáforas heredadas a depurar:**
   - **Conservar:** levantar el capó (`Ti`), trenes en estación de paso (`Fe`), guante de seda (`Fe`), pequeño dictador (`Te`), ancla de hierro (`Fi`), barra entre los radios (`Se`), nube eléctrica / pararrayos (`Ne`), postales fijas (`Ni`).
   - **Corregir o reemplazar:** «grandes cubos» (`Si`, calco de *big buckets*), «llave inglesa en medio del engranaje» (`Se`, calco de *wrench in the works*), «gota fuera de lugar» (huérfana en `Ne:L175`), «estruendo nocturno como fuegos artificiales» (contradictoria en `Si:L106`), «ciudadanos sin papeles» (`Te:L103`), «barco en llamas sin haber unido las columnas de humo» (`Se:L97`), «estalactita sobre el mismo eje» (`Ni:L82`), «borrar la niebla de un mapa entero» (`Ne:L93`, referencia *gamer*), «solo alimentos de un ingrediente» (`Si:L225`, calco cultural).
4. **Sesgo de género gramatical:** reescribir las ~20 citas en 1.ª persona feminizadas de Sec 5 y Sec 6 con fórmulas invariables en género, corregir discordancias (*«alguien cansado»* vs. *«me quedo sola»*) y evitar participios femeninos tras el sujeto neutro «quien».

---

### Eje 3 · Diagramas SVG, Sección 6 (Tabla) y `estilo.css`

- **Los 8 SVG:**
  - Los 6 pies internos (`.pie`) duplican `<figcaption>` y alcanzan 48–50 caracteres en `Te:L173`, `Fe:L163`, `Se:L179` y `Ni:L165`, rozando los límites de columna.
  - En móvil, `min-width: 30rem` (`estilo.css:L430-L435`) obliga a scroll horizontal y encoge `.sub` a ~8,4 px efectivos.
  - **Claridad sin pie:** bien (`Se`, `Ne`, `Fe`), parciales (`Te`, `Ni`), débiles/abstractos (`Ti`, `Fi`, `Si` izq., `Ni` der.). En `Fi`, la nube inferior (`y=204`) pisa la casilla central (`y=208`).
  - **Propuesta:** quitar las 3+3 frases largas de `.pie` (dejar como mucho 1 rótulo breve de 4–6 palabras por lado), añadir microetiquetas dentro de los elementos gráficos, bajar `viewBox` a `0 0 680 310` y subir `.sub` a `13px`.
- **Sección 6 (Tabla comparativa rápida):** las 6 filas replican íntegramente contenido ya visto en Sec 1–5 y Sec 7. Además, `tbody th { width: 11.5rem; }` aprieta las columnas en pantallas medianas.
  - **Opción A (recomendada):** eliminar la Sección 6 y dejar una mini-síntesis en Sec 7 (~190 palabras menos por archivo).
  - **Opción B:** reducirla a 4 filas telegráficas (≤10 palabras por celda) y suprimir el recuadro «El autoengaño más frecuente» de Sec 3 para evitar duplicación.
- **Detalles de `estilo.css`:** actualizar comentario `Pauta v1.0` en `L1` y revisar posible recorte silencioso en `.eje-base` (`L319-320`) en pantallas de 320–360 px.

---

## 3. Fallos específicos por archivo

- **[`00 - Inicio.html`](./00%20-%20Inicio.html):** promesa de «2 min / 5–7 min» incumplida (`L49`); la ficha de 4 datos (`L40-54`) duplica el lema y el pie (`L159`); en `L84` mezcla `[Te]` con rasgos de `[Si]` («listas de colores / horarios»); el recuadro `L75-78` necesita ejemplo concreto Persona A vs. Persona B.
- **[`01 - Te.html`](./01%20-%20Te.html):** la más larga (2.668 palabras); «culpa al descansar» repetida 7 veces y «dar pasos al amigo» 5 veces; SVG sin etiquetas en rombos/tareas (`L137-166`); recortar Escena 4 o Quejas base 3–4 y podar Sec 1 (`L84`).
- **[`02 - Ti.html`](./02%20-%20Ti.html):** Escena 4 (`L230-242`, elegir prenda por calidad-precio) choca con `Fi` inferior en `04 - Fi.html:L189`; «quedarse en blanco» repetido 5 veces (fusionar Quejas inf 1–2); SVG difícil de leer sin pie.
- **[`03 - Fe.html`](./03%20-%20Fe.html):** «no poder apagar el radar» repetido 6 veces y «decir que no» 4 veces; `L107` calca `Ti:L177`; SVG `L163` llega a 50 caracteres; eliminar Escena 4 (`L226-238`) y Quejas redundantes (base 3 e inf 3).
- **[`04 - Fi.html`](./04%20-%20Fi.html):** «métricas» ×4; Escena 1 duplica `Te:L103`; «aguantar y estallar» repetido 6 veces; SVG críptico y con solapamiento visual en `y=204..208`; recortar Escena 4 (`L227-239`) y podar Sec 1.
- **[`05 - Se.html`](./05%20-%20Se.html):** inciso confuso en Escena 2 (`L219`, «emergencia real y grave»); Escena 4 (`L245`) se desvía del título («cuerpo y objetos» → «habitación desordenada»); «mano en la puerta» repetida 4 veces; `L179` del SVG (49 car.) al ras del borde.
- **[`06 - Si.html`](./06%20-%20Si.html):** «grandes cubos» (`L183, L187`), «fuegos artificiales» mal planteado (`L106`) y duplicado en `Ne`, «alimentos de un ingrediente» (`L225`); Escena 1 y Escena 4 cubren el mismo contraste; SVG necesita microetiquetas y desduplicar `regla gruesa` ×2.
- **[`07 - Ne.html`](./07%20-%20Ne.html):** «gota fuera de lugar» huérfana en el SVG (`L175`); «relatos lentos» ×3 y «diez proyectos sin terminar» ×4; eliminar Escena 1 o Quejas base 3–4.
- **[`08 - Ni.html`](./08%20-%20Ni.html):** «eje» ×5 con sentido distinto al de `Inicio`; «ensayar charlas» ×3, «principio general» ×3, «recortar intereses» ×3; rectángulo derecho del SVG (`L159-163`) críptico y `L165` de 49 car.; eliminar Escena 4 y Queja base 2.

---

## 4. Plan de 7 decisiones concretas para aprobar

| # | Decisión | Efecto principal | ¿Toca `Pauta.md`? |
|---|---|---|---|
| **1** | **Recortar al presupuesto real de `Pauta.md` (1.500–1.750 palabras por guía; ~650–750 en `Inicio`):** 3 escenas (no 4), 3+2 quejas concisas (no 4+3), Sec 1–2 más compactas y cabecera sin triple repetición. | Baja ~750 palabras de grasa por guía y cumple los 5–7 min prometidos. | Sí |
| **2** | **Destino de la Sección 6 (Tabla comparativa):** **A)** eliminarla (recomendado), o **B)** reducirla a 4 filas telegráficas y suprimir el bloque «Autoengaño» de Sec 3. | Elimina ~190 palabras de pura repetición por página. | Sí |
| **3** | **Puente explícito Persona A vs. Persona B** entre Sec 2 y Sec 3 (ejemplo concreto en `Inicio`, frase de cambio de sujeto en Sec 3 y etiquetas con base opuesta en Sec 4). | Elimina el mayor tropiezo de comprensión para lectores nuevos. | Sí (menor) |
| **4** | **Desduplicar ejemplos entre parejas opuestas (`Te↔Fi`, `Ti↔Fe`, `Se↔Ni`, `Si↔Ne`):** cada anécdota emblemática vive en una sola página del par. | Quita el efecto *déjà vu* al leer las parejas recomendadas. | No |
| **5** | **Rediseñar/limpiar los 8 SVG y `estilo.css`:** sacar las 3+3 frases largas de `.pie`, añadir microetiquetas dentro de los dibujos, rehacer `Ti`, `Fi`, `Si` izq. y `Ni` der., arreglar la gota huérfana de `Ne` y mejorar móvil. | Gráficos comprensibles a simple vista sin leer el pie ni cortar texto. | No |
| **6** | **Neutralizar género en citas en 1.ª persona y prosa:** eliminar las ~20 citas feminizadas por defecto, discordancias y participios femeninos tras «quien». | Voz coherente y natural sin sesgo artificial. | Sí (1 línea) |
| **7** | **Purga léxica y de metáforas:** quitar «opuesta polar», desambiguar «eje», recortar «90 % / 10 %» a la mitad, cambiar calcos (*grandes cubos*, *llave inglesa*, *métricas*, *ancho de banda*, etc.) y el inciso confuso de `Se:L219`. | Lenguaje verdaderamente llano desde cero. | No |
