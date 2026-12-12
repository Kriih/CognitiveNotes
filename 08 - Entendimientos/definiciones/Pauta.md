# Pauta de definiciones para lectura general (`08 - Entendimientos/definiciones/`)

Versión 1.2 (2026-12-11)

## 1. Propósito y audiencia

Esta carpeta ofrece una **puerta de entrada en lenguaje cotidiano** a las ocho funciones cognitivas, pensada para **cualquier persona que no conoce Jung, MBTI ni OPS** y quiere responder dos preguntas prácticas:

1. **¿Qué significa tener una función como base?** (el piloto automático que gobierna cerca del 90 % de la atención en su eje y lo que queda desatendido en su función opuesta, el 10 %).
2. **¿Cómo se distingue tener esa función como base frente a tener esa misma función como punto ciego (inferior)?** (por qué se confunden, cómo se ven en las mismas escenas de la vida cotidiana y cómo desempatarlas).

No es un test ni un diagnóstico cerrado. Describe tendencias y asimetrías cotidianas de atención y energía.

---

## 2. Arquitectura y archivos de la carpeta

La sección funciona como un conjunto de páginas HTML enlazadas mediante una barra lateral/superior compartida y una sola hoja de estilos (`estilo.css`), en el **orden clásico de Jung** (`Te`, `Ti`, `Fe`, `Fi`, `Se`, `Si`, `Ne`, `Ni`):

- `Pauta.md` — este documento (reglas de contenido, estilo y diseño).
- `estilo.css` — hoja común compartida (excepción deliberada a la regla de archivo autocontenido, igual que en `08 - Entendimientos/teorico/`).
- `00 - Inicio.html` — introducción de lectura rápida (2 minutos) que explica qué es una función de base, qué es una función inferior, por qué solemos confundirlas y cómo recorrer las ocho páginas.
- `01 - Te.html` — Pensamiento orientado a resultados `[Te]` (opuesta: `[Fi]`).
- `02 - Ti.html` — Pensamiento orientado a la coherencia `[Ti]` (opuesta: `[Fe]`).
- `03 - Fe.html` — Sentimiento orientado al grupo `[Fe]` (opuesta: `[Ti]`).
- `04 - Fi.html` — Sentimiento orientado al valor propio `[Fi]` (opuesta: `[Te]`).
- `05 - Se.html` — Sensación orientada al presente `[Se]` (opuesta: `[Ni]`).
- `06 - Si.html` — Sensación orientada a lo probado `[Si]` (opuesta: `[Ne]`).
- `07 - Ne.html` — Intuición orientada a las posibilidades `[Ne]` (opuesta: `[Si]`).
- `08 - Ni.html` — Intuición orientada a un solo rumbo `[Ni]` (opuesta: `[Se]`).

---

## 3. Reglas de lenguaje y tono

1. **Lenguaje 100 % cotidiano + puente suave.** Cada función lleva un nombre claro en español (*«Pensamiento orientado a resultados»*, *«Intuición orientada a las posibilidades»*) acompañado de su código breve entre corchetes (`[Te]`, `[Ne]`) como etiqueta discreta de referencia.
2. **Sin jerga ni siglas cerradas.** No se usan siglas de tipos (`ENTP`, `ISFJ`, `INFJ`, etc.) ni vocabulario técnico de OPS (`Savior`, `Demon`, `jumper`, `Sleep/Play/Consume/Blast`, `FF/FM/MF/MM`, `tidal wave`, `doble activación`). Cuando un matiz del sistema importa —por ejemplo, que una misma función pueda expresarse más directa o más suave, o que alguien ejercite mucho su inferior por necesidad—, se explica con palabras comunes.
3. **Proporción 90/10 explicada sin abstracción.** Se presenta como el contraste entre el **piloto automático** (lo que una persona hace sin esfuerzo ni darse cuenta) y el **punto ciego o talón de Aquiles** (lo que cuesta sostener, suele postergarse y aparece con tensión o en ráfagas bajo estrés).
4. **Tono claro, humano y directo, siempre en tercera persona.** Toda la redacción —prosa, escenas cotidianas, tablas, rótulos y preguntas de desempate— se escribe en **tercera persona** («la persona», «quien tiene `[X]` como base», «Cuando `[X]` es la base» frente a «Cuando `[X]` es el punto ciego»), sin tutear al lector. Muestra con honestidad tanto el talento real como el exceso ciego y el autoengaño habitual (sobre todo por qué mucha gente confunde su función inferior con su fortaleza). Evita el determinismo («tiende a», «suele», no «siempre») y prescinde de relleno motivacional o emojis.
5. **Privacidad y fuentes.** Todo el contenido se apoya en el conocimiento consolidado del proyecto (`08 - Entendimientos/entrevistas/funciones/`, `08 - Entendimientos/metaforas/`, `08 - Entendimientos/teorico/`, `Libro+` y Jung), pero **nunca cita nombres propios, videos, canales ni números de entrevista**. Las escenas son paráfrasis cotidianas universales.
6. **Extensión orientativa.** Entre **1.200 y 1.800 palabras** por página de función (5 a 7 minutos de lectura).

---

## 4. Estructura obligatoria de cada página de función

Cada uno de los 8 HTML sigue exactamente este orden:

