"""Escribe probar_regex.ipynb con celdas de markdown y código.

Uso, desde esta carpeta: python3 -I _generar_notebook.py
"""
import json
import sys
from pathlib import Path

celdas = []


def md(texto):
    celdas.append({"cell_type": "markdown", "metadata": {}, "source": texto.strip("\n")})


def py(texto):
    celdas.append({"cell_type": "code", "metadata": {}, "execution_count": None,
                   "outputs": [], "source": texto.strip("\n")})


md("""
# Probar el regex de configuraciones OPS

Este cuaderno usa `regex_configuraciones.py` y `modelo_probabilidades.py`, que están en `workflow/02 - Entendimiento del sistema/`. Los busca subiendo desde esta carpeta, así que funciona mientras el cuaderno esté dentro del proyecto. Solo necesita la biblioteca estándar de Python.

Formato de un código: `SEXUALIDAD-SAVIOR1/SAVIOR2-A1A2/A3(A4)`. La sexualidad es FF, FM, MF o MM; las modalidades son Tester, Visual, Audio y Kinesthetic, por ejemplo `FM-Ni/Ti-SC/P(B)`.

Ejecutá las celdas en orden. La que más te sirve para jugar es la **3**: cambiá la lista `codigos` y volvé a ejecutarla.
""")

md("""
## Cómo abrirlo

Con uv, que lo descarga la primera vez en un entorno aparte sin tocar el Python del sistema. En una terminal:

```bash
cd "/home/cri/Projects/CognitiveNotes/08 - Entendimientos/teorico"
uv run --with jupyter jupyter lab probar_regex.ipynb
```

Se abre el navegador en `localhost:8888`. La terminal tiene que quedar abierta mientras se usa; para cerrar, Ctrl+C.

1. **Run → Run All Cells.** Las secciones usan lo que importa la celda 1, así que la primera vez conviene ejecutar todo.
2. Para cambiar algo, se edita la celda y se vuelve a ejecutar con **Shift+Enter**.
3. Los diagramas de la sección 6 son anchos: se deslizan de costado dentro de la salida de la celda.

También se puede abrir en VS Code con la extensión de Jupyter: al elegir un intérprete de Python como kernel ofrece instalar `ipykernel`. Si el Python del sistema no deja instalar paquetes, el camino de uv es el más seguro.
""")

md("## 1. Preparación")
py("""
import re
import sys
from itertools import permutations
from pathlib import Path

MODELO = "workflow/02 - Entendimiento del sistema"
carpeta = next(p / MODELO for p in [Path.cwd(), *Path.cwd().parents] if (p / MODELO).is_dir())
sys.path.insert(0, str(carpeta))
import regex_configuraciones as rc
import modelo_probabilidades as mp

try:
    from IPython.display import HTML, display
except ImportError:  # fuera de Jupyter: se imprime texto
    HTML, display = str, print


def tabla(filas, encabezado):
    \"\"\"Muestra una tabla HTML simple.\"\"\"
    th = "".join(f"<th style='text-align:left;padding:2px 10px'>{h}</th>" for h in encabezado)
    trs = "".join(
        "<tr>" + "".join(f"<td style='text-align:left;padding:2px 10px'>{c}</td>" for c in f) + "</tr>"
        for f in filas)
    display(HTML(f"<table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table>"))


print("Listo.")
""")

md("""
## 2. Las dos regex

- **Validez**: dice si el código existe.
- **Validez y nivel**: además, el nivel sale en un grupo con nombre (`central`, `medio` o `extremo`).

Están en la forma de PCRE y JavaScript, `(?<nombre>...)`, la que acepta regex101. Python escribe los grupos como `(?P<nombre>...)`, pero el resto es igual.
""")
py("""
print("VALIDEZ\\n" + rc.para_js(rc.regex_validez()))
print()
print("VALIDEZ Y NIVEL\\n" + rc.para_js(rc.regex_nivel()))
""")

