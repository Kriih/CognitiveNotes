# Proceso — Lectura del tipo

Registro del flujo: qué se hizo, en qué orden, qué se decidió y cómo repetirlo cuando haya más información.

- Prompt original: `prompt original.txt` (no se modifica)
- Prompt vigente: `prompt mejorado.txt` (v1.0)
- Estado: **esperando la revisión del usuario y las respuestas a las preguntas abiertas (sección 8 del prompt)**

## Pasos

| # | Paso | Estado | Fecha | Salida |
|---|---|---|---|---|
| 0 | Guardar los prompts y abrir este registro | hecho | 2026-10-24 | esta carpeta |
| 1 | Responder las preguntas abiertas P1-P6 | en curso (P1, P4 y P5 resueltas) | 2026-10-24 | `como-se-lee.md` para la app |
| 2 | Leer las fuentes y armar la tabla de reglas | pendiente | | tabla de reglas |
| 3 | Notación, regex, parser, validador y tests | pendiente | | código + tests |
| 4 | Pauta de la carpeta nueva de fichas | pendiente | | pauta |
| 5 | Piloto: fichas de moneda del ejemplo (11) | pendiente | | 11 fichas |
| 6 | Caras opuestas de las monedas (11) | pendiente | | 11 fichas |
| 7 | Piloto: ficha de tipo Ni/Fe con molécula | pendiente | | 1 ficha + diagrama |
| 8 | Fichas de los 15 tipos restantes | pendiente | | 15 fichas |
| 9 | Pestaña "Cómo se lee" generada por el parser | pendiente | | lectura compuesta |
| 10 | Actualizar CLAUDE.md y progreso.md | pendiente | | |
| 11 | Documento de síntesis (cuando se pida) | pendiente | | |

## Decisiones

(Se completa a medida que el usuario responde. Formato: fecha, pregunta, decisión, motivo.)

- **2026-10-24 · Animal doblemente activado.** Es el **opuesto del último animal** en la misma moneda, no "el que forman las dos Savior". En `BP/C(S)` el doblemente activado es Play (2º). Lo corrigió el usuario y coincide con el uso de los apuntes ("Play Last: Sleep doblemente activado"). `Animals/Animals.txt` (línea ~65) tiene la definición equivocada y hay que corregirlo. El animal que forman las dos Savior va siempre 1º (verificado en la grilla), pero ese es otro concepto.
- **2026-10-25 · Por qué "doblemente activado".** Sale de la entrevista INFJ/07 de `07 - Entrevistas`. Cada función aparece en 2 de los 4 animales. Las del último animal quedan con 1 aparición en los tres primeros y las otras dos, con 2 ("funciones doblemente activadas"). Esas dos forman el animal opuesto al último. Verificado en 6 tipos. Unifica lo que antes parecían tres usos distintos. Se agregó a `como-se-lee.md`, sección 3. **Hay que volver a copiar ese archivo a OPS-elimination-tool.**
- **2026-10-24 · Orden de las modalidades.** La 1ª letra es la Sensorial M/F y la 2ª es el De M/F: `MF` = Masculine Sensory + Feminine extraverted Decider. La app OPS-elimination-tool lo tiene al revés y hay que corregirla (anotado en `como-se-lee.md`, 5.1).
- **2026-10-24 · Colores de la molécula.** Van por letra de función: N amarillo `#E8C547` / `rgb(232, 197, 71)`; S verde `#4CAF6E` / `rgb(76, 175, 110)`; T azul `#4A90D9` / `rgb(74, 144, 217)`; F rojo `#D9534F` / `rgb(217, 83, 79)`. Se definen en un solo lugar del código (variables CSS) y se anotan en `contexto.md` de la app, para poder cambiarlos después. Es una excepción aprobada a la paleta roja de la app, solo para los nodos de función.

## Hallazgos durante la preparación (2026-10-24)

- La forma larga `O/De/Oi/N/F/P/B/INFO/E/M-S/F-De` es la lista de las 11 monedas, en el orden de la Elimination Tool (coincide con `Monedas/01` a `Monedas/11`). Casi toda se puede derivar de la forma corta `MF-Ni/Fe-BP/C(S)`, así que el código puede convertir una en otra y validar las dos.
- ~~Según `Animals/Animals.txt`, el ejemplo tiene dos inconsistencias (P4).~~ **Resuelto el mismo día con la grilla de 128 de OPS-elimination-tool**: `Ni/Fe-BP/C(S)` es válido y es Info. En las 128 celdas se cumple que (a) el animal que forman las dos Savior va siempre 1º (no es el "doblemente activado": ver Decisiones) y (b) Info ⇔ el último animal es Sleep o Play. Las afirmaciones de `Animals.txt` y `Monedas/08` ("los animales del medio deciden Info/Energy", "Blast doblemente activado ⇒ Consume último") son imprecisas: **corregir esos documentos**.
- La escala de -7 a +7 (P5) es el `score` de `TOTEMS` en la app (`BP/CS` = Kangaroos = +6). El signo coincide con I/E. Falta definir qué significa el valor absoluto.
- Inconsistencia nueva: la app ordena las modalidades como `[De][S]`, mientras que CognitiveNotes y el PDF dicen `[S][De]` ("MF = sensorial M + De F"). Hay que verificarlo.
- P1: la "pestaña" es de OPS-elimination-tool (React/Vite), así que el código va en JavaScript, en esa app. Se generó `como-se-lee.md` para pegar en esa carpeta, con la especificación, las reglas, los regex (probados con node) y las decisiones pendientes.

## Cómo replicar o refinar este flujo

1. Si llega información nueva (otra fuente, una corrección o un tipo real tipado), primero se registra acá en "Decisiones" o en "Hallazgos".
2. Si cambia una regla del sistema, se actualiza la tabla de reglas (paso 2) y se corren los tests del parser (paso 3). Lo que falle indica qué fichas revisar.
3. Si cambia el criterio de redacción, se sube la versión de la pauta de fichas (paso 4) y se regeneran las fichas afectadas.
4. Si cambia el pedido, se crea `prompt mejorado v1.1.txt` (o se versiona dentro del archivo) y se anota el cambio acá.
5. Para un flujo nuevo, se crea `workflow/NN - <nombre>/` con la misma estructura: prompt original, prompt mejorado y proceso.md.
