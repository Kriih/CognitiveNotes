"""Genera las pestañas de teorico/ con el estilo de la Pauta de html por función.

El texto de todas las pestañas está en _fuente.html, una sección por <section id>. Este script
las reparte en páginas, escribe estilo.css y al final corre _generar_python.py, que escribe la
pestaña Python. El cuaderno se genera aparte con _generar_notebook.py.

Uso, desde esta carpeta: python3 -I _generar_pestanas.py
"""
import re
import subprocess
import sys
import unicodedata
from pathlib import Path
from urllib.parse import quote

DIR = Path(__file__).resolve().parent
src = (DIR / "_fuente.html").read_text(encoding="utf-8")

PAGINAS = [
    ("00 - Inicio.html", "Inicio", "Modelo de configuraciones OPS", ["breve", "datos", "glosario"], None),
    ("01 - Necesidades humanas.html", "Necesidades humanas", None, ["necesidades"],
     "Observer o Decider, Di o De, Oi u Oe: las tres monedas que fijan la pareja de Savior y, con ella, el primer animal."),
    ("02 - Reglas.html", "Reglas", "Reglas del sistema", ["lectura", "validez", "top3"],
     "Cómo se lee una configuración, qué órdenes de animales son válidos y cómo se cruzan los Top 3 de funciones, modalidades y animales."),
    ("03 - Sexualidad y modalidades.html", "Sexualidad y modalidades", None, ["modalidades"],
     "Funciones masculinas y femeninas, las cuatro sexualidades y el orden de Tester, Visual, Audio y Kinesthetic."),
    ("04 - Uso de la inferior y niveles.html", "Uso de la inferior y niveles", "Uso de la inferior y niveles",
     ["uso", "normal", "grupos", "tipo", "prob", "hardware"],
     "La hipótesis del modelo: cómo se mide el uso de la inferior, la curva que da el peso de cada nivel, "
     "qué orden cae en cada nivel según el grupo, la tabla de las 512 configuraciones y una analogía para leerla."),
    ("05 - Observaciones por orden.html", "Observaciones por orden", None, ["observaciones"],
     "Cómo se manifiesta cada uno de los ocho órdenes de cada grupo, con los casos de referencia."),
    ("06 - Mismo orden en dos grupos.html", "Mismo orden, dos grupos", None, ["cruces"],
     "Cada código de animales en los dos grupos donde aparece, y qué cambia de uno a otro."),
    ("07 - Limites.html", "Límites", None, ["limites"],
     "Los supuestos del modelo, las preguntas abiertas y qué leer después."),
]
# Pestañas que viven aparte de _fuente.html (escritas a mano o por _generar_python.py) pero van en la barra.
APARTE = [
    ("comentarios.html", "Comentarios", None, None,
     "Qué describe el sistema, cómo valorarlo sin perder criterio científico, qué implicaría y qué pesa más en la jerarquía 90/10."),
    ("tidal-waves.html", "Tidal waves", None, None,
     "Cómo el tipo 1/512 funciona como mapa de vulnerabilidad, las once monedas en orden y su lectura combinada."),
    ("tablas.html", "Tablas", None, None,
     "Bloques visuales de las cuatro sexualidades y modalidades, y la pila de funciones con colores de los dieciséis tipos."),
    ("anexos.html", "Anexos", None, None,
     "Ilustraciones conceptuales de los cuatro animales (Consume, Sleep, Blast y Play) según su dirección de energía y fórmula OPS."),
    ("08 - Regex de configuraciones.html", "Python", None, None,
     "La regex que dice si un código existe y en qué nivel cae, el script que la arma y el cuaderno para probarla."),
]
TODAS = PAGINAS + APARTE
# Grupos del panel de pestañas: la página con la que empieza cada uno. Inicio va sin grupo.
# Fundamentos sale de OPS sin supuestos; Modelo es la hipótesis; Casos, su aplicación.
GRUPOS_PANEL = {
    "01 - Necesidades humanas.html": "Fundamentos",
    "04 - Uso de la inferior y niveles.html": "Modelo",
    "05 - Observaciones por orden.html": "Casos",
    "07 - Limites.html": "Cierre",
    "08 - Regex de configuraciones.html": "Código",
}
# Sección -> número de página, para los enlaces entre pestañas.
PAGINA_DE = {sid: i for i, p in enumerate(PAGINAS) for sid in p[3]}

FICHA_INICIO = [
    ("Configuraciones", "512: 32 parejas de Savior, 4 sexualidades y 4 órdenes por pareja"),
    ("Niveles de orden", "central, medio y extremo"),
    ("Amplitud de la curva", "σ = 1,5"),
    ("Muestra", "424 títulos, solo como referencia"),
]
SUBTITULO = ("Cuán probable es cada configuración, inferido de la lógica del sistema. "
             "La muestra del canal solo sirve de referencia. Notas de Claude, 14 de noviembre de 2026.")
