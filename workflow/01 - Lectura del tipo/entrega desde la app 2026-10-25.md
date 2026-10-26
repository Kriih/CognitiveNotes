# Entrega desde OPS-elimination-tool (2026-10-25)

> De: la app `OPS-elimination-tool` (`/home/cri/Projects/OPS-elimination-tool`).
> Para: el flujo `workflow/01 - Lectura del tipo/` de CognitiveNotes.
> Motivo: la app ya tiene la pestaña lista para recibir las fichas. Este documento cuenta qué cambió y en qué formato se necesita el contenido.

**La copia de `como-se-lee.md` de esta carpeta está desactualizada.** La versión vigente está en la raíz de la app (`OPS-elimination-tool/como-se-lee.md`), con las secciones 4.1, 4.2, 5 y 6 al día.

## 1. Estado de la app

| Paso (sección 6 del plan) | Estado |
|---|---|
| 1. Orden de las modalidades y colores de función | Hecho |
| 2. `typeCode.js`: regex, `parse`, `toLong`, `validate` y tests | Hecho (24 tests con Vitest) |
| 3. Esqueleto de la pestaña, con textos de relleno | Hecho: pestaña **"Reading"** |
| 4. Molécula en SVG | Hecho: sirve para los 32 pares |
| 5. Cargar las fichas de CognitiveNotes (piloto) | **Esperando este contenido** |
| 6. Resto de fichas y tipos | Pendiente |

## 2. Decisiones nuevas que afectan a las fichas

- **Modalidades.** Orden `[Sensorial M/F][De M/F]`, como ya estaba decidido. En la app, el toggle `weak/strong` es el eje **S** (weak = F, strong = M) y `cat/dog` es el eje **De** (cat = F: "F-De ve a la gente como gatitos"; dog = M). La app ya está corregida; la nota de `proceso.md` que dice que la tiene al revés quedó vieja.
- **Sigla MBTI.** La I/E del MBTI sale de la **orientación de la primera función**: Ni/Te → INTJ, Ni/Fe → **INFJ**. **No es lo mismo que la moneda 9** (I/E de OPS, que depende del último animal). El caso base es INFJ y a la vez extravertido en OPS. Conviene que la ficha del tipo lo explique, porque es justo la advertencia de que "la sigla no siempre coincide".
- **Caso base fijo:** `MF-Ni/Fe-BP/C(S)`, con M-S ("audio", `strong`) y F-De (`cat`). La app da: `INFJ MF-Ni/Fe-BP/C(S)`, forma larga `O/De/Oi/N/F/P/B/INFO/E/M-S/F-De` y escala +6 (Kangaroos).
- **Molécula.** Las dos Savior van arriba, unidas por el enlace del 1º animal ("Blast (B)"). Debajo de cada una va su opuesta, con los ejes 1–4 (90/10) y 2–3 (60/40). El color va por letra de función. **Propuesta a confirmar por el usuario:** disco relleno = introvertida, anillo = extravertida; Savior grandes y Demon chicas y tenues.

## 3. Cómo se usan las fichas en la pestaña

Cada ficha de moneda aparece en uno de estos modos. Esto condiciona cómo conviene escribirlas:

| Modo | Cuándo | Qué campos se ven |
|---|---|---|
| Ficha completa | La moneda está marcada o se deduce de la grilla | Todos |
| **Lado a lado** | La moneda todavía no está decidida | **Solo `definition` y `everyday` de cada lado**, uno al lado del otro, como ayuda para elegir |
| "Falta elegir" | Una modalidad sin marcar | Solo el título de cada lado |

Consecuencias para la redacción:

1. **`definition` tiene que entenderse sola.** En el modo lado a lado no aparece el contraste, así que no puede depender de él ("a diferencia de lo anterior…").
2. **`contrast` sí puede nombrar al opuesto.** La app muestra arriba el título "Contraste con <opuesto>".
3. **Texto plano, sin markdown ni saltos de línea.** Cada campo de texto se muestra como un solo párrafo. Si alguna ficha necesita más de un párrafo, avisar y la app pasa ese campo a una lista de párrafos.

## 4. Formato del contenido

### 4.1 Fichas de moneda

En la app viven en `frontend/src/readingData.js` (`COIN_READINGS`). Por cada cara:

| Campo | Tipo | Qué va |
|---|---|---|
| `title` | texto corto | Nombre del lado (ya está: "Observer", "Decider extravertido", etc.) |
| `definition` | 1 párrafo | Definición del lado |
| `contrast` | 1 párrafo | "Todos pueden X; la diferencia está en…", con ejemplos de una misma situación |
| `everyday` | lista | Cómo se nota en la vida diaria |
| `pitfalls` | lista | Confusiones frecuentes al tipar |
| `crossChecks` | lista | Con qué otras monedas se verifica |

Además, cada moneda tiene un `decides` (una oración: qué decide la moneda). Ahora tiene un texto provisorio de la app; si CognitiveNotes quiere escribirlo, se reemplaza.

**Para entregar**, lo más cómodo para los dos lados es un archivo por cara (`.txt` o `.md`) con estos títulos exactos, que se pasan uno a uno a los campos:

```
# O · Observer

## Definición
(un párrafo)

## Contraste
(un párrafo)

## En la vida diaria
- ...
- ...

## Confusiones frecuentes
- ...

## Se verifica con
- ...
```

