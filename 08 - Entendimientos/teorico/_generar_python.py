"""Escribe la pestaña Python: documenta regex_configuraciones.py y probar_regex.ipynb.

Toma la barra de pestañas de 00 - Inicio.html y usa la hoja común estilo.css. Lo corre al final
_generar_pestanas.py, que es el que pone la pestaña Python en la barra.
"""
import html
import re
import sys
from pathlib import Path

TEORICO = Path(__file__).resolve().parent
MODELO = TEORICO.parents[1] / "workflow" / "02 - Entendimiento del sistema"
sys.path.insert(0, str(MODELO))
import regex_configuraciones as rc  # noqa: E402

inicio = (TEORICO / "00 - Inicio.html").read_text(encoding="utf-8")
ARCHIVO = "08 - Regex de configuraciones.html"
barra = re.search(r'<header class="barra">.*?</header>', inicio, re.S).group(0)
barra = barra.replace(' aria-current="page"', "")
barra = barra.replace('>Python</a>', ' aria-current="page">Python</a>', 1)
assert 'aria-current="page">Python' in barra, "falta la pestaña Python: correr _generar_pestanas.py"
# Enlaces a otras pestañas, tomados de la barra para que sigan la numeración.
PESTANAS = re.findall(r'<a href="([^"]+)"[^>]*>([^<]+)</a>', re.search(r'<nav class="pestanas".*?</nav>', barra, re.S).group(0))
HREF = {nombre: href for href, nombre in PESTANAS}
ANTERIOR = PESTANAS[[n for _, n in PESTANAS].index("Python") - 1]


def fn(nombre):
    return f'<span class="fn"><span class="{nombre.lower()}">{nombre}</span></span>'


def par(a, b):
    return f'<span class="fn"><span class="{a.lower()}">{a}</span>/<span class="{b.lower()}">{b}</span></span>'


def bloque(texto, clase=""):
    c = f' class="{clase}"' if clase else ""
    return f"<pre{c}><code>{html.escape(texto)}</code></pre>"


def comando(cmd, salida):
    return (f"<pre><code>{html.escape(cmd)}\n"
            f'<span class="salida">{html.escape(salida)}</span></code></pre>')


RX_VALIDEZ = rc.para_js(rc.regex_validez())
RX_NIVEL = rc.para_js(rc.regex_nivel())
EJEMPLO_PY = """import regex_configuraciones as rc

rc.clasificar("FM-Ni/Fe-BP/C(S)")    # "extremo"
rc.VALIDEZ.match("FF-Ni/Ne-SC/P(B)")  # None: dos Observers"""
assert rc.clasificar("FM-Ni/Fe-BP/C(S)") == "extremo" and not rc.VALIDEZ.match("FF-Ni/Ne-SC/P(B)")

