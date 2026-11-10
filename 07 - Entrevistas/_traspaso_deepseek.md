# Traspaso: resúmenes base que faltan (para DeepSeek)

Te paso un trabajo concreto dentro de este proyecto. Lee este archivo
completo antes de empezar.

## Qué es el proyecto (lo mínimo)

`/home/cri/Projects/CognitiveNotes/` es un proyecto de estudio sobre
tipología (funciones cognitivas y el sistema OPS, Objective Personality).
La carpeta `07 - Entrevistas/` resume entrevistas en video del canal
PersonalityTrainer: una carpeta por tipo y un resumen por video, en español.
El entrevistador del canal es Kendrick.

Todo el trabajo mecánico ya está automatizado en
`07 - Entrevistas/_herramientas/entrevista.py`. Tu tarea es la parte
interpretativa: leer cada transcripción y escribir su resumen.

## La tarea: 6 entrevistas

Son las 6 entrevistas "base" que faltan: una por tipo y por último animal.
Las transcripciones ya están bajadas y al empezar ninguna tenía resumen; el
avance se lleva en la columna Estado.

| TIPO | NN | Código | Estado |
|---|---|---|---|
| ISTJ | 08 | FF-Si/Fi-SC/P(B) | hecho 2026-10-26 · 2.517 palabras · VÁLIDO |
| ISTJ | 02 | FF-Si/Fi-SC/B(P) | hecho 2026-10-26 · 2.702 palabras · VÁLIDO |
| ISTJ | 01 | FF-Si/Fi-SB/P(C) | hecho 2026-10-26 · 2.811 palabras · VÁLIDO |
| ISTJ | 03 | FF-Si/Te-BP/C(S) | hecho 2026-10-26 · 2.902 palabras · VÁLIDO |
| ISTP | 02 | FF-Ti/Se-CP/S(B) | hecho 2026-10-26 · 2.536 palabras · VÁLIDO |
| ISTP | 01 | MF-Ti/Ni-SC/B(P) | hecho 2026-10-26 · 2.699 palabras · VÁLIDO |

Hazlas de a una y en ese orden. Termina cada una del todo antes de pasar a
la siguiente.

## Cómo hacer cada entrevista

Trabaja siempre desde `/home/cri/Projects/CognitiveNotes/07 - Entrevistas`.

1. **Instrucciones y datos.** Corre:
   ```
   python3 "_herramientas/entrevista.py" inicio TIPO NN
   ```
   La salida trae, en este orden:
   - las instrucciones completas: formato, reglas y etiquetas;
   - los principios del sistema, que se usan para la sección 0;
   - los datos de la entrevista: encabezado, lectura estructural, cruces,
     esqueleto de la sección 3 y rutas.

   **Esas instrucciones mandan.** Síguelas al pie de la letra. Están
   escritas para otro asistente que usa las herramientas Write y Read: tú
   haz lo mismo con comandos de shell, como se explica en los pasos
   siguientes.
2. **Sección 0, a ciegas.** Antes de mirar la transcripción, escribe solo
   la sección 0 ("0. LO QUE ESPERARÍA PARA ESTE TIPO (ANTES DE LEER)") en
   la ruta que `inicio` muestra como "Cuerpo a escribir". Por ejemplo:
   ```
   cat > "/tmp/claude-1000/entrevistas/TIPO-NN.cuerpo.txt" <<'FIN0'
   0. LO QUE ESPERARÍA PARA ESTE TIPO (ANTES DE LEER)
   --------------------------------------------------
   ...
   FIN0
   ```
   Usa la ruta exacta que muestra `inicio`. Esta sección no se corrige
   después de leer: las diferencias van en la sección 6.
3. **Lee la transcripción completa.** Está en la ruta "Transcripción" que
   muestra `inicio`, en inglés, con una marca `[Nm]` por minuto. Léela
   entera, de principio a fin. Si es larga, léela por partes, por ejemplo
   con `sed -n '1,30p' archivo` y después `sed -n '31,60p' archivo`, pero
   sin saltear nada.
4. **Guarda el resto con un solo comando.** Las secciones 1 a 6 van por la
   entrada estándar de `guardar`. La última línea es el hallazgo:
   ```
   python3 "_herramientas/entrevista.py" guardar TIPO NN <<'FIN_CUERPO'
   1. CONTEXTO
   -----------
   ...
   6. COMENTARIOS CLAUDE
   ---------------------
   ...
   HALLAZGO: <una frase con lo principal de tu sección 6 para las preguntas abiertas P2-P10, o "ninguno">
   FIN_CUERPO
   ```
   `guardar` pone delante la sección 0 que ya escribiste, valida el texto,
   arma el archivo final en `TIPO/` y anota el hallazgo.
   - Si responde "NO SE GUARDÓ", lee los errores, corrígelos y repite el
     comando completo, con el cuerpo entero.
   - Errores típicos: más de 3.000 palabras, una variable escrita en prosa
     ("Ne masculino" en vez de `[M-Ne]`), voseo ("tenés"), una sección
     faltante o una línea "Contenido reducido:" ausente.
5. **Comprueba.** Corre `python3 "_herramientas/entrevista.py" validar TIPO NN`
   hasta que diga `VÁLIDO`.

Cuando termines las 6, corre `python3 _herramientas/estado.py` para
actualizar `_progreso.txt`.

## Reglas que más se rompen (todas están en la salida de `inicio`)

- **Paráfrasis propia en español neutro**, con tuteo y nunca voseo. Nada de
  citas textuales: las transcripciones tienen derechos de autor.