**Las 22 caras**, con la clave que usa la app (la forma larga) y la numeración de `05 - ObjectivePersonality/03 - Documentos/Monedas/` entre paréntesis. **Conviene nombrar los archivos con esa misma numeración** (por ejemplo `06b. Play`): así se evita el choque de la clave `S`, que aparece dos veces, una como Sensación (moneda 4) y otra como Sleep (moneda 6). Ojo con las modalidades: en `Monedas/` la "a" es la masculina, mientras que en la app el lado izquierdo del toggle es el femenino. Lo que cuenta es la clave, no la posición.

| # | Moneda | Lado del caso base (piloto) | Lado opuesto |
|---|---|---|---|
| 1 | Observer / Decider | `O` Observer (01a) | `D` Decider (01b) |
| 2 | Di / De | `De` Decider extravertido (02b) | `Di` Decider introvertido (02a) |
| 3 | Oi / Oe | `Oi` Observer introvertido (03a) | `Oe` Observer extravertido (03b) |
| 4 | N / S | `N` Intuición (04a) | `S` Sensación (04b) |
| 5 | F / T | `F` Sentimiento (05a) | `T` Pensamiento (05b) |
| 6 | Sleep / Play | `P` Play (06b) | `S` Sleep (06a) |
| 7 | Consume / Blast | `B` Blast (07b) | `C` Consume (07a) |
| 8 | Info / Energy | `INFO` Info (08a) | `ENERGY` Energy (08b) |
| 9 | Introvertido / Extravertido | `E` Extravertido (09b) | `I` Introvertido (09a) |
| 10 | Sensorial F / M | `M-S` Sensorial masculina (10a) | `F-S` Sensorial femenina (10b) |
| 11 | De F / M | `F-De` De femenino (11b) | `M-De` De masculino (11a) |

**Piloto:** la columna del caso base (11 fichas; coincide con el paso 5 de `proceso.md`). Después, la columna opuesta (paso 6). Mientras falten las opuestas, el modo lado a lado muestra texto de relleno en ese lado; no rompe nada.

### 4.2 Ficha del tipo (piloto Ni/Fe)

La app todavía no la muestra: se suma cuando llegue. La propuesta de formato sigue siendo la de la sección 4.4 del plan:

```
TYPE_READINGS["Ni/Fe"] = {
  mbti: "INFJ",
  stack: ["Ni", "Fe", "Ti", "Se"],
  notation: "...",                       // notación y sigla (y por qué la sigla no siempre coincide)
  dominant: "...",                       // Ni dominante
  opposites: "...",                      // el problema de los opuestos: 90/10, 60/40, el medio se siente "normal"
  functions: { Fe: "...", Ti: "...", Se: "..." },
  axes: { "Ni/Se": "...", "Fe/Ti": "..." },
  jumper: "...",                         // variante jumper
}
```

La app calcula `mbti`, `stack` y la molécula, así que la ficha solo trae texto. Entregar en un archivo con un título por campo, igual que las fichas de moneda y en este orden (sigue la sección 7 del plan): **Notación y sigla** (`notation`), **Ni dominante** (`dominant`), **El problema de los opuestos** (`opposites`), **Fe**, **Ti**, **Se** (`functions`), **Eje Ni/Se**, **Eje Fe/Ti** (`axes`), **Variante jumper** (`jumper`).

## 5. Correcciones pendientes en CognitiveNotes

Verificado el 2026-10-25: los pasajes siguen sin corregir. Rutas relativas a `05 - ObjectivePersonality/03 - Documentos/` (las copias de `_version 1` y `_version 2` son historial y no se tocan):

1. **`Animals/Animals.txt`, línea 65**: dice que el animal doblemente activado "es el que forman las dos funciones Savior". Lo correcto es el **opuesto del último** animal, en la misma moneda (en `BP/C(S)`, Play). **Respaldo:** la decisión del usuario del 2026-10-24 y el uso del resto de los apuntes (la línea 148 del mismo archivo ya lo usa bien: "Consume Last → Blast doblemente activado"). Lo que sí verifica la grilla, con tests en las 128 celdas, es que el animal que forman las dos Savior va siempre **1º**, que es otro concepto.
2. **`Monedas/08. Info vs Energy.txt`, líneas 10–12** (y lo que diga `Animals.txt` sobre esto): Info/Energy depende del **último animal** (Sleep o Play último → Info; Consume o Blast último → Energy), no de qué par queda "en el medio". **Respaldo:** tests automáticos en las 128 celdas de la grilla. El caso base lo muestra: `BP/C(S)` tiene Play y Consume en el medio y es Info, porque el último es Sleep.
3. **`proceso.md`**: la nota de que la app tiene las modalidades al revés ya no aplica; el hallazgo "inconsistencia nueva… hay que verificarlo" quedó resuelto.

## 6. Preguntas que siguen abiertas

- **Escala de -7 a +7:** ¿el valor absoluto significa "qué tan extravertido" o es solo el orden del sitio fuente? Cambia el texto de la ficha `[E]`. Si no hay fuente, marcarlo como interpretación propia.
- **Alcance:** primero el piloto (11 caras + Ni/Fe) y después el resto, salvo que el usuario diga otra cosa.
- **Molécula:** confirmar la forma para i/e (disco relleno / anillo).