PIE = ("Modelo: <code>workflow/02 - Entendimiento del sistema/modelo_probabilidades.py</code>, "
       "que calcula todas las cifras de estas páginas. Estilo según la Pauta de html por función 1.7, "
       "en una hoja común (<code>estilo.css</code>): excepción a la regla de archivo autocontenido. "
       "Documento de trabajo, no publicado.")


def url(nombre, ancla=""):
    return quote(nombre) + (f"#{ancla}" if ancla else "")


def enlace(i, texto=None, ancla=""):
    return f'<a href="{url(TODAS[i][0], ancla)}">{texto or TODAS[i][1]}</a>'


def href_sec(m):
    """href="@sid" en la fuente -> archivo (y ancla) de la pestaña que tiene esa sección."""
    sid = m.group(1)
    if sid == "python":
        return f'href="{url(TODAS[-1][0])}"'
    i = PAGINA_DE[sid]
    return f'href="{url(PAGINAS[i][0], sid if len(PAGINAS[i][3]) > 1 else "")}"'


def slug(texto):
    t = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def sin_etiquetas(html):
    return re.sub(r"<[^>]+>", "", html).strip()


# --- Colores (pauta, criterio visual 3) --------------------------------------
CLARO = dict(fondo="#f8f1de", texto="#3d2e1e", tenue="#6b5a46", linea="#dcc9a6", panel="#efe4c8",
             acento="#6b4c9a", te="#0a64b2", ti="#3d4f8f", fe="#be241f", fi="#a23b63",
             se="#227637", si="#2b6e4f", ne="#8c6802", ni="#8a5a00", rotulo="Tema oscuro", esquema="light")
OSCURO = dict(fondo="#16171a", texto="#e6e4df", tenue="#a3a6ad", linea="#34363c", panel="#1f2125",
              acento="#b9a2e6", te="#67b0f9", ti="#9fb0ee", fe="#fb8274", fi="#ee92b3",
              se="#73d484", si="#7fd1a6", ne="#f5ba26", ni="#e3b560", rotulo="Tema claro", esquema="dark")


def tema(t, sangria="    "):
    s = sangria
    return (f'{s}color-scheme: {t["esquema"]};\n{s}--rotulo-tema: "{t["rotulo"]}";\n'
            f'{s}--fondo: {t["fondo"]}; --texto: {t["texto"]}; --tenue: {t["tenue"]};\n'
            f'{s}--linea: {t["linea"]}; --panel: {t["panel"]}; --acento: {t["acento"]};\n'
            f'{s}--c-te: {t["te"]}; --c-ti: {t["ti"]}; --c-fe: {t["fe"]}; --c-fi: {t["fi"]};\n'
            f'{s}--c-se: {t["se"]}; --c-si: {t["si"]}; --c-ne: {t["ne"]}; --c-ni: {t["ni"]};\n')


