# CognitiveNotes

Proyecto de estudio y escritura sobre tipología junguiana y funciones cognitivas: Te, Ti, Fe, Fi, Se, Si, Ne y Ni. Parte del texto original de Carl Gustav Jung, *Tipos psicológicos* (1921), y suma, fuente por fuente, material de divulgación de YouTube. Cada fuente pasa por el mismo método: de los videos a los resúmenes, de los resúmenes a apuntes, de los apuntes a documentos redactados y, por último, a libros.

El contenido son archivos de texto en español (`.txt` y `.md`), algunos PDF y algunos HTML. No hay una aplicación que instalar. Para procesar las entrevistas hay unos scripts de Python en `07 - Entrevistas/_herramientas/`.

> **Qué no es.** No es un test de personalidad ni una herramienta diagnóstica, y no sirve para determinar con certeza el tipo de nadie. Las fuentes de divulgación no están validadas científicamente. Varias partes del modelo (las ocho funciones repartidas en cuatro posiciones, el sistema OPS) son posteriores a Jung o provienen de otros autores. El proyecto separa en todo momento qué es de Jung, qué es posterior y qué es de cada canal.

## Por dónde empezar

Según lo que busques:

- **Quiero entender la base.** Lee el texto original de Jung en `00 - Fuente Original de Jung/`, después la introducción y el marco de `Libro+/` (archivos `00` a `09`).
- **Quiero una visión por función.** Ve a `descripciones/Funciones/`. Empieza por `00 - Como leer estas descripciones.txt`.
- **Quiero ver casos reales.** Ve a `08 - Entendimientos/` (síntesis por tipo y por función) o a `07 - Entrevistas/` (resúmenes de entrevistas).
- **Quiero saber cómo se hizo.** Lee la sección "Cómo se trabaja" de este archivo y las pautas de cada carpeta.
- **Quiero sumar una fuente nueva.** Empieza por `02 - Base (plantilla para nuevas fuentes)/README - Como usar esta base.txt`.

## Conceptos mínimos

**Jung y las funciones.** En 1921 Jung describió dos actitudes, la extraversión (orientación al mundo exterior) y la introversión (orientación al mundo interior), y cuatro funciones psicológicas: dos de juicio (pensamiento y sentimiento) y dos de percepción (sensación e intuición). Cada función puede usarse de forma extravertida o introvertida. Así se obtienen las ocho funciones del proyecto. La notación abreviada (Te, Ti, Fe…) es posterior a Jung.

**Posiciones (modelo estándar, no es de Jung).** Las ocho funciones se reparten en cuatro posiciones: dominante, auxiliar, terciaria e inferior. Jung habló de la función dominante y de la auxiliar. El esquema completo viene de autores posteriores, como Myers y Beebe. TypeCastHeroes usa los nombres Hero, Parent, Child e Inferior para las mismas posiciones.

**Vocabulario del sistema OPS (Objective Personality).** Es un sistema de otra tradición, con términos propios:

- **Savior y Demon.** Cada persona tiene dos funciones *Savior* y sus dos opuestas, las *Demon*.
- **Animales.** Son cuatro combinaciones de una función de percepción con una de juicio: *Sleep*, *Play*, *Consume* y *Blast*. Cada persona ordena sus cuatro animales.
- **Monedas.** Son pares de indicadores (por ejemplo, I/E o M/F) que describen la forma de una persona dentro del sistema.
- **Modalidades.** Combinan la polaridad masculina o femenina de cada función con modalidades sensoriales, como Visual, Audio, Kinesthetic o Tester.
- **Tipos sociales.** Clasificación del 1 al 4.
- **Jumpers.** Tipos en los que una de las Savior aparece en tercera posición en lugar de en segunda.

## Fuentes

