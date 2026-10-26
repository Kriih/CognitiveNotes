#!/usr/bin/env python3
"""Flujo por entrevista: bajar subtítulos, preparar la lectura, cerrar el resumen.

Pensado para que cada video lo procese un contexto nuevo (un subagente) con
tres llamadas: preparar -> leer la transcripción -> escribir el cuerpo ->
finalizar. Todo lo mecánico (encabezado, animal doblemente activado, cruces
con otras entrevistas, esqueleto de la sección 3, validación, borrado de
temporales) lo hace este script. Ver "_herramientas/prompt-resumen.md".

Transcripciones, dentro del proyecto (pauta 1.6):
  <TIPO>/Transcripciones/Transcripcion - <Título> - PersonalityTrainer.txt
    transcripción limpia y compactada, con el mismo nombre que el resumen. Se
    CONSERVA al finalizar; solo se borra con "borrar-transcripciones", cuando
    lo pida el usuario.
Temporales, fuera del proyecto:
  $ENTREVISTAS_TMP (por defecto /tmp/claude-<uid>/entrevistas; se pierde al reiniciar)
    TIPO-NN.header.txt      encabezado generado por preparar
    TIPO-NN.cuerpo.txt      secciones 1-5 que escribe el modelo
Cada resumen cerrado con finalizar (sin --prueba) se anota en _flujo_nuevo.txt.

Uso:
  entrevista.py bajar TIPO N1 N2 ...      baja y limpia (pausa de 120 s entre
                                          videos; los errores van a _pendientes.txt)
  entrevista.py preparar TIPO NN [--codigo "Ne-Ti CS/B(P) FF"] [--genero masculino]
  entrevista.py finalizar TIPO NN [--prueba] [--forzar]
                                          --prueba: escribe en $TMP/prueba/ en vez
                                          de la carpeta del tipo
  entrevista.py inicio TIPO NN [--forzar|--prueba]   turno 1 del subagente
  entrevista.py guardar TIPO NN [--forzar|--prueba] < cuerpo   turno 3 del subagente
  entrevista.py validar TIPO NN           revisa el resumen ya guardado
  entrevista.py compactar ARCHIVO         recompacta un .clean.txt viejo
  entrevista.py borrar-transcripciones [TIPO]   SOLO si lo pide el usuario
"""
import datetime
import os
import re
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tipo as T  # noqa: E402

RAIZ = T.RAIZ
TMP = Path(os.environ.get("ENTREVISTAS_TMP", f"/tmp/claude-{os.getuid()}/entrevistas"))
FLUJO_NUEVO = RAIZ / "_flujo_nuevo.txt"
YTDLP = os.environ.get("YTDLP", str(Path.home() / ".local/bin/yt-dlp"))
PAUSA = 120

PAUTA = "1.8"  # versión de la pauta que fijó el FORMATO vigente
SECCIONES = [
    "0. LO QUE ESPERARÍA PARA ESTE TIPO (ANTES DE LEER)",
    "1. CONTEXTO",
    "2. PREGUNTAS Y RESPUESTAS (INTERPRETADAS)",
    "3. EVIDENCIA POR MONEDA",
    "4. DEMONS, TIDAL WAVES Y CRECIMIENTO",
    "5. NOTAS PARA EL PROYECTO",
    "6. COMENTARIOS CLAUDE",
]
# "Contenido reducido" solo admite categorías genéricas: nunca el dato omitido
CATEGORIAS_REDUCIDO = ["datos personales sensibles", "datos de terceros", "figuras públicas",
                       "anécdotas del entrevistador", "generalizaciones hostiles", "promoción",
                       "zonas muertas", "ninguno"]


def items_reducido(cuerpo):
    m = re.search(r"Contenido reducido:(.*?)(?:\n\s*\n|\n- |\n6\. |\Z)", cuerpo, re.S)
    if not m:
        return None
    txt = re.sub(r"\s+", " ", m[1]).strip().rstrip(".")
    return [x.strip() for x in re.split(r"[;,]| y ", txt) if x.strip()]