md("""
## 3. Probar tus códigos

Cambiá la lista y volvé a ejecutar la celda. Para cada código se muestra:

- **Regex**: lo que dice la regex (válido o no, y el nivel).
- **Regla paso a paso**: la misma decisión explicada sin regex, para ver *por qué*. Si un código no es válido, dice qué regla falla.
- **Modelo**: lo que dice `modelo_probabilidades.py`. Las tres columnas tienen que coincidir.
""")
py("""
codigos = [
    "FM-Ni/Ti-SC/P(B)",   # INFJ jumper, ejemplo de la tabla
    "FM-Ni/Fe-BP/C(S)",   # INFJ estándar, el otro ejemplo
    "FM-Si/Te-BS/C(P)",
    "FF-Ne/Te-PC/B(S)",
    "MF-Fi/Ne-CS/B(P)",
    "MM-Ne/Fi-CS/B(P)",
    "FF-Ni/Ti-SP/C(B)",   # no válido: el 2º animal es de la misma clase
    "FF-Ni/Ne-SC/P(B)",   # no válido: dos Observers
    "FF-Ni/Te-SC/P(B)",   # no válido: Ni/Te es Blast, no Sleep
]

ANIMAL = {"S": "Sleep", "P": "Play", "C": "Consume", "B": "Blast"}
FORMATO = re.compile(r"^(FF|MF|MM|FM)-([NSFT][ie])/([NSFT][ie])-([SPCB])([SPCB])/([SPCB])\\(([SPCB])\\)$")
NIVEL_POR_POSICION = {2: "central", 3: "medio", 4: "extremo"}


def regla(codigo):
    \"\"\"Devuelve (nivel o None, explicación).\"\"\"
    m = FORMATO.match(codigo)
    if not m:
        return None, "formato: se espera MOD-F1/F2-A1A2/A3(A4) con sexualidad FF, MF, MM o FM"
    _, f1, f2, *animales = m.groups()
    if len(set(animales)) != 4:
        return None, "los cuatro animales tienen que ser distintos"
    obs = [f for f in (f1, f2) if f[0] in "NS"]
    if len(obs) != 1:
        return None, f"la pareja {f1}/{f2} tiene que tener un Observer (N, S) y un Decider (F, T)"
    o, d = obs[0], f2 if obs[0] == f1 else f1
    sav = {("i", "i"): "S", ("e", "e"): "P", ("e", "i"): "C", ("i", "e"): "B"}[(o[1], d[1])]
    if animales[0] != sav:
        return None, f"O{o[1]}+D{d[1]} da {ANIMAL[sav]} ({sav}) como primer animal, no {animales[0]}"
    clase = lambda a: "SP" if a in "SP" else "CB"
    if clase(animales[1]) == clase(sav):
        return None, f"el 2º animal tiene que ser de la otra clase que {sav} ({'C o B' if sav in 'SP' else 'S o P'})"
    primera = "Observer" if f1[0] in "NS" else "Decider"
    gemelo = rc.GEMELO["obs" if primera == "Observer" else "dec"][sav]
    pos = animales.index(gemelo) + 1
    nivel = NIVEL_POR_POSICION[pos]
    return nivel, (f"1ª función {f1} ({primera}) → el animal que marca el nivel es {gemelo}; "
                   f"está {pos}º → {nivel}")


def nivel_modelo(codigo):
    m = FORMATO.match(codigo)
    if not m:
        return None
    sex, f1, f2, *a = m.groups()
    for o in mp.ordenes((f1, f2)) if (f1[0] in "NS") != (f2[0] in "NS") else []:
        if o["orden"] == "".join(a):
            return mp.ETIQUETA_D[o["d"]]
    return None


filas = []
for c in codigos:
    por_regex = rc.clasificar(c)
    por_regla, por_que = regla(c)
    por_modelo = nivel_modelo(c)
    ok = "✓" if por_regex == por_regla == por_modelo else "✗ NO COINCIDEN"
    filas.append([f"<code>{c}</code>", por_regex or "no válido", por_que, por_modelo or "no válido", ok])
tabla(filas, ["Código", "Regex", "Regla paso a paso", "Modelo", ""])
""")

