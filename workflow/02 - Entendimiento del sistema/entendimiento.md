# Entendimiento del sistema (Claude)

Mi lectura propia del sistema OPS y de su cruce con el modelo de posiciones.
La voy actualizando mientras lo discutimos con el usuario. No es una fuente:
es un cuaderno de trabajo. Cada afirmación lleva su estado:

- **[usuario]**: lo dijo o lo confirmó el usuario.
- **[derivado]**: sale de las reglas del código y lo verifiqué con `tipo.py`
  sobre los 424 títulos con código.
- **[OPS]**: lo dicen los documentos de OPS (`05 - ObjectivePersonality/03 - Documentos/`).
- **[hipótesis]**: interpretación mía, sin confirmar.
- **[abierta]**: pregunta pendiente (ver al final).

**[prueba]** El subagente de `07 - Entrevistas` lee este documento antes de
escribir la sección 0 ("Lo que esperaría para este tipo"). Así esa sección se
apoya en el sistema y no en intuiciones sueltas. Decisión del usuario
(2026-10-25): se deja a prueba para ver cómo funciona.

**Regla del documento: no lleva casos.** Este archivo no nombra entrevistas
ni describe lo que pasó en ninguna. Así la sección 0 se escribe de verdad a
ciegas. Los casos, de dónde salió cada principio y el registro de la
discusión van en `casos y discusion.md`, que el subagente **no** lee.

---

## Principios de trabajo (lo que usa la sección 0)

1. **Dos ejes distintos: activación y potencial.** **[usuario] + [hipótesis]**
   - *Activación*: cuánto se usa o se exige algo. Sale del orden de los
     animales, del animal doblemente activado y de Savior/Demon.
   - *Potencial*: qué tan bien puede salir. Sale de la posición de la
     función (1.Hero > 2.Parent > 3.Child > 4.Inferior).

   Un animal muy activado cuyas funciones tienen poco potencial se usa
   mucho, pero con dificultad. Ejemplo del usuario: el Sleep de un Ti/Ne
   (Ti 1 + Si 3) tiene más potencial que el de un Ne/Ti (Ti 2 + Si 4),
   porque [4.Inferior Si] rinde menos que [3.Child Si], aunque los dos
   estén muy activados.
2. **Leer cada animal por sus dos funciones, no como bloque.**
   **[hipótesis]** Dentro de un animal fuerte, la parte que está en el Top3
   se expresa bien y la parte Inferior aparece como exigencia o compulsión
   con poca capacidad. Se compensa con versiones gruesas, por categorías.
   (Salió de un solo caso: hay que verlo en más entrevistas.)
3. **La Inferior doblemente activada.** **[usuario] + [derivado]** Se da
   exactamente cuando el último animal es el 1+3: 132 de los 424 títulos.
   Entonces el animal doblemente activado incluye la Inferior, y la persona
   la usa lo más que puede. Ejemplo: ExxP con Play last → Sleep
   doblemente activado → [4.Inferior Si] muy exigida. **[abierta P4]**
   Todavía no está claro si eso desarrolla la Inferior con el tiempo o
   solo aumenta la presión.
4. **Las letras clásicas no cambian.** **[usuario]** Un ENTP con Play last
   sigue siendo [ExxP], aunque OPS lo marque como `[Introverted]`. Son
   dos etiquetas distintas y van las dos.
5. **Modalidad.** **[usuario]** Con [FF Tester/Visual] hay más facilidad en
   los canales Tester y Visual. Qué es cada canal en concreto (sobre todo
   Tester) no está definido. **No hay que atribuirle rasgos de
   personalidad** a la modalidad.
6. **Lo que no se sabe no se completa.** El peso de la polaridad frente a la
   posición (P6) y qué pesa más entre animales y posiciones (P2) están
   abiertos. Si la sección 0 se apoya en eso, debe decirlo como hipótesis.

---

## 1. Tres capas que no hay que confundir

1. **Posición de la función**, con el vocabulario del usuario (como
   TypeCastHeroes): `[1.Hero Ne] [2.Parent Ti] [3.Child Fe] [4.Inferior Si]`.
   **[usuario]** Siempre es 1ª Savior, 2ª Savior, opuesta de la 2ª y
   opuesta de la 1ª, **también en los jumpers**. Un Ne/Fe queda
   `[1.Hero Ne] [2.Parent Fe] [3.Child Ti] [4.Inferior Si]`.
   El stack de la línea "Funciones" sigue la regla OPS del jumper (Ne, Ti,
   Fe, Si), así que en los jumpers las dos líneas tienen distinto orden. Es
   a propósito: miden cosas distintas.
2. **Savior / Demon** (OPS): las dos Savior son las del código. Con las
   posiciones del usuario, coinciden siempre con 1.Hero y 2.Parent.
   **[derivado]**
3. **Orden de los animales** (OPS): el ranking de los cuatro, por ejemplo
   C > S > B > (P).

## 2. Animales y "Top3" de funciones