# Formas de voseo frecuentes (la pauta pide español neutro)
RX_VOSEO = re.compile(r"\b(?:vos|sos|tenés|sabés|podés|querés|hacés|decís|sentís|vivís|escuchás|necesitás|"
                      r"pensás|mirás|hacelo|decime|mirá|fijate|andá|vení|pensá|contame|imaginate)\b", re.I)
# Variables del sistema escritas en prosa en vez de etiqueta: "Ne masculino", "Si femenino"
RX_SIN_ETIQUETA = re.compile(r"\b(?:[NSFT][ie]) (?:masculin|femenin)[oa]s?\b")


def transcripcion(tipo, archivo_resumen):
    nombre = archivo_resumen.replace("Resumen - ", "Transcripcion - ", 1)
    return RAIZ / tipo / "Transcripciones" / nombre


def ruta(tipo, n, sufijo):
    if sufijo == "clean":
        return transcripcion(tipo, T.orden(tipo)[n]["archivo"])
    return TMP / f"{tipo}-{n}.{sufijo}.txt"


# ------------------------------------------------------------ limpieza

# Muletillas que no aportan nada. "you know" / "i mean" solo cuando no son
# parte de una pregunta o de una frase con sentido ("do you know", "what i mean").
_MULETILLAS = [
    (re.compile(r"\b(?:um+|uh+|uhm+|hmm+|mhm)\b,?\s*"), ""),
    (re.compile(r"(?<!\bdo )(?<!\bdid )(?<!\bdon't )(?<!\bif )(?<!\bwould )(?<!\bcould )"
                r"(?<!\bcan )(?<!\blet )(?<!\bas )(?<!\bwill )(?<!\bwhat )\byou know\b,?\s*"), ""),
    (re.compile(r"(?<!\bwhat )(?<!\bthat )(?<!\byou )\bi mean\b,?\s*"), ""),
]
# Palabras o pares repetidos seguidos: "i i i", "and and", "you know you know"
_REPETIDAS = re.compile(r"\b(\w+(?:'\w+)?(?: \w+(?:'\w+)?)?)(?: \1\b)+")


def compactar_texto(t):
    for rx, rep in _MULETILLAS:
        t = rx.sub(rep, t)
    t = _REPETIDAS.sub(r"\1", t)
    return re.sub(r"[ \t]{2,}", " ", t)


def limpiar_vtt(src):
    """vtt -> líneas '[Nm] texto' (un párrafo por minuto), sin repeticiones."""
    out, prev, mm = [], None, 0
    for l in Path(src).read_text(encoding="utf-8").splitlines():
        m = re.match(r"(\d\d):(\d\d):(\d\d)\.\d+ -->", l)
        if m:
            mm = int(m[1]) * 60 + int(m[2])
            continue
        if not l.strip() or l.startswith(("WEBVTT", "Kind:", "Language:")):
            continue
        t = re.sub(r"<[^>]+>", "", l).replace("&nbsp;", " ").strip()
        if not t or t == prev:
            continue
        prev = t
        out.append((mm, t))
    res, cur, marca = [], [], None
    for m, t in out:
        if marca is None:
            marca = m
        if m != marca and cur:
            res.append(f"[{marca}m] " + compactar_texto(" ".join(cur)))
            cur, marca = [], m
        cur.append(t)
    if cur:
        res.append(f"[{marca}m] " + compactar_texto(" ".join(cur)))
    return "\n".join(res)


# ------------------------------------------------------------ bajar

def anotar_pendiente(tipo, n, vid, error):
    p = RAIZ / "_pendientes.txt"
    txt = p.read_text(encoding="utf-8")
    if re.search(rf"^{tipo}/{n} \|", txt, re.M):
        return
    if not txt.endswith("\n"):
        txt += "\n"
    p.write_text(txt + f"{tipo}/{n} | {vid} | {error} | {datetime.date.today().isoformat()}\n",
                 encoding="utf-8")


