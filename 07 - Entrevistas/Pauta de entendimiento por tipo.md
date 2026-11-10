# Pauta de entendimiento por tipo (`07 - Entrevistas/<TIPO>/entendimiento.md`)

## Propósito y alcance

Cada archivo `07 - Entrevistas/<TIPO>/entendimiento.md` sintetiza cómo opera en la práctica uno de los **16 tipos base** (p. ej. `ENTP`, `ISFP`) cruzando dos fuentes:

1. **La arquitectura deductiva del sistema** (`workflow/02 - Entendimiento del sistema/entendimiento.md` y `workflow/01 - Lectura del tipo/como-se-lee.md`): posiciones `1/2/3/4`, pesos `90/10` y `60/40`, animales posibles, doble activación, modalidades y letras clásicas.
2. **La evidencia empírica de las entrevistas del canal** (`07 - Entrevistas/<TIPO>/`): tanto los **resúmenes** (flujo nuevo con Sección 0 y flujo anterior v1) como las **transcripciones completas** disponibles en `07 - Entrevistas/<TIPO>/Transcripciones/`.

### Regla de aislamiento respecto a la Sección 0 a ciegas

- **`workflow/02 - Entendimiento del sistema/entendimiento.md` se mantiene libre de casos** para que `_herramientas/entrevista.py inicio` siga generando la Sección 0 ("Expectativa a ciegas") únicamente por deducción pura desde el código OPS y los principios del sistema, sin contaminarse con entrevistas previas.
- **Los archivos `07 - Entrevistas/<TIPO>/entendimiento.md` NO son leídos por `entrevista.py`**. Por lo tanto, aquí **sí se citan entrevistas concretas** (`ENTP/02`, `ENTP/03`, `ENTP/16`, etc.) para documentar mecanismos, contrastar subvariantes y responder las preguntas abiertas (`P2`–`P10`) de `entendimiento.md`.

---

## Reglas de escritura y formato

1. **Idioma y tono:** Español neutro y claro, usando tuteo cuando corresponda, sin jerga innecesaria.
2. **Etiquetas del sistema entre corchetes (`[...]`):** Toda referencia a una variable o posición del sistema lleva corchetes para distinguirla del lenguaje común:
   - Posiciones: `[1.Hero Ne]`, `[2.Parent Ti]`, `[3.Child Fe]`, `[4.Inferior Si]`.
   - Saviors/Demons con polaridad: `[Sav M-Ne]`, `[Sav F-Ti]`, `[Dem F-Fe]`, `[Dem M-Si]`.
   - Animales y activación: `[Play last]`, `[Blast last]`, `[Sleep doblemente activado]`, `[Inferior doblemente activada]`, `[MM ST Sleep]`, `[FF SF Blast]`.
   - Modalidades y letras: `[FF Tester/Visual]`, `[FM Visual/Tester]`, `[MF Audio/Kinesthetic]`, `[MM Kinesthetic/Audio]`, `[ExxP]`, `[IxxJ]`, `[Introverted]`, `[Extroverted]`, `[Thinking]`, `[Feeling]`, `[Intuition]`, `[Sensing]`.
3. **Marcas de estado epistémico:** Cada afirmación relevante indica de dónde sale:
   - `[usuario]` — regla o principio confirmado explícitamente por el usuario.
   - `[derivado]` — consecuencia lógica directa de las reglas en `entendimiento.md` / `como-se-lee.md`.
   - `[observado: <TIPO>/NN, <TIPO>/MM]` — patrón respaldado por 2 o más entrevistas. Si el caso citado solo tiene resumen del flujo anterior (sin transcripción en disco ni Sección 0), se aclara con `[resumen v1]` cuando ese matiz sea relevante. Si el hallazgo proviene de la lectura directa de la transcripción completa, se puede indicar `(transcripción)`.
   - `[caso aislado: <TIPO>/NN]` — observación interesante en una sola persona que aún no puede generalizarse al tipo.
   - `[hipótesis]` — inferencia plausible pendiente de validación.
   - `[abierta P2..P10]` — conexión directa con las preguntas abiertas de `entendimiento.md`.
4. **Uso de las transcripciones sin citas literales:**
   - Las transcripciones completas en `07 - Entrevistas/<TIPO>/Transcripciones/` se leen para recuperar **mecanismos finos, ejemplos cotidianos, matices de polaridad y dinámica conversacional en vivo** (cómo responde la persona, si da rodeos o va al grano, cómo procesa una pregunta inesperada, qué corrige al hablar) que suelen comprimirse en un resumen.
   - **Nunca se copian frases textuales en inglés ni traducciones palabra por palabra** (por derechos de autor y claridad). Todo se parafrasea describiendo la mecánica cognitiva y la escena concreta.

---

## Proceso de elaboración (en 2 capas)

