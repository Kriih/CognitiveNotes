#!/usr/bin/env python3
"""Lectura de tipos OPS para las entrevistas de PersonalityTrainer.

Lee el código OPS que viene en el título de un video (ej. "Ni-Fe BP/C(S) MF")
y deriva todo lo que va en el encabezado de un resumen: código en la notación
del proyecto, forma larga de las 11 monedas, stack con polaridad, totem,
animal doblemente activado, etc. Las reglas son las de
"workflow/01 - Lectura del tipo/como-se-lee.md" (sección 3).

Uso:
  python3 tipo.py header TIPO N [código] [género]
                                     encabezado del resumen TIPO/N; código y
                                     género opcionales si el título no los trae
  python3 tipo.py info TIPO N        datos derivados, legibles (para revisar)
  python3 tipo.py parse "título"     igual que info, a partir de un título
  python3 tipo.py test               verifica las reglas sobre casos conocidos
"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent  # .../07 - Entrevistas

ENTREVISTADOR = "presentador del canal (ENFP Male) — MF-Ne/Te-PB/C(S)"
SEPARADOR = "=" * 62

# Animales como par (orientación del Observer, orientación del Decider)
ANIMALES = {"S": ("Oi", "Di"), "P": ("Oe", "De"), "C": ("Oe", "Di"), "B": ("Oi", "De")}
NOMBRE_ANIMAL = {"S": "Sleep", "P": "Play", "C": "Consume", "B": "Blast"}
OPUESTO_ANIMAL = {"S": "P", "P": "S", "C": "B", "B": "C"}

# Totems de la app OPS-elimination-tool (typeGrid.js, TOTEMS): -7..+7
TOTEMS = {
    "SC/BP": ("Owls", "-7"), "SC/PB": ("Hedgehogs", "-5"), "SB/CP": ("Rhinos", "-2"),
    "SB/PC": ("Beavers", "+1"), "CS/BP": ("Turtles", "-6"), "CS/PB": ("Pandas", "-4"),
    "CP/SB": ("Hares", "-0"), "CP/BS": ("Zebras", "+3"), "BS/CP": ("Deer", "-3"),
    "BS/PC": ("Raccoons", "+0"), "BP/SC": ("Otters", "+4"), "BP/CS": ("Kangaroos", "+6"),
    "PC/SB": ("Tigers", "-1"), "PC/BS": ("Foxes", "+2"), "PB/SC": ("Seals", "+5"),
    "PB/CS": ("Dolphins", "+7"),
}

NOMBRE_POSICION = ["Hero", "Parent", "Child", "Inferior"]
NOMBRE_MODALIDAD = {"FF": "Double Feminine", "FM": '"Visual"', "MF": '"Audio"', "MM": "Double Masculine"}
# Etiqueta corta de la modalidad sensorial (para [FF Tester], etc.)
ETIQUETA_MODALIDAD = {"FF": "Tester", "FM": "Visual", "MF": "Audio", "MM": "Kinesthetic"}


def orden_modalidades(mod):
    """Las 4 modalidades de más a menos cercana: la propia, la que comparte la
    letra sensorial, la que comparte la letra del De y la opuesta.
    FF -> Tester > Visual > Audio > Kinesthetic"""
    otra = {"M": "F", "F": "M"}
    s, d = mod
    return [ETIQUETA_MODALIDAD[x] for x in (s + d, s + otra[d], otra[s] + d, otra[s] + otra[d])]


def etiqueta_modalidad(mod):
    """FF -> '[FF Tester/Visual]': la propia y la que comparte la letra sensorial"""
    o = orden_modalidades(mod)
    return f"[{mod} {o[0]}/{o[1]}]"

# Savior pair: "Ni-Fe", "Fi-NI", "Ti - Si", "Ni/Fe"
RX_FUNCIONES = re.compile(r"\b(?P<s1>[NSFT][ieIE])\s*[-/]\s*(?P<s2>[NSFT][ieIE])\b")
# Animales: "BP/C(S)", "SB/P (C)"
RX_ANIMALES = re.compile(r"\b(?P<a12>[SPCB]{2})\s*/\s*(?P<a3>[SPCB])\s*\(\s*(?P<a4>[SPCB])\s*\)")
# Modalidad justo después de los animales: "MF", "FF (Possibly MF)", "MF (Maybe FF?)", "MF or FF"
RX_MODALIDAD = re.compile(
    r"\s*(?P<mod>[FM]{2})\b(?:\s*(?:\(\s*(?:possibly|maybe)\s+(?P<alt1>[FM]{2})\??\s*\)|or\s+(?P<alt2>[FM]{2})\b))?",
    re.IGNORECASE,
)
RX_SOCIAL = re.compile(r"Social Type\s*#?\s*(?P<t1>[1-4])(?:\s*or\s*#?\s*(?P<t2>[1-4]))?", re.IGNORECASE)


def _f(x):
    """'NI' -> 'Ni'"""
    return x[0].upper() + x[1].lower()


def coin(func):
    """'Ni' -> 'Oi', 'Fe' -> 'De'"""
    return ("O" if func[0] in "NS" else "D") + func[1]


def opuesta(func):
    """Ni<->Se, Ne<->Si, Fe<->Ti, Fi<->Te"""
    return {"N": "S", "S": "N", "F": "T", "T": "F"}[func[0]] + ("e" if func[1] == "i" else "i")


class TipoInvalido(ValueError):
    pass


def leer_titulo(titulo):
    """Devuelve dict con s1, s2, animales (4 letras), mod, mod_alt, social, declarado."""
    mf = RX_FUNCIONES.search(titulo)
    ma = RX_ANIMALES.search(titulo)
    if not mf or not ma:
        return None
    mod = alt = None
    fin = ma.end()
    mm = RX_MODALIDAD.match(titulo, ma.end())
    if mm:
        mod = mm["mod"].upper()
        alt = (mm["alt1"] or mm["alt2"] or "").upper() or None
        fin = mm.end()
    ms = RX_SOCIAL.search(titulo)
    social = None
    if ms:
        social = ms["t1"] + (f" o {ms['t2']}" if ms["t2"] else "")
        if ms.start() >= fin:
            fin = ms.end()
    return {
        "s1": _f(mf["s1"]), "s2": _f(mf["s2"]),
        "animales": ma["a12"] + ma["a3"] + ma["a4"],
        "mod": mod, "mod_alt": alt, "social": social,
        "declarado": titulo[mf.start():fin].strip(),
    }


def derivar(s1, s2, animales, mod):
    """Todas las derivaciones de un tipo. mod puede ser None (desconocida)."""
    a1, a2, a3, a4 = animales
    avisos = []
    if len(set(animales)) != 4:
        raise TipoInvalido(f"animales repetidos: {animales}")
    obs = [f for f in (s1, s2) if f[0] in "NS"]
    dec = [f for f in (s1, s2) if f[0] in "FT"]
    if len(obs) != 1 or len(dec) != 1:
        raise TipoInvalido(f"las Savior deben ser un Observer y un Decider: {s1}/{s2}")
    obs, dec = obs[0], dec[0]

    # Stack: estándar si las Savior tienen distinta orientación; jumper si igual
    jumper = s1[1] == s2[1]
    stack = [s1, opuesta(s2), s2, opuesta(s1)] if jumper else [s1, s2, opuesta(s2), opuesta(s1)]

    # Animales: el 1º lo forman las dos Savior; los dos primeros son uno de cada moneda
    if ANIMALES[a1] != (coin(obs), coin(dec)):
        avisos.append(f"el 1º animal debería ser el que forman las Savior ({coin(obs)}+{coin(dec)})")
    if not ({a1, a2} & {"S", "P"} and {a1, a2} & {"C", "B"}):
        avisos.append("los dos primeros animales deberían ser uno de Sleep/Play y uno de Consume/Blast")

    por_coin = {coin(f): f for f in stack}
    apariciones = {f: 0 for f in stack}
    for a in (a1, a2, a3):
        for c in ANIMALES[a]:
            apariciones[por_coin[c]] += 1
    doble = OPUESTO_ANIMAL[a4]
    doble_funcs = [por_coin[c] for c in ANIMALES[doble]]

    polaridad = {}
    if mod:
        m_s, m_de = mod[0], mod[1]
        otra = {"M": "F", "F": "M"}
        for f in stack:
            if f[0] == "S":
                polaridad[f] = m_s
            elif f[0] == "N":
                polaridad[f] = otra[m_s]
            elif f[1] == "e":
                polaridad[f] = m_de
            else:
                polaridad[f] = otra[m_de]

    # Posiciones (vocabulario del usuario, como TypeCastHeroes): 1ª y 2ª Savior,
    # opuesta de la 2ª, opuesta de la 1ª. También en los jumpers (Ne/Fe ->
    # Ne, Fe, Ti, Si), aunque el stack OPS de la línea Funciones los ordene distinto.
    pos = [s1, s2, opuesta(s2), opuesta(s1)]
    posiciones = [f"[{i}.{n} {f}]" for i, (n, f) in enumerate(zip(NOMBRE_POSICION, pos), 1)]
    num_pos = {f: i for i, f in enumerate(pos, 1)}
    # Letras clásicas por la 1ª función: E/I por su orientación; J/P según si la
    # 1ª extravertida (o la 2ª, en un introvertido) es de juicio o de percepción
    obs1 = s1[0] in "NS"
    letras = "E" if s1[1] == "e" else "I"
    clasico = f"[{letras}xx{('P' if obs1 else 'J') if letras == 'E' else ('J' if obs1 else 'P')}]"
    # Posiciones de las dos funciones de cada animal: siempre 1+2, 1+3, 4+2, 4+3
    animal_pos = {a: tuple(sorted(num_pos[por_coin[c]] for c in ANIMALES[a])) for a in animales}

    # Cada animal con sus dos funciones y la polaridad de cada una:
    # [<pol. Observer><pol. Decider> <letra Observer><letra Decider> <Animal>]
    animales_tags = []
    for a in animales:
        o_f, d_f = por_coin[ANIMALES[a][0]], por_coin[ANIMALES[a][1]]
        pol = polaridad.get(o_f, "?") + polaridad.get(d_f, "?")
        animales_tags.append(f"[{pol} {o_f[0]}{d_f[0]} {NOMBRE_ANIMAL[a]}]")
    sav = [s1, s2]
    etiquetas = (
        posiciones
        + [clasico]
        + [f"[Sav {polaridad.get(f, '?')}-{f}]" for f in stack if f in sav]
        + [f"[Dem {polaridad.get(f, '?')}-{f}]" for f in stack if f not in sav]
        + animales_tags
        + [f"[{NOMBRE_ANIMAL[a1]} > {NOMBRE_ANIMAL[a2]}]", f"[{NOMBRE_ANIMAL[a2]} > {NOMBRE_ANIMAL[a3]}]",
           f"[{NOMBRE_ANIMAL[a4]} last]", f"[{NOMBRE_ANIMAL[doble]} doblemente activado]"]
        + ([etiqueta_modalidad(mod)] if mod in ETIQUETA_MODALIDAD else [])
        + ["[Info dom]" if a4 in "SP" else "[Energy dom]", "[Extraverted]" if a4 in "SC" else "[Introverted]"]
        + (["[Jumper]"] if jumper else [])
        + (["[Inferior doblemente activada]"] if pos[3] in doble_funcs else [])
    )

    top = a1 + a2
    largo = "/".join([
        "O" if s1[0] in "NS" else "D",
        coin(dec)[0] + coin(dec)[1],
        coin(obs),
        obs[0],
        dec[0],
        "S" if "S" in top else "P",
        "C" if "C" in top else "B",
        "INFO" if a4 in "SP" else "ENERGY",
        "E" if a4 in "SC" else "I",
        f"{mod[0]}-S" if mod else "?-S",
        f"{mod[1]}-De" if mod else "?-De",
    ])
    cabeza = f"{a1}{a2}/{a3}{a4}"
    return {
        "codigo": f"{mod or '??'}-{s1}/{s2}-{a1}{a2}/{a3}({a4})",
        "largo": largo,
        "stack": stack,
        "jumper": jumper,
        "funciones": "[ " + " / ".join(f"{polaridad.get(f, '?')}-{f}" for f in stack) + " ]",
        "totem": TOTEMS.get(cabeza),
        "doble": doble,
        "doble_funcs": doble_funcs,
        "apariciones": apariciones,
        "ie": "E" if a4 in "SC" else "I",
        "info_energy": "INFO" if a4 in "SP" else "ENERGY",
        "avisos": avisos,
        "animales_tags": animales_tags,
        "posiciones": posiciones,
        "clasico": clasico,
        "animal_pos": animal_pos,
        "inferior_doble": pos[3] in doble_funcs,
        "etiquetas": etiquetas,
    }


# ---------------------------------------------------------------- archivos

def video_ids():
    """id -> (playlist, duración s, título original)"""
    out = {}
    for linea in (RAIZ / "_video_ids.txt").read_text(encoding="utf-8").splitlines():
        if linea.startswith("#") or "|" not in linea:
            continue
        pl, vid, dur, titulo = linea.split("|", 3)
        out.setdefault(vid, (pl, dur, titulo))
    return out


def orden(tipo):
    """N -> dict(id, minutos, archivo)"""
    out = {}
    for linea in (RAIZ / tipo / "_orden_procesamiento.txt").read_text(encoding="utf-8").splitlines():
        m = re.match(r"^(\d+) \| (\S+) \| ([^|]+) \| ([^|]+) \| (Resumen - .*?\.txt)", linea)
        if m:
            out[m[1]] = {"id": m[2], "min": m[3].strip(), "archivo": m[5]}
    return out


def genero(titulo):
    if re.search(r"\bfemale\b", titulo, re.I):
        return "femenino"
    if re.search(r"\bmale\b", titulo.split("Interview")[0], re.I):
        return "masculino"
    return "no indicado"


def encabezado(tipo, n, codigo_video=None, genero_video=None):
    o = orden(tipo)[n]
    titulo = video_ids()[o["id"]][2]
    t = leer_titulo(titulo)
    fuente_codigo = ""
    if not t and codigo_video:
        t = leer_titulo(codigo_video)
        fuente_codigo = " (no está en el título; lo dice el entrevistado en el video)"
    lineas = [
        f"RESUMEN — {titulo}",
        f"Fuente: Personality Trainer — https://www.youtube.com/watch?v={o['id']}",
        f"Playlist: {tipo} · Duración: {o['min']}",
    ]
    if not t:
        lineas += [
            "Tipo declarado en el título: (el título no trae el código completo)",
            "Código (notación del proyecto): ver sección 1",
        ]
    else:
        d = derivar(t["s1"], t["s2"], t["animales"], t["mod"])
        alt = derivar(t["s1"], t["s2"], t["animales"], t["mod_alt"]) if t["mod_alt"] else None
        nota_alt = lambda campo: f"   (en duda: {alt[campo]})" if alt else ""
        jump = "   (jumper: Savior en 1ª y 3ª)" if d["jumper"] else ""
        totem = f"{d['totem'][1]} ({d['totem'][0]})" if d["totem"] else "?"
        mod = t["mod"] or "no indicada"
        if t["mod"] in NOMBRE_MODALIDAD:
            mod = (f"{t['mod']} ({NOMBRE_MODALIDAD[t['mod']]}) · "
                   + " > ".join(orden_modalidades(t["mod"])))
        if t["mod_alt"]:
            mod += f" (en duda: {t['mod_alt']})"
        lineas += [
            f"Tipo declarado en el título: {t['declarado']}{fuente_codigo}",
            f"Código (notación del proyecto): {d['codigo']}{nota_alt('codigo')}",
            f"Monedas: {d['largo']}{nota_alt('largo')}",
            f"Funciones: {d['funciones']}{jump}{nota_alt('funciones')}",
            "Posiciones: " + " ".join(d["posiciones"]) + f"   · letras clásicas: {d['clasico']}",
            "Animales: " + " > ".join(d["animales_tags"])
            + (f"   (en duda: {' > '.join(alt['animales_tags'])})" if alt else ""),
            f"Modalidad: {mod} · Escala del totem: {totem}",
        ]
        if t["social"]:
            lineas.append(f"Tipo social: {t['social']}")
        lineas.append("Etiquetas: " + " ".join(d["etiquetas"]))
        for a in d["avisos"]:
            lineas.append(f"AVISO: {a}")
    lineas += [
        f"Género del entrevistado: {genero_video or genero(titulo)}",
        f"Entrevistador: {ENTREVISTADOR}",
        SEPARADOR,
    ]
    return "\n".join(lineas)


def info(titulo):
    t = leer_titulo(titulo)
    if not t:
        return "sin código OPS reconocible en el título"
    d = derivar(t["s1"], t["s2"], t["animales"], t["mod"])
    ap = ", ".join(f"{f}×{k}" for f, k in d["apariciones"].items())
    return "\n".join([
        f"declarado: {t['declarado']}",
        f"código:    {d['codigo']}" + (f"  (alt {t['mod_alt']})" if t["mod_alt"] else ""),
        f"monedas:   {d['largo']}",
        f"funciones: {d['funciones']}" + ("  jumper" if d["jumper"] else ""),
        f"doblemente activado: {NOMBRE_ANIMAL[d['doble']]} = {' + '.join(d['doble_funcs'])}",
        f"apariciones en los 3 primeros animales: {ap}",
        f"totem: {d['totem']}  ·  social: {t['social']}",
    ] + [f"AVISO: {a}" for a in d["avisos"]])


def test():
    casos = {
        "INFJ Male Kevin Starkey Ni-Fe BP/C(S) MF Interviewed by ENFP Male":
            ("MF-Ni/Fe-BP/C(S)", "O/De/Oi/N/F/P/B/INFO/E/M-S/F-De", "[ F-Ni / F-Fe / M-Ti / M-Se ]", "P"),
        "INFJ Male Alexander Schanne Ni-Ti SC/P(B) FF Interviewed by ENFP Male":
            ("FF-Ni/Ti-SC/P(B)", "O/Di/Oi/N/T/S/C/ENERGY/I/F-S/F-De", "[ M-Ni / F-Fe / M-Ti / F-Se ]", "C"),
        "Entrevistador Ne-Te PB/C(S) MF":
            ("MF-Ne/Te-PB/C(S)", "O/De/Oe/N/T/P/B/INFO/E/M-S/F-De", "[ F-Ne / M-Fi / F-Te / M-Si ]", "P"),
        "INFJ Female Karin S. Ni-Fe BS/C(P) FF (Possibly MF) Interviewed by ENFP Male":
            ("FF-Ni/Fe-BS/C(P)", "O/De/Oi/N/F/S/B/INFO/I/F-S/F-De", "[ M-Ni / F-Fe / M-Ti / F-Se ]", "S"),
        "ISFP Male Aiden A. Fi-NI SC/B(P) FM Social Type 1  Interviewed by ENFP Male":
            ("FM-Fi/Ni-SC/B(P)", "D/Di/Oi/N/F/S/C/INFO/I/F-S/M-De", "[ F-Fi / F-Se / M-Ni / M-Te ]", "S"),
    }
    ok = True
    for titulo, (cod, largo, funcs, doble) in casos.items():
        t = leer_titulo(titulo)
        d = derivar(t["s1"], t["s2"], t["animales"], t["mod"])
        got = (d["codigo"], d["largo"], d["funciones"], d["doble"])
        if got != (cod, largo, funcs, doble) or d["avisos"]:
            ok = False
            print("FALLA:", titulo, got, d["avisos"])
    # Las dos funciones doblemente activadas son siempre las del animal opuesto al último
    for vid, (pl, dur, titulo) in video_ids().items():
        t = leer_titulo(titulo)
        if not t:
            continue
        try:
            d = derivar(t["s1"], t["s2"], t["animales"], t["mod"])
        except TipoInvalido as e:
            print(f"inválido ({pl}): {titulo} -> {e}")
            continue
        dobles = sorted(f for f, k in d["apariciones"].items() if k == 2)
        if dobles != sorted(d["doble_funcs"]):
            ok = False
            print("FALLA doble activación:", titulo)
        for a in d["avisos"]:
            print(f"aviso ({pl}): {titulo} -> {a}")
    print("OK" if ok else "HAY FALLAS")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    cmd = sys.argv[1]
    if cmd == "header":
        extra = sys.argv[4] if len(sys.argv) > 4 and sys.argv[4] else None
        gen = sys.argv[5] if len(sys.argv) > 5 else None
        print(encabezado(sys.argv[2], sys.argv[3].zfill(2), extra, gen))
    elif cmd == "info":
        o = orden(sys.argv[2])[sys.argv[3].zfill(2)]
        print(info(video_ids()[o["id"]][2]))
    elif cmd == "parse":
        print(info(sys.argv[2]))
    elif cmd == "test":
        test()
    else:
        sys.exit(__doc__)