def bajar(tipo, nums):
    TMP.mkdir(parents=True, exist_ok=True)
    (RAIZ / tipo / "Transcripciones").mkdir(parents=True, exist_ok=True)
    o = T.orden(tipo)
    primero = True
    for n in nums:
        n = n.zfill(2)
        if n not in o:
            print(f"SKIP {tipo}/{n} (no está en el orden)")
            continue
        clean = ruta(tipo, n, "clean")
        if clean.exists():
            print(f"YA {tipo}/{n}")
            continue
        if not primero:
            time.sleep(PAUSA)
        primero = False
        vid = o[n]["id"]
        base = TMP / f"{tipo}-{n}"
        r = subprocess.run([YTDLP, "-q", "--no-warnings", "--write-auto-sub", "--sub-lang", "en",
                            "--skip-download", "--sub-format", "vtt", "-o", str(base),
                            f"https://www.youtube.com/watch?v={vid}"],
                           capture_output=True, text=True)
        vtt = Path(f"{base}.en.vtt")
        if vtt.exists():
            clean.write_text(limpiar_vtt(vtt), encoding="utf-8")
            vtt.unlink()
            print(f"OK {tipo}/{n} {clean.stat().st_size} bytes", flush=True)
        else:
            err = (r.stderr.strip().splitlines() or ["sin subtítulos"])[-1]
            err = re.sub(r"^ERROR:\s*(\[[^\]]+\]\s*\S+:\s*)?", "", err)
            anotar_pendiente(tipo, n, vid, err)
            print(f"FAIL {tipo}/{n} | {vid} | {err}", flush=True)
    print("DONE", flush=True)


# ------------------------------------------------------------ preparar

def nombre_entrevistado(titulo):
    """'ENTP Male Drew Cietek Ne-Ti ...' -> ['Drew', 'Cietek']"""
    m = re.search(r"\b(?:Female|Male)\s+(.*?)\s+(?=[NSFT][ieIE]\s*[-/])", titulo)
    if not m:
        return []
    return [p.strip(".,") for p in m[1].split() if len(p.strip(".,")) > 2 and p[0].isupper()]


def todas_las_entrevistas():
    """[(tipo, n, código, archivo, título)] de las 16 carpetas"""
    ids = T.video_ids()
    out = []
    for d in sorted(p for p in RAIZ.iterdir() if p.is_dir() and not p.name.startswith("_")):
        f = d / "_orden_procesamiento.txt"
        if not f.exists():
            continue
        for linea in f.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^(\d+) \| (\S+) \| [^|]+ \| ([^|]+) \| (Resumen - .*?\.txt)", linea)
            if m:
                out.append((d.name, m[1], m[3].strip(), m[4], ids.get(m[2], ("", "", ""))[2]))
    return out


def cruces(tipo, n, codigo, nombre):
    """Otras entrevistas relacionadas, para la sección 5."""
    m = re.match(r"(\w\w)-(\w\w)/(\w\w)-(\w\w/\w\(\w\))", codigo)
    yo = (tipo, n)
    exacto, animales, persona = [], [], []
    for t, k, c, archivo, titulo in todas_las_entrevistas():
        if (t, k) == yo:
            continue
        hecho = "" if (RAIZ / t / archivo).exists() else " (sin resumen)"
        if c == codigo:
            exacto.append(f"{t}/{k}{hecho}")
        elif m and t == tipo and c.endswith("-" + m[4]):
            animales.append(f"{t}/{k} {c}{hecho}")
        if nombre and all(re.search(rf"\b{re.escape(p)}\b", titulo) for p in nombre[:2]):
            persona.append(f"{t}/{k}{hecho}")
    return exacto, animales, persona


NOMBRES_MONEDA = ["O/D", "Di/De", "Oi/Oe", "N/S", "F/T", "Sleep/Play", "Consume/Blast",
                  "Info/Energy", "I/E", "Sensorial M/F", "De M/F"]
LADO = {"S": "Sleep", "P": "Play", "C": "Consume", "B": "Blast"}


