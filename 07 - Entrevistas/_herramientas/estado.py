#!/usr/bin/env python3
"""Recalcula _progreso.txt contando los resúmenes escritos en cada carpeta.

Conserva el bloque "NOTAS" que haya al final del archivo (todo lo que va
después de una línea que empieza con "NOTAS").
Uso: python3 estado.py ["texto para la línea Próximo"]
"""
import os, re, sys, datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
prog = RAIZ / "_progreso.txt"
notas = ""
if prog.exists():
    txt = prog.read_text(encoding="utf-8")
    m = re.search(r"^NOTAS.*", txt, re.M | re.S)
    if m:
        notas = m.group(0)
pend = [l.split("|")[0].strip() for l in (RAIZ / "_pendientes.txt").read_text(encoding="utf-8").splitlines()
        if re.match(r"^[A-Z]{4}/\d+ \|", l)]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from entrevista import PAUTA  # versión vigente del formato
nuevo = set()
if (RAIZ / "_flujo_nuevo.txt").exists():
    # solo cuentan los hechos con la versión vigente de la pauta
    nuevo = set(re.findall(rf"^([A-Z]{{4}}/\d+) \|.*\| pauta {re.escape(PAUTA)}$",
                           (RAIZ / "_flujo_nuevo.txt").read_text(encoding="utf-8"), re.M))
filas, th, tt, tp, tn, tv, tb = [], 0, 0, 0, 0, 0, 0
detalle = []
for d in sorted(p for p in RAIZ.iterdir() if p.is_dir() and not p.name.startswith("_")):
    orden = (d / "_orden_procesamiento.txt").read_text(encoding="utf-8")
    total = len(re.findall(r"^\d+ \|", orden, re.M))
    archivos = re.findall(r"^(\d+) \| \S+ \|.*?\| (Resumen - .*?\.txt)", orden, re.M)
    hechos_n = [n for n, a in archivos if (d / a).exists()]
    hechos = len(hechos_n)
    nuevos = [n for n in hechos_n if f"{d.name}/{n}" in nuevo]
    viejos = [n for n in hechos_n if f"{d.name}/{n}" not in nuevo]
    bajados = [n for n, a in archivos if not (d / a).exists()
               and (d / "Transcripciones" / a.replace("Resumen - ", "Transcripcion - ", 1)).exists()]
    p = sum(1 for x in pend if x.startswith(d.name + "/"))
    filas.append(f"{d.name:<6} {hechos:>3} / {total:<3}  flujo nuevo: {len(nuevos):>2} · "
                 f"por pasar al nuevo: {len(viejos):>2} · bajados sin resumen: {len(bajados):>2} · "
                 f"error: {p}")
    if viejos:
        detalle.append(f"  {d.name} por pasar al flujo nuevo: {', '.join(viejos)}")
    if bajados:
        detalle.append(f"  {d.name} transcripción bajada, falta el resumen: {', '.join(bajados)}")
    th, tt, tp = th + hechos, tt + total, tp + p
    tn, tv, tb = tn + len(nuevos), tv + len(viejos), tb + len(bajados)
proximo = sys.argv[1] if len(sys.argv) > 1 else "ver orden de trabajo en la pauta"
out = [
    "PROGRESO — 07 - Entrevistas",
    f"Actualizado: {datetime.date.today().isoformat()} (generado con _herramientas/estado.py)",
    "",
    f"Estado: {th} de {tt} entrevistas individuales resumidas · {tp} pendientes por error (ver _pendientes.txt)",
    f"Flujo nuevo (pauta {PAUTA}, ver _flujo_nuevo.txt): {tn} hechos · {tv} resúmenes del flujo anterior por pasar al nuevo"
    f" · {tb} transcripciones bajadas sin resumen",
    f"Próximo: {proximo}",
    "",
    "TIPO   HECHOS / TOTAL",
    *filas,
    "",
    "DETALLE (números de entrevista)",
    *(detalle or ["  nada"]),
    "",
    f"Paneles (sin asignar): {len(re.findall(r'^[A-Za-z0-9_-]{11} [|]', (RAIZ/'_paneles.txt').read_text(encoding='utf-8'), re.M))}",
    f"Excluidos (no son entrevistas): {len(re.findall(r'^[A-Za-z0-9_-]{11} [|]', (RAIZ/'_excluidos.txt').read_text(encoding='utf-8'), re.M))}",
    "",
]
prog.write_text("\n".join(out) + ("\n" + notas if notas else ""), encoding="utf-8")
print("\n".join(out))