SANS = 'system-ui, -apple-system, "Segoe UI", "Helvetica Neue", Arial, sans-serif'
CSS = f"""  :root {{
{tema(CLARO)}    --tinte: color-mix(in srgb, var(--acento) 8%, var(--fondo));
    /* Niveles de orden: una escala del acento, de más probable a menos */
    --n1: var(--acento);
    --n2: color-mix(in srgb, var(--acento) 58%, var(--fondo));
    --n3: color-mix(in srgb, var(--acento) 30%, var(--fondo));
    --serif: Charter, "Bitstream Charter", "Charis SIL", Georgia, serif;
    --sans: {SANS};
    --mono: ui-monospace, Menlo, Consolas, monospace;
    --medida: 78ch;
    --medida-ancha: 62rem;
  }}
  /* El tema sigue al sistema; el botón de la cabecera lo invierte. */
  @media (prefers-color-scheme: dark) {{
    :root {{
{tema(OSCURO, "      ")}    }}
    :root:has(#tema:checked) {{
{tema(CLARO, "      ")}    }}
  }}
  @media (prefers-color-scheme: light) {{
    :root:has(#tema:checked) {{
{tema(OSCURO, "      ")}    }}
  }}

  * {{ box-sizing: border-box; }}
  html {{ -webkit-text-size-adjust: 100%; scroll-behavior: smooth; }}
  body {{
    margin: 0;
    background: var(--fondo);
    color: var(--texto);
    font-family: var(--serif);
    font-size: clamp(1.0625rem, 1rem + 0.3vw, 1.1875rem);
    line-height: 1.65;
  }}
  .hoja {{ padding: 0 1.25rem 5rem; }}
  .col {{ max-width: var(--medida); margin-inline: auto; }}
  p {{ margin: 0 0 1.1em; }}
  ul, ol {{ margin: 0 0 1.1em; padding-left: 1.3rem; }}
  li {{ margin-bottom: 0.4em; }}
  a {{ color: var(--acento); text-decoration-color: var(--linea); text-underline-offset: 2px; }}
  a:hover {{ text-decoration-color: var(--acento); }}
  code, .notacion {{ font-family: var(--mono); font-size: 0.86em; }}
  small {{ font-size: 0.82em; }}

  /* Funciones: sans, sin corte y con el color de cada una */
  .fn {{ font-family: var(--sans); font-size: 0.88em; font-weight: 600; white-space: nowrap; letter-spacing: 0.01em; }}
  .notacion .fn, code .fn {{ font-family: inherit; font-size: inherit; font-weight: inherit; letter-spacing: 0; }}

  /* Rótulos */
  .rotulo {{
    font-family: var(--sans); font-size: 0.72rem; font-weight: 700; letter-spacing: 0.09em;
    text-transform: uppercase; color: var(--acento); margin: 0 0 0.5rem;
  }}

  /* ---------- Pestañas ---------- */
  header.barra {{
    position: sticky; top: 0; z-index: 10;
    margin: 0 -1.25rem; padding: 0 1.25rem;
    background: var(--fondo); border-bottom: 1px solid var(--linea);
  }}
  nav.pestanas {{
    max-width: var(--medida-ancha); margin-inline: auto;
    display: flex; gap: 0.2rem; overflow-x: auto; white-space: nowrap; scrollbar-width: none;
    font-family: var(--sans); font-size: 0.86rem;
  }}
  nav.pestanas::-webkit-scrollbar {{ display: none; }}
  nav.pestanas a {{
    color: var(--tenue); text-decoration: none;
    padding: 0.8rem 0.6rem 0.7rem; border-bottom: 2px solid transparent;
  }}
  nav.pestanas a:hover {{ color: var(--texto); }}
  nav.pestanas a[aria-current="page"] {{ color: var(--acento); border-bottom-color: var(--acento); font-weight: 700; }}
  .barra .sitio, nav.pestanas .grupo {{ display: none; }}
  /* Botón de tema: en la barra de arriba va a la derecha; en el panel, al pie */
  header.barra {{ display: flex; align-items: center; gap: 0.75rem; }}
  header.barra nav.pestanas {{ flex: 1 1 auto; min-width: 0; }}
  .barra .tema-boton {{ order: 2; }}

  /* Panel a la izquierda en pantallas anchas */
  @media (min-width: 64rem) {{
    :root {{ --ancho-panel: 14rem; }}
    .hoja {{ padding-left: calc(var(--ancho-panel) + 1.25rem); }}
    header.barra {{
      position: fixed; top: 0; bottom: 0; left: 0; width: var(--ancho-panel);
      margin: 0; padding: 1.6rem 0.9rem 2rem; overflow-y: auto;
      border-bottom: 0; border-right: 1px solid var(--linea);
    }}
    .barra .sitio {{
      display: block; margin: 0 0.6rem 1.2rem; text-decoration: none;
      font-family: var(--sans); font-size: 0.72rem; font-weight: 700; letter-spacing: 0.09em;
      text-transform: uppercase; color: var(--tenue); line-height: 1.4;
    }}
    .barra .sitio:hover {{ color: var(--acento); }}
    header.barra {{ flex-direction: column; align-items: stretch; gap: 0; }}
    header.barra nav.pestanas {{ flex: 0 0 auto; margin-bottom: 1.6rem; }}
    .barra .tema-boton {{ align-self: flex-start; margin: auto 0.6rem 0; }}
    nav.pestanas {{ flex-direction: column; gap: 0.1rem; overflow: visible; white-space: normal; max-width: none; }}
    nav.pestanas .grupo {{
      display: block; margin: 1.1rem 0.6rem 0.3rem;
      font-size: 0.68rem; font-weight: 700; letter-spacing: 0.09em; text-transform: uppercase; color: var(--tenue);
    }}
    nav.pestanas .grupo:first-child {{ margin-top: 0; }}
    nav.pestanas a {{
      padding: 0.42rem 0.6rem; line-height: 1.3; border-bottom: 0;
      border-left: 2px solid transparent; border-radius: 0 4px 4px 0;
    }}
    nav.pestanas a[aria-current="page"] {{ border-left-color: var(--acento); background: var(--tinte); }}
  }}

  /* ---------- Cabecera ---------- */
  .portada {{ padding: 3.6rem 0 1rem; }}
  .arriba {{ display: flex; justify-content: space-between; align-items: center; gap: 1rem; margin: 0 0 1rem; }}
  .sobretitulo {{
    font-family: var(--sans); font-size: 0.78rem; letter-spacing: 0.12em;
    text-transform: uppercase; color: var(--tenue); margin: 0;
  }}
  h1 {{
    font-family: var(--serif); font-weight: normal;
    font-size: clamp(2.1rem, 1.5rem + 3vw, 3.1rem); line-height: 1.12;
    margin: 0 0 1.6rem; text-wrap: balance;
  }}
  .etiquetas {{ margin: -0.6rem 0 1.8rem; }}
  .etiquetas .etiqueta:first-child {{ margin-left: 0; }}
  .lema {{ color: var(--tenue); margin: 0 0 2rem; }}

  .ficha {{
    display: grid; grid-template-columns: 1fr 1fr; gap: 1.1rem 2rem;
    margin: 0 0 2.2rem; padding: 1.3rem 0;
    border-top: 1px solid var(--linea); border-bottom: 1px solid var(--linea);
    font-family: var(--sans);
  }}
  .ficha dt {{
    font-size: 0.72rem; font-weight: 700; letter-spacing: 0.09em; text-transform: uppercase;
    color: var(--tenue); margin-bottom: 0.2rem;
  }}
  .ficha dd {{ margin: 0; font-size: 0.98rem; line-height: 1.4; }}

  .indice {{ font-family: var(--sans); font-size: 0.92rem; }}
  .indice ol {{ margin: 0; padding: 0; list-style: none; counter-reset: sec; }}
  .indice li {{ counter-increment: sec; border-top: 1px solid var(--linea); margin: 0; }}
  .indice li:last-child {{ border-bottom: 1px solid var(--linea); }}
  .indice a {{ display: flex; gap: 0.9rem; padding: 0.55rem 0; text-decoration: none; color: var(--texto); }}
  .indice a::before {{ content: counter(sec); color: var(--acento); font-weight: 700; min-width: 1ch; }}
  .indice a:hover, .indice a:focus-visible {{ color: var(--acento); }}

  /* ---------- Secciones ---------- */
  /* La sección es la columna; el ancho en ch se mide con la letra del cuerpo */
  section {{ padding-top: 3.6rem; scroll-margin-top: 2.5rem; max-width: var(--medida); margin-inline: auto; }}
  /* Páginas de una sola sección: el título ya está en la portada */
  main > section:first-child:not(:has(> h2)) {{ padding-top: 0.6rem; }}
  h2 {{
    font-family: var(--sans); font-size: clamp(1.35rem, 1.2rem + 0.7vw, 1.65rem);
    line-height: 1.25; font-weight: 700; margin-top: 0; margin-bottom: 1.5rem;
    padding-top: 1.4rem; border-top: 2px solid var(--texto); text-wrap: balance;
  }}
  h2 .num {{ display: block; font-size: 0.78rem; letter-spacing: 0.12em; color: var(--acento); margin-bottom: 0.35rem; }}
  h3 {{ font-family: var(--sans); font-size: 1.08rem; line-height: 1.3; font-weight: 700; margin-top: 2.4rem; margin-bottom: 0.8rem; scroll-margin-top: 3.5rem; }}
  section > h3:first-child {{ margin-top: 0; }}
  h4, h5 {{ font-family: var(--sans); }}

  /* Etiquetas de estado de cada sección */
  .etiqueta {{
    display: inline-block; vertical-align: middle; margin-left: 0.45rem;
    font-family: var(--sans); font-size: 0.64rem; font-weight: 700; letter-spacing: 0.08em;
    text-transform: uppercase; line-height: 1.5; padding: 0.1rem 0.45rem;
    border: 1px solid var(--linea); border-radius: 3px; color: var(--tenue);
  }}
  .etiqueta.referencia {{ color: var(--tenue); border-color: var(--tenue); }}
  .etiqueta.derivado {{ color: var(--texto); border-color: var(--texto); }}
  .etiqueta.hipotesis {{ color: var(--acento); border-color: var(--acento); }}
  .etiqueta.abierto {{ color: var(--acento); border-color: var(--acento); border-style: dashed; }}
  dl.leyenda {{ display: grid; grid-template-columns: max-content 1fr; gap: 0.5rem 0.9rem; margin: 0 0 1rem; }}
  dl.leyenda dt .etiqueta {{ margin-left: 0; }}
  dl.leyenda dd {{ margin: 0; }}

  /* Bloque destacado */
  .bloque-destacado {{ margin: 1.8rem auto; padding: 1.2rem 1.4rem 0.3rem; border-left: 3px solid var(--acento); background: var(--tinte); }}

  /* Notación (Reglas) */
  dl.formula {{
    display: grid; grid-template-columns: max-content 1fr; gap: 0.5rem 1.2rem;
    margin: 1.2rem auto 1.6rem; padding: 1.1rem 1.4rem;
    background: var(--panel); border: 1px solid var(--linea); border-radius: 6px;
  }}
  dl.formula dt {{ font-family: var(--mono); font-size: 0.92rem; color: var(--acento); padding-top: 0.15rem; }}
  dl.formula dd {{ margin: 0; }}

  /* Tablas */
  .tabla-envoltura {{ overflow-x: auto; margin: 1.2rem auto 1.6rem; }}
  table {{ border-collapse: collapse; width: 100%; font-family: var(--sans); font-size: 0.92rem; line-height: 1.45; }}
  th, td {{ padding: 0.55rem 0.6rem; border-bottom: 1px solid var(--linea); text-align: right; vertical-align: top; }}
  th {{ font-size: 0.7rem; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; color: var(--tenue); }}
  th:first-child, td:first-child {{ text-align: left; }}
  td.texto, th.texto {{ text-align: left; }}
  td.num {{ white-space: nowrap; font-variant-numeric: tabular-nums; }}
  td.notacion {{ font-size: 0.84rem; }}
  th small {{ font-weight: 400; letter-spacing: 0; text-transform: none; }}

  /* Tabla del modelo */
  table.mapa-calor {{ table-layout: fixed; }}
  table.mapa-calor th, table.mapa-calor td {{ text-align: center; vertical-align: middle; }}
  table.mapa-calor th {{ border-bottom: none; }}
  table.mapa-calor tbody th {{ text-align: left; color: var(--texto); font-size: 0.8rem; }}
  table.mapa-calor td {{
    font-size: 1.05rem; font-variant-numeric: tabular-nums; padding: 0.9rem 0.3rem;
    border: 3px solid var(--fondo);
    background: color-mix(in srgb, var(--acento) calc(var(--p) * 42%), var(--fondo));
  }}
  table.mapa-calor td.marcada {{ outline: 2px solid var(--texto); outline-offset: -5px; }}
  .nota {{ font-family: var(--sans); font-size: 0.82rem; color: var(--tenue); }}

  /* Figura de reparto (Curva y niveles) */
  .figura {{ margin: 1.6rem auto 2rem; }}
  .figura figcaption {{ font-family: var(--sans); font-size: 0.82rem; color: var(--tenue); margin-top: 0.5rem; }}
  /* Sexualidades y modalidades con los colores de OPS; cada modalidad lleva el de su sexualidad */
  :root {{ --s-ff: #c27ba0; --s-fm: #a64d79; --s-mf: #674ea7; --s-mm: #351c75; }}
  .sx {{ display: inline-block; font-family: var(--sans); font-size: 0.78em; font-weight: 700; line-height: 1.4;
    padding: 0.05em 0.45em; border-radius: 3px; color: #fff; }}
  .sx-ff, td.m-ff {{ background: var(--s-ff); color: #1d1018; }}
  .sx-fm, td.m-fm {{ background: var(--s-fm); color: #fff; }}
  .sx-mf, td.m-mf {{ background: var(--s-mf); color: #fff; }}
  .sx-mm, td.m-mm {{ background: var(--s-mm); color: #fff; }}
  td.m-ff, td.m-fm, td.m-mf, td.m-mm {{ font-family: var(--sans); font-weight: 700; border-bottom-color: var(--fondo); }}
  .modalidades-ops {{ display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 1rem;
    max-width: 36rem; margin: 1.4rem auto 0.6rem; font-family: var(--sans); text-align: center; }}
  .modalidades-ops p {{ margin: 0 0 0.45rem; }}
  .modalidades-ops .cab {{ font-weight: 700; font-size: 1.05rem; color: var(--texto); margin-bottom: 0.3rem; }}
  .modalidades-ops .par {{ display: block; padding: 0.3rem; border-radius: 3px; font-weight: 700; font-size: 0.9rem; line-height: 1.45; }}
  @media (max-width: 30rem) {{ .modalidades-ops {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }} }}
  table.tabla-sexualidades {{ min-width: 38rem; }}
  th .sx {{ font-size: 0.8rem; letter-spacing: 0.02em; }}
  table.letras-sexuales th:not(.texto) {{ text-align: center; }}
  table.letras-sexuales td {{ text-align: center; }}
  table.letras-sexuales td.texto {{ text-align: left; }}
  table.letras-sexuales tr.moneda td {{ background: var(--tinte); font-weight: 700; }}
  /* Diagrama de Mismo orden, dos grupos: grupos como vértices, animales Savior como aristas */
  .diagrama-cruces svg {{ display: block; width: 100%; max-width: 32rem; height: auto; margin-inline: auto; font-family: var(--sans); }}
  .diagrama-cruces .arista {{ stroke: var(--texto); stroke-width: 2.5; stroke-linecap: round; }}
  .diagrama-cruces .arista.jumper {{ stroke-dasharray: 2 7; }}
  .diagrama-cruces .diagonal {{ stroke: var(--tenue); stroke-width: 1.25; stroke-opacity: 0.6; }}
  .diagrama-cruces .diagonal-texto {{ fill: var(--tenue); font-size: 12px; font-style: italic; }}
  .diagrama-cruces .nodo {{ fill: var(--fondo); stroke: var(--texto); stroke-width: 2.5; }}
  .diagrama-cruces .nombre-grupo {{ fill: var(--texto); font-size: 17px; font-weight: 700; }}
  .diagrama-cruces .animal {{ fill: var(--acento); font-size: 16px; font-weight: 700; }}
  .diagrama-cruces .detalle {{ fill: var(--tenue); font-size: 12.5px; }}
  .diagrama-cruces a:hover .animal, .diagrama-cruces a:focus-visible .animal {{ text-decoration: underline; }}
  .diagrama-cruces figcaption {{ max-width: var(--medida); margin-inline: auto; }}
  @media (max-width: 40rem) {{
    .diagrama-cruces .nombre-grupo {{ font-size: 21px; }}
    .diagrama-cruces .animal {{ font-size: 20px; }}
    .diagrama-cruces .detalle {{ font-size: 16px; }}
    .diagrama-cruces .diagonal-texto {{ font-size: 15px; }}
  }}
  .reparto {{ display: flex; gap: 3px; height: 2.8rem; font-family: var(--sans); font-size: 0.86rem; }}
  .reparto .seg {{
    display: flex; align-items: center; justify-content: center; min-width: 0;
    font-weight: 700; white-space: nowrap; overflow: hidden; border-radius: 2px;
  }}
  .seg.n1 {{ background: var(--n1); color: var(--fondo); }}
  .seg.n2 {{ background: var(--n2); color: var(--texto); }}
  .seg.n3 {{ background: var(--n3); color: var(--texto); }}
  .reparto-etiquetas {{ display: flex; gap: 3px; margin-top: 0.35rem; text-align: center; font-family: var(--sans); font-size: 0.8rem; color: var(--tenue); }}
  .reparto-etiquetas span {{ min-width: 0; }}

  /* Nivel con su marca de color */
  .n-central, .n-medio, .n-extremo {{ white-space: nowrap; }}
  .n-central::before, .n-medio::before, .n-extremo::before {{
    content: ""; display: inline-block; width: 0.62em; height: 0.62em; border-radius: 2px;
    margin-right: 0.35em; vertical-align: 0.02em;
  }}
  .n-central::before {{ background: var(--n1); }}
  .n-medio::before {{ background: var(--n2); }}
  .n-extremo::before {{ background: var(--n3); border: 1px solid var(--n2); }}

  /* Observaciones: un bloque por orden */
  .orden {{ padding: 1.2rem 0 0.6rem; border-top: 1px solid var(--linea); }}
  h3 + .orden {{ border-top: none; padding-top: 0.2rem; }}
  .orden h4 {{ font-size: 1rem; font-weight: 700; margin: 0 0 0.6rem; color: var(--acento); }}
  .orden h4 .nivel {{ color: var(--tenue); font-weight: 400; }}
  .orden dl {{ display: grid; grid-template-columns: 8.5rem 1fr; gap: 0.35rem 1rem; margin: 0; }}
  .orden dt {{
    font-family: var(--sans); font-size: 0.7rem; font-weight: 700; letter-spacing: 0.08em;
    text-transform: uppercase; color: var(--tenue); padding-top: 0.32rem;
  }}
  .orden dd {{ margin: 0; }}
  .tension {{ color: var(--acento); font-weight: 600; }}

  /* Mismo orden, dos grupos: tarjetas como las ramas de la pauta */
  .cruce {{
    position: relative; left: 50%; transform: translateX(-50%);
    width: min(var(--medida-ancha), calc(100vw - var(--ancho-panel, 0px) - 2.5rem));
    margin: 1.5rem 0; border: 1px solid var(--linea); border-radius: 6px; overflow: hidden;
  }}
  .cruce h4 {{
    margin: 0; padding: 0.9rem 1.5rem; background: var(--panel); border-bottom: 1px solid var(--linea);
    font-size: 1.15rem; font-weight: 700; font-family: var(--mono);
  }}
  .cruce h4 .nivel {{ font-family: var(--sans); font-size: 0.8rem; font-weight: 400; color: var(--tenue); }}
  .lados {{ display: grid; grid-template-columns: 1fr 1fr; }}
  .lado {{ padding: 1.1rem 1.5rem 0.4rem; }}
  .lado + .lado {{ border-left: 1px solid var(--linea); }}
  .lado h5 {{ font-size: 0.95rem; font-weight: 700; margin: 0 0 0.3rem; }}
  .lado p {{ margin: 0 0 0.7rem; }}
  .secuencia {{ font-family: var(--mono); font-size: 0.82rem; color: var(--tenue); }}
  .cambia {{ margin: 0; padding: 1rem 1.5rem 1.1rem; border-top: 1px solid var(--linea); background: var(--tinte); }}

  /* Inicio: lista de pestañas */
  dl.contenido {{ margin: 0 0 1rem; }}
  dl.contenido dt {{ font-family: var(--sans); font-size: 1rem; font-weight: 700; margin-top: 1rem; }}
  dl.contenido dt a {{ text-decoration: none; }}
  dl.contenido dd {{ margin: 0.15rem 0 0; }}

  /* Anterior y siguiente */
  nav.paso {{
    margin: 3.6rem 0 0; padding-top: 1.2rem; border-top: 1px solid var(--linea);
    display: flex; justify-content: space-between; gap: 1rem; font-family: var(--sans); font-size: 0.92rem;
  }}
  nav.paso a {{ text-decoration: none; }}
  nav.paso .siguiente {{ margin-left: auto; text-align: right; }}

  /* Color de cada función (va al final para ganar a los colores genéricos) */
  .te {{ color: var(--c-te); }} .ti {{ color: var(--c-ti); }} .fe {{ color: var(--c-fe); }} .fi {{ color: var(--c-fi); }}
  .se {{ color: var(--c-se); }} .si {{ color: var(--c-si); }} .ne {{ color: var(--c-ne); }} .ni {{ color: var(--c-ni); }}

  footer {{ margin-top: 3rem; padding-top: 1.2rem; border-top: 1px solid var(--linea); }}
  footer p {{ font-family: var(--sans); font-size: 0.8rem; color: var(--tenue); }}

  /* ---------- Botón de tema (sin JavaScript: casilla oculta + :has) ---------- */
  .tema-casilla {{ position: absolute; width: 1px; height: 1px; opacity: 0; pointer-events: none; }}
  .tema-boton {{
    flex: none; font-family: var(--sans); font-size: 0.78rem; line-height: 1; color: var(--tenue);
    border: 1px solid var(--linea); border-radius: 999px; padding: 0.45rem 0.85rem;
    cursor: pointer; user-select: none;
  }}
  .tema-boton::after {{ content: var(--rotulo-tema); }}
  .tema-boton:hover {{ color: var(--texto); border-color: var(--tenue); }}
  .tema-casilla:focus-visible + .tema-boton {{ outline: 2px solid var(--acento); outline-offset: 2px; }}

  /* ---------- Adaptación ---------- */
  @media (max-width: 45rem) {{
    .portada {{ padding-top: 2.4rem; }}
    .ficha, .lados {{ grid-template-columns: 1fr; }}
    .lado + .lado {{ border-left: none; border-top: 1px solid var(--linea); }}
    .orden dl {{ display: block; }}
    .orden dt {{ margin-top: 0.6rem; padding-top: 0; }}
    .reparto, .reparto-etiquetas {{ font-size: 0.74rem; }}
  }}

  /* ---------- Impresión ---------- */
  @page {{ size: A4; margin: 2.2cm; }}
  @media print {{
    :root, :root:has(#tema:checked) {{
{tema(CLARO, "      ")}      --fondo: #fff; --texto: #000; --tenue: #444; --linea: #bbb; --panel: #fff; --tinte: #fff;
    }}
    body {{ font-size: 10.5pt; line-height: 1.5; }}
    .hoja {{ padding: 0; }}
    header.barra, nav.paso, .indice, .tema-boton {{ display: none; }}
    .portada {{ padding-top: 0; }}
    section {{ padding-top: 1.6rem; }}
    section, .col {{ max-width: none; }}
    .cruce {{ left: 0; transform: none; width: auto; }}
    .cruce, .orden, .bloque-destacado, table, figure {{ break-inside: avoid; }}
    h2, h3, h4 {{ break-after: avoid; }}
  }}"""