def esqueleto_monedas(d, a4):
    lados = d["largo"].split("/")
    lineas = []
    for nombre, lado in zip(NOMBRES_MONEDA, lados):
        lado = LADO.get(lado, lado) if nombre in ("Sleep/Play", "Consume/Blast") else lado
        extra = f" ({T.NOMBRE_ANIMAL[a4]} último)" if nombre in ("Info/Energy", "I/E") else ""
        lineas.append(f"- {nombre} → {lado}{extra}. …")
    dob = d["doble"]
    lineas.append(f"- Animal doblemente activado: {T.NOMBRE_ANIMAL[dob]} (opuesto de "
                  f"{T.NOMBRE_ANIMAL[a4]}): {' y '.join(d['doble_funcs'])}. …")
    lineas.append("- Tipo social: … (o \"no se menciona\")")
    return lineas


def preparar(tipo, n, codigo_video=None, genero_video=None):
    n = n.zfill(2)
    o = T.orden(tipo)[n]
    titulo = T.video_ids()[o["id"]][2]
    destino = RAIZ / tipo / o["archivo"]
    TMP.mkdir(parents=True, exist_ok=True)
    header = T.encabezado(tipo, n, codigo_video, genero_video)
    ruta(tipo, n, "header").write_text(header + "\n", encoding="utf-8")

    print(header)
    print()
    t = T.leer_titulo(titulo) or (T.leer_titulo(codigo_video) if codigo_video else None)
    if not t:
        print("FALTA CÓDIGO: el título no trae el código OPS. Búscalo en la transcripción y vuelve a")
        print(f'  correr: entrevista.py preparar {tipo} {n} --codigo "Xx-Yy AB/C(D) MF" --genero …')
    else:
        d = T.derivar(t["s1"], t["s2"], t["animales"], t["mod"])
        a4 = t["animales"][3]
        ap = ", ".join(f"{f}×{k}" for f, k in d["apariciones"].items())
        print("DATOS DERIVADOS (no hace falta deducirlos)")
        print(f"- Stack: {' > '.join(d['stack'])}" + ("  · JUMPER: Savior en 1ª y 3ª" if d["jumper"] else ""))
        print(f"- Último animal: {T.NOMBRE_ANIMAL[a4]} → {d['info_energy']}, {d['ie']}")
        print(f"- Doblemente activado: {T.NOMBRE_ANIMAL[d['doble']]} = {' + '.join(d['doble_funcs'])}"
              f"  (apariciones en los 3 primeros: {ap})")
        fac = [T.NOMBRE_ANIMAL[x] for x in t["animales"] if 4 not in d["animal_pos"][x]]
        dif = [T.NOMBRE_ANIMAL[x] for x in t["animales"] if 4 in d["animal_pos"][x]]
        print("LECTURA ESTRUCTURAL (para la sección 0; ver workflow/02 - Entendimiento del sistema)")
        print(f"- Posiciones: {' '.join(d['posiciones'])} · {d['clasico']}")
        print("- Posiciones de cada animal: " + ", ".join(
            f"{T.NOMBRE_ANIMAL[x]} {'+'.join(map(str, d['animal_pos'][x]))}" for x in t["animales"]))
        print(f"- Animales con sus dos funciones en el Top3: {', '.join(fac)} · con la Inferior: {', '.join(dif)}")
        print("- Inferior doblemente activada: " + (
            f"SÍ ([{d['posiciones'][3][1:-1]}] dentro de [{T.NOMBRE_ANIMAL[d['doble']]} doblemente activado], "
            f"porque el último animal es el 1+3)" if d["inferior_doble"] else "no"))
        nombre = nombre_entrevistado(titulo)
        exacto, animales, persona = cruces(tipo, n, d["codigo"], nombre)
        print("CRUCES (para la sección 5; no hace falta leer esos resúmenes)")
        print(f"- Mismo código exacto: {', '.join(exacto) or 'ninguno'}")
        print(f"- Mismo orden de animales en {tipo}: {', '.join(animales) or 'ninguno'}")
        if persona:
            print(f"- Misma persona (¿seguimiento?): {', '.join(persona)}")
        print(f"NOMBRE (se puede usar como apodo): {' '.join(nombre[:1]) or '(no se detectó)'}")
        print("ESQUELETO DE LA SECCIÓN 3")
        print("\n".join(esqueleto_monedas(d, a4)))
    clean = ruta(tipo, n, "clean")
    print("ARCHIVOS")
    if clean.exists():
        b = clean.stat().st_size
        lineas = clean.read_text(encoding="utf-8").count("\n") + 1
        lectura = "una sola lectura" if b < 80_000 else f"dos lecturas (líneas 1-{lineas // 2} y {lineas // 2 + 1}-{lineas})"
        print(f"- Transcripción: {clean}  ({b} bytes, {lineas} líneas, ~{b // 4} tokens; {lectura})")
    else:
        print(f"- Transcripción: NO EXISTE ({clean}). Bajar con: entrevista.py bajar {tipo} {n}")
    print(f"- Cuerpo a escribir: {ruta(tipo, n, 'cuerpo')}")
    print(f"- Destino final: {destino}" + ("  (YA EXISTE)" if destino.exists() else ""))