md("""
## 4. Los cuatro órdenes de una pareja

Cada pareja de Savior tiene cuatro órdenes válidos: dos centrales, uno medio y uno extremo. Cambiá `pareja` para ver otra.
""")
py("""
pareja = "Ni/Ti"

f1, f2 = pareja.split("/")
tipo = mp.NOMBRE_TIPO[mp.stack(f1, f2)]
forma = "jumper" if f1[1] == f2[1] else "estándar"
filas = []
for o in mp.pesos_orden((f1, f2), mp.SIGMA_DEFAULT):
    a = o["orden"]
    cod = f"{a[0]}{a[1]}/{a[2]}({a[3]})"
    filas.append([f"<code>{cod}</code>", rc.clasificar(f"FF-{pareja}-{cod}"),
                  str(o["uso"]).replace(".", ","), f"{o['p'] * 100:.1f} %".replace(".", ",")])
print(f"{pareja}: {tipo} {forma}")
tabla(filas, ["Orden", "Nivel (regex)", "Uso de la inferior", "P(orden | pareja), σ = 1,5"])
""")

md("""
## 5. Los tres Top 3

Para cada código muestra los tres rankings (funciones, modalidades y animales) con el Top 3 y lo que queda afuera. Después cuenta cuántas veces aparece cada función en los tres primeros animales y dónde quedó el animal 1+3, que es el que da el nivel. Es la sección *Los tres Top 3* de la pestaña Reglas.

La regla de las modalidades se compara contra la tabla de los documentos de OPS (`Sexuals.txt`): si no coincidiera, la celda fallaría.
""")
py('''
codigos_top3 = [
    "FM-Ni/Ti-SC/P(B)",   # extremo: el 1+3 queda último
    "FM-Ni/Ti-SB/P(C)",   # central: el 1+3 va segundo
]

NOMBRE = {"S": "Sleep", "P": "Play", "C": "Consume", "B": "Blast"}
MODALIDAD = {"FF": "Tester", "FM": "Visual", "MF": "Audio", "MM": "Kinesthetic"}
# Orden de modalidades según Sexuals.txt (documentos de OPS).
ORDEN_OPS = {
    "FF": ["Tester", "Visual", "Audio", "Kinesthetic"],
    "FM": ["Visual", "Tester", "Kinesthetic", "Audio"],
    "MF": ["Audio", "Kinesthetic", "Tester", "Visual"],
    "MM": ["Kinesthetic", "Audio", "Visual", "Tester"],
}
otra = {"M": "F", "F": "M"}


def orden_modalidades(sex):
    """Propia, la que comparte la letra sensorial, la que comparte la del De, la opuesta."""
    s, d = sex
    return [MODALIDAD[c] for c in (s + d, s + otra[d], otra[s] + d, otra[s] + otra[d])]


assert all(orden_modalidades(m) == ORDEN_OPS[m] for m in ORDEN_OPS), "la regla no coincide con OPS"


def letra_sexual(f, sex):
    """Sensorial y De toman la letra de la sexualidad; intuición y Di, la opuesta."""
    if f[0] in "NS":
        return sex[0] if f[0] == "S" else otra[sex[0]]
    return sex[1] if f[1] == "e" else otra[sex[1]]


def marca(lista, pos_afuera=3):
    return ["<b>" + x + "</b>" if i < pos_afuera else "<s>" + x + "</s> (afuera)" for i, x in enumerate(lista)]


def top3(codigo):
    m = FORMATO.match(codigo)
    if not m or not rc.clasificar(codigo):
        print(codigo, "no es válido")
        return
    sex, f1, f2, *animales = m.groups()
    funciones = [f1, f2, mp.opuesta(f2), mp.opuesta(f1)]
    posicion = {f: i + 1 for i, f in enumerate(funciones)}

    def funciones_de(a):
        o, d = mp.ANIMAL[a]
        fo = next(f for f in funciones if f[0] in "NS" and f[1] == o[1])
        fd = next(f for f in funciones if f[0] in "FT" and f[1] == d[1])
        return fo, fd

    pares = {a: funciones_de(a) for a in animales}
    def posiciones(a):
        """Como en las pestañas: 1+2, 1+3, 4+2, 4+3."""
        n = sorted(posicion[f] for f in pares[a])
        return f"4+{n[0]}" if n[1] == 4 else f"{n[0]}+{n[1]}"

    etiqueta = {a: posiciones(a) for a in animales}
    cuenta = {f: sum(f in pares[a] for a in animales[:3]) for f in funciones}
    dobles = [f for f in funciones if cuenta[f] == 2]
    doble = next(a for a in animales if set(pares[a]) == set(dobles))
    uno_tres = next(a for a in animales if etiqueta[a] == "1+3")
    lugar = animales.index(uno_tres) + 1

    print(codigo)
    tabla([
        ["Funciones"] + marca([f"{letra_sexual(f, sex)}-{f}" for f in funciones]),
        ["Modalidades"] + marca(orden_modalidades(sex)),
        ["Animales"] + marca([f"{NOMBRE[a]} ({'+'.join(pares[a])}, {etiqueta[a]})" for a in animales]),
    ], ["Capa", "1º", "2º", "3º", "4º"])
    ultimo = animales[3]
    tabla([
        ["Veces en los tres primeros animales", ", ".join(f"{f}: {cuenta[f]}" for f in funciones)],
        ["Doblemente activado", f"{NOMBRE[doble]} ({'+'.join(pares[doble])}, {etiqueta[doble]})"],
        ["Introvertido / extravertido", "introvertido" if ultimo in "PB" else "extravertido"],
        ["Info / Energy", "Info" if ultimo in "SP" else "Energy"],
        ["Lugar del 1+3", f"{lugar}º → {NIVEL_POR_POSICION[lugar]} (regex: {rc.clasificar(codigo)})"],
    ], ["", ""])


for c in codigos_top3:
    top3(c)
''')