| Carpeta | Qué contiene |
|---|---|
| `00 - Fuente Original de Jung/` | El texto de 1921 en PDF y en transcripción `.txt`, con párrafos numerados. Es la base común de todas las fuentes. |
| `01 - Edicion Comentada de Jung/` | Edición anotada del libro de Jung, parte por parte. Es un proyecto aparte, sin cruce con ningún canal. |
| `02 - Base (plantilla para nuevas fuentes)/` | Pautas genéricas, con placeholders, para sumar una fuente nueva. |
| `03 - Skimmerlit/` | Fuente 1. Canal de una sola persona, informal, con una "regla de tres". 127 resúmenes. |
| `04 - TypeCastHeroes/` | Fuente 2. Dos presentadoras con contenido sistemático (Hero, Parent, Child, Inferior). 77 videos. |
| `05 - ObjectivePersonality/` | Fuente 3. Sistema OPS: Saviors y Demons, monedas, animales, modalidades y tipos sociales. 63 videos y un PDF de referencia. |
| `06 - PersonalityTrainer/` | Fuente 4. Explica el mismo sistema OPS. 45 videos. |
| `07 - Entrevistas/` | Entrevistas individuales del canal PersonalityTrainer, con una carpeta por cada uno de los 16 tipos (426 videos). Son casos reales que ilustran cada moneda, animal y modalidad. |
| `08 - Entendimientos/` | Síntesis por tipo (16) y por función (8) a partir de las entrevistas, con su pauta de formato. |
| `Libro Skimmerlit/` y `Skimmerlit Pure/` | Libro de la fuente 1. El primero cita sus fuentes. El segundo es la reescritura en primera persona del mismo contenido. |
| `Libro TypeCastHeroes/`, `Libro ObjectivePersonality/`, `Libro PersonalityTrainer/` | Un libro por fuente, que cita explícitamente a su canal. |
| `Libro+/` | El libro integrador: las cuatro fuentes y Jung, en una sola voz, sin atribución, como un tratado. |
| `descripciones/` | Fichas de consulta sobre `Libro+`. Cada función, animal, modalidad o tipo social se describe por contraste con su opuesta. |
| `workflow/` | Registro de cómo se diseñaron algunos procesos: la forma de leer un tipo y el entendimiento del sistema OPS. |

## Cómo se trabaja

Cada fuente sigue el mismo pipeline:

```
YouTube ──► 01 - Resumenes ──► 02 - Apuntes ──► 03 - Funciones Cognitivas ──► Libro <Fuente> ──► Libro+ ──► descripciones
           (paráfrasis)       (notas atómicas)  (o "03 - Documentos" en OPS)   (con citas)       (sin citas)  (fichas)
```

1. **Resúmenes.** Se extrae el contenido de cada video a partir de sus subtítulos automáticos, y se escribe un resumen propio, en paráfrasis. Nunca se copia ni se transcribe. Los archivos temporales se borran.
2. **Apuntes.** Notas crudas y atómicas: una idea por entrada, sin interpretar y sin conectar con Jung. Se organizan por función cognitiva o, en OPS, por moneda y capa.
3. **Documentos.** Textos redactados a partir de los apuntes. En el modelo estándar, cada función tiene una definición, las cuatro posiciones con sus dimensiones, ejemplos de la fuente, límites, una lectura autónoma del texto de Jung y una narración poética y otra realista de su posición dominante.
4. **Libros.** Cada fuente tiene su libro. `Libro+` integra todo sin citar canales ni videos, y se escribe de cero a partir del material.
5. **Fichas.** `descripciones/` es la consulta rápida sobre `Libro+`.

Cada etapa tiene una **pauta** (`Pauta de ... .txt` o `.md`) que define formato, extensión, estructura y reglas, además de un historial de cambios. Antes de tocar una carpeta, se lee su pauta. Cuando una pauta cambia de fondo, la versión anterior se guarda en una carpeta `_version N (fecha)/` sin modificarla.

### Reglas que se cumplen en todo el proyecto