1. **Capa 1 — Barrido completo de la carpeta `07 - Entrevistas/<TIPO>/`:**
   - Leer `_orden_procesamiento.txt` para mapear el universo completo de entrevistas del tipo: cuántas hay en total, cuántas tienen resumen en flujo nuevo (con transcripción), cuántas en flujo anterior (v1), cuántas faltan por descargar y si hay entrevistas de seguimiento de la misma persona años después.
   - Clasificar todos los casos por **Saviors** (estándar vs. jumper), por **familia de último animal** (`1+3`, `2+4`, `3+4`), por **orden de animales** (`CP/S(B)`, `CS/P(B)`, `CP/B(S)`, `CS/B(P)`, etc.) y por **modalidad** (`FF`, `MF`, `FM`, `MM`).
   - Extraer de todos los resúmenes existentes las secciones de retrato, contradicciones (Sección 3), puesta a prueba de principios (Sección 4) y citas/ejemplos (Sección 5).
2. **Capa 2 — Inmersión en las transcripciones completas (`Transcripciones/`):**
   - Leer las transcripciones disponibles del tipo buscando:
     - Cómo se articula en vivo la función `[1.Hero]` y qué pasa cuando el entrevistador toca la `[4.Inferior]`.
     - Cómo interactúan `[2.Parent]` y `[3.Child]` (especialmente el contraste entre estándar y jumper).
     - Ejemplos cotidianos que ilustren la separación interna de un animal cuando mezcla una función alta con la `[4.Inferior]` (Principio 2).
     - Qué vacíos, sesgos de muestreo o preguntas quedan abiertos para cuando se descarguen las transcripciones restantes.

---

## Estructura obligatoria del documento (`6 secciones`)

### 1. Radiografía estructural del tipo (`[derivado]` + mapa de la muestra)
- **Eje polar fijo (90/10):** Qué significa tener `[1.Hero X]` frente a `[4.Inferior Y]` como columna vertebral invariante del tipo, y qué letras clásicas fija (`[ExxP]`, `[IxxJ]`, `[ExxJ]` o `[IxxP]`).
- **Eje medio (60/40) — Estándar vs. Jumper:** Tabla comparativa entre la variante estándar y la variante jumper: posiciones `1/2/3/4`, stack OPS, primer animal obligatorio, animales posibles en el Top 3 y qué cambia en la letra clásica del medio (`[Thinking]` vs `[Feeling]` o `[Sensing]` vs `[Intuition]`).
- **Mapa de las 8 combinaciones de animales posibles** (4 estándar + 4 jumper), indicando en cuáles el último animal es `3+4`, `2+4` o `1+3`, qué animal queda doblemente activado y en qué casos la `[4.Inferior]` queda doblemente activada.
- **Estado de la muestra en el canal:** Tabla y conteo de las entrevistas de `_orden_procesamiento.txt` por variante, último animal y modalidad, señalando qué subtipos están bien cubiertos, cuáles tienen transcripción completa en disco, cuáles tienen seguimiento longitudinal y qué combinaciones tienen **0 casos** en la playlist.

### 2. Las 4 funciones en vivo (Posiciones 1, 2, 3 y 4 + Polaridad M/F)
Recorrido por las cuatro funciones del stack mostrando cómo se ven en la vida real según las transcripciones y los resúmenes:
- **`[1.Hero]` (el aire que respira):** Cómo opera por defecto y cómo cambia entre versión masculina (`[M]`) y femenina (`[F]`).
- **El eje medio (`[2.Parent]` y `[3.Child]`):**
  - Cómo opera en la **variante estándar** (`[2.Parent]` como herramienta responsable y criterio propio; `[3.Child]` como motor lúdico, alivio o amortiguador social/técnico).
  - Cómo se invierte en la **variante jumper** (cuando la tercera función del stack OPS sube a `[2.Parent]` y la segunda baja a `[3.Child]` con peso de Demon en el código OPS, pero manteniendo soltura de posición 3).
  - Diferencias observables según la polaridad `[M]`/`[F]` de las funciones del medio.
- **`[4.Inferior]` (el punto ciego, el miedo y la compensación):**
  - Cómo se manifiesta el déficit real en el día a día.
  - Cómo reacciona cuando se siente amenazada o controlada desde afuera (y qué matiz introduce `[M]` vs `[F]`).
  - Cómo intenta compensarla la persona (p. ej., apoyándose en `[2.Parent]` o trabajando por categorías gruesas en lugar de precisión fina, conforme al Principio 2).

### 3. Las familias de último animal y la doble activación
Agrupación de los casos reales según la estructura posicional del último animal y del animal doblemente activado:
- **Familia A — Último animal `1+3` (`2+4` doblemente activado, con `[Inferior doblemente activada]`):**
  - Qué animales caen aquí (en estándar y en jumper).
  - Cómo se ve el último animal `1+3` cuando sus dos funciones están en el Top 3 (`P7`).
  - Cómo se parte por dentro el animal `2+4` doblemente activado entre la maestría de `[2.Parent]` y la compulsión/torpeza de `[4.Inferior]` (`P4` y Principio 2).