# --- Secciones -------------------------------------------------------------
secciones = {sid: bloque for bloque, sid in
             re.findall(r'(<section id="(\w+)">.*?</section>)', src, re.S)}
assert len(secciones) == 17, sorted(secciones)

for k, v in secciones.items():
    secciones[k] = re.sub(r'href="@(\w+)"', href_sec, v)

FN = r"(?:Te|Ti|Fe|Fi|Se|Si|Ne|Ni)"
PATRON_FN = re.compile(
    rf"(?P<par>\b{FN}(?:[/-]{FN}\b)+)"
    r"|(?P<solo>\b(?:Te|Ti|Fe|Fi|Ne|Ni)\b)"
    r"|(?P<sesi>\bSi(?= como presión| masculino)|(?<=con )Se(?=\)))")


def color_fn(m):
    if m.group("par"):
        partes = re.split(r"([/-])", m.group("par"))
        dentro = "".join(p if p in "/-" else f'<span class="{p.lower()}">{p}</span>' for p in partes)
        return f'<span class="fn">{dentro}</span>'
    f = m.group(0)
    return f'<span class="fn {f.lower()}">{f}</span>'


def colorear(html):
    trozos = re.split(r"(<[^>]+>)", html)
    return "".join(t if t.startswith("<") else PATRON_FN.sub(color_fn, t) for t in trozos)


