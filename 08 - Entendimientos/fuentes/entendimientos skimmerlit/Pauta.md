# Pauta de entendimientos (`08 - Entendimientos/fuentes/entendimientos skimmerlit/`)

Versión 2.1 (2026-12-14)

## 1. Propósito y enfoque

Esta carpeta presenta un **entendimiento propio, directo y sin citas** de las ocho funciones cognitivas y de los límites prácticos de la tipología, generado a partir del material procesado en `03 - Skimmerlit/` pero escrito en una sola voz limpia, como síntesis original.

A diferencia de una ficha bibliográfica:
- **No cita videos, canales ni autores** dentro de los HTML (ni nombres de videos, ni menciones a Skimmerlit, Jung, Myers, Beebe o MBTI).
- **No utiliza siglas de los 16 tipos** (`INTP`, `ENTJ`, `INFJ`, etc.) ni **vocabulario técnico de funciones sombra** (*némesis*, *crítica*, *demonio*).
- Conserva únicamente los **códigos breves de función** (`[Te]`, `[Ti]`, `[Fe]`, `[Fi]`, `[Se]`, `[Si]`, `[Ne]`, `[Ni]`) junto con explicaciones en lenguaje cotidiano y las cuatro posiciones conscientes (*dominante*, *auxiliar*, *terciaria*, *inferior*). Cuando importa hablar de las funciones más alejadas o reprimidas, se describen con palabras comunes.

---

## 2. Arquitectura y archivos de la carpeta

- `Pauta.md` — este documento (reglas de contenido, tono, estructura y diseño).
- `estilo.css` — hoja común compartida (heredada de `08 - Entendimientos/definiciones/estilo.css`, sin JavaScript, tema claro sepia y oscuro por CSS puro, paleta por función, adaptable e impresión A4).
- `00 - Inicio.html` — portada con las advertencias y límites clave del modelo, cómo se ordenan las posiciones y los ejes transversales, y el índice enlazado de las ocho funciones.
- `01 - Te.html` — Pensamiento Extravertido `[Te]`.
- `02 - Ti.html` — Pensamiento Introvertido `[Ti]`.
- `03 - Fe.html` — Sentimiento Extravertido `[Fe]`.
- `04 - Fi.html` — Sentimiento Introvertido `[Fi]`.
- `05 - Se.html` — Sensación Extravertida `[Se]`.
- `06 - Si.html` — Sensación Introvertida `[Si]`.
- `07 - Ne.html` — Intuición Extravertida `[Ne]`.
- `08 - Ni.html` — Intuición Introvertida `[Ni]`.
- `09 - Ilustraciones.html` — galería simbólica en SVG inline de las ocho funciones, con un pie breve por dibujo y una tabla de lectura cruzada entre pares.

---

## 3. Reglas de redacción y tono

1. **Tercera persona directa y natural.** Prosa fluida de tratado claro («El pensamiento extravertido organiza…», «Quien opera desde esta función tiende a…»), sin primera persona («yo»), sin tutear al lector y sin fórmulas de atribución («según…», «en el video…»).
2. **Lenguaje cotidiano puro.** Solo códigos de función (`[Te]`–`[Ni]`) y términos transparentes. Cero siglas de tipos de 4 letras, cero nombres técnicos de sombra y cero jerga de comunidad online.
3. **Prudencia y cero determinismo.** Se usan formulaciones medidas («tiende a», «suele», «con frecuencia»), sin absolutos ni relleno motivacional ni emojis.
4. **Rigor heredado sin comentarios meta.** No se incluyen notas sobre «huecos de cobertura» ni sobre «inconsistencias de videos», pero sí se respeta internamente la cautela del material (no convertir especulaciones aisladas en reglas firmes ni reproducir encuadres hostiles o manipuladores).
5. **Extensión orientativa.** Alrededor de **650 a 950 palabras** por página de función (y extensión comparable en la portada), priorizando claridad, ritmo y bloques bien estructurados. Las ilustraciones SVG simbólicas viven reunidas en `09 - Ilustraciones.html`.

---

## 4. Estructura fija de las páginas

### A. Portada (`00 - Inicio.html`)
1. **Cabecera:** sobretítulo, `<h1>`, lema, ficha de 4 datos e índice.
2. **Sección 1 — Advertencias y límites antes de empezar:** herramienta acotada (no respuesta a «quién soy» ni sustituto del trato humano), *alto nivel / bajo nivel* en vez de *saludable / no saludable* (dominio técnico ≠ bondad), procesamiento ≠ acción y correlación ≠ causación, y por qué la lectura de tipos suele despertar reacciones defensivas.
3. **Sección 2 — Posiciones, zonas lejanas y ejes principales:** las cuatro posiciones conscientes (*dominante, auxiliar, terciaria, inferior*), la zona más alejada o reprimida explicada en lenguaje común, y los ejes transversales (identidad `[Ti]`/`[Fi]` que diverge frente a ejecución `[Te]`/`[Fe]` que converge; mando rotativo entre funciones).
4. **Sección 3 — Las ocho funciones:** tarjetas enlazadas a `01 - Te.html` … `08 - Ni.html`.

### B. Fichas de función (`01 - Te.html` a `08 - Ni.html`) — 4 secciones compactas
1. **Cabecera:** sobretítulo, `<h1>` con nombre y `[Código]`, lema, ficha de 4 datos (*Imagen central*, *Opuesta en el eje*, *Contrastes clave*, *Pregunta que mueve esta función*) e índice.
2. **Sección 1 — Qué es y cómo se siente:** núcleo de la función y cómo opera y se experimenta en la vida cotidiana, integrado en una sola exposición fluida.
3. **Sección 2 — Contrastes clave:** dos bloques lado a lado (`.contraste`) frente a su función hermana en actitud opuesta y/o su par estructural más revelador.
4. **Sección 3 — Niveles y posiciones:** contraste breve entre *bajo nivel* y *alto nivel* (sin equiparar dominio con virtud moral) y tabla limpia de las cuatro posiciones (*Dominante, Auxiliar, Terciaria, Inferior*) más una nota cuando la función queda muy alejada, siempre sin siglas de tipos.
5. **Sección 4 — Malentendidos frecuentes:** los errores de interpretación más comunes y los límites prácticos específicos de esa función.

---

## HISTORIAL DE CAMBIOS

- **1.0 (2026-12-14).** Versión inicial con citas explícitas a videos de Skimmerlit, siglas MBTI, vocabulario de sombra y 6 secciones por ficha.
- **2.0 (2026-12-14).** Reescritura completa a pedido del usuario: eliminación total de citas, autores, videos, siglas MBTI y jerga de sombra; prosa propia en tercera persona directa; paso a 4 secciones compactas por ficha.
- **2.1 (2026-12-14).** Incorporación de `09 - Ilustraciones.html` (8 ilustraciones simbólicas en SVG inline con estilos compartidos en `estilo.css`) e integración en la navegación lateral de toda la carpeta.