# ------------------------------------------------------------ finalizar


def revisar(cuerpo, titulo):
    """(errores, avisos, palabras) del cuerpo de un resumen"""
    errores, avisos = [], []
    pos = -1
    for s in SECCIONES:
        i = cuerpo.find(s)
        if i < 0:
            errores.append(f"falta la sección «{s}»")
        elif i < pos:
            errores.append(f"la sección «{s}» está fuera de orden")
        pos = max(pos, i)
    sueltas = sorted(set(RX_SIN_ETIQUETA.findall(cuerpo)))
    if sueltas:
        errores.append(f"variables sin etiqueta (usar [M-Ne], [F-Si]...): {', '.join(sueltas)}")
    voseo = sorted(set(m.lower() for m in RX_VOSEO.findall(cuerpo)))
    if voseo:
        errores.append(f"voseo (usar español neutro, tuteo): {', '.join(voseo)}")
    if "Contenido reducido:" not in cuerpo:
        errores.append("falta la línea «Contenido reducido: …» al final de la sección 5")
    if "…" in cuerpo.split(SECCIONES[2])[-1].split(SECCIONES[3])[0]:
        errores.append("quedó un «…» del esqueleto sin completar en la sección 3")
    sin_reducido = re.sub(r"Contenido reducido:.*?(?:\n\s*\n|\n6\. |\Z)", "", cuerpo, flags=re.S)
    if re.search(r"(?i)enneagram|eneagrama|\b[1-9]w[1-9]\b", sin_reducido):
        avisos.append("se menciona el eneagrama (la convención es omitirlo)")
    palabras = len(cuerpo.split())
    if palabras < 1200:
        avisos.append(f"cuerpo corto ({palabras} palabras; orientativo 1500-3000)")
    elif palabras > 3000:
        errores.append(f"cuerpo largo: {palabras} palabras; el máximo es 3000 (apuntar a 2400)")
    return errores, avisos, palabras

def finalizar(tipo, n, prueba=False, forzar=False):
    n = n.zfill(2)
    o = T.orden(tipo)[n]
    titulo = T.video_ids()[o["id"]][2]
    h, c = ruta(tipo, n, "header"), ruta(tipo, n, "cuerpo")
    if not h.exists() or not c.exists():
        sys.exit(f"ERROR: falta {h if not h.exists() else c}. Correr preparar y escribir el cuerpo.")
    cuerpo = c.read_text(encoding="utf-8").strip("\n")
    errores, avisos, palabras = revisar(cuerpo, titulo)
    if errores:
        print("NO SE GUARDÓ. Corregir el cuerpo y volver a correr el mismo comando (guardar o finalizar):")
        print("\n".join(f"- {e}" for e in errores + avisos))
        sys.exit(1)

    destino = (TMP / "prueba" / o["archivo"]) if prueba else (RAIZ / tipo / o["archivo"])
    if destino.exists() and not forzar:
        sys.exit(f"ERROR: {destino} ya existe (usar --forzar o --prueba)")
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(h.read_text(encoding="utf-8") + "\n" + cuerpo + "\n", encoding="utf-8")
    for f in (h, c):
        f.unlink(missing_ok=True)
    if not prueba:
        anotar_flujo_nuevo(tipo, n)
    print(f"OK {tipo}/{n} → {destino} ({palabras} palabras)" + "".join(f" · AVISO: {a}" for a in avisos))


