README — CÓMO REPLICAR ESTE PROCESO PARA UNA NUEVA FUENTE
==============================================================
Versión: 1.0 — 2026-09-11

QUÉ ES ESTA CARPETA
------------------------
"02 - Base" es la plantilla genérica del proceso que ya se aplicó una
vez, de punta a punta, al canal de YouTube Skimmerlit (ver
"../03 - Skimmerlit/"). Contiene versiones SIN nombre de canal de las
cuatro pautas que gobiernan cada etapa, más el único archivo de
referencia que ya era genérico desde el principio. La idea es que, para
sumar un canal, autor o fuente nueva, alcance con copiar esta carpeta,
renombrarla con el nombre de la fuente, completar los placeholders
"[CANAL]" / "[N]" de cada pauta, y seguir el proceso en el orden que
describe este archivo — sin tener que rediseñar el método de nuevo.

VISIÓN GENERAL DE TODO EL PROYECTO "Jung"
------------------------------------------------
La carpeta madre "Jung" tiene, en total, cinco tipos de contenido:

  00 - Fuente Original de Jung/
      El texto de 1921 "Descripción General de los Tipos" (PDF +
      transcripción en .txt). Es la única fuente que NO depende de
      ningún canal: se usa igual sin importar cuántas fuentes nuevas se
      agreguen después.

  01 - Edicion Comentada de Jung/
      Un proyecto aparte: una edición anotada del propio libro de Jung
      (interpretación parte por parte, sin cruzar con ningún canal de
      YouTube). No es parte del pipeline de "funciones cognitivas por
      canal" que describe este README — se menciona acá solo para que
      quede claro qué es y por qué no está mezclado con lo demás.

  02 - Base (plantilla para nuevas fuentes)/      ← esta carpeta
      Las pautas genéricas, reutilizables para cualquier fuente nueva.

  03 - <Nombre de la fuente>/    (ej.: "03 - Skimmerlit")
      Una carpeta por cada canal/autor ya procesado, con la misma
      estructura interna de tres pasos (ver más abajo). Cuando se agregue
      una segunda fuente, se crea "04 - <Nombre de la fuente 2>/" con la
      misma estructura, copiada de esta plantilla.

  Libro <Nombre de la fuente>/  y  Libro+/
      Los libros finales. "Libro <Nombre de la fuente>" existe una vez
      por cada fuente ya integrada al pipeline (cita esa fuente
      explícitamente). "Libro+" es distinto: es UN SOLO libro, sin cita
      de fuentes, pensado para ir integrando el contenido de todas las
      fuentes procesadas a medida que existan (ver su propia pauta para
      el detalle del enfoque y su estado actual).

EL PROCESO DE TRES PASOS, POR CADA FUENTE NUEVA
------------------------------------------------------
Dentro de cada carpeta "03 - <Fuente>/" (numerada según cuántas fuentes
ya existan: la segunda sería "04 - <Fuente>/", etc.), el proceso siempre
tiene tres pasos, en este orden:

  PASO 1 — 01 - Resumenes/
    Insumo crudo: un resumen no-verbatim (paráfrasis, no transcripción
    literal) por cada video/artículo/episodio de la fuente. Si la fuente
    ya viene en video, primero hay que resumir cada uno por separado en
    un archivo .txt con un nombre consistente (ver convención de nombres
    más abajo). Este paso no tiene una "pauta" propia en esta carpeta
    porque el criterio de resumen (qué tan literal, qué tono, qué
    filtrar) puede variar según la fuente — definirlo al empezar con la
    fuente nueva y anotarlo en un archivo de pauta si conviene
    mantenerlo estable en el tiempo.

  PASO 2 — 02 - Apuntes/
    Gobernado por "Pauta de apuntes (plantilla).txt" de esta carpeta.
    Convierte los resúmenes del Paso 1 en NOTAS CRUDAS Y ATÓMICAS,
    organizadas en 8 archivos (uno por función cognitiva: Ti, Te, Fi, Fe,
    Si, Se, Ni, Ne) más un archivo "Conceptos e ideas - <Fuente>.txt"
    para todo lo que no sea de una sola función. No se interpreta ni se
    conecta con Jung en este paso — solo se registra qué dice la fuente y
    de dónde salió.

  PASO 3 — 03 - Funciones Cognitivas/
    Gobernado por "Pauta de redaccion (plantilla).txt" y por "Las 4
    posiciones - que implica cada una.txt" (ambas en esta carpeta). Usa
    los apuntes del Paso 2 para escribir 8 documentos ya elaborados —uno
    por función—, cada uno con: definición, las 4 posiciones (dominante,
    auxiliar, terciaria, inferior) con sus 5 dimensiones, ejemplos
    concretos de la fuente, límites de ese material, una lectura
    independiente y autónoma del texto de Jung, y una narración poética +
    realista de la posición dominante.

