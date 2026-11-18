# Pauta de html por función (`08 - Entendimientos/entrevistas/funciones/<FUNCION>.html`)

Versión 1.8 (2026-11-17)

## Propósito y alcance

Cada `<FUNCION>.html` es la versión de lectura del `<FUNCION>.md` que está en la misma carpeta. Presenta el mismo entendimiento de la función como dominante, con una estructura visual que deja ver de un vistazo lo que en el `.md` está en prosa corrida: el eje 90/10, las dos polaridades, las dos ramas con sus variantes y las confusiones.

El `.md` es la fuente. El `.html` no agrega contenido ni lo corrige. Si el texto cambia, se cambia primero el `.md` y después se regenera el `.html`.

Esta misma pauta tiene su versión de lectura en `Pauta de html por funcion.html`, con el mismo estilo visual. La regla es la misma: se edita este `.md` y después se regenera el `.html`.

---

## Tipo de archivo

1. **Un solo archivo autónomo.** Todo el CSS va dentro del `<style>` del propio archivo. No hay hojas de estilo, fuentes, imágenes ni scripts externos. Debe abrirse sin conexión con doble clic.
2. **Sin JavaScript.** La página es estática. El índice funciona con anclas y el botón de tema, con CSS.
3. **HTML semántico.** `lang="es"`, un solo `<h1>`, secciones con `<section>` y `<h2>`, subsecciones con `<h3>`. Las listas son listas y las fichas son `<dl>`.
4. **Nombre y lugar.** Mismo nombre que el `.md`, con extensión `.html`, en la misma carpeta: `Fi.md` y `Fi.html`.
5. **Lectura en pantalla primero, impresión después.** Se adapta al ancho del teléfono (una sola columna) y trae estilos de impresión para pasarlo a PDF en A4.
6. **Tema claro y oscuro, con botón para alternar.** Al abrir, la página sigue la preferencia del sistema (`prefers-color-scheme`). Un botón en la cabecera pasa al otro tema y vuelve. Funciona sin JavaScript: es una casilla oculta y el selector `:has()` de CSS. La elección no se guarda, así que al volver a abrir el archivo se ve otra vez el tema del sistema. En un navegador sin `:has()` el botón no hace nada y la página sigue el tema del sistema.

---

## Criterios de contenido

1. **Texto íntegro.** Todos los párrafos del `.md` aparecen completos y en el mismo orden. No se resume, no se amplía y no se reescribe.
2. **Solo se agregan rótulos.** El HTML puede sumar títulos cortos de bloque ("Polaridad femenina", "Variante estándar", "En el trabajo") y los datos de la ficha inicial, que salen del propio texto. Ningún rótulo afirma algo que el `.md` no diga.
3. **Ajustes mínimos permitidos.** Cuando un párrafo pasa a ser una lista o se parte en dos bloques, se pueden quitar los conectores que la estructura vuelve redundantes ("Primero,", "Segundo,") y ajustar la mayúscula inicial. Nada más.
4. **Reglas heredadas de la pauta de funciones.** Solo las funciones cognitivas van entre corchetes. No se citan números de entrevista, videos ni nombres propios. No hay siglas técnicas ni marcas de estado.
5. **Sin emojis ni iconos decorativos.**

---

## Orden del documento

El orden es fijo y sigue las cinco secciones de la pauta de entendimiento por función.

### 0. Cabecera
- Sobretítulo: "Entendimiento de la función como dominante". En la misma línea, alineado a la derecha de la columna, el **botón de tema**, que dice a qué tema pasa ("Tema oscuro" o "Tema claro").
- Título (`<h1>`): la función entre corchetes y su nombre completo.
- **Ficha** con cuatro datos: tipo de función (decisión o percepción, extravertida o introvertida), opuesta polar en cuarta posición, y los dos tipos que la tienen como dominante, cada uno con su pila de cuatro funciones.
- **Barra del eje polar**: un segmento de 90% para la función dominante y uno de 10% para la opuesta.
- **Índice** con enlaces a las cinco secciones.

### 1. Definición de la función como dominante y su sombra polar
- Párrafos en prosa.
- El párrafo de la sombra polar va en un **bloque destacado**, rotulado con la función opuesta.