1. **Cabecera:** sobretítulo de familia, `<h1>` con nombre cotidiano y código de función, lema breve, ficha rápida de 4 datos (qué hace, su opuesta con enlace, la pregunta que responde, el vértigo de fondo), **barra visual 90/10** e índice de secciones.
2. **Sección 1 — Qué es tener `[X]` como base (el 90 %):** cómo se vive el filtro automático en vigilia, sus matices naturales (estilo más firme frente a más flexible en lenguaje común) y dónde se pasa de rosca cuando no frena.
3. **Sección 2 — El otro lado de la balanza: `[Y]` en el 10 %:** cómo convive la función base con su opuesta polar dentro de la misma persona, qué queda desatendido sin querer y cómo irrumpe la factura acumulada (bloque destacado).
4. **Sección 3 — `[X]` como base frente a `[X]` como inferior:**
   - **Un único diagrama SVG minimalista inline** (`viewBox="0 0 680 390"`) al estilo geométrico sobrio de `anexo-claude.html`, comparando visualmente `[X]` como **base (izquierda)** frente a **esa misma `[X]` como inferior (derecha)**.
   - Explicación del contraste central (fluidez silenciosa vs. esfuerzo ruidoso o defensivo) y del **autoengaño típico** por el que alguien con `[X]` inferior suele creer que la tiene de base.
5. **Sección 4 — Mismas escenas cotidianas, lado a lado:** 3 a 4 situaciones reconocibles (trabajo, casa, pareja/amistades, imprevistos) mostradas en dos columnas paralelas (*Cuando `[X]` es la base* vs. *Cuando `[X]` es el punto ciego*) con una línea de cierre (*Qué delata la diferencia*).
6. **Sección 5 — Quejas comunes:** dos bloques diferenciados —quejas típicas de quien tiene `[X]` como base (saturación por no poder apagar el piloto automático + roce contra su opuesta al 10 %) frente a quejas típicas de quien tiene `[X]` como punto ciego (10 %)—. Cada queja se presenta como una frase cotidiana reconocible entre comillas («...»), seguida de una explicación breve en tercera persona del mecanismo que revela.
7. **Sección 6 — Tabla comparativa rápida:** contraste directo entre `[X]` como base y `[X]` como inferior en seis criterios concretos (sensación al usarla, cuándo aparece, reacción ante crítica o imprevisto, qué da alivio, cómo se ve el exceso, autoengaño frecuente).
8. **Sección 7 — Confusiones habituales y prueba rápida de desempate:** distinción breve frente a 2–3 funciones vecinas parecidas (enlazadas), seguida de **3 preguntas prácticas de desempate** y un bloque destacado de cierre.
9. **Navegación inferior y pie:** enlaces a la función anterior y siguiente, más nota de alcance.

---

## 5. Criterios visuales y técnicos

1. **Sin JavaScript y sin recursos externos.** Todo funciona offline con doble clic. El cambio entre tema claro sepia (`#f8f1de`, texto `#3d2e1e`) y oscuro (`#16171a`, texto `#e6e4df`) usa únicamente CSS (`prefers-color-scheme` + `:has(#tema:checked)`).
2. **Paleta de colores heredada de la Pauta de html por función v1.8:**
   - `[Te]` azul intenso (`#0a64b2` / `#67b0f9`), `[Ti]` azul índigo (`#3d4f8f` / `#9fb0ee`).
   - `[Fe]` rojo vivo (`#be241f` / `#fb8274`), `[Fi]` rojo frambuesa (`#a23b63` / `#ee92b3`).
   - `[Se]` verde vivo (`#227637` / `#73d484`), `[Si]` verde esmeralda (`#2b6e4f` / `#7fd1a6`).
   - `[Ne]` amarillo dorado (`#8c6802` / `#f5ba26`), `[Ni]` amarillo ocre (`#8a5a00` / `#e3b560`).
   - Cada página adopta el color de su función como `--acento` y el de su opuesta polar como `--opuesta`.
3. **Un solo SVG por página de función.** Sobrio, legible en claro, oscuro e impresión, usando variables CSS (sin colores fijos que rompan el contraste). El resto de la página es estrictamente tipografía, tablas, bloques lado a lado y la barra 90/10.
4. **Adaptación e impresión.** Una sola columna por debajo de 720 px, sin desbordamiento horizontal; estilos `@media print` en A4 con fondo blanco, texto negro y sin barra ni índice.

---

## HISTORIAL DE CAMBIOS

- **1.0 (2026-12-11).** Creación inicial de la carpeta `08 - Entendimientos/definiciones/`, su `estilo.css`, la portada `00 - Inicio.html` y las 8 páginas de funciones (`01 - Te.html` a `08 - Ni.html`).
- **1.1 (2026-12-11).** A pedido del usuario, toda la redacción de la sección (portada, prosa, escenas lado a lado, tablas y preguntas de desempate) pasa de segunda persona a tercera persona impersonal y descriptiva.
- **1.2 (2026-12-11).** A pedido del usuario, se suma la Sección 5 «Quejas comunes» en las ocho páginas de función (frases cotidianas entre comillas contrastando base vs. inferior, explicadas en tercera persona), desplazando la tabla comparativa a la Sección 6 y las confusiones/desempate a la Sección 7.