def validar(tipo, n):
    """Revisa el resumen ya guardado (por ejemplo, tras editarlo a mano)."""
    n = n.zfill(2)
    o = T.orden(tipo)[n]
    titulo = T.video_ids()[o["id"]][2]
    f = RAIZ / tipo / o["archivo"]
    cuerpo = f.read_text(encoding="utf-8").split("=" * 62, 1)[-1].strip("\n")
    errores, avisos, palabras = revisar(cuerpo, titulo)
    if errores:
        print("NO VÁLIDO:\n" + "\n".join(f"- {e}" for e in errores + avisos))
        sys.exit(1)
    print(f"VÁLIDO {tipo}/{n} ({palabras} palabras)" + "".join(f" · AVISO: {a}" for a in avisos))


ENTENDIMIENTO = RAIZ.parent / "workflow" / "02 - Entendimiento del sistema"
PROMPT = Path(__file__).resolve().parent / "prompt-resumen.md"


def principios():
    """Solo la sección "Principios de trabajo" de entendimiento.md (sin casos)."""
    f = ENTENDIMIENTO / "entendimiento.md"
    if not f.exists():
        return "(no existe entendimiento.md)"
    m = re.search(r"^## Principios de trabajo.*?(?=^---|^## 1\.)", f.read_text(encoding="utf-8"), re.M | re.S)
    return m[0].strip() if m else "(sin sección de principios)"


def inicio(tipo, n, flags):
    """Turno 1 del subagente: instrucciones + principios + datos del tipo, en una sola salida."""
    print(PROMPT.read_text(encoding="utf-8").strip())
    print("\n" + "=" * 62 + "\nPRINCIPIOS DE TRABAJO (de entendimiento.md, para la sección 0)\n" + "=" * 62)
    print(principios())
    print("\n" + "=" * 62 + f"\nDATOS DE ESTA ENTREVISTA: {tipo} {n.zfill(2)}"
          + (f" · flags para guardar: {' '.join(flags)}" if flags else "") + "\n" + "=" * 62)
    preparar(tipo, n)


def anotar_hallazgo(tipo, n, texto):
    m = None
    for t_, k, c, archivo, titulo in todas_las_entrevistas():
        if (t_, k) == (tipo, n):
            m = re.match(r"^\w\w-(\w\w)/(\w\w)-(\w\w)/(\w)\((\w)\)", c.strip())
    extra = ""
    if m:
        d = T.derivar(m[1], m[2], m[3] + m[4] + m[5], None)
        a4 = m[5]
        extra = f" ([{T.NOMBRE_ANIMAL[a4]} last], familia {'+'.join(map(str, d['animal_pos'][a4]))})"
    f = ENTENDIMIENTO / "casos y discusion.md"
    with f.open("a", encoding="utf-8") as fh:
        fh.write(f"- **{tipo}/{n}**{extra} {texto}\n")


def quitar_censurado(tipo, n):
    f = RAIZ / "_censurados.txt"
    if f.exists():
        txt = f.read_text(encoding="utf-8")
        nuevo = re.sub(rf"^{tipo}/{n} \|.*\n", "", txt, flags=re.M)
        if nuevo != txt:
            f.write_text(nuevo, encoding="utf-8")