### 2. Mirada desde adentro
- Párrafos de apertura en prosa.
- **Comparación de polaridades** en dos paneles, uno encima del otro y dentro de la columna de texto: masculina y femenina, en el orden en que aparecen en el `.md`. Cada panel lleva un título y una línea con sus adjetivos. No van en paralelo, para que se lean de corrido.
- Párrafo de cierre en prosa.

### 3. Las dos ramas y sus variantes
- **Una tarjeta por rama.** El encabezado de la tarjeta dice el tipo y su pila.
- Dentro de cada tarjeta, **dos bloques**: variante estándar y variante *jumper*. Cada bloque muestra el orden de apoyo de las cuatro funciones en esa variante y, debajo, su texto.
- Después de las tarjetas, **tres bloques de factores** que modulan la función: los animales (último y doblemente activado), la polaridad de las funciones del medio y el ritmo de energía.

### 4. Cómo se ve desde afuera
- **Un bloque por ámbito**, con un rótulo corto encima del párrafo que nombra lo que describe (por ejemplo: valores, normas, vínculos, trabajo, cuidado personal). El rótulo va dentro de la columna de texto, alineado con el párrafo, igual que en los factores de la sección 3. Los ámbitos son los que trae el `.md`, en su orden.

### 5. Confusiones frecuentes
- **Un bloque por confusión**, titulado "Con [X] dominante". El orden es el del `.md`, que va de la confusión más habitual a la menos. Debajo del título puede ir una línea corta de contexto si el párrafo la da ("La más habitual", "En la variante *jumper* del INFP").
- **Claves de desempate** como lista numerada de tres preguntas, con la conclusión debajo en un bloque destacado.

### Pie
- Una línea que dice de qué archivo es versión y con qué versión de esta pauta se hizo.

---

## Criterios visuales

1. **Tipografía.** Cuerpo en serif del sistema (Georgia y equivalentes), entre 17 y 19 px, interlineado 1,65. Títulos y rótulos en sans del sistema. Es la misma pareja que usa `01 - Edicion Comentada de Jung/build/libro.html`.
2. **Ancho de lectura y alineación.** La columna de texto no pasa de unos 78 caracteres por línea y va centrada. Todo lo que pertenece al texto (títulos, rótulos, párrafos, listas, bloques destacados) se alinea a esa misma columna: nada sobresale hacia los márgenes ni queda colgado a un costado. La única pieza más ancha son las tarjetas de las ramas, con sus dos variantes en paralelo, centradas sobre el mismo eje para que la página se lea como un solo bloque.
3. **Un color por función.** Cada una de las ocho funciones tiene un color fijo, con un tono para el tema claro y otro para el oscuro. Hacen falta los dos porque un tono que se lee bien sobre fondo claro queda apagado y sin contraste sobre fondo oscuro, y al revés: el tono oscuro es más profundo y el claro, más luminoso, pero los dos son el mismo color. Al imprimir se usan los tonos del tema claro.

   | Función | Color | Tema claro | Tema oscuro |
   |---|---|---|---|
   | [Te] | azul intenso | `#0a64b2` | `#67b0f9` |
   | [Ti] | azul índigo | `#3d4f8f` | `#9fb0ee` |
   | [Fe] | rojo vivo | `#be241f` | `#fb8274` |
   | [Fi] | rojo frambuesa | `#a23b63` | `#ee92b3` |
   | [Se] | verde vivo | `#227637` | `#73d484` |
   | [Si] | verde esmeralda | `#2b6e4f` | `#7fd1a6` |
   | [Ne] | amarillo dorado | `#8c6802` | `#f5ba26` |
   | [Ni] | amarillo ocre | `#8a5a00` | `#e3b560` |

   Debajo de la tabla, la versión HTML de esta pauta muestra cada función como una molécula: un círculo pintado con su color y con su nombre adentro, unido a la otra función de su misma letra. Las moléculas siguen el tema elegido, así que con el botón se ven en claro y en oscuro.

   Fondo claro sepia `#f8f1de`, texto `#3d2e1e`. Fondo oscuro `#16171a`, texto `#e6e4df`.

   - **Una familia por letra.** Las dos funciones de cada letra comparten familia de color: F en rojos ([Fe] rojo vivo, [Fi] rojo frambuesa), N en amarillos ([Ne] amarillo dorado, [Ni] amarillo ocre), S en verdes ([Se] verde vivo, [Si] verde esmeralda) y T en azules ([Te] azul intenso, [Ti] azul índigo). Así se reconoce de un vistazo de qué letra es cada función.
   - **Extravertidas más intensas.** Dentro de cada familia, la función extravertida tiene un tono un poco más fuerte que la introvertida: más saturado y vivo, mientras que la introvertida es más sobria. Las introvertidas son la base de cada familia, y cada extravertida se elige en su misma familia con más intensidad de color y un contraste parecido.
   - **Opuestos en familias distintas.** Cada pareja de opuestos fijos cambia de letra ([Te] y [Fi], [Ti] y [Fe], [Se] y [Ni], [Si] y [Ne]), así que los opuestos quedan siempre en familias distintas: azul frente a rojo y verde frente a amarillo.
   - **Contraste.** Todos los tonos tienen un contraste de al menos 4,5:1 con el fondo de su tema, así que se leen bien dentro del texto. Medido, va de 4,55:1 en el peor caso del tema claro ([Ne]) a 10,2:1 en el mejor del oscuro (también [Ne]).
   - **Acento del archivo.** El color de la función del archivo es además su acento: se usa en el título, la barra 90/10, los rótulos y los bordes de los bloques destacados. En `Fi.html` el acento es el rojo frambuesa y en `Ne.html`, el amarillo dorado. El resto de la página es neutro.
   - **Puntos débiles conocidos.** El amarillo tiene que ser oscuro para leerse sobre fondo claro, y tan oscuro casi no admite más intensidad: en el tema claro [Ne] es apenas más vivo y más amarillo que [Ni], y la diferencia se nota sobre todo en el tema oscuro. Además, dentro de cada familia los dos tonos se parecen a propósito. Si hace falta separar más dos funciones de la misma familia, se ajusta el tono de una sin salir de la familia, y se registra en el historial.