- **Paráfrasis, no transcripción.** Los resúmenes son propios. El material de los canales tiene derechos de sus autores.
- **Honestidad sobre el origen.** Cada afirmación debe separar lo que es de Jung, lo que es posterior, lo que es de cada canal y lo que es interpretación propia. Hay excepciones deliberadas: `Libro+`, `descripciones/` y los documentos de OPS v3 van sin atribución por diseño.
- **No inventar.** Todo debe estar respaldado por un resumen, un apunte o el texto de Jung.
- **Lo aislado no es regla.** Una observación que aparece en una sola fuente se marca como aislada. El lenguaje evita el determinismo: se escribe "tienden a", no "siempre".
- **Contenido excluido.** Las generalizaciones deshumanizantes hacia un tipo, o las instrucciones para manipular a alguien, se reducen a su mecanismo funcional, sin el encuadre hostil. Los libros heredan esta exclusión.
- **Nombres de archivo seguros.** Sin `\ / : * ? " < > |`. El título original va dentro del archivo.

## Estado

El estado detallado está en [progreso.md](progreso.md) (estimación al 2026-10-25) y en `07 - Entrevistas/_progreso.txt` (al 2026-10-29). Las cifras cambian con cada tanda de trabajo, así que conviene consultar esos archivos en vez de confiar en este resumen.

- **Completo:** texto original, edición comentada, resúmenes y apuntes de Skimmerlit y TypeCastHeroes, sus documentos de función, los libros de Skimmerlit (salvo el cierre), TypeCastHeroes y PersonalityTrainer, y Skimmerlit Pure.
- **En curso:**
  - ObjectivePersonality: segunda revisión de los resúmenes (49 de 63) y su libro, que es anterior a esa revisión.
  - Entrevistas: se resumen una por una con un flujo automatizado.
  - `08 - Entendimientos/`: síntesis por tipo y por función.
  - `Libro+`: Partes 1 y 2 en curso, con correcciones pendientes en seis capítulos de funciones. Las Partes 3 (perfiles de los 16 tipos) y 4 (capas OPS) no están escritas.

**Cosas a saber antes de leer `Libro+/`:**

- Su carpeta mezcla archivos de dos versiones de la estructura, así que hay números de capítulo repetidos. La lista válida está en `Libro+/Pauta del libro+.txt`, en la sección "ESTRUCTURA GENERAL DEL LIBRO".
- Las fichas de animales y modalidades de `descripciones/` se adelantaron a la Parte 4 de `Libro+`. Hay que revisarlas cuando esa parte exista, para que no se contradigan.

## Límites

- **Las fuentes son de divulgación.** Son valiosas para pensar el modelo, pero no son investigación empírica.
- **Las entrevistas son casos, no una muestra.** Muestran personas concretas en el canal, no la población general. Los conteos de cada tipo describen el material, no la frecuencia real en la población.
- **Hay sesgos.** `Libro+` tiene un concepto específico sobre los sesgos de género de las fuentes y sobre lo que quedó afuera.
- **Tipar a alguien es difícil.** Las propias fuentes reconocen que la autotipificación suele equivocarse. Este proyecto no pretende resolverlo.

## Estructura del repositorio

```
CognitiveNotes/
├── CLAUDE.md                 Mapa del proyecto para el asistente de IA que escribe y revisa
├── progreso.md               Estado del trabajo
├── 00 - Fuente Original de Jung/
├── 01 - Edicion Comentada de Jung/
├── 02 - Base (plantilla para nuevas fuentes)/
├── 03 - Skimmerlit/          01 Resumenes · 02 Apuntes · 03 Funciones Cognitivas
├── 04 - TypeCastHeroes/      01 Resumenes · 02 Apuntes · 03 Funciones Cognitivas
├── 05 - ObjectivePersonality/ 01 Resumenes · 02 Apuntes · 03 Documentos · Documentos (PDF y FAQ)
├── 06 - PersonalityTrainer/  01 Resumenes · 02 Apuntes · 03 Documentos
├── 07 - Entrevistas/         una carpeta por tipo + _herramientas/
├── 08 - Entendimientos/      síntesis por tipo y por función
├── Libro Skimmerlit/ · Skimmerlit Pure/ · Libro TypeCastHeroes/
├── Libro ObjectivePersonality/ · Libro PersonalityTrainer/ · Libro+/
├── descripciones/            fichas de consulta sobre Libro+
└── workflow/                 registro de procesos de diseño
```

