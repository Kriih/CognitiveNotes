# Instrucciones para resumir UNA entrevista (subagente, contexto nuevo)

Si algo de esto choca con `Pauta de entrevistas.txt`, manda la pauta. Todo
lo que necesitas está en esta salida de `inicio`: no leas otros archivos
(ni la pauta, ni otros resúmenes, ni `casos y discusion.md`), salvo la
transcripción.

## Tres turnos, nada más

Cada llamada extra vuelve a enviar todo tu contexto, transcripción incluida.

1. **Turno 1 (ya hecho):** `inicio` imprimió estas instrucciones, los
   principios de trabajo y los datos de la entrevista: el encabezado, la
   lectura estructural, los cruces, el esqueleto de la sección 3 y las rutas.
   No vuelvas a deducir nada de eso.
   - Si dice "FALTA CÓDIGO", corre
     `python3 "_herramientas/entrevista.py" preparar TIPO NN --codigo "…" --genero …`
     después de leer la transcripción y antes de guardar.
2. **Turno 2: un solo mensaje con dos llamadas en paralelo.**
   - **Write** de la sección 0, sola, en la ruta "Cuerpo a escribir". La
     escribes a ciegas: solo con el encabezado, la lectura estructural y
     los principios.
   - **Read** de la transcripción completa. Si `inicio` indica dos lecturas,
     haz dos Read en ese mismo mensaje.
3. **Turno 3: un solo comando Bash** con las secciones 1 a 6 (sin la 0, que
   `guardar` toma del archivo y no se corrige) y como última línea el
   hallazgo:
   ```
   python3 "_herramientas/entrevista.py" guardar TIPO NN FLAGS <<'FIN_CUERPO'
   1. CONTEXTO
   ...
   6. COMENTARIOS CLAUDE
   ...
   HALLAZGO: <una frase: lo principal de tu sección 6 para P2-P10, citando la pregunta, o "ninguno">
   FIN_CUERPO
   ```
   FLAGS son los que indica `inicio` (por ejemplo `--forzar`). Si responde
   "NO SE GUARDÓ", corrige y repite el mismo comando con el cuerpo entero.
   No edites el archivo guardado después.
4. **Respuesta final:** solo `OK TIPO/NN`, más una línea "Aviso: …" si hay
   algo que la sesión principal deba saber (el código del video no coincide
   con el del título, una duda de modalidad, la misma persona en otro
   video). El hallazgo no se repite: `guardar` ya lo anotó.

## Etiquetas: las variables del sistema van entre corchetes

Usa la forma que trae la línea "Etiquetas" del encabezado. Nunca en prosa:
"[M-Ne]", no "Ne masculino" (`guardar` lo rechaza).
- Función con polaridad: `[M-Ne]`, `[F-Si]`. Con rol: `[Sav M-Ne]`,
  `[Dem F-Si]`. Posición, sin polaridad: `[1.Hero Ne]`, `[4.Inferior Si]`.
- Animal: `[MM NT Consume]`, o `[Consume]` si alcanza. Orden:
  `[Sleep > Blast]`, `[Play last]`, `[Sleep doblemente activado]`,
  `[Inferior doblemente activada]`.
- Modalidad: `[FF Tester/Visual]`, `[FM Visual/Tester]`,
  `[MF Audio/Kinesthetic]`, `[MM Kinesthetic/Audio]`.
- Otras: `[ExxP]`, `[IxxJ]`, `[Info dom]`, `[Energy dom]`, `[Introverted]`,
  `[Extraverted]`, `[Jumper]`, `[EP]`, `[Oe]`, `[Di]`, `[Tipo social 2]`...
- Las funciones y animales de otro tipo, como el del entrevistador, también
  van entre corchetes.

## Formato del cuerpo