- Las respuestas (R.) van **en primera persona**, con la voz del
  entrevistado. Lo que interpreta Kendrick va aparte, en "Lectura del
  entrevistador:".
- **Toda variable del sistema va como etiqueta entre corchetes**, con la
  forma que trae la línea "Etiquetas" del encabezado: `[M-Ne]`,
  `[Sav F-Si]`, `[4.Inferior Fe]`, `[Play last]`,
  `[FF Tester/Visual]`, etc.
- **Sin censura**: los temas personales se cuentan con el detalle que
  tengan en la entrevista. Los nombres de pila se pueden usar.
- **Se omiten**: el eneagrama, la promoción y las anécdotas largas de
  Kendrick (se reducen a una frase sobre qué ilustran).
- **Extensión**: apunta a unas 2.400 palabras. Más de 3.000 se rechaza.
- La sección 0 se escribe sin haber leído la transcripción.
- No juzgues si la persona está bien tipada: las dudas van en la sección 6.

## Qué NO hacer

- No leas `workflow/02 - Entendimiento del sistema/casos y discusion.md`:
  trae casos concretos y arruinaría la sección 0 a ciegas. `inicio` ya te
  da los principios que necesitas.
- No edites a mano los resúmenes ya guardados. Si hace falta corregir uno,
  repite el paso 4 agregando `--forzar` a `guardar`.
- No borres, copies ni edites las transcripciones (`TIPO/Transcripciones/`).
- No toques otros resúmenes, las pautas, los scripts ni los archivos de
  control que empiezan con `_`.
- No hagas commits de git.
- No uses `--prueba`: esta vez se guarda en serio.

## Al terminar, informa

Por cada entrevista, una línea: `OK TIPO/NN`, o el error si no pudiste
guardarla, más cualquier aviso. Por ejemplo:
- el código que da la persona en el video no coincide con el del título;
- alguien duda de la modalidad o del orden de los animales;
- la persona parece ser la misma de otra entrevista (los "CRUCES" de
  `inicio` lo sugieren);
- los subtítulos son de mala calidad.

Esos avisos se anotan en `_avisos.txt`, con el formato `TIPO/NN | texto`.
Puedes agregarlos tú al final de ese archivo; es el único archivo de
control que puedes editar.

## Estado (2026-10-26)

- Hecho: ISTJ/08, resumen guardado y `validar` da `VÁLIDO` (2.517
  palabras). Archivo:
  `ISTJ/Resumen - ISTJ Female Alica Y. Si-Fi SC-P(B) FF Interviewed by
  ENFP Male - PersonalityTrainer.txt`.
- Hecho: ISTJ/02, resumen guardado y `validar` da `VÁLIDO` (2.702
  palabras). Archivo:
  `ISTJ/Resumen - ISTJ Female Sammy Si-Fi SC-B(P) FF Social Type 4
  Interviewed by ENFP Male - PersonalityTrainer.txt`.
- Hecho: ISTJ/01, resumen guardado y `validar` da `VÁLIDO` (2.811
  palabras). Archivo:
  `ISTJ/Resumen - ISTJ Female Hannah H. Si-Fi SB-P(C) FF
  Interviewed by ENFP Male - PersonalityTrainer.txt`.
- Hecho: ISTJ/03 (2.901 palabras) e ISTP/02 (2.536 palabras), ambos
  `VÁLIDO`.
- Hecho: ISTP/01, resumen guardado y `validar` da `VÁLIDO` (2.699
  palabras). Archivo:
  `ISTP/Resumen - ISTP Male Uzair H. Ti-Ni SC-B(P) MF Interviewed by ENFP
  Male - PersonalityTrainer.txt`.
- Hecho: ISTP/04, resumen guardado y `validar` da `VÁLIDO` (2.735
  palabras). Archivo:
  `ISTP/Resumen - ISTP Male Michael Reif Ti-Se CS-B(P) FM Interviewed by ENFP
  Male - PersonalityTrainer.txt`.
- Hecho: ISTP/09, resumen guardado y `validar` da `VÁLIDO` (2.773
  palabras). Archivo:
  `ISTP/Resumen - ISTP Female Heather Hatherly Ti-Se CS-B(P) FM Interviewed by ENFP
  Male - PersonalityTrainer.txt`.
- Tanda de 10 entrevistas adicionales completadas y validadas (`VÁLIDO`):
  * ISTP/34 (2.343 palabras)
  * ISTJ/10 (2.217 palabras)
  * ISTJ/14 (2.646 palabras)
  * ISFP/07 (2.522 palabras)
  * ISFP/10 (2.774 palabras)
  * ISFP/18 (2.675 palabras)
  * ISFJ/03 (2.694 palabras)
  * ISFJ/08 (2.566 palabras)
  * ISFJ/11 (2.673 palabras)
  * ISFJ/12 (2.671 palabras)
- Nota de entorno: en esta máquina `/tmp/claude-1000/entrevistas/` no
  persiste entre un comando y el siguiente. El `.header.txt` que escribe
  `preparar` se pierde, así que hay que correr `preparar` y `guardar` en
  la misma llamada (y recrear el archivo del cuerpo ahí mismo).
- Aviso de datos: en los encabezados generados, la línea "Posiciones"
  puede contradecir las etiquetas Sav/Dem y el stack derivado (en ISTJ/08
  ponía `[2.Parent Fi] [3.Child Te]` y el resto daba Te Parent, Fi
  Child). Vale revisar el generador antes de tomar esas posiciones al pie
  de la letra.
