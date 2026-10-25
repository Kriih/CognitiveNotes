# CLAUDE.md — CognitiveNotes (carpeta "Jung")

## Qué es esto

Un proyecto de estudio y escritura sobre tipología junguiana y funciones cognitivas (Te, Ti, Fe, Fi, Se, Si, Ne, Ni). Parte del texto original de Jung ("Descripción general de los tipos", *Tipos psicológicos*, 1921) y le suma, una por una, fuentes de divulgación en YouTube. Cada fuente se procesa con el mismo método por etapas: de los videos a resúmenes, de los resúmenes a apuntes atómicos, de los apuntes a documentos redactados y, por último, a libros.

No hay código. Todo son archivos `.txt` en español, más algunos PDF de referencia. El trabajo consiste en leer, extraer, clasificar y redactar siguiendo las **pautas** que hay en cada carpeta.

## Regla número uno: las pautas mandan

Cada etapa tiene un archivo `Pauta de ... .txt` que define exactamente cómo se hace: formato, extensión, estructura, qué no hacer e historial de cambios. **Antes de escribir o modificar cualquier archivo de una carpeta, lee su pauta.** Si el usuario cambia el criterio, primero se actualiza la pauta (versión + entrada en "HISTORIAL DE CAMBIOS") y después se regeneran los documentos.

Este CLAUDE.md es solo un mapa. Si contradice una pauta, la que vale es la pauta.

## Mapa de carpetas

| Carpeta | Qué contiene |
|---|---|
| `00 - Fuente Original de Jung/` | El texto de 1921 (PDF + transcripción .txt con párrafos numerados `[612]`, etc.). Es la base común de todas las fuentes. |
| `01 - Edicion Comentada de Jung/` | Proyecto aparte: edición anotada del libro de Jung, sin cruzarlo con ningún canal. `Pauta de interpretacion.txt` (7 ejes por parte), `build/libro.html` → PDF. |
| `02 - Base (plantilla para nuevas fuentes)/` | Plantillas genéricas con placeholders `[CANAL]`. **Empieza por `README - Como usar esta base.txt`** si vas a sumar una fuente nueva. |
| `03 - Skimmerlit/` | Fuente 1: canal de una sola persona, informal, con su "regla de tres". 127 resúmenes. |
| `04 - TypeCastHeroes/` | Fuente 2: dos presentadoras, contenido sistemático (Hero/Parent/Child/Inferior). 77 videos. |
| `05 - ObjectivePersonality/` | Fuente 3: sistema OPS (Saviors/Demons, monedas, Animals, Sexuals, Socials). 63 videos + `Documentos/OPS traducido.pdf`. |
| `06 - PersonalityTrainer/` | Fuente 4: enseña el mismo sistema OPS. 45 videos. |
| `Libro <Fuente>/` | Un libro por fuente que **cita** explícitamente sus fuentes. |
| `Skimmerlit Pure/` | Reescritura en primera persona de `Libro Skimmerlit`, con el mismo contenido y la misma honestidad sobre los límites. |
| `Libro+/` | El libro integrador: las cuatro fuentes + Jung en **una sola voz, sin atribución** (como un tratado). |
| `descripciones/` | Fichas de consulta sobre `Libro+`: cada pieza (función, animal, modalidad, tipo social) descrita por contraste con su opuesta. |

## El proceso (pipeline por fuente)

```
YouTube ──► 01 - Resumenes ──► 02 - Apuntes ──► 03 - Funciones Cognitivas ──► Libro <Fuente> ──► Libro+ ──► descripciones
           (paráfrasis)       (notas atómicas)  (o "03 - Documentos" en OPS)   (con citas)       (sin citas)  (fichas)
```

### Paso 1 — Resúmenes (`01 - Resumenes/`)

Así se extrae el contenido de cada video:

1. Listar los videos de la playlist con `yt-dlp` (`--flat-playlist --print "%(id)s|%(title)s"`). Se guardan en `_video_ids.txt` (títulos originales) y `_orden_procesamiento.txt` (sin duplicados y con nombres sanitizados).
2. Bajar los subtítulos automáticos en inglés a un archivo **temporal en el scratchpad, nunca dentro del proyecto**:
   `python3 -m yt_dlp --write-auto-sub --sub-lang en --skip-download --sub-format vtt -o "<tmp>" "<URL>"`