def guardar(tipo, n, prueba=False, forzar=False):
    """Turno 3 del subagente: recibe por stdin las secciones 1 a 6 y una última línea
    "HALLAZGO: ...". Antepone la sección 0 escrita antes de leer (la que ya está en
    el archivo de cuerpo), finaliza y, si sale bien, anota el hallazgo."""
    n = n.zfill(2)
    c = ruta(tipo, n, "cuerpo")
    if not c.exists() or not c.read_text(encoding="utf-8").lstrip().startswith(SECCIONES[0]):
        sys.exit("ERROR: falta la sección 0 en el archivo de cuerpo; tiene que escribirse antes de leer la transcripción")
    previo = c.read_text(encoding="utf-8")
    s0 = previo.split(SECCIONES[1])[0].rstrip()
    lineas = sys.stdin.read().rstrip().splitlines()
    hallazgo = None
    if lineas and lineas[-1].startswith("HALLAZGO:"):
        hallazgo = lineas.pop()[len("HALLAZGO:"):].strip()
    resto = "\n".join(lineas).strip()
    if SECCIONES[1] in resto:
        resto = resto[resto.index(SECCIONES[1]):]
    c.write_text(s0 + "\n\n" + resto + "\n", encoding="utf-8")
    finalizar(tipo, n, prueba, forzar)  # sale con error si algo no valida
    if not prueba:
        quitar_censurado(tipo, n)
        if hallazgo:
            anotar_hallazgo(tipo, n, hallazgo)


def anotar_flujo_nuevo(tipo, n):
    txt = FLUJO_NUEVO.read_text(encoding="utf-8") if FLUJO_NUEVO.exists() else (
        "FLUJO NUEVO — resúmenes hechos con entrevista.py + prompt-resumen.md\n"
        "Los resúmenes que existen y no están en esta lista se hicieron con el flujo\n"
        "anterior y faltan pasar por el nuevo. Lo escribe \"entrevista.py finalizar\".\n\n")
    if not re.search(rf"^{tipo}/{n} \|", txt, re.M):
        txt += f"{tipo}/{n} | {datetime.date.today().isoformat()} | pauta {PAUTA}\n"
    else:
        txt = re.sub(rf"^{tipo}/{n} \|.*$", f"{tipo}/{n} | {datetime.date.today().isoformat()} | pauta {PAUTA}",
                     txt, flags=re.M)
    FLUJO_NUEVO.write_text(txt, encoding="utf-8")


def borrar_transcripciones(tipo=None):
    patron = f"{tipo or '*'}/Transcripciones/Transcripcion - *.txt"
    archivos = sorted(RAIZ.glob(patron))
    for f in archivos:
        f.unlink()
    print(f"borradas {len(archivos)} transcripciones ({patron})")


# ------------------------------------------------------------ main

def _opt(args, nombre):
    if nombre in args:
        i = args.index(nombre)
        v = args[i + 1]
        del args[i:i + 2]
        return v
    return None


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    cmd = a.pop(0)
    if cmd == "bajar" and len(a) >= 2:
        bajar(a[0], a[1:])
    elif cmd == "preparar" and len(a) >= 2:
        cod, gen = _opt(a, "--codigo"), _opt(a, "--genero")
        preparar(a[0], a[1], cod, gen)
    elif cmd == "finalizar" and len(a) >= 2:
        finalizar(a[0], a[1], "--prueba" in a, "--forzar" in a)
    elif cmd == "inicio" and len(a) >= 2:
        inicio(a[0], a[1], [x for x in a[2:] if x.startswith("--")])
    elif cmd == "guardar" and len(a) >= 2:
        guardar(a[0], a[1], "--prueba" in a, "--forzar" in a)
    elif cmd == "validar" and len(a) >= 2:
        validar(a[0], a[1])
    elif cmd == "borrar-transcripciones":
        borrar_transcripciones(a[0] if a else None)
    elif cmd == "compactar" and a:
        p = Path(a[0])
        antes = p.stat().st_size
        p.write_text(compactar_texto(p.read_text(encoding="utf-8")), encoding="utf-8")
        print(f"{p.name}: {antes} → {p.stat().st_size} bytes")
    else:
        sys.exit(__doc__)
