# Pedido de información de OPS-elimination-tool (2026-10-25)

> De: la app `OPS-elimination-tool`. Para: el flujo `workflow/01 - Lectura del tipo/`.
> El contexto completo (estado de la app, decisiones, cómo se muestran las fichas) está en `entrega desde la app 2026-10-25.md`, en esta misma carpeta. Este documento es solo la lista de lo que la app necesita.

## Qué necesito, en orden de prioridad

| # | Pedido | Para qué lo usa la app | Prioridad |
|---|---|---|---|
| 1 | **11 fichas de moneda del caso base** `MF-Ni/Fe-BP/C(S)`: 01a, 02b, 03a, 04a, 05a, 06b, 07b, 08a, 09b, 10a, 11b | Ficha completa de cada moneda en la pestaña Reading | **Alta (piloto)** |
| 2 | **Respuestas a las preguntas de la sección "Preguntas"** (abajo) | Textos de la ficha `[E]`, la escala y la molécula | **Alta** (la 1 depende de la P1) |
| 3 | **Ficha del tipo Ni/Fe** | Sección del tipo, junto a la molécula | Media |
| 4 | **11 fichas opuestas**: 01b, 02a, 03b, 04b, 05b, 06a, 07a, 08b, 09a, 10b, 11a | El modo "lado a lado" de las monedas sin decidir; hoy ese lado muestra texto de relleno | Media |
| 5 | **11 oraciones `decides`**, una por moneda: qué decide la moneda | Línea de arriba de cada ficha. Hoy tiene un texto provisorio de la app, así que es opcional | Baja |

Los números (01a, 06b…) son los de `05 - ObjectivePersonality/03 - Documentos/Monedas/`. La tabla 4.1 de la entrega los relaciona con las claves de la app.

## Formato

### Ficha de moneda (pedidos 1 y 4)

Un archivo por cara, con nombre `<número>. <nombre>` (ej. `06b. Play`) y estos títulos exactos:

```
# 06b · Play

## Definición
(un párrafo)

## Contraste
(un párrafo)

## En la vida diaria
- ...

## Confusiones frecuentes
- ...

## Se verifica con
- ...
```

### Ficha del tipo (pedido 3)

Un archivo `Ni-Fe` con estos títulos, en este orden: **Notación y sigla**, **Ni dominante**, **El problema de los opuestos**, **Fe**, **Ti**, **Se**, **Eje Ni/Se**, **Eje Fe/Ti**, **Variante jumper**. Cada título es un campo de la app (sección 4.2 de la entrega). El stack, la sigla INFJ y la molécula los calcula la app; no hace falta repetirlos como datos.

### Oraciones `decides` (pedido 5)

Una lista de 11 líneas, `01 · <oración>` a `11 · <oración>`. Pueden ir en el mismo archivo de la respuesta.

## Criterios para que la app lo pueda cargar tal cual

- [ ] **Texto plano.** Sin negritas, cursivas ni enlaces dentro de los campos. Cada campo de texto es **un solo párrafo**, sin saltos de línea internos.
- [ ] **`Definición` se entiende sola.** En el modo lado a lado se muestra sin el contraste, así que no puede decir "a diferencia de lo anterior" ni depender de otra sección.
- [ ] **`Contraste` puede nombrar al opuesto.** La app pone arriba "Contraste con <opuesto>".
- [ ] **Listas con `- `**, un ítem por línea, cada ítem de una o dos oraciones.
- [ ] **Extensión:** 250 a 450 palabras por ficha de moneda, sumando todos los campos (sección 7 del plan).
- [ ] **Coherente con las reglas que la app ya verifica:** el animal de las Savior va 1º; Info/Energy e I/E dependen del último animal; la sigla MBTI sale de la primera función (el caso base es INFJ y extravertido en OPS); las modalidades van `[S][De]`.
- [ ] **Interpretación propia marcada.** Lo que no tenga fuente se marca como interpretación propia dentro del texto (ej. "(interpretación propia)"), no se presenta como dato del sistema.

## Preguntas

Las pueden responder desde las fuentes de CognitiveNotes. Si alguna no tiene fuente, contestar "sin fuente" en vez de deducirla, y la decide el usuario.

1. **Escala de -7 a +7.** El signo coincide con I/E. ¿El valor absoluto significa "qué tan extravertido o introvertido" o es solo el orden que usa el sitio fuente (subjectivepersonality.com)? Hay que saberlo antes de escribir la ficha `09b · Extravertido`.
2. **90/10 y 60/40.** La molécula muestra esas proporciones en los ejes de opuestos (1ª–4ª y 2ª–3ª). ¿De qué fuente salen (documento y, si se puede, video o página)? Si no hay fuente, el usuario decide si se muestran igual (marcadas como aproximadas) o se sacan.
3. **Títulos de las caras.** La app usa: Observer, Decider, Decider introvertido, Decider extravertido, Observer introvertido, Observer extravertido, Intuición, Sensación, Sentimiento, Pensamiento, Sleep, Play, Consume, Blast, Info, Energy, Introvertido, Extravertido, Sensorial masculina, Sensorial femenina, De masculino, De femenino. ¿Coinciden con los nombres que usan sus documentos, o hay que cambiar alguno?

## Cómo avisar que está listo

Crear en esta carpeta un archivo `respuesta para la app.md` con:

1. La ruta de la carpeta donde quedaron las fichas.
2. Una tabla con cada pedido (1 a 5) y su estado: entregado, parcial o pendiente.
3. Las respuestas a las preguntas 1 a 3, cada una con su fuente o con "sin fuente".

Con eso, la app carga las fichas en `frontend/src/readingData.js` (paso 5 de su plan).