3. Limpiar el `.vtt` (cabeceras, timestamps, tags, líneas repetidas) y leerlo.
4. Escribir el resumen como **paráfrasis propia**. Nunca transcripción, nunca un collage de frases casi literales: es material con derechos de autor.
5. **Borrar los temporales** (`.vtt`, `.clean.txt`). No debe quedar ninguna transcripción, ni completa ni parcial, en ninguna carpeta.
6. Si un video no tiene subtítulos se escribe un resumen "stub" que lo indica, sin inventar contenido.

Nombre de archivo: `Resumen - <Título> - <Fuente>.txt`. El nivel de detalle varía según la fuente: OPS usa un formato detallado "punto por punto" en el orden del video. Consulta `Pauta de resumenes.txt` de cada fuente.

### Paso 2 — Apuntes (`02 - Apuntes/`)

Notas **crudas y atómicas**: una idea por entrada, sin interpretar y sin conectar con Jung. En las fuentes de modelo estándar hay un archivo por función (`Apuntes Ti - <Fuente>.txt`, etc.) más `Conceptos e ideas - <Fuente>.txt`. OPS suma archivos por moneda (`Apuntes O vs D.txt`...) y por capa (Animals, Sexuals, Socials, Tipos, Metodología, Crecimiento).

Formato de cada entrada:
```
[#N] Tema breve (3-8 palabras)
"Cita o paráfrasis cercana del resumen"
Fuente: Resumen - <Título exacto> - <Fuente>.txt
Ver también: Apuntes <Otra función> - <Fuente>.txt   (si es comparación o va duplicada)
```
- `[#N]` es correlativo dentro de cada archivo. La línea `Fuente:` es obligatoria.
- Una comparación entre dos funciones se duplica en ambos archivos.
- En esta etapa se anota **todo**, sin filtrar por "regla de tres". El filtro se aplica después.

### Paso 3 — Documentos redactados

- **Modelo estándar** (Skimmerlit, TypeCastHeroes): `03 - Funciones Cognitivas/`, con 8 documentos `<Función> - <Nombre>.txt`. Estructura fija: definición → las 4 posiciones (dominante/auxiliar/terciaria/inferior), cada una con las 5 dimensiones de `Las 4 posiciones - que implica cada una.txt` → ejemplos de la fuente (varios por posición) → límites → qué dice Jung (lectura **autónoma** del texto original, sin mezclarla con la fuente) → narración poética (solo dominante, 80-140 palabras) → narración realista (solo dominante, 300-450 palabras). Total orientativo: 3200-4200 palabras.
- **OPS** (ObjectivePersonality, PersonalityTrainer): `03 - Documentos/`, con subcarpetas temáticas (Funciones, Monedas, Animals, Sexuals, Socials, Tipos, Metodología, Crecimiento). La versión 3.0 de la pauta de OP **no menciona fuentes, videos ni personas con nombre** y no lleva secciones de límites.

### Paso 4 — Libros

- `Libro <Fuente>/`: Parte 1 Conceptos (prosa continua) + Parte 2 Funciones (parte del documento del Paso 3 e integra lo que sumaron los apuntes). Cita las fuentes de forma narrativa.
- `Libro+/`: integra todo **interpolando, no pegando**. Se lee todo el material relevante y se escribe de cero una síntesis, sin nombrar canales ni videos. Tiene cuatro partes: 1 Marco (01-09), 2 Funciones (10-17), 3 Perfiles de los 16 tipos (20-35, de TypeCastHeroes), 4 Capas OPS (40-89). Para Skimmerlit se parte de `Skimmerlit Pure`, no de `Libro Skimmerlit`.
- Numeración de capítulos: `00 - Introduccion`, `0N - Concepto - <tema>`, `10..17 - Funcion - <X>` en orden fijo **Te, Ti, Fe, Fi, Se, Si, Ne, Ni** (el orden de Jung), `99 - Cierre`.

## Convenciones de trabajo