DESPUÉS DE LOS TRES PASOS: EL LIBRO
------------------------------------------
Una vez completo el Paso 3 para una fuente, se puede armar
"Libro <Fuente>/" siguiendo "Pauta del libro (plantilla).txt": Parte 1
(conceptos generales, en prosa continua) + Parte 2 (los 8 capítulos de
función, partiendo de los documentos del Paso 3 e integrando lo que los
apuntes del Paso 2 hayan sumado y esos documentos todavía no reflejen).

CONVENCIÓN DE NOMBRES
--------------------------
- Importante: si el título de un video/artículo trae dos puntos (":") u
  otro carácter ilegal en Windows o problemático para sincronización en
  la nube (\ / : * ? " < > |), reemplazarlo en el NOMBRE DE ARCHIVO por
  " - " (u otro separador seguro) — nunca dejar el carácter original en
  el nombre de archivo, aunque sí se puede (y conviene) citar el título
  exacto, con sus dos puntos originales, DENTRO del contenido del
  archivo. Esto ya causó un problema real con Type Cast Heroes (varios
  títulos tienen ":") — los primeros archivos se escribieron mal y no le
  aparecían al usuario en su explorador de archivos.
- Resúmenes: "Resumen - <Título del video/artículo, sin caracteres
  ilegales> - <Fuente>.txt"
- Apuntes: "Apuntes <Función> - <Fuente>.txt" (ocho archivos) +
  "Conceptos e ideas - <Fuente>.txt"
- Documentos de función: "<Función> - <Nombre completo de la función>.txt"
  (ej. "Te - Pensamiento Extravertido.txt")
- Capítulos del libro: "00 - Introduccion.txt", "01...08 - Concepto -
  <tema>.txt", "10 - Funcion - Te.txt" ... "17 - Funcion - Ni.txt" (orden
  fijo: Te/Ti, Fe/Fi, Se/Si, Ne/Ni — extravertida antes que introvertida
  dentro de cada par, el mismo orden del texto original de Jung).

QUÉ HACER AL EMPEZAR UNA FUENTE NUEVA — LISTA RÁPIDA
------------------------------------------------------------
1. Crear "0N - <Nombre de la fuente>/" en la raíz de "Jung" (siguiente
   número disponible), con subcarpetas "01 - Resumenes/",
   "02 - Apuntes/" y "03 - Funciones Cognitivas/".
2. Copiar a "02 - Apuntes/" y a "03 - Funciones Cognitivas/" las pautas
   de esta carpeta, reemplazando cada "[CANAL]" (o "[FUENTE]") por el
   nombre real, y quitando "(plantilla)" del nombre de archivo.
3. Copiar también "Las 4 posiciones - que implica cada una.txt" a
   "03 - Funciones Cognitivas/" (no necesita edición: ya es genérico).
4. Resumir el material fuente y guardarlo en "01 - Resumenes/".
5. Seguir el Paso 2 y el Paso 3 de más arriba.
6. Si se quiere un libro dedicado a esa fuente, copiar
   "Pauta del libro (plantilla).txt" a una carpeta nueva
   "Libro <Fuente>/", completar los placeholders, y seguir esa pauta.
7. Si ya existe más de una fuente procesada, considerar sumar lo nuevo a
   "Libro+/" en vez de (o además de) crear un libro dedicado — ver la
   nota sobre alcance actual en "Libro+/Pauta del libro+.txt".

HISTORIAL DE CAMBIOS
---------------------
- 2026-09-11: versión inicial, creada al reorganizar la carpeta "Jung"
  para poder replicar el proceso con otras fuentes además de Skimmerlit.