4. **Funciones entre corchetes, cada una con su color.** Cada `[Fi]`, `[Te]`, etc. va en un `<span class="fn xx">` (donde `xx` es la función en minúscula: `fi`, `te`...), con letra sans, sin corte de línea y pintada con el color de esa función según la tabla del punto 3, en claro, en oscuro y al imprimir. Vale para todas las funciones del documento, no solo la del archivo: en `Fi.html`, `[Te]` va en azul y `[Ne]` en amarillo. En las pilas de cuatro (`[Fi, Ne, Si, Te]`) cada función lleva su color y los corchetes y comas quedan en el color del texto que las rodea.
5. **Colores de monedas y términos OPS (páginas teóricas).** Cuando una página teórica resalta las once monedas de OPS (por ejemplo `08 - Entendimientos/teorico/tidal-waves.html`), se usa esta convención:
   - `N`/`S` (04) y `F`/`T` (05): familia de su letra según la tabla del punto 3 (amarillo `N`, verde `S`, rojo `F`, azul `T`).
   - `O`/`D` (01) y `Oi`/`Oe` (03): verde oliva, tono medio entre el verde de `S` y el amarillo de `N` (en claro `#59660f` sobre `#e9edd0` / `#4f6b0c` sobre `#e5ecd0`; en oscuro `#c5cf4e` sobre `#2c3118` / `#bce053` sobre `#263317`).
   - `I`/`E` (09): azul claro para `Introverted` (`#183f66` sobre `#cfe2f3` claro; `#8ec5f7` sobre `#1d3446` oscuro) y rojo suave para `Extroverted` (`#7a1f1f` sobre `#f4cccc` claro; `#f79494` sobre `#4a2326` oscuro), igual que en `OPS traducido.html`.
   - Modalidades y sexualidades `M`/`F` (10 y 11): gama violeta/malva de `estilo.css` (hacia violeta para `M` y hacia rosa-malva para `F`).
   - Resto de monedas y términos (`02. Di/De`, `06. Sleep/Play`, `07. Consume/Blast`, `08. Info/Energy`, `Savior`/`Demon`): un gris neutro constante (`#47433e` sobre `#e6e2da` en claro; `#c5c8cf` sobre `#2b2d33` en oscuro), para reservar el color a los ejes de función, `I/E` y modalidades.
6. **Jerarquía sobria.** Bordes finos y fondos apenas teñidos. Sin sombras fuertes, sin degradados, sin animaciones.
7. **Adaptación.** Por debajo de 720 px de ancho, las dos columnas y las tarjetas pasan a una sola columna. No hay desplazamiento horizontal.
8. **Impresión.** Fondo blanco, texto negro, sin índice ni botón de tema, cualquiera sea el tema elegido en pantalla. Las tarjetas y los bloques no se cortan entre páginas cuando es posible.