- **Tandas de 5** (o lo que pida el usuario). Al terminar cada tanda se actualiza `_progreso.txt` y se pregunta al usuario si se sigue.
- Archivos de control: `_orden_procesamiento.txt`, `_progreso.txt`, `_pendientes.txt`, `_video_ids.txt`. Cualquier archivo que empieza con `_` es de control, no contenido.
- **Versionado**: cuando una pauta cambia de fondo, la versión anterior y sus archivos se mueven a `_version N (AAAA-MM-DD)/` sin tocarlos.
- **Nombres de archivo**: nunca `\ / : * ? " < > |`. Se reemplazan por ` - ` o se eliminan; el título original va dentro del archivo. (Ya causó archivos invisibles en el explorador del usuario.)
- **Honestidad de fuentes**: hay que separar siempre qué es de Jung, qué es posterior (Myers, Beebe: el modelo de 8 funciones en 4 posiciones **no es de Jung**), qué es de cada canal y qué es interpretación propia. Excepción deliberada: `Libro+`, `descripciones` y los Documentos de OP v3, que van sin atribución por diseño.
- **No inventar**: todo debe estar respaldado por un resumen, un apunte o el texto de Jung.
- Una observación que aparece en una sola fuente se marca como aislada, no como regla. Nada de determinismo ("tienden a", no "siempre").
- **Contenido excluido**: el material con generalizaciones deshumanizantes hacia un tipo o con instrucciones de manipulación se reduce a su mecanismo funcional, sin el encuadre hostil. Los libros heredan esas exclusiones.
- Estilo: español neutro, directo, sin emojis, sin relleno motivacional. Los términos propios de cada fuente se explican la primera vez que aparecen (en OPS, en inglés: Savior, Demon, coin...).

## Equivalencias de vocabulario

- TypeCastHeroes: Hero = dominante, Parent = auxiliar, Child = terciaria, Inferior = inferior.
- OPS: Deciders = juicio (Fi, Fe, Ti, Te); Observers = percepción (Se, Si, Ne, Ni). Savior/Demon **no** equivale 1:1 a las posiciones. La 1ª función es siempre Savior y la 4ª siempre Demon, pero los "jumpers" tienen Savior en 1ª y 3ª. Animals, Sexuals y Socials no tienen equivalente en Jung.
- Opuestos fijos (base de `descripciones/`): Te↔Fi, Ti↔Fe, Se↔Ni, Si↔Ne; Sleep↔Play, Consume↔Blast; tipo social 1↔4, 2↔3.

## Estado actual y cosas raras a saber (al 2026-10-24)

- Resúmenes completos en las 4 fuentes. En ObjectivePersonality, la "Revisión 2" (punto por punto) va en 49/63. Los 14 que faltan están en `05 - ObjectivePersonality/01 - Resumenes/_pendientes.txt`: 10 por error 429 de YouTube (se pueden reintentar) y 4 sin subtítulos. En los apuntes, los resúmenes v1 no verificados llevan la marca `[resumen v1, no verificado]`.
- `05 - ObjectivePersonality/` tiene `03 - Funciones Cognitivas/` (solo pautas heredadas de la plantilla, sin uso) y `03 - Documentos/` (la que vale), además de `Documentos/` (PDF y FAQ oficiales de OPS como fuente).
- `Libro+/` mezcla archivos de la estructura v1 (fechados 2026-09-11) con los de la v2 (2026-09-17). Por eso hay números de capítulo repetidos (dos "02", dos "03", etc.). Los válidos son los que lista "ESTRUCTURA GENERAL DEL LIBRO" en `Pauta del libro+.txt`. Las Partes 3 y 4 todavía no están escritas. Varios capítulos de la Parte 2 (Te, Ti, Fe, Fi, Se, Si) tienen pendientes las correcciones de la 4ª a la 6ª pasada del historial de la pauta (sacar siglas de tipo y vocabulario OPS, agregar ejemplos concretos); `16 - Ne` ya está corregido.
- Las fichas de Animales y Modalidades de `descripciones/` se adelantaron a la Parte 4 de `Libro+`. Cuando esa parte exista, hay que revisarlas para que no se contradigan.
- `.claude/settings.local.json` está en `.gitignore` (configuración local de Claude Code).

## Sumar una fuente nueva (lista rápida)

1. Crear `0N - <Fuente>/` con `01 - Resumenes/`, `02 - Apuntes/`, `03 - Funciones Cognitivas/`.
2. Copiar las pautas de `02 - Base/`, reemplazar `[CANAL]` y quitar "(plantilla)" del nombre. Copiar tal cual `Las 4 posiciones - que implica cada una.txt`.
3. Escribir `Pauta de resumenes.txt` para la fuente (qué es el canal, alcance, terminología propia).
4. Pasos 1 → 2 → 3, en tandas, actualizando `_progreso.txt`.
5. Opcional: `Libro <Fuente>/`. Después, integrar a `Libro+/` según su pauta.