for k, v in secciones.items():
    v = re.sub(r"<h3>(.*?)</h3>", lambda m: f'<h3 id="{slug(re.split(r" ·|:| primero", sin_etiquetas(m.group(1)))[0])}">{m.group(1)}</h3>', v)
    secciones[k] = colorear(v)
assert 'href="@' not in "".join(secciones.values())

contenido = "\n".join(f"    <dt>{enlace(i)}</dt><dd>{p[4]}</dd>" for i, p in enumerate(TODAS) if p[4])
SECCION_CONTENIDO = f"""<section id="contenido">
  <h2>Pestañas</h2>
  <dl class="contenido">
{contenido}
  </dl>
</section>"""


def separar_h2(seccion):
    m = re.search(r"<h2>(.*?)</h2>", seccion, re.S)
    interior = m.group(1)
    etiquetas = "".join(re.findall(r'<span class="etiqueta[^"]*">[^<]*</span>', interior))
    titulo = re.sub(r'\s*<span class="etiqueta[^"]*">[^<]*</span>', "", interior).strip()
    return titulo, etiquetas, seccion[:m.start()] + seccion[m.end():]


# Bloques de código y lista del script (página Python).
CSS += """
  pre { font-family: var(--mono); font-size: 0.8rem; line-height: 1.5; margin: 1rem 0 1.3rem;
    padding: 0.8rem 1rem; background: var(--panel); border: 1px solid var(--linea);
    border-radius: 4px; overflow-x: auto; }
  pre code { font-size: inherit; }
  pre.regex { white-space: pre-wrap; overflow-wrap: anywhere; word-break: break-all; }
  pre .salida { color: var(--tenue); }
  dl.api dt { font-family: var(--mono); font-size: 0.9rem; margin-top: 1rem; color: var(--acento); }
  dl.api dd { margin: 0.2rem 0 0; }
"""