SECCIONES = [
    ("archivos", "Archivos", "", f"""
  <p>El código vive junto al modelo, y el cuaderno para probarlo, en esta carpeta. Ninguno necesita más que la biblioteca estándar de Python.</p>
  <div class="tabla-envoltura"><table>
    <thead><tr><th class="texto">Archivo</th><th class="texto">Carpeta</th><th class="texto">Qué hace</th></tr></thead>
    <tbody>
      <tr><td class="texto"><code>regex_configuraciones.py</code></td><td class="texto"><code>workflow/02 - Entendimiento del sistema/</code></td><td class="texto">Arma las dos regex, clasifica códigos y prueba la regex contra el modelo.</td></tr>
      <tr><td class="texto"><code>modelo_probabilidades.py</code></td><td class="texto"><code>workflow/02 - Entendimiento del sistema/</code></td><td class="texto">El modelo de las pestañas. Es la referencia contra la que se prueba la regex.</td></tr>
      <tr><td class="texto"><code>probar_regex.ipynb</code></td><td class="texto"><code>08 - Entendimientos/teorico/</code></td><td class="texto">Cuaderno de Jupyter para probar códigos a mano y ver las tablas.</td></tr>
      <tr><td class="texto"><code>_generar_pestanas.py</code>, <code>_fuente.html</code></td><td class="texto"><code>08 - Entendimientos/teorico/</code></td><td class="texto">El texto de todas las pestañas y el script que las arma, junto con <code>estilo.css</code> y esta página.</td></tr>
      <tr><td class="texto"><code>_generar_notebook.py</code></td><td class="texto"><code>08 - Entendimientos/teorico/</code></td><td class="texto">Escribe el cuaderno.</td></tr>
    </tbody>
  </table></div>
"""),
    ("formato", "Formato del código", "", f"""
  <p>La regex lee los códigos con la notación de los títulos, sin espacios ni partes extra. Ejemplo: <code>FM-{par('Ni', 'Ti')}-SC/P(B)</code>.</p>
  <dl class="formula">
    <dt>FM</dt><dd>Sexualidad: FF, MF, MM o FM.</dd>
    <dt>{par('Ni', 'Ti')}</dt><dd>Las dos Savior, la primera función a la izquierda.</dd>
    <dt>SC</dt><dd>Los dos primeros animales.</dd>
    <dt>/P</dt><dd>El tercer animal.</dd>
    <dt>(B)</dt><dd>El cuarto animal, entre paréntesis.</dd>
  </dl>
  <p>Los animales se escriben con su inicial: S (Sleep), P (Play), C (Consume) y B (Blast).</p>
"""),
    ("validez", "Reglas de validez", '<span class="etiqueta derivado">derivado</span>', f"""
  <p>Un código es válido si cumple las cinco reglas. Son las mismas de la pestaña <a href="{HREF['Reglas']}#validez">Reglas</a>.</p>
  <ol>
    <li><strong>Sexualidad.</strong> Una de las cuatro.</li>
    <li><strong>Pareja.</strong> Un Observer ({fn('Ni')}, {fn('Si')}, {fn('Ne')}, {fn('Se')}) y un Decider ({fn('Fi')}, {fn('Fe')}, {fn('Ti')}, {fn('Te')}), en cualquier orden. Las 32 parejas corresponden a los 16 tipos, dos por tipo.</li>
    <li><strong>Primer animal.</strong> Lo fija la orientación de las dos Savior (tabla de abajo).</li>
    <li><strong>Segundo animal.</strong> De la otra clase que el primero. Sleep y Play son una clase; Consume y Blast, la otra.</li>
    <li><strong>Tercero y cuarto.</strong> Los dos animales que quedan, en cualquier orden.</li>
  </ol>
  <div class="tabla-envoltura"><table>
    <thead><tr><th>Observer</th><th>Decider</th><th>Primer animal</th><th class="texto">Órdenes válidos</th></tr></thead>
    <tbody>
      <tr><td>Oi</td><td>Di</td><td>S</td><td class="texto notacion">SC/P(B), SC/B(P), SB/P(C), SB/C(P)</td></tr>
      <tr><td>Oe</td><td>De</td><td>P</td><td class="texto notacion">PC/S(B), PC/B(S), PB/S(C), PB/C(S)</td></tr>
      <tr><td>Oe</td><td>Di</td><td>C</td><td class="texto notacion">CS/P(B), CS/B(P), CP/S(B), CP/B(S)</td></tr>
      <tr><td>Oi</td><td>De</td><td>B</td><td class="texto notacion">BS/P(C), BS/C(P), BP/S(C), BP/C(S)</td></tr>
    </tbody>
  </table></div>
  <p>Así quedan 32 parejas × 4 sexualidades × 4 órdenes = 512 códigos válidos.</p>
"""),
    ("nivel", "Regla del nivel", '<span class="etiqueta derivado">derivado</span>', f"""
  <p>El modelo clasifica cada orden como central, medio o extremo según cuánto usa la función inferior en las posiciones 2 y 3 (pestaña <a href="{HREF['Uso de la inferior y niveles']}#uso">Uso de la inferior y niveles</a>). La regex no hace esa cuenta: usa una regla equivalente que solo mira posiciones.</p>
  <div class="bloque-destacado">
    <p><strong>Hay un animal que comparte con el Savior la letra de la primera función y no contiene la inferior. Su posición da el nivel: 2º es central, 3º es medio y 4º es extremo.</strong></p>
  </div>
  <p>Ese animal es el 1+3: el que forman la primera y la tercera función. Por eso el nivel también se lee como cuánto coinciden los tres primeros animales con las tres primeras funciones (pestaña <a href="{HREF['Reglas']}#top3">Reglas, Los tres Top 3</a>).</p>
  <p>Cuál es depende de si la primera función es Observer o Decider:</p>
  <div class="tabla-envoltura"><table>
    <thead><tr><th>Primera función</th><th class="texto">Comparte</th><th class="texto">Pares de animales</th></tr></thead>
    <tbody>
      <tr><td>Observer</td><td class="texto">la O</td><td class="texto notacion">S–B, P–C</td></tr>
      <tr><td>Decider</td><td class="texto">la D</td><td class="texto notacion">S–C, P–B</td></tr>
    </tbody>
  </table></div>
  <p><strong>Ejemplo.</strong> En <code>FM-{par('Ni', 'Ti')}-SC/P(B)</code> el Savior es S y la primera función es {fn('Ni')}, un Observer. El animal que marca el nivel es B, el que comparte la Oi. Está 4º, así que el orden es extremo.</p>
  <h3>Por qué es la misma regla</h3>
  <p>La inferior es la opuesta de la primera función, así que está en dos de los tres animales que siguen al Savior. El tercero es justamente el que comparte la letra de la primera función, y siempre es de la otra clase, así que puede ir 2º. Según dónde quede, el uso de la inferior es:</p>
  <div class="tabla-envoltura"><table>
    <thead><tr><th>Posición del animal</th><th>Uso de la inferior</th><th>d</th><th>Nivel</th></tr></thead>
    <tbody>
      <tr><td>2º</td><td class="num">0 + 0,5 = 0,5</td><td class="num">0</td><td><span class="n-central">central</span></td></tr>
      <tr><td>3º</td><td class="num">1 + 0 = 1</td><td class="num">1</td><td><span class="n-medio">medio</span></td></tr>
      <tr><td>4º</td><td class="num">1 + 0,5 = 1,5</td><td class="num">2</td><td><span class="n-extremo">extremo</span></td></tr>
    </tbody>
  </table></div>
  <p>Con d = 2 · (uso − 0,5), igual que en el modelo. Si el animal va 2º, el 3º y el 4º se pueden intercambiar; por eso cada pareja tiene dos órdenes centrales, uno medio y uno extremo.</p>
"""),
    ("regex", "Las dos regex", "", f"""
  <p>Las dos se arman en el script a partir de las tablas de arriba; no se escriben a mano. Aquí están en la forma de PCRE y JavaScript, que es la que acepta regex101. En Python los grupos con nombre se escriben <code style="white-space:nowrap">(?P&lt;nombre&gt;…)</code> y el resto es igual.</p>
  <h3>Validez</h3>
  <p>Cuatro ramas, una por animal Savior. Cada una une las parejas que dan ese Savior con sus cuatro órdenes válidos.</p>
  {bloque(RX_VALIDEZ, "regex")}
  <h3>Validez y nivel</h3>
  <p>Empieza con un lookahead, <code>(?=…)</code>, que exige la regex de validez. Después vienen tres grupos con nombre, <code>central</code>, <code>medio</code> y <code>extremo</code>. Cada uno busca el animal que marca el nivel en su posición, con una rama para la primera función Observer y otra para Decider. En un código válido participa exactamente uno de los tres grupos.</p>
  {bloque(RX_NIVEL, "regex")}
"""),
    ("api", "Qué hay en el script", "", """
  <dl class="api">
    <dt>PAREJA</dt><dd>Para cada animal Savior, las dos formas de pareja que lo dan (Observer primero o Decider primero), como fragmentos de regex.</dd>
    <dt>OTRA_CLASE</dt><dd>Los animales que pueden ir segundos después de cada Savior.</dd>
    <dt>GEMELO</dt><dd>El animal que marca el nivel, según el Savior y según si la primera función es Observer (<code>"obs"</code>) o Decider (<code>"dec"</code>).</dd>
    <dt>animales_validos(sav)</dt><dd>Los cuatro órdenes válidos que empiezan por <code>sav</code>, ya escapados para la regex.</dd>
    <dt>regex_validez()</dt><dd>Devuelve la regex de validez (sintaxis de Python).</dd>
    <dt>regex_nivel()</dt><dd>Devuelve la regex de validez y nivel (sintaxis de Python).</dd>
    <dt>para_js(rx)</dt><dd>Pasa una regex a la sintaxis de PCRE y JavaScript (<code style="white-space:nowrap">(?P&lt;</code> → <code style="white-space:nowrap">(?&lt;</code>).</dd>
    <dt>VALIDEZ, NIVEL</dt><dd>Las dos regex ya compiladas.</dd>
    <dt>clasificar(codigo)</dt><dd>Devuelve <code>"central"</code>, <code>"medio"</code>, <code>"extremo"</code> o <code>None</code> si el código no es válido.</dd>
    <dt>probar()</dt><dd>La prueba completa contra el modelo (<a href="#prueba">sección 8</a>). Devuelve <code>True</code> si no hay errores.</dd>
  </dl>
"""),
    ("uso", "Línea de comandos", "", f"""
  <p>Desde <code>workflow/02 - Entendimiento del sistema/</code>:</p>
  <h3>Imprimir las dos regex</h3>
  {bloque("python3 regex_configuraciones.py")}
  <h3>Clasificar códigos</h3>
  <p>Los códigos van entre comillas, porque el paréntesis tiene significado en la terminal.</p>
  {comando('python3 regex_configuraciones.py "FM-Ni/Ti-SC/P(B)" "FM-Si/Te-BS/C(P)" "FF-Ni/Ti-SP/C(B)"',
           "FM-Ni/Ti-SC/P(B): extremo\nFM-Si/Te-BS/C(P): central\nFF-Ni/Ti-SP/C(B): no válido")}
  <h3>Probar contra el modelo</h3>
  {comando("python3 regex_configuraciones.py --probar",
           "7685 códigos probados, 512 válidos según el modelo, 0 errores.\nVálidos por nivel: {'central': 256, 'medio': 128, 'extremo': 128}")}
  <p>Si hay errores, imprime cada código que falla y termina con código de salida 1.</p>
  <h3>Desde otro script</h3>
  {bloque(EJEMPLO_PY)}
"""),
    ("prueba", "Cómo se prueba", "", """
  <p><code>probar()</code> no compara la regex consigo misma: compara contra los niveles que calcula <code>modelo_probabilidades.py</code> con la regla del uso de la inferior. Para eso genera todos los códigos posibles con este formato:</p>
  <ul>
    <li>las 4 sexualidades y una inválida (<code>XX</code>);</li>
    <li>las 64 parejas de dos funciones cualesquiera, también las que no son válidas (dos Observers, dos Deciders o la misma función dos veces);</li>
    <li>los 24 órdenes de los cuatro animales.</li>
  </ul>
  <p>Son 5 × 64 × 24 = 7.680 códigos, más 5 con errores de formato (un espacio al final, minúsculas, sin barra ni paréntesis, guion en lugar de barra y el texto vacío). Para cada uno revisa dos cosas: que la regex de validez acepte exactamente los 512 códigos del modelo y que la de nivel dé el mismo nivel que el modelo.</p>
  <p>Resultado: 7.685 códigos, 0 errores. La forma de JavaScript se probó aparte con Node, sobre los mismos 7.680 códigos, y da lo mismo que Python.</p>
"""),
    ("cuaderno", "El cuaderno", "", """
  <p><code>probar_regex.ipynb</code> está en esta carpeta y busca los dos scripts subiendo desde donde se abre, así que funciona mientras siga dentro del proyecto. Tiene nueve partes:</p>
  <ol>
    <li><strong>Preparación.</strong> Importa los scripts.</li>
    <li><strong>Las dos regex</strong>, para copiar.</li>
    <li><strong>Tus códigos.</strong> Se edita la lista <code>codigos</code> y se vuelve a ejecutar la celda. Cada código sale con tres respuestas que tienen que coincidir: la de la regex, la regla explicada paso a paso (que dice qué regla falla si el código no es válido) y la del modelo.</li>
    <li><strong>Una pareja.</strong> Con <code>pareja = "Ni/Ti"</code> muestra sus cuatro órdenes con el nivel, el uso de la inferior y la probabilidad.</li>
    <li><strong>Los tres Top 3.</strong> Para cada código muestra los rankings de funciones, modalidades y animales con lo que queda afuera, cuántas veces aparece cada función en los tres primeros animales, el doblemente activado, las monedas I/E e Info/Energy y el lugar del 1+3. Compara la regla de las modalidades con la tabla de OPS.</li>
    <li><strong>El sistema como autómata.</strong> Construye el autómata mínimo que lee el código pieza por pieza: 23 estados para la validez y 49 con el nivel, más uno de rechazo. Después de la 1ª función los estados son los cuatro grupos; después de la 2ª, el animal Savior (validez) o grupo × forma (nivel), y la sexualidad se lee y se olvida. Lo prueba contra la regex en los 7.680 códigos y lo dibuja. Con pesos, el producto de las flechas reproduce las probabilidades del modelo.</li>
    <li><strong>Las 32 parejas</strong>, por grupo en el orden IxxP, ExxP, IxxJ, ExxJ, con sus órdenes centrales, el medio y el extremo.</li>
    <li><strong>Prueba completa</strong> contra el modelo.</li>
    <li><strong>regex101.</strong> Cómo pegar la regex (flag <code>m</code>, sabor PCRE2 o ECMAScript) y la lista de códigos para probarla allí.</li>
  </ol>
  <p>Para abrirlo hace falta un kernel de Jupyter. Con uv, desde esta carpeta:</p>
  <pre><code>uv run --with jupyter jupyter lab probar_regex.ipynb</code></pre>
  <p>También se abre en VS Code con la extensión de Jupyter, que ofrece instalar <code>ipykernel</code> al elegir el intérprete.</p>
"""),
    ("limites", "Límites", '<span class="etiqueta abierto">abierto</span>', f"""
  <ul>
    <li><strong>Hereda la hipótesis.</strong> La regex valida la sintaxis del sistema, pero el nivel sale de la regla del uso de la inferior, que es una hipótesis del modelo (pestaña <a href="{HREF['Límites']}">Límites</a>). Si esa regla cambia, hay que cambiar <code>GEMELO</code> o la regla, y volver a correr la prueba.</li>
    <li><strong>No da el grupo.</strong> La regex dice validez y nivel, no si el código es IxxP, ExxP, IxxJ o ExxJ, ni si la pareja es estándar o jumper. El cuaderno lo calcula aparte con el modelo.</li>
    <li><strong>Solo esta notación.</strong> No acepta espacios, minúsculas ni otras partes del tipo completo, como el sexual o el social.</li>
    <li><strong>Es larga.</strong> La regex de nivel es difícil de leer. La versión legible es el script, que la arma desde tablas cortas.</li>
  </ul>
"""),
]