Los archivos que empiezan con `_` son de control (listas de pendientes, progreso, orden de procesamiento), no contenido.

Las transcripciones de las entrevistas se guardan en `07 - Entrevistas/<TIPO>/Transcripciones/`. Están fuera del control de versiones (`.gitignore`) porque son material con derechos de autor, no se publican ni se citan.

## Herramientas

- **Python 3** para los scripts de `07 - Entrevistas/_herramientas/` (`entrevista.py`, `buscar.py`, `estado.py`, `tipo.py`).
- **yt-dlp** para bajar subtítulos y listas de reproducción.
- **Claude Code** como asistente de redacción y revisión. `CLAUDE.md` es la instrucción que sigue ese asistente, y cada carpeta tiene su pauta.

## Cómo sumar una fuente nueva

1. Copia `02 - Base (plantilla para nuevas fuentes)/` y renómbrala con el siguiente número disponible.
2. Completa los placeholders `[CANAL]` y `[N]` en cada pauta.
3. Sigue el pipeline: resúmenes, apuntes, documentos y, si corresponde, un libro propio.
4. Decide si la fuente se integra a `Libro+/` y registra la decisión en su pauta.

El detalle está en `02 - Base (plantilla para nuevas fuentes)/README - Como usar esta base.txt`.

## Licencia

El repositorio no tiene licencia definida. Los resúmenes y los libros son paráfrasis propias, y las transcripciones no se publican.

## Fuentes

### Texto base

- Carl Gustav Jung, *Tipos psicológicos* (1921), capítulo "Descripción general de los tipos". Está en `00 - Fuente Original de Jung/`, en PDF y en transcripción con párrafos numerados.
- `01 - Edicion Comentada de Jung/` es una edición anotada propia del libro de Jung. No cruza ninguna de las fuentes de YouTube.

### Canales de YouTube

| Fuente | Canal | Material procesado |
|---|---|---|
| Skimmerlit | Canal de una sola persona | 127 resúmenes de videos. El canal no tiene una URL registrada en el repositorio. |
| TypeCastHeroes | https://www.youtube.com/@TypeCastHeroes | 77 videos de las playlists de cada tipo y de "Comparing the Functions". |
| ObjectivePersonality | https://www.youtube.com/@ObjectivePersonality | 63 videos de la playlist [NEW OPS PLAYLIST (2026)](https://www.youtube.com/playlist?list=PL4xdmElBVuNGD_RS8hW4Cw8c7Y_IT1wNM). |
| PersonalityTrainer | https://www.youtube.com/@PersonalityTrainer | 45 videos de la playlist [Explainer Videos - MBTI, Objective Personality](https://www.youtube.com/playlist?list=PLKVpuhWj-e4d_1I-eGloLNrL_K_89lX1L). Además, 426 entrevistas individuales, una por cada video de las 16 playlists por tipo. |

### Documentos de Objective Personality

- Preguntas frecuentes de https://www.objectivepersonality.com/faq. El proyecto las tiene parafraseadas en `05 - ObjectivePersonality/Documentos/`.
- `05 - ObjectivePersonality/Documentos/OPS traducido.pdf` y `checklist.pdf`, documentos de referencia del sistema.

### Autores mencionados

Myers y Beebe aparecen como origen del modelo de cuatro posiciones. No son fuentes de contenido procesadas en este proyecto.