import textwrap
(DIR / "estilo.css").write_text("/* Hoja común de las pestañas de teorico. La genera _generar_pestanas.py. */\n"
                                + textwrap.dedent(CSS).strip() + "\n", encoding="utf-8")
print("escrito estilo.css")

for i, (archivo, pestana, titulo, ids, _) in enumerate(PAGINAS):
    cuerpo = [secciones[s] for s in ids]
    if i == 0:
        cuerpo.insert(ids.index("glosario"), SECCION_CONTENIDO)
    if titulo is None:
        titulo, etiquetas, cuerpo[0] = separar_h2(cuerpo[0])
        cuerpo[0] = re.sub(r"(<section id=\"\w+\">)\n\s*\n", r"\1\n", cuerpo[0])
        entradas = [(a, re.sub(r'\s*<span class="etiqueta[^"]*">[^<]*</span>', "", t))
                    for a, t in re.findall(r'<h3 id="([^"]+)">(.*?)</h3>', cuerpo[0])]
    else:
        etiquetas = ""
        entradas = []
        for n, c in enumerate(cuerpo, 1):
            sid = re.search(r'<section id="(\w+)">', c).group(1)
            t, et, _ = separar_h2(c)
            entradas.append((sid, t))
        cuerpo = [re.sub(r"<h2>", f'<h2><span class="num">{n}</span>', c, count=1)
                  for n, c in enumerate(cuerpo, 1)]

    sobre = "Entendimiento del sistema · Teórico" if i == 0 else "Modelo de configuraciones OPS"
    partes = [f"""  <div class="arriba">
    <p class="sobretitulo">{sobre}</p>
  </div>
  <h1>{titulo}</h1>"""]
    if etiquetas:
        partes.append(f'  <p class="etiquetas">{etiquetas}</p>')
    if i == 0:
        partes.append(f'  <p class="lema">{SUBTITULO}</p>')
        partes.append('  <dl class="ficha">\n' + "\n".join(
            f"    <div>\n      <dt>{a}</dt>\n      <dd>{b}</dd>\n    </div>" for a, b in FICHA_INICIO) + "\n  </dl>")
    if len(entradas) > 1:
        partes.append('  <nav class="indice" aria-label="Índice">\n    <ol>\n' + "\n".join(
            f'      <li><a href="#{a}">{t}</a></li>' for a, t in entradas)
            + "\n    </ol>\n  </nav>")
    portada = "\n".join(partes)

    filas = []
    for j, p in enumerate(TODAS):
        if p[0] in GRUPOS_PANEL:
            filas.append(f'    <span class="grupo">{GRUPOS_PANEL[p[0]]}</span>')
        filas.append(f'    <a href="{url(p[0])}"' + (' aria-current="page"' if j == i else "") + f">{p[1]}</a>")
    pestanas = "\n".join(filas)
    paso = []
    if i > 0:
        paso.append(f'<a class="anterior" href="{url(TODAS[i-1][0])}">← {TODAS[i-1][1]}</a>')
    if i < len(TODAS) - 1:
        paso.append(f'<a class="siguiente" href="{url(TODAS[i+1][0])}">{TODAS[i+1][1]} →</a>')
    titulo_texto = sin_etiquetas(titulo)
    titulo_pagina = titulo_texto if i == 0 else f"{titulo_texto} · Modelo de configuraciones OPS"

    html = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo_pagina}</title>
<link rel="stylesheet" href="estilo.css">
</head>
<body>
<div class="hoja">

<header class="barra">
  <a class="sitio" href="{url(PAGINAS[0][0])}">Modelo de configuraciones OPS</a>
  <input type="checkbox" id="tema" class="tema-casilla" aria-label="Alternar entre tema claro y oscuro">
  <label for="tema" class="tema-boton"></label>
  <nav class="pestanas" aria-label="Pestañas">
{pestanas}
  </nav>
</header>

<header class="portada col">
{portada}
</header>

<main>

{chr(10).join(c + chr(10) for c in cuerpo)}
<div class="col">
<nav class="paso" aria-label="Pestaña anterior y siguiente">
  {' '.join(paso)}
</nav>
</div>

</main>

<footer class="col">
  <p>{PIE}</p>
</footer>

</div>
</body>
</html>
"""
    (DIR / archivo).write_text(html, encoding="utf-8")
    print("escrito", archivo, len(html))

# La pestaña Python toma la barra de 00 - Inicio.html, así que va después.
subprocess.run([sys.executable, "-I", str(DIR / "_generar_python.py")], check=True)