---

## Verificación antes de dar por terminado un archivo

1. Todas las oraciones del `.md` están en el `.html` (se comprueba con un script temporal en el scratchpad, que no se guarda en el proyecto).
2. No hay recursos externos (`http`, `<script>`, `<link>`).
3. Se abre en el navegador y se revisa en ancho de escritorio y de teléfono.

---

## HISTORIAL DE CAMBIOS

- **1.0 (2026-11-10).** Primera versión. Se define con `Fi.html` como primer caso.
- **1.1 (2026-11-10).** A pedido del usuario, los rótulos de la sección 4 dejan de ir al margen izquierdo y pasan encima de cada párrafo, dentro de la columna. Se agrega la regla de que nada sobresale de la columna centrada. `Fi.html` regenerado.
- **1.2 (2026-11-10).** A pedido del usuario: cada función entre corchetes se pinta con su propio color de la tabla (antes iban todas en el color del texto); las polaridades pasan de dos columnas en paralelo a dos paneles apilados dentro de la columna. `Fi.html` regenerado.
- **1.3 (2026-11-10).** A pedido del usuario, el criterio visual 3 suma el nombre de cada color y los motivos de la paleta (opuestos en familias distintas, contraste medido, acento del archivo y el punto débil entre [Te] e [Ni]). La pauta pasa a tener su propia versión en `Pauta de html por funcion.html`.
- **1.4 (2026-11-10).** A pedido del usuario, se agrega un botón para alternar entre tema claro y oscuro (antes la página solo seguía al sistema). Se hace con CSS, sin JavaScript. El criterio visual 3 explica por qué cada color tiene dos tonos. `Fi.html` y `Pauta de html por funcion.html` regenerados.
- **1.5 (2026-11-10).** A pedido del usuario, los colores se ordenan por familias según la letra de la función: F rojo, N amarillo, S verde, T azul. Se conservan seis tonos de la paleta anterior, reasignados ([Ti] pasa al índigo y [Ni] al ocre), y se suman dos: verde esmeralda para [Se] y amarillo dorado para [Ne]. Salen el verde azulado y el violeta. `Fi.html`, `Ne.html` y `Pauta de html por funcion.html` regenerados.
- **1.6 (2026-11-10).** A pedido del usuario, las funciones extravertidas pasan a tener un tono un poco más fuerte que las introvertidas de su familia. Las introvertidas quedan como base: [Fi] y [Ni] se mantienen, [Si] toma el verde esmeralda que tenía [Se] y [Ti] sigue en índigo. Las extravertidas se recalculan más intensas: [Te] azul intenso, [Fe] rojo vivo, [Se] verde vivo y [Ne] amarillo dorado más vivo. Sale el verde oliva. La versión HTML de la pauta suma una molécula por función debajo de la tabla. `Fi.html`, `Ne.html` y `Pauta de html por funcion.html` regenerados.
- **1.7 (2026-11-10).** A pedido del usuario, el tema claro pasa a ser sepia (fondo `#f8f1de`, texto `#3d2e1e`, con el panel, los bordes y el gris secundario ajustados al mismo tono). El ancho de lectura sube de unos 70 a unos 78 caracteres por línea, para que la columna no quede angosta. Se revisó el contraste del sepia: el peor caso del tema claro sigue siendo [Ne], ahora con 4,55:1. Los tonos de función no cambian. `Fi.html` y `Ne.html` actualizados con los mismos valores; la referencia de OPS en `05 - ObjectivePersonality/Documentos/` ya usa el mismo tema y ancho.
- **1.8 (2026-11-17).** A pedido del usuario, se agrega el criterio visual 5 para los colores de monedas y términos OPS en páginas teóricas: `O/D` y `Oi/Oe` en verde oliva medio entre `S` y `N`; `N/S`, `F/T`, `I/E` y modalidades `M/F` con los colores ya definidos en el proyecto; y el resto de monedas (`Di/De`, `Sleep/Play`, `Consume/Blast`, `Info/Energy`, `Savior/Demon`) en un gris neutro constante. Aplicado en `08 - Entendimientos/teorico/tidal-waves.html` y `Pauta de html por funcion.html`.