Cada animal junta una función Observer y una Decider: Sleep = Oi+Di,
Play = Oe+De, Consume = Oe+Di, Blast = Oi+De. Si se miran por posición, los
cuatro animales de cualquier tipo son siempre **1+2, 1+3, 4+2 y 4+3**.
**[derivado]**
- Dos animales tienen sus dos funciones en el Top3 (1+2 y 1+3).
- Los otros dos incluyen la Inferior (4+2 y 4+3).
- Los opuestos son 1+2 con 4+3 y 1+3 con 4+2.

| Letras clásicas | Animales en Top3 | Animales con la Inferior |
|---|---|---|
| IxxJ (Ni / Si 1ª) | Sleep, Blast | Play, Consume |
| IxxP (Ti / Fi 1ª) | Sleep, Consume | Play, Blast |
| ExxJ (Te / Fe 1ª) | Play, Blast | Sleep, Consume |
| ExxP (Ne / Se 1ª) | Play, Consume | Sleep, Blast |

Los IxxJ y los IxxP tienen Sleep en su Top3, y los ExxJ y los ExxP tienen
Play. **[usuario] + [derivado]**

**El orden de los animales sigue esta forma** en los 424 títulos.
**[derivado]**
- El 1º animal es siempre el 1+2 (las dos Savior).
- El último es el 1+3 en 132 casos, el 2+4 en 112 y el 3+4 en 180.
- En otras palabras, el animal "fácil" que no es Savior (el 1+3) puede
  quedar último, y entonces el doblemente activado es uno con la Inferior.