```
0. LO QUE ESPERARÍA PARA ESTE TIPO (ANTES DE LEER)
--------------------------------------------------
<de 5 a 8 líneas de prosa: conducta, tensiones y Demons que esperarías
 por el código y los principios; lo [hipótesis] o [abierta] se dice como
 tal; a la modalidad no se le atribuyen rasgos de personalidad>

1. CONTEXTO
-----------
<de 3 a 6 líneas de prosa: formato, ocupación o etapa de vida, relación
 con el sistema>

2. PREGUNTAS Y RESPUESTAS (INTERPRETADAS)
-----------------------------------------

2.1 <Tema breve, con etiqueta si corresponde>
P.  <qué quiere averiguar el entrevistador, interpretado>
R.  <EN PRIMERA PERSONA, con la voz del entrevistado. Es paráfrasis, no
    cita>
Lectura del entrevistador: <solo si la hay; en tercera persona>

3. EVIDENCIA POR MONEDA
-----------------------
<el esqueleto de inicio, con cada "…" reemplazado por una o dos frases
 con su (2.N); si no aparece, "sin material en esta entrevista">

4. DEMONS, TIDAL WAVES Y CRECIMIENTO
------------------------------------
- <Demons, crisis repetidas y herramientas de crecimiento, con (2.N)>

5. NOTAS PARA EL PROYECTO
-------------------------
- [Etiqueta] <lo que confirma, matiza o contradice; se marca como caso
  aislado; usa los CRUCES si sirven>
- Contenido reducido: <lo omitido por pertinencia (zonas muertas,
  anécdotas largas del entrevistador, promoción, eneagrama), o "ninguno">

6. COMENTARIOS CLAUDE
---------------------
- <interpretación propia después de leer: en qué coincidió y en qué no
  con la sección 0 y los principios, si aporta a P2-P10, qué sorprendió,
  dudas. Sin juicios sobre la persona>
```

- Ancho de línea: unos 72 caracteres. Las secciones 0 y 1 son prosa sin
  sangría. En P./R./Lectura y en las viñetas, las líneas de continuación
  llevan 4 espacios.
- La sección 2 es la más larga: de 10 a 13 intercambios en el orden del
  video.
- **Extensión: apunta a 2400 palabras en total.** Con más de 3000,
  `guardar` lo rechaza y hay que reescribir, que es lo más caro. Vale más la
  idea y el matiz que el detalle de cada anécdota.

## Reglas

- **Paráfrasis propia en español neutro, con tuteo y nunca voseo**
  ("tienes", no "tenés"; `guardar` lo rechaza). Nada de citas textuales.
  La primera persona de las R. es una reconstrucción interpretada. Las
  comillas van solo para un término del entrevistado, de una a tres palabras.
- Se saltan saludos, problemas técnicos, silencios y muletillas.
- **Nombres** (decisión del usuario, pauta 1.12): se tratan como apodos.
  Se puede usar el nombre de pila del entrevistado y el del entrevistador
  (Kendrick), o decir "el entrevistado" o "la entrevistada". No es
  obligatorio usarlos ni hace falta evitarlos.
- **Sin censura** (decisión del usuario, pauta 1.10): las entrevistas son
  públicas. Los temas personales (salud, diagnósticos, religión,
  sexualidad, sustancias, familia, origen, crisis) se cuentan como los
  cuenta el entrevistado, con su detalle, ligados a lo tipológico cuando se
  pueda.
- **Se omiten**: el eneagrama, las anécdotas largas del entrevistador (una
  frase que diga qué ilustran), la promoción y los comentarios largos sobre
  figuras públicas.
- Las generalizaciones hostiles hacia un tipo se reducen a su mecanismo.
- Lo que interpreta el entrevistador va en "Lectura del entrevistador:".
  Su tipo de referencia es MF-Ne/Te-PB/C(S), aunque en el video diga otro.
- Si el entrevistado da un código distinto del título, se dice en la
  sección 1 y se pone "AVISO:" al comienzo de la sección 5.
- Si los subtítulos son de mala calidad, se anota en la sección 5.
- No se juzga si la persona está bien tipada: las dudas van en la sección 6.