md("""
## 6. El sistema como autómata

La regex es un autómata finito: lee el código pieza por pieza (sexualidad, 1ª función, 2ª función y los cuatro animales) y en cada paso recuerda solo lo necesario para seguir. Esta celda construye el autómata **mínimo**: junta en un mismo estado todos los comienzos de código que admiten exactamente los mismos finales (teorema de Myhill-Nerode).

- Con `con_nivel = False` el autómata solo dice si el código es válido: 23 estados.
- Con `con_nivel = True` además termina en central, medio o extremo: 49 estados.
- Con `con_pesos = True` cada flecha lleva la probabilidad del modelo. El producto de las flechas de un camino es la probabilidad de esa configuración. Solo cierra con `con_nivel = True`.

Las dos opciones están en las primeras líneas de la celda (`con_nivel = True`, `con_pesos = False`). Se cambian y se vuelve a ejecutar la celda con **Shift+Enter**. El diagrama es ancho y se desliza de costado.

Lo que conviene mirar en el diagrama: después de la 1ª función los estados son los cuatro grupos; después de la 2ª, el animal Savior (validez) o grupo × forma (nivel). La sexualidad se lee y se olvida.
""")
py('''
con_nivel = True
con_pesos = False

import itertools

PASOS = ["inicio", "sexualidad", "1ª función", "2ª función", "1º animal", "2º animal", "3º animal", "4º animal"]
NOMBRE = {"S": "Sleep", "P": "Play", "C": "Consume", "B": "Blast"}

configs, _ = mp.modelo()
palabras, masa = {}, {}
for c in configs:
    f1, f2 = c["pareja"].split("/")
    w = (c["sexualidad"], f1, f2, *c["orden"])
    palabras[w] = mp.ETIQUETA_D[c["d"]]
    for i in range(8):
        masa[w[:i]] = masa.get(w[:i], 0) + c["p"]


def grupo(f1):
    return ("I" if f1[1] == "i" else "E") + "xx" + ("J" if (f1[0] in "NS") == (f1[1] == "i") else "P")


def savior(f1, f2):
    o, d = (f1, f2) if f1[0] in "NS" else (f2, f1)
    return {("i", "i"): "S", ("e", "e"): "P", ("e", "i"): "C", ("i", "e"): "B"}[(o[1], d[1])]


def construir(con_nivel):
    """Autómata mínimo: un estado por cada conjunto distinto de finales posibles."""
    restos = {}
    for w, n in palabras.items():
        for i in range(8):
            restos.setdefault(w[:i], set()).add((w[i:], n if con_nivel else "válido"))
    ids, estado, ejemplo = {}, {}, {}
    for p in sorted(restos, key=len):
        clave = (len(p), frozenset(restos[p]))
        if clave not in ids:
            ids[clave] = len(ids)
            ejemplo[ids[clave]] = p
        estado[p] = ids[clave]
    trans, pesos, pesos_ok = {}, {}, True
    for q in restos:
        if not q:
            continue
        clave = (estado[q[:-1]], q[-1])
        assert trans.setdefault(clave, estado[q]) == estado[q], "no es determinista"
        peso = masa[q] / masa[q[:-1]]
        if abs(pesos.setdefault(clave, peso) - peso) > 1e-12:
            pesos_ok = False
    salida = {estado[w]: (n if con_nivel else "válido") for w, n in palabras.items()}
    paso = {s: len(p) for s, p in ejemplo.items()}
    restos_de = {estado[p]: restos[p] for p in restos}
    return trans, pesos if pesos_ok else None, salida, paso, ejemplo, restos_de


def etiqueta(s, paso, ejemplo, restos_de, con_nivel):
    p = ejemplo[s]
    n = paso[s]
    if n == 0:
        return ["inicio"]
    if n == 1:
        return ["sexualidad", "leída"]
    if n == 2:
        return [grupo(p[1])]
    if n in (3, 4):
        if con_nivel:
            return [grupo(p[1]), "estándar" if p[1][1] != p[2][1] else "jumper"]
        return ["Savior", NOMBRE[savior(p[1], p[2])]]
    if n == 7:
        return [salida[s]]
    quedan = [NOMBRE[a] for a in "SPCB" if a not in p[3:]]
    linea = ("quedan " if len(quedan) > 1 else "queda ") + ", ".join(quedan)
    if not con_nivel:
        return [linea]
    niveles = {o for _, o in restos_de[s]}
    return [linea, "→ " + niveles.pop() if len(niveles) == 1 else "nivel abierto"]


trans, pesos, salida, paso, ejemplo, restos_de = construir(con_nivel)

# 1. Estados por paso
por_paso = [sum(1 for s in paso if paso[s] == i) for i in range(8)]
tabla([[PASOS[i], por_paso[i]] for i in range(8)] + [["total", f"{sum(por_paso)} + 1 de rechazo"]],
      ["Después de leer", "Estados"])

# 2. Prueba: el autómata contra la regex, en todos los códigos posibles
def correr(w):
    s = 0
    for simbolo in w:
        s = trans.get((s, simbolo))
        if s is None:
            return None
    return salida.get(s)


funciones = [l + a for l in "NSFT" for a in "ie"]
errores = 0
for sex in ("FF", "MF", "MM", "FM", "XX"):
    for f1, f2 in itertools.product(funciones, repeat=2):
        for a in permutations("SPCB"):
            codigo = f"{sex}-{f1}/{f2}-{a[0]}{a[1]}/{a[2]}({a[3]})"
            esperado = rc.clasificar(codigo)
            if not con_nivel and esperado:
                esperado = "válido"
            errores += correr((sex, f1, f2, *a)) != esperado
print(f"Autómata contra regex: {5 * 64 * 24} códigos, {errores} diferencias.")

# 3. Pesos
if con_pesos and pesos is None:
    print("Con solo validez los pesos no cierran: un mismo estado junta grupos donde un orden es central "
          "y otro extremo. Hace falta con_nivel = True.")
elif pesos is not None:
    dif = 0.0
    for w in palabras:
        s, p = 0, 1.0
        for x in w:
            p *= pesos[(s, x)]
            s = trans[(s, x)]
        dif = max(dif, abs(p - masa[w]))
    print(f"Autómata con pesos: el producto de las flechas reproduce la probabilidad de las 512 "
          f"configuraciones (diferencia máxima {dif:.1e}).")


# 4. Diagrama
ORDEN_GRUPOS = ["IxxP", "ExxP", "IxxJ", "ExxJ"]
ORDEN_SAVIOR = ["Consume", "Sleep", "Play", "Blast"]  # el de la pestaña Mismo orden, dos grupos
ORDEN_FINAL = ["central", "medio", "extremo", "válido"]


def clave_fija(s):
    l = etiqueta(s, paso, ejemplo, restos_de, con_nivel)
    if paso[s] == 2:
        return ORDEN_GRUPOS.index(l[0])
    if paso[s] in (3, 4):
        return (ORDEN_GRUPOS.index(l[0]), l[1] != "estándar") if con_nivel else ORDEN_SAVIOR.index(l[1])
    if paso[s] == 7:
        return ORDEN_FINAL.index(l[0])
    return 0


def nivel_de(s):
    """En el 3º animal el nivel ya está decidido: esa columna se agrupa por nivel."""
    l = etiqueta(s, paso, ejemplo, restos_de, con_nivel)[-1]
    return ORDEN_FINAL.index(l[2:]) if paso[s] == 6 and l.startswith("→") else 0


def dibujar(con_pesos):
    previos = {}
    for (s, x), t in trans.items():
        previos.setdefault(t, set()).add(s)
    col, lugar = {}, {}
    for i in range(8):
        ss = [s for s in paso if paso[s] == i]
        if i in (5, 6):  # baricentro: cada estado cerca de los que llegan a él, para cruzar menos
            def baricentro(s):
                return sum(lugar[q] for q in previos[s]) / len(previos[s])


            ss.sort(key=lambda s: (nivel_de(s), baricentro(s), etiqueta(s, paso, ejemplo, restos_de, con_nivel)))
        else:
            ss.sort(key=clave_fija)
        col[i] = ss
        lugar.update({s: k / max(len(ss) - 1, 1) for k, s in enumerate(ss)})
    # Segunda pasada: el 2º animal se ordena también mirando hacia el 3º, y el 3º se reacomoda.
    siguientes = {}
    for (s, x), t in trans.items():
        siguientes.setdefault(s, set()).add(t)
    for _ in range(3):
        col[5].sort(key=lambda s: (sum(lugar[q] for q in previos[s]) / len(previos[s])
                                   + sum(lugar[t] for t in siguientes[s]) / len(siguientes[s])) / 2)
        lugar.update({s: k / max(len(col[5]) - 1, 1) for k, s in enumerate(col[5])})
        col[6].sort(key=lambda s: (nivel_de(s), sum(lugar[q] for q in previos[s]) / len(previos[s])))
        lugar.update({s: k / max(len(col[6]) - 1, 1) for k, s in enumerate(col[6])})
    AN, AL, DX, DY, M = 118, 38, 240, 52, 30
    alto = max(len(v) for v in col.values()) * DY + 2 * M + 20
    ancho = 7 * DX + AN + 2 * M
    pos = {}
    for i, ss in col.items():
        y0 = (alto - len(ss) * DY) / 2
        for k, s in enumerate(ss):
            pos[s] = (M + i * DX, y0 + k * DY)
    flechas = {}
    for (s, x), t in trans.items():
        flechas.setdefault((s, t), []).append(x)
    salen = {s: sum(1 for a, _ in flechas if a == s) for s in paso}
    entran = {t: sum(1 for _, b in flechas if b == t) for t in paso}
    partes = []
    for (s, t), xs in flechas.items():
        x1, y1 = pos[s][0] + AN, pos[s][1] + AL / 2
        x2, y2 = pos[t][0], pos[t][1] + AL / 2
        xs = sorted(xs, key=lambda x: (["FF", "MF", "MM", "FM"] + [x]).index(x))
        texto = "" if paso[s] >= 5 else ",".join(xs)  # desde el 2º animal la letra se deduce de los recuadros
        if con_pesos and pesos is not None:
            pc = [f"{pesos[(s, x)] * 100:.1f}".replace(".", ",") for x in xs]
            if paso[s] == 6:
                pass
            elif len(set(pc)) == 1:
                texto = (texto + " · " if texto else "") + f"{pc[0]} %" + (" c/u" if len(xs) > 1 else "")
            else:  # la sexualidad: cada una con su peso
                texto = "|".join(f"{x} {v} %" for x, v in zip(xs, pc))  # una línea por sexualidad
        partes.append(f'<line x1="{x1}" y1="{y1}" x2="{x2 - 4}" y2="{y2}" stroke="currentColor" '
                      f'stroke-opacity="0.45" marker-end="url(#punta)"/>')
        f = 0.28 if salen[s] <= max(2, entran[t]) else 0.72  # la etiqueta, del lado con menos flechas
        lineas = texto.split("|")
        tx, ty = x1 + f * (x2 - x1), y1 + f * (y2 - y1) - 3 - (len(lineas) - 1) * 11
        tspans = "".join(f'<tspan x="{tx}" dy="{0 if k == 0 else 11}">{l}</tspan>' for k, l in enumerate(lineas))
        partes.append(f'<text x="{tx}" y="{ty}" font-size="9" text-anchor="middle" '
                      f'fill="currentColor" fill-opacity="0.85">{tspans}</text>')
    for s, (x, y) in pos.items():
        lineas = etiqueta(s, paso, ejemplo, restos_de, con_nivel)
        final = paso[s] == 7
        partes.append(f'<rect x="{x}" y="{y}" width="{AN}" height="{AL}" rx="6" fill="none" '
                      f'stroke="currentColor" stroke-width="{2 if final else 1}"/>')
        for k, l in enumerate(lineas):
            dy = AL / 2 + (k - (len(lineas) - 1) / 2) * 12 + 4
            partes.append(f'<text x="{x + AN / 2}" y="{y + dy}" font-size="10.5" text-anchor="middle" '
                          f'fill="currentColor">{l}</text>')
    for i in range(8):
        partes.append(f'<text x="{M + i * DX + AN / 2}" y="16" font-size="10" text-anchor="middle" '
                      f'fill="currentColor" fill-opacity="0.6">{PASOS[i]}</text>')
    return (f'<div style="overflow-x:auto"><svg xmlns="http://www.w3.org/2000/svg" width="{ancho}" height="{alto}" '
            f'viewBox="0 0 {ancho} {alto}" style="font-family:sans-serif">'
            '<defs><marker id="punta" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="6" markerHeight="6" '
            'orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="currentColor" fill-opacity="0.6"/></marker></defs>'
            + "".join(partes) + "</svg></div>")


display(HTML(dibujar(con_pesos)))
''')