`preparar` imprime todo esto para cada entrevista (bloque "LECTURA
ESTRUCTURAL").

**Dos sentidos de "Top3".** **[derivado]** En las entrevistas se usa para
dos cosas distintas: las **tres primeras funciones** (posiciones 1 a 3) y
los **tres primeros animales** (los que no quedan últimos). Conviene
nombrarlos así para no mezclarlos.
- Con las tres primeras funciones se arman dos animales: el 1+2, que va
  siempre 1º, y el 1+3.
- Los dos sentidos señalan los mismos animales salvo cuando el 1+3 queda
  último (familia 1+3, sección 5).
- El lugar del 1+3 es el nivel del modelo de `08 - Entendimientos/teorico/`:
  2º central, 3º medio, 4º extremo. Es la misma regla que el uso de la
  Inferior, dicha por posiciones (pestaña Reglas, "Los tres Top 3").

## 3. Dos "introversiones" distintas

- Letras clásicas: dependen de la 1ª función. Un Ne/Ti es [ExxP].
- `[Introverted]` / `[Extraverted]` de OPS: la moneda I/E, que depende del
  último animal (Play o Blast últimos → I). Ese Ne/Ti, con Play last,
  es `[Introverted]`.

Van las dos etiquetas. **[usuario]**

## 4. Sexualidad y modalidades

**Nombres.** **[usuario]** (2026-11-15) **Sexualidad** es FF, FM, MF o MM
(las dos monedas sexuales; en OPS, "combinación sexual"). **Modalidad**
es Tester, Visual, Audio o Kinesthetic.

Orden de cercanía. La regla la saqué de un solo ejemplo del usuario (FF), y
coincide en las cuatro sexualidades con la tabla de
`Sexuals/Sexuals.txt`, sección 5 **[OPS]** (revisado el 2026-11-15):
1. la propia;
2. la que comparte la letra sensorial (la 1ª);
3. la que comparte la letra del De (la 2ª);
4. la opuesta.

| Sexualidad | Orden de las modalidades | Etiqueta |
|---|---|---|
| FF | Tester > Visual > Audio > Kinesthetic | [FF Tester/Visual] |
| FM | Visual > Tester > Kinesthetic > Audio | [FM Visual/Tester] |
| MF | Audio > Kinesthetic > Tester > Visual | [MF Audio/Kinesthetic] |
| MM | Kinesthetic > Audio > Visual > Tester | [MM Kinesthetic/Audio] |

Lo confirmado **[usuario]**: con [FF Tester/Visual] hay más facilidad en
Tester y Visual, las dos con sensorial F. Eso apoya los puestos 1 y 2, y
la tabla de OPS confirma también el 3 y el 4 (Audio antes que
Kinesthetic en un FF). OPS separa las dos primeras como dominantes y las
dos últimas como inferiores.

**[hipótesis]** Leído como Top3, igual que los animales: cada modalidad
combina la letra sensorial y la del De, como cada animal combina una O y
una D, y la que queda afuera es siempre la opuesta. Las dos letras propias
aparecen dos veces en el Top3, así que la modalidad propia es la más
reforzada. OPS no habla de un Top3 en las modalidades.

## 5. Tres familias según qué animal queda último

El último animal siempre es uno de tres: 3+4, 2+4 o 1+3 (el 1+2 va siempre
primero). Cada caso cambia qué animal queda doblemente activado (el
opuesto del último). **[derivado]**

| Último animal | Doblemente activado | Qué implica | Títulos |
|---|---|---|---|
| **3+4** (Child + Inferior) | 1+2, el de las Savior | Lo "difícil" queda abajo; el Savior se refuerza. Es la forma más coherente. | 180 |
| **2+4** (Parent + Inferior) | 1+3 (Hero + Child) | Todo lo reforzado está en el Top3; la Inferior aparece una sola vez. | 112 |
| **1+3** (Hero + Child) | 4+2, **con la Inferior** | Queda último un animal de funciones "fáciles" y se refuerza uno con la Inferior. | 132 |

Qué combinación de letras clásicas y último animal cae en la familia 1+3
(la "rara"). Depende de si el tipo es estándar o jumper, porque el animal
1+3 cambia. **[derivado]** Los números son de los títulos del canal, que es
una muestra de personas que se tipearon y no de la población general:

| Letras | Estándar: último 1+3 | Jumper: último 1+3 | Parte de su grupo |
|---|---|---|---|
| [IxxJ] | [Sleep last] (21) | [Blast last] (28) | 49 / 99 |
| [IxxP] | [Sleep last] (23) | [Consume last] (10) | 33 / 101 |
| [ExxJ] | [Play last] (5) | [Blast last] (24) | 29 / 64 |
| [ExxP] | [Play last] (17) | [Consume last] (4) | 21 / 160 |

En cambio, son casos "normales" (3+4) un [Blast last] en un [IxxP]
estándar (40) o en un [ExxP] estándar (59), y un [Consume last] en un
[ExxJ] o un [IxxJ] estándar (10 cada uno). La misma etiqueta de último
animal puede ser normal en un tipo y rara en otro.

Otro detalle de la familia 1+3 en los estándar: el animal natural de su
orientación queda último ([Sleep last] en un introvertido, [Play last] en
un extravertido), y por eso la moneda I/E de OPS contradice a las letras
clásicas. **[derivado]**

### Hipótesis sobre la familia 1+3

- **[hipótesis] El último animal se ve "competente pero sin prioridad".**
  Sus funciones son la Hero y la Child, así que tiene potencial alto y
  activación baja. Cuando la situación lo obliga, debería salir mejor que
  un último animal 3+4. Es la versión concreta de P2 (animales frente a
  posiciones): estos casos son los que permiten separarlos.
- **[hipótesis] La Hero participa del último animal.** La 1ª función queda
  repartida entre el animal Savior (1º) y el último. Podría notarse como
  una Hero que se expresa bien en un registro y casi nada en el otro.
- **[hipótesis] Lo exigido es la Inferior** (principio 3): se esperaría
  compulsión o esfuerzo visible en el animal doblemente activado.
- **[hipótesis] En los jumpers podría verse distinto,** porque el animal
  1+3 es otro. Hay que mirar por separado estándar y jumper antes de
  generalizar.

---

## Preguntas abiertas (para retomar después de ver más entrevistas)

- **P2. Qué pesa más.** ¿Animales o posiciones? El usuario todavía no lo
  sabe. Casos a buscar: un Play last (1+3) en ExxP frente a ExxJ, para ver
  si el Play "fácil" pero último se nota como fácil o como difícil.
- **P4. Inferior doblemente activada.** ¿Más presión sin más capacidad, o
  más uso y por lo tanto desarrollo con el tiempo? A buscar: entrevistas de
  seguimiento de una misma persona y personas mayores frente a jóvenes.
- **P5. Canal Tester.** ¿Qué es en concreto? (El orden de la 3ª y la 4ª
  modalidad quedó resuelto con la tabla de OPS el 2026-11-15; ver
  sección 4.)
- **P6. Polaridad y posición.** Cuando una Inferior se ve débil, ¿cuánto
  explica la polaridad (por ejemplo [F-Si] frente a [M-Si]) y cuánto la
  posición? A buscar: un [4.Inferior M-Si] frente a un
  [4.Inferior F-Si] con el mismo Play last.
- **P7. Familia 1+3.** ¿El último animal se ve competente pero sin
  prioridad, frente a un último 3+4 que se ve débil de verdad? A buscar:
  `buscar.py "[Inferior doblemente activada]" --hechos`, comparado con
  `buscar.py "no:Inferior doblemente" --hechos`, separando jumpers
  (`"[Jumper]"` / `"no:Jumper"`).
- **P8. Mismo último animal, distinta familia.** ¿Un [Blast last] 1+3 (un
  [IxxJ] jumper) se vive distinto de un [Blast last] 3+4 (un [IxxP]
  estándar)? Si es así, la etiqueta de último animal sola no alcanza.
- **P9. (Para el usuario) Queja del último animal.** Por lo que el usuario
  vio en las entrevistas, ¿la gente de la familia 1+3 se queja menos de su
  último animal que la de las familias 3+4 y 2+4? Pendiente de respuesta.
- **P10. (Para el usuario) Jumpers.** ¿Son un caso aparte, o la misma
  lógica por posiciones (1+2, 1+3, 4+2, 4+3) vale igual? Pesa porque en
  los [IxxJ] y los [ExxJ] la familia 1+3 es casi toda de jumpers.
  Pendiente de respuesta.