indice = "\n".join(f'      <li><a href="#{sid}">{titulo}</a></li>' for sid, titulo, _, _ in SECCIONES)
cuerpo = "\n\n".join(
    f'<section id="{sid}">\n  <h2><span class="num">{i}</span>{titulo}{" " + etq if etq else ""}</h2>{texto.rstrip()}\n</section>'
    for i, (sid, titulo, etq, texto) in enumerate(SECCIONES, 1))

pagina = f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Regex de configuraciones · Modelo de configuraciones OPS</title>
<link rel="stylesheet" href="estilo.css">
</head>
<body>
<div class="hoja">

{barra}

<header class="portada col">
  <div class="arriba">
    <p class="sobretitulo">Modelo de configuraciones OPS · Código</p>
  </div>
  <h1>Regex de configuraciones</h1>
  <p class="lema">Una regex que dice si un código como <code>FM-{par('Ni', 'Ti')}-SC/P(B)</code> existe y en qué nivel cae, armada desde la lógica del modelo y probada contra él. Documentación de <code>regex_configuraciones.py</code> y del cuaderno <code>probar_regex.ipynb</code>.</p>
  <dl class="ficha">
    <div>
      <dt>Códigos válidos</dt>
      <dd>512: 256 centrales, 128 medios y 128 extremos</dd>
    </div>
    <div>
      <dt>Probados</dt>
      <dd>7.685 contra el modelo, 0 errores</dd>
    </div>
    <div>
      <dt>Sabores</dt>
      <dd>Python, PCRE y JavaScript</dd>
    </div>
    <div>
      <dt>Dependencias</dt>
      <dd>ninguna fuera de la biblioteca estándar</dd>
    </div>
  </dl>
  <nav class="indice" aria-label="Índice">
    <ol>
{indice}
    </ol>
  </nav>
</header>

<main>

{cuerpo}

<div class="col">
<nav class="paso" aria-label="Pestaña anterior y siguiente">
  <a class="anterior" href="{ANTERIOR[0]}">← {ANTERIOR[1]}</a>
</nav>
</div>

</main>

<footer class="col">
  <p>Código: <code>workflow/02 - Entendimiento del sistema/regex_configuraciones.py</code>. Estilo según la Pauta de html por función 1.7, en una hoja común (<code>estilo.css</code>): excepción a la regla de archivo autocontenido. Documento de trabajo, no publicado.</p>
</footer>

</div>
</body>
</html>
"""
salida = TEORICO / ARCHIVO
salida.write_text(pagina, encoding="utf-8")
print("escrito", salida.name, len(pagina))