md("""
## 7. Las 32 parejas, por grupo

Grupos en el orden IxxP, ExxP, IxxJ, ExxJ. En cada fila están los cuatro órdenes ya clasificados por la regex.
""")
py("""
GRUPOS = ["IxxP", "ExxP", "IxxJ", "ExxJ"]


def grupo(tipo):
    return tipo[0] + "xx" + tipo[3]


filas = []
for par in mp.parejas():
    tipo = mp.NOMBRE_TIPO[mp.stack(*par)]
    forma = "jumper" if par[0][1] == par[1][1] else "estándar"
    niveles = {"central": [], "medio": [], "extremo": []}
    for o in mp.ordenes(par):
        a = o["orden"]
        cod = f"{a[0]}{a[1]}/{a[2]}({a[3]})"
        niveles[rc.clasificar(f"FF-{par[0]}/{par[1]}-{cod}")].append(cod)
    filas.append((GRUPOS.index(grupo(tipo)), forma != "estándar", tipo,
                  [grupo(tipo), forma, tipo, f"{par[0]}/{par[1]}",
                   ", ".join(niveles["central"]), niveles["medio"][0], niveles["extremo"][0]]))
filas.sort(key=lambda f: f[:3])
tabla([f[3] for f in filas], ["Grupo", "Forma", "Tipo", "Pareja", "Centrales", "Medio", "Extremo"])
""")