- **Familia B — Último animal `2+4` (`1+3` doblemente activado):**
  - Qué pasa cuando el último animal contiene a `[2.Parent]` junto a `[4.Inferior]`: en qué contextos `[2.Parent]` rescata o activa ese animal a solas/bajo presión, y en qué contextos `[4.Inferior]` lo hunde.
  - Cómo el animal `1+3` doblemente activado en un jumper puede hacer que una función Demon en posición `[3.Child]` parezca Savior.
- **Familia C — Último animal `3+4` (`1+2` doblemente activado):**
  - Qué pasa cuando el último animal reúne a las dos funciones más bajas (`[3.Child]` + `[4.Inferior]`): el bloqueo real, la asimetría extrema con el primer animal (`1+2` doblemente activado) y el rol del tercer animal como puente o "botón aprendido".
- **Impacto de la polaridad del último animal (`MM`, `FF`, `MF`, `FM`):** Cómo cambia la expresión del último animal cuando sus dos funciones son masculinas (evitación seguida de irrupción brusca o agresiva) frente a cuando son femeninas (congelamiento, silencio o postergación pasiva).

### 4. Modalidades y letras clásicas en la práctica
- **Regla estricta de derivación de polaridades (verificar siempre con `_herramientas/tipo.py`):**
  - **1ª letra de la modalidad = función Sensorial (`Se` o `Si`)**; la Intuitiva (`Ne` o `Ni`) lleva la polaridad opuesta.
  - **2ª letra de la modalidad = Decider extravertido (`De`: `Fe` o `Te`)**; el Decider introvertido (`Di`: `Fi` o `Ti`) lleva la polaridad opuesta.
  - **Atención en tipos con `Di` Savior (`IxxP` y `ExxP` estándar como `ENTP`, `ENFP`, `ESTP`, `ESFP`):** Nunca leer la 2ª letra de la modalidad como la polaridad de `Di`. Por ejemplo, en un tipo con `Si` y `Fe`/`Ti` (como `ENTP`), `MM` (`[MM Kinesthetic/Audio]`) significa `M-Si` y `M-Fe` (por lo que `Ti` es femenino `[F-Ti]`, el animal `MM` es `[MM SF Blast]` y `Sleep` queda `[MF ST Sleep]`). Para tener `[MM ST Sleep]` (`M-Si` + `M-Ti`), el tipo necesita `M-Sensory` y `M-Di` (es decir, `F-De`), que corresponde a la modalidad **`MF` (`[MF Audio/Kinesthetic]`)**.
  - **Etiqueta de cada animal:** Se arma siempre como `[<polaridad Observer><polaridad Decider> <letra Observer><letra Decider> <Animal>]` (`Sleep` = `Oi+Di`, `Play` = `Oe+De`, `Consume` = `Oe+Di`, `Blast` = `Oi+De`).
  - **Etiqueta de canales por modalidad:** `FF` → `[FF Tester/Visual]`, `FM` → `[FM Visual/Tester]`, `MF` → `[MF Audio/Kinesthetic]`, `MM` → `[MM Kinesthetic/Audio]`.
- Distribución de modalidades (`FF`, `MF`, `FM`, `MM`) en el tipo y qué combinaciones de polaridades de funciones y animales producen.
- Cómo se expresan las letras clásicas (`[Introverted]` vs `[Extroverted]`, `[Thinking]` vs `[Feeling]`, `[Intuition]` vs `[Sensing]`) cuando entran en tensión con el código de animales o con el salto de un jumper (`P2`, `P5`, `P6`).

### 5. Señales en la entrevista y errores frecuentes de tipeo (Mistypings)
- **Dinámica en vivo frente a Kendrick:** Patrones recurrentes de habla, estructura de respuesta, uso del humor, manejo de notas, relación con el silencio y reacciones ante preguntas sobre sus puntos débiles observables en las transcripciones.
- **Autotipeos y confusiones frecuentes:** Con qué otros tipos suelen confundirse antes de recibir su código oficial (y por qué mecanismo específico ocurre cada confusión: polaridad masculina de una función, animal `1+3` doblemente activado, animal `2+4` con `[Inferior doblemente activada]`, etc.).

### 6. Aportes del tipo a las preguntas abiertas del sistema (`P2`–`P10`) y vacíos de la muestra
- Resumen directo de qué evidencia aporta este tipo a cada una de las preguntas abiertas de `workflow/02 - Entendimiento del sistema/entendimiento.md` (`P2` a `P10`) y a la puesta a prueba de los Principios 1 y 2.
- Lista de vacíos actuales en la carpeta del tipo (combinaciones sin casos en la playlist, entrevistas pendientes de descarga por límite de red, o subvariantes que requieren leer más transcripciones completas).
