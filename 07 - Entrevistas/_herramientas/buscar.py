#!/usr/bin/env python3
"""Busca entrevistas por etiquetas, sin leer los resúmenes.

Las etiquetas se calculan con tipo.py a partir del código de cada entrevista
(_orden_procesamiento.txt), así que la búsqueda cubre las 426 entrevistas,
tengan o no resumen. Las condiciones se combinan con Y.

Uso:
  buscar.py TÉRMINO [TÉRMINO ...] [opciones]
    TÉRMINO   "[Play last]"       etiqueta exacta (con corchetes)
              "Inferior Si"       parte de alguna etiqueta (sin corchetes)
              "no:Jumper"         que NO tenga una etiqueta con eso
  --tipo ENTP        solo esa carpeta (se puede repetir)
  --hechos           solo entrevistas con resumen
  --texto PALABRA    además, que el cuerpo del resumen contenga PALABRA
                     (muestra cuántas veces); implica --hechos
  --contar           solo totales por tipo
  --etiquetas TIPO NN   lista las etiquetas de una entrevista

Ejemplos:
  buscar.py "[Inferior doblemente activada]" "4.Inferior Si" "[FF Tester/Visual]"
  buscar.py "[Play last]" ExxP --contar
  buscar.py "Sleep doblemente" --texto rutina
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tipo as T  # noqa: E402
from entrevista import RAIZ, todas_las_entrevistas  # noqa: E402

RX_CODIGO = re.compile(r"^(?P<mod>[FM]{2}|\?\?)-(?P<s1>[NSFT][ie])/(?P<s2>[NSFT][ie])-"
                       r"(?P<a1>[SPCB])(?P<a2>[SPCB])/(?P<a3>[SPCB])\((?P<a4>[SPCB])\)")


def etiquetas(codigo):
    m = RX_CODIGO.match(codigo.strip())
    if not m:
        return None
    mod = None if m["mod"] == "??" else m["mod"]
    try:
        d = T.derivar(m["s1"], m["s2"], m["a1"] + m["a2"] + m["a3"] + m["a4"], mod)
    except T.TipoInvalido:
        return None
    return d["etiquetas"]


def version_resumen():
    f = RAIZ / "_flujo_nuevo.txt"
    if not f.exists():
        return {}
    return dict(re.findall(r"^([A-Z]{4}/\d+) \|.*\| pauta (\S+)$", f.read_text(encoding="utf-8"), re.M))


def coincide(term, tags):
    neg = term.startswith("no:")
    term = term[3:] if neg else term
    if term.startswith("["):
        hit = term.lower() in (t.lower() for t in tags)
    else:
        hit = any(term.lower() in t.lower() for t in tags)
    return hit != neg


def main(args):
    if not args:
        sys.exit(__doc__)
    if args[0] == "--etiquetas":
        tipo, n = args[1], args[2].zfill(2)
        for t, k, c, archivo, titulo in todas_las_entrevistas():
            if (t, k) == (tipo, n):
                print(f"{t}/{k} {c}\n" + " ".join(etiquetas(c) or ["(código no reconocido)"]))
        return
    tipos, texto, hechos, contar, terms = [], None, False, False, []
    i = 0
    while i < len(args):
        a = args[i]
        if a == "--tipo":
            tipos.append(args[i + 1].upper()); i += 1
        elif a == "--texto":
            texto = args[i + 1]; hechos = True; i += 1
        elif a == "--hechos":
            hechos = True
        elif a == "--contar":
            contar = True
        else:
            terms.append(a)
        i += 1
    versiones = version_resumen()
    filas, sin_codigo, por_tipo = [], 0, {}
    for t, k, c, archivo, titulo in todas_las_entrevistas():
        if tipos and t not in tipos:
            continue
        tags = etiquetas(c)
        if tags is None:
            sin_codigo += 1
            continue
        if not all(coincide(x, tags) for x in terms):
            continue
        ruta = RAIZ / t / archivo
        existe = ruta.exists()
        if hechos and not existe:
            continue
        veces = ""
        if texto:
            cuerpo = ruta.read_text(encoding="utf-8").split("=" * 62, 1)[-1]
            n = len(re.findall(re.escape(texto), cuerpo, re.I))
            if not n:
                continue
            veces = f"  «{texto}» ×{n}"
        estado = f"resumen {versiones[f'{t}/{k}']}" if f"{t}/{k}" in versiones else (
            "resumen viejo" if existe else "sin resumen")
        filas.append(f"{t}/{k}  {c:<18} {estado:<14}{veces}")
        por_tipo.setdefault(t, [0, 0])
        por_tipo[t][0] += 1
        por_tipo[t][1] += existe
    if contar:
        for t, (n, h) in sorted(por_tipo.items()):
            print(f"{t}  {n:>3}  (con resumen: {h})")
    else:
        print("\n".join(filas))
    total = sum(n for n, h in por_tipo.values())
    con = sum(h for n, h in por_tipo.values())
    print(f"-- {total} entrevistas ({con} con resumen)"
          + (f" · {sin_codigo} sin código reconocible, no evaluadas" if sin_codigo and not hechos else ""))


if __name__ == "__main__":
    main(sys.argv[1:])