md("""
## 8. Prueba completa contra el modelo

Genera todos los códigos posibles con este formato: 4 sexualidades más una inválida (`XX`), cualquier pareja de funciones (también Ni/Ne o Ti/Ti) y los 24 órdenes de animales. Para cada uno compara la regex con el modelo. Tiene que terminar con 0 errores.
""")
py("""
rc.probar()
""")

md("""
## 9. Probarlo en regex101

1. Entrá a regex101.com y elegí el sabor **PCRE2** o **ECMAScript**.
2. Pegá la regex de *Validez y nivel* de la celda 2 y activá el flag **m** (multilínea).
3. Pegá en el área de prueba la lista que imprime la celda de abajo: un código por línea.

Las líneas válidas se marcan y el panel de la derecha muestra qué grupo (`central`, `medio`, `extremo`) capturó cada una.
""")
py("""
for c in codigos:
    print(c)
""")

nb = {"cells": celdas, "metadata": {
    "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
    "language_info": {"name": "python"}}, "nbformat": 4, "nbformat_minor": 5}
for i, c in enumerate(nb["cells"]):
    c["id"] = f"celda-{i:02d}"
SALIDA = sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().with_name("probar_regex.ipynb")
with open(SALIDA, "w", encoding="utf-8") as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)
    f.write("\n")
print("escrito", SALIDA, len(celdas), "celdas")
