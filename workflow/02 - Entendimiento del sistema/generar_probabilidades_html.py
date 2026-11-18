#!/usr/bin/env python3
"""Genera probabilidades.html desde modelo_probabilidades.py.

Uso:
  python3 generar_probabilidades_html.py     escribe probabilidades.html en esta carpeta

Sin recursos externos: CSS y gráficos SVG van dentro del archivo.
Pauta del documento: ver la sección "Rúbrica" del entendimiento.
"""
import math
import re
from pathlib import Path

import modelo_probabilidades as M

RUTA = Path(__file__).resolve().parent
SIGMA = M.SIGMA_DEFAULT
configs, _ = M.modelo(SIGMA)
dist = M.distancia(configs)
ult = M.ultimo_animal(configs)
sens = {s: M.distancia(M.modelo(s)[0]) for s in (1.0, 1.5, 2.0)}
N = 424

# Orden de grupos de la rúbrica: IxxP, ExxP, IxxJ, ExxJ.
GRUPOS_ORDEN = ["IxxP", "ExxP", "IxxJ", "ExxJ"]
ORDEN_TIPOS = ["INFJ", "INTJ", "ISTJ", "ISFJ", "INTP", "ISTP", "ISFP", "INFP",
               "ENTJ", "ESTJ", "ESFJ", "ENFJ", "ENTP", "ENFP", "ESTP", "ESFP"]
NIVEL = {0: "central", 1: "medio", 2: "extremo"}
NOMBRE_ANIMAL = {"S": "Sleep", "P": "Play", "C": "Consume", "B": "Blast"}

# Grupos por letra: Savior válidos (con una pareja de ejemplo), inferior y animales que la usan.
GRUPOS = {
    "IxxP": {"savior": {"C": ("Ti", "Se"), "S": ("Ti", "Ni")}, "inferior": "De",
             "usan": "Play y Blast", "tipos": "ISTP, INTP, ISFP, INFP"},
    "ExxP": {"savior": {"C": ("Ne", "Fi"), "P": ("Ne", "Te")}, "inferior": "Oi",
             "usan": "Sleep y Blast", "tipos": "ENFP, ENTP, ESFP, ESTP"},
    "IxxJ": {"savior": {"B": ("Ni", "Fe"), "S": ("Ni", "Ti")}, "inferior": "Oe",
             "usan": "Play y Consume", "tipos": "INFJ, INTJ, ISTJ, ISFJ"},
    "ExxJ": {"savior": {"B": ("Te", "Ni"), "P": ("Te", "Se")}, "inferior": "Di",
             "usan": "Sleep y Consume", "tipos": "ENTJ, ESTJ, ENFJ, ESFJ"},
}


def pct(x, dec=1):
    return f"{x*100:.{dec}f}".replace(".", ",")


def num(x, dec=1):
    return f"{x:.{dec}f}".replace(".", ",")


def etiqueta_orden(o):
    """'CSPB' -> 'CS/P(B)', la notación de los títulos."""
    return f"{o[:2]}/{o[2]}({o[3]})"


def cfg(tipo, pareja, sex, orden):
    return next(c for c in configs if c["tipo"] == tipo and c["pareja"] == pareja
                and c["sexualidad"] == sex and c["orden"] == orden)


ej1 = cfg("INFJ", "Ni/Ti", "FM", "SCPB")
ej2 = cfg("INFJ", "Ni/Fe", "FM", "BPCS")
top = sorted(configs, key=lambda c: -c["p"])[:6]
bottom = sorted(configs, key=lambda c: c["p"])[:6]


# ---------------------------------------------------------------- grupos

def ordenes_grupo(grupo):
    """Los 8 órdenes válidos del grupo, con su Savior, uso y nivel."""
    out = []
    for letra, par in GRUPOS[grupo]["savior"].items():
        for o in M.ordenes(par):
            out.append({"savior": letra, "par": par, **o})
    return out


def reparto(grupo, sigma):
    """Reparto de los 8 órdenes en 100; las dos familias de Savior pesan igual."""
    pesos = {}
    for letra, par in GRUPOS[grupo]["savior"].items():
        for o in M.pesos_orden(par, sigma):
            pesos[o["orden"]] = 0.5 * o["p"]
    tot = sum(pesos.values())
    return {k: 100 * v / tot for k, v in pesos.items()}


def suma_nivel(grupo, nivel, sigma=SIGMA):
    r = reparto(grupo, sigma)
    niv = {o["orden"]: o["d"] for o in ordenes_grupo(grupo)}
    return sum(v for k, v in r.items() if niv[k] == nivel)


# ---------------------------------------------------------------- gráficos

def svg(w, h, cuerpo_svg, titulo):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{titulo}" class="grafico">'
            f'{cuerpo_svg}</svg>')


def curva_normal(sigma, x):
    return 2 * math.exp(-(x ** 2) / (2 * sigma ** 2)) / (sigma * math.sqrt(2 * math.pi))


def grafico_curva():
    W, H, L, R, T, B = 640, 340, 56, 20, 16, 62
    xmax, ymax = 3.2, 0.62
    px = lambda x: L + (W - L - R) * x / xmax
    py = lambda y: T + (H - T - B) * (1 - y / ymax)
    out = []
    for x0, x1, color in [(0, 0.5, "var(--c1)"), (0.5, 1.5, "var(--c2)"), (1.5, xmax, "var(--c3)")]:
        out.append(f'<rect x="{px(x0):.1f}" y="{T}" width="{px(x1)-px(x0):.1f}" '
                   f'height="{H-T-B}" fill="{color}" opacity="0.13"/>')
    out.append(f'<line x1="{L}" y1="{H-B}" x2="{W-R}" y2="{H-B}" class="eje"/>')
    out.append(f'<line x1="{L}" y1="{T}" x2="{L}" y2="{H-B}" class="eje"/>')
    for d in (0, 1, 2, 3):
        out.append(f'<text x="{px(d):.1f}" y="{H-B+18}" class="marca" text-anchor="middle">d = {d}</text>')
    out.append(f'<text x="{(L+W-R)/2:.0f}" y="{H-14}" class="marca" text-anchor="middle">'
               f'distancia d: uso temprano de la función inferior</text>')
    for sg, clase, dash in [(1.0, "trazo-suave", "1,5"), (2.0, "trazo-suave", "5,4"), (1.5, "trazo", None)]:
        pts = " ".join(f"{px(i*xmax/200):.1f},{py(curva_normal(sg, i*xmax/200)):.1f}"
                       for i in range(201))
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        out.append(f'<polyline points="{pts}" class="{clase}"{extra} fill="none"/>')
    for d, (nombre, color) in {0: ("central", "var(--c1)"), 1: ("medio", "var(--c2)"),
                               2: ("extremo", "var(--c3)")}.items():
        y = curva_normal(SIGMA, d)
        out.append(f'<circle cx="{px(d):.1f}" cy="{py(y):.1f}" r="5" fill="{color}" class="punto"/>')
        out.append(f'<text x="{px(d)+8:.1f}" y="{py(y)-8:.1f}" class="etiqueta-grafico">'
                   f'{nombre}: {pct(dist[d], 0)} %</text>')
    out.append(f'<text x="{W-R-4}" y="{T+14}" class="marca" text-anchor="end">'
               f'línea sólida: σ = 1,5 · punteadas: σ = 1 y σ = 2</text>')
    return svg(W, H, "".join(out), "Curva normal de la distancia d")


def grafico_categorias():
    W, H, L, B = 640, 300, 56, 56
    cats = [(0, "central"), (1, "medio"), (2, "extremo")]
    series = [(1.0, "var(--s1)"), (1.5, "var(--s2)"), (2.0, "var(--s3)")]
    ymax = 80
    gw = (W - L - 20) / len(cats)
    bw = 22
    out = [f'<line x1="{L}" y1="{H-B}" x2="{W-20}" y2="{H-B}" class="eje"/>']
    for i, (d, nombre) in enumerate(cats):
        x0 = L + gw * i + gw / 2 - (len(series) * bw) / 2
        for j, (sg, color) in enumerate(series):
            v = sens[sg][d] * 100
            h = (H - B - 30) * v / ymax
            x = x0 + j * bw
            out.append(f'<rect x="{x:.1f}" y="{H-B-h:.1f}" width="{bw-4}" height="{h:.1f}" fill="{color}"/>')
            out.append(f'<text x="{x+(bw-4)/2:.1f}" y="{H-B-h-5:.1f}" class="valor-grafico" '
                       f'text-anchor="middle">{pct(sens[sg][d], 0)}</text>')
        out.append(f'<text x="{L+gw*i+gw/2:.1f}" y="{H-B+20}" class="marca" text-anchor="middle">{nombre}</text>')
    for k, (t, c) in enumerate([("σ = 1", "var(--s1)"), ("σ = 1,5", "var(--s2)"), ("σ = 2", "var(--s3)")]):
        out.append(f'<rect x="{L+k*110}" y="{H-18}" width="12" height="12" fill="{c}"/>')
        out.append(f'<text x="{L+k*110+18}" y="{H-7}" class="marca">{t}</text>')
    out.append(f'<text x="{L-8}" y="12" class="marca" text-anchor="end">%</text>')
    return svg(W, H, "".join(out), "Peso de cada categoría de orden según sigma")


def grafico_ultimo():
    W, L, RW, row, top_ = 640, 96, 14, 22, 14
    H = top_ + row * len(ORDEN_TIPOS) + 56
    colores = {"S": "var(--s1)", "B": "var(--s2)", "P": "var(--s3)", "C": "var(--s4)"}
    anchoPista = W - L - RW
    out = []
    for i, t in enumerate(ORDEN_TIPOS):
        y = top_ + i * row
        out.append(f'<text x="{L-8}" y="{y+15}" class="marca" text-anchor="end">{t}</text>')
        x = L
        for letra in ("S", "B", "P", "C"):
            v = ult[t].get(letra, 0)
            w = anchoPista * v
            out.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{row-5}" fill="{colores[letra]}"/>')
            if v >= 0.07:
                out.append(f'<text x="{x+w/2:.1f}" y="{y+14}" class="valor-grafico" text-anchor="middle">'
                           f'{letra} {pct(v, 0)}</text>')
            x += w
    yl = top_ + row * len(ORDEN_TIPOS) + 14
    for k, letra in enumerate(("S", "B", "P", "C")):
        out.append(f'<rect x="{L+k*100}" y="{yl}" width="12" height="12" fill="{colores[letra]}"/>')
        out.append(f'<text x="{L+k*100+18}" y="{yl+10}" class="marca">último = {letra}</text>')
    return svg(W, H, "".join(out), "Último animal por tipo")


# ---------------------------------------------------------------- observaciones

# Por orden: qué se manifiesta, cómo influye en la persona, cómo lo perciben otros y referencia.
# "Lo perciben otros" sale de la sección "cómo se ve desde afuera" de las guías de tipo
# (ISTP, ENFP, INFJ, ESTJ) y de las notas de los casos. Las referencias son cualitativas.
OBSERVACIONES = {
    "IxxP": {
        "CSBP": dict(manifiesta="La energía social aparece después de la lógica: Ti y Se primero, y Play cierra. Se escucha antes de hablar y se suelta cuando ya tiene el panorama.",
                     influye="Sociabilidad sin urgencia; la inferior no pesa en el arranque, así que el desgaste social es moderado.",
                     perciben="Lo ven tranquilo y de pocas palabras, que al final se integra a la conversación. La sociabilidad se nota aprendida, no como primera reacción.",
                     ref="ISTP/04 (Play último; sensibilidad al clima de la tribu)."),
        "CSPB": dict(manifiesta="Sleep segundo organiza; la inferior llega después y se nota como ajuste.",
                     influye="Concentración en el criterio propio; la inferior aparece cuando el grupo lo exige.",
                     perciben="Lo ven concentrado y poco expresivo al principio. El ajuste social llega tarde y puede parecer desconexión.",
                     ref="—"),
        "CPSB": dict(manifiesta="Play temprano: la preocupación por la tribu aparece antes que la lógica, y Sleep tercero la sostiene.",
                     influye="Presión social temprana, con una lógica que ordena después.",
                     perciben="Se nota la fluidez social y el camuflaje. A veces lo ven como alguien que se adapta rápido, sin que se note el costo.",
                     ref="ISTP/02 (Play segundo; Fe dentro de Play como facilidad social, con oscilación emocional ante el conflicto)."),
        "CPBS": dict(manifiesta="Imagen y fluidez social como exigencia constante desde el inicio; Sleep queda como refugio que se usa poco.",
                     influye="Desgaste alto: puede agotarse y necesitar descanso largo. La energía se gasta rápido en situaciones sociales intensas.",
                     perciben="Lo ven muy atento al clima y al juicio ajeno. El cansancio se nota después de los eventos, y a veces se confunde con un ENFP o un INFJ.",
                     ref="ISTP/17 (Sleep último; Fe inferior entrenada como habilidad social estratégica)."),
        "SCPB": dict(manifiesta="Consume temprano, con foco en hechos y experiencias; Play tercero, con la inferior llegando tarde; Blast al final.",
                     influye="La inferior aparece como ajuste. La persona se mueve más por datos y experiencias que por la imagen.",
                     perciben="Lo ven involucrado con lo práctico, y se abre al grupo cuando hace falta.",
                     ref="—"),
        "SCBP": dict(manifiesta="Consume y Blast antes que la inferior; Play al final, como cierre social.",
                     influye="Poco desgaste social: la energía de grupo sale al final.",
                     perciben="Lo ven reservado al principio y luego sociable. El cierre es amable.",
                     ref="—"),
        "SBPC": dict(manifiesta="Blast y Play tempranos: el componente lento domina la secuencia. Reacciona al clima del grupo y a las emociones ajenas antes de pensar; Consume queda como salida.",
                     influye="Hipervigilancia del clima. Agotamiento y necesidad de recogerse; la lógica llega tarde.",
                     perciben="Lo ven tenso o susceptible, con estallidos cortos. A veces brusco ante invasiones del grupo, con dificultad para explicarse.",
                     ref="ISTP/15 (Consume último; hipervigilancia del clima de la tribu y miedo a dañarla)."),
        "SBCP": dict(manifiesta="Blast temprano con Fe: se nota la tensión del grupo. Consume tercero y Play al cierre.",
                     influye="Tensión moderada del clima; el cierre social ayuda a descargar.",
                     perciben="Lo ven atento a las tensiones y luego sociable. Puede pasar por reservado con momentos de estallido.",
                     ref="ISTP/01 (Play último, jumper; preocupación intensa por la reputación; tensión, el modelo lo ubica medio)."),
    },
    "ExxP": {
        "CPSB": dict(manifiesta="Play temprano; Sleep tercero, con la inferior lejos del arranque; Blast al final.",
                     influye="Desgaste moderado. La inferior aparece cuando hace falta, con el Savior sosteniendo.",
                     perciben="Lo ven competente sin prioridad en las rutinas: se usa poco y sale bien cuando sale.",
                     ref="ESFP/02 (Blast último; competente sin prioridad, sale bien cuando sale)."),
        "CPBS": dict(manifiesta="Play temprano; Blast tercero; Sleep último, donde queda el refugio de rutina.",
                     influye="La persona descansa poco en su propia rutina. Puede costarle dormir o cerrarse a solas.",
                     perciben="Lo ven activo y sociable; cuando se queda sola se nota la fatiga. Puede parecer que nunca se detiene.",
                     ref="ESTP/06 (Sleep último; la inferior sale fluida en Blast y casi nula en Sleep)."),
        "PCSB": dict(manifiesta="Consume temprano, con conexión y recolección; Sleep tercero; Blast al final.",
                     influye="La inferior aparece como ajuste después de Consume. Buen balance.",
                     perciben="Lo ven con energía de conexión y luego con pausa. A veces la inferior se nota en la forma de planificar.",
                     ref="ENFP/01 (jumper, Blast último; el Fi se vive con claridad como Demon)."),
        "PCBS": dict(manifiesta="Consume temprano; Blast tercero; Sleep último.",
                     influye="Igual que CPBS en un jumper, con Consume al inicio: la rutina llega al final.",
                     perciben="Lo ven muy activo socialmente y reservado en la rutina.",
                     ref="—"),
        "PBCS": dict(manifiesta="Blast temprano: la inferior en 2º. Consume tercero y Sleep último.",
                     influye="Presión de la inferior en la forma de lidiar con el grupo. Sleep como refugio que cuesta.",
                     perciben="Lo ven cuidadoso y tenso. El cansancio aparece cuando se le exige.",
                     ref="ESFP/01 (jumper, Sleep último; la inferior se nota en que no detecta patrones)."),
        "PBSC": dict(manifiesta="Blast y Sleep tempranos: la inferior en la ruta dos veces, con rutina y clima. Consume como salida.",
                     influye="Desgaste doble: puede necesitar retirarse para recuperarse.",
                     perciben="Lo ven ansioso por la rutina y atento al grupo a la vez. Es difícil de leer por los cambios.",
                     ref="—"),
        "CSPB": dict(manifiesta="Sleep segundo: rutina y orden como exigencia temprana. Play tercero y Blast último.",
                     influye="Presión de rutina y cuidado personal. El cansancio llega cuando se rompe el orden.",
                     perciben="Lo ven como alguien que cuida hábitos y espacios, y se incomoda si cambian el plan. Con Si masculino, la guía advierte que se confunde con un ISTJ o un ISFJ.",
                     ref="—"),
        "CSBP": dict(manifiesta="Sleep y Blast tempranos: rutina y estado interno como exigencia desde el inicio. Play al final, como salida.",
                     influye="Presión constante, con compensaciones fuertes desde la función demonio. El esfuerzo se ve y agota.",
                     perciben="Lo ven ordenado con esfuerzo, rígido en lo cotidiano y muy exigente consigo mismo. El desgaste se nota.",
                     ref="ENFP/18 (Play último; Si como presión constante y lucha por mejorar). ESFP/10 (Play último; Ni exigido, con resultados: tensión, a favor de desarrollo)."),
    },
    "IxxJ": {
        "BSPC": dict(manifiesta="Sleep y Blast tempranos, sin inferior. Play tercero y Consume último: la inferior llega tarde.",
                     influye="Vida interna estable. La inferior se usa cuando hace falta, por ejemplo ante un cambio de plan.",
                     perciben="Lo ven estable y con criterio, y a veces reacio a lo nuevo hasta que lo prueba. La guía de INFJ habla de un “no” automático a planes nuevos, que se ablanda si lo sorprenden.",
                     ref="—"),
        "BSCP": dict(manifiesta="Consume tercero y Play al cierre: la inferior se usa como cierre de la jornada.",
                     influye="Pocas exigencias tempranas. La energía externa llega al final.",
                     perciben="Lo ven reservado y luego curioso o sociable. En el INFJ, la inferior se nota en el “no” que se ablanda cuando lo sorprenden.",
                     ref="ISFJ/06 (Play último; inferior Ne vivida como certeza). INFJ/09 (Play último; ciclo de desgaste con Se; tensión, el modelo lo ubica central)."),
        "SBPC": dict(manifiesta="Blast segundo: visión y marco interno primero. Play tercero y Consume final.",
                     influye="El criterio interno se activa primero; la inferior de experiencia llega tarde.",
                     perciben="Lo ven con visión y poco práctico en lo inmediato, y luego se abre.",
                     ref="INFJ/10 (Consume último con Blast doble; el Consume bloqueado, sin urgencia por salir a buscar datos)."),
        "SBCP": dict(manifiesta="Blast segundo; Consume tercero; Play al final.",
                     influye="Poca presión de la inferior; el cierre social es amable.",
                     perciben="Lo ven concentrado y luego conversador. Se abren de a poco.",
                     ref="—"),
        "BPSC": dict(manifiesta="Play segundo: la inferior temprana en la energía social; Sleep tercero; Consume al final.",
                     influye="Presión social. La inferior se nota en la exigencia de conexión y en el cansancio.",
                     perciben="Lo ven sociable con esfuerzo; el cansancio es visible.",
                     ref="—"),
        "BPCS": dict(manifiesta="Play y Consume tempranos: la inferior en 2º y 3º. Sleep al final, donde queda la vida interna.",
                     influye="Exigencia social y energética desde el inicio. El cansancio aparece y el descanso cuesta.",
                     perciben="Lo ven muy sociable y a la vez agotado. Se nota el pánico ante cambios pequeños de plan que describe la guía de INFJ.",
                     ref="INFJ/02 (Sleep último; responde bien al caos grande, pero entra en pánico ante cambios pequeños de plan). ISTJ/03 (Sleep último; Play doble con Ne)."),
        "SCBP": dict(manifiesta="Consume segundo: la inferior temprana. Blast tercero y Play al cierre.",
                     influye="Presión moderada en la energía externa; el cierre social ayuda.",
                     perciben="Lo ven práctico y atento a lo que se puede medir. Luego se abre.",
                     ref="—"),
        "SCPB": dict(manifiesta="Consume y Play tempranos; Blast al final. Es el lagarto de cristal: la inferior extravertida funciona como exigencia temprana.",
                     influye="Sobrecarga de energía externa. La vida interna queda al final y la persona se concentra en lo práctico con mucho esfuerzo.",
                     perciben="Lo ven cálido y con mucha energía al principio, y luego como un bloque pesado que cuesta poner en marcha. La guía lo describe como saltar a conclusiones sin explicar el contexto ni avisar cuando cambian de plan.",
                     ref="INFJ/04 e INFJ/13 (Blast último; exigencia que se puede entrenar). INTJ/04 (Blast último; consumo intenso pero impreciso)."),
    },
    "ExxJ": {
        "BSPC": dict(manifiesta="Sleep temprano: decisiones internas, valores y coherencia pesan antes que la acción. Consume al final.",
                     influye="Presión de valor propio, que se nota en la vida cotidiana y en los vínculos.",
                     perciben="Lo ven serio, con criterio firme. Les cuesta responder qué sienten: la guía de ESTJ habla de un rodeo teórico cuando se les pregunta por lo afectivo.",
                     ref="ESTJ/04 (Consume último; Sleep en 2º, con Fi inferior como herida y miedo a no valer). ENTJ/02 (Consume último; Fi inferior móvil, siempre cambiando de dirección)."),
        "BSCP": dict(manifiesta="Sleep y Consume tempranos: la inferior en 2º y 3º. Play al final.",
                     influye="Presión interna doble. El valor personal se vuelve exigencia y cuesta cambiar juicios.",
                     perciben="Lo ven muy firmes y con dificultad para expresar lo que sienten. Si se les presiona, se cierran.",
                     ref="ESTJ/08 (Play último; se ve competente sin prioridad: tensión, el modelo lo ubica extremo)."),
        "BPSC": dict(manifiesta="Play segundo sostiene la energía. Sleep tercero, con la inferior; Consume último.",
                     influye="Energía social primero, decisión interna después. Desgaste moderado.",
                     perciben="Lo ven sociables y decididos. El criterio interno aparece después y sorprende.",
                     ref="—"),
        "BPCS": dict(manifiesta="Play temprano; Consume tercero, con la inferior; Sleep último.",
                     influye="Sleep último: cuesta dormirse y poner límites. El cierre del día es cuando reaccionan.",
                     perciben="Lo ven con energía social y sensibles a los límites. A veces se nota irritabilidad al final del día.",
                     ref="ENTJ/05 (Sleep último; el último débil solo en la inferior Fi; tensión, el modelo lo ubica central)."),
        "PCSB": dict(manifiesta="Consume y Sleep tempranos: la inferior dos veces cerca del inicio. Blast al final.",
                     influye="Presión sobre el valor propio. El estilo de decidir se vuelve tajante o se cierra.",
                     perciben="Lo ven con mucha conexión y reserva interna. A veces no se sabe qué sienten.",
                     ref="ESFJ/01 (Blast último, jumper; lo usa con naturalidad en versión suave: tensión, el modelo lo ubica extremo)."),
        "PCBS": dict(manifiesta="Consume temprano, con la inferior en 2º; Blast tercero; Sleep último.",
                     influye="Presión moderada del valor propio. El descanso llega con el cierre.",
                     perciben="Lo ven sociables al inicio y sensibles después.",
                     ref="—"),
        "PBSC": dict(manifiesta="Blast segundo; Sleep tercero, con la inferior; Consume final.",
                     influye="Desgaste moderado. Las decisiones internas llegan después.",
                     perciben="Lo ven práctico y con criterio, y luego reflexivo.",
                     ref="—"),
        "PBCS": dict(manifiesta="Blast segundo; Consume tercero, con la inferior; Sleep último.",
                     influye="El descanso y el límite llegan tarde.",
                     perciben="Lo ven activos. La reflexión aparece al final.",
                     ref="—"),
    },
}


def tabla_observaciones(grupo):
    """Bloques con las cuatro lecturas de los 8 órdenes de un grupo, de central a extremo."""
    bloques = []
    ords = sorted(ordenes_grupo(grupo), key=lambda o: (o["d"], o["savior"]))
    for o in ords:
        k = o["orden"]
        inf = M.animales_inferiores(o["par"])
        pos = []
        for i, nombre in ((1, "2º"), (2, "3º")):
            if k[i] in inf:
                pos.append(f"{nombre} {NOMBRE_ANIMAL[k[i]]}")
        donde = ", ".join(pos) if pos else "ni en 2º ni en 3º"
        x = OBSERVACIONES[grupo][k]
        bloques.append(
            f"<div class='orden'><h4>{etiqueta_orden(k)} · {NIVEL[o['d']]} · inferior: {donde}</h4>"
            f"<dl><dt>Se manifiesta</dt><dd>{x['manifiesta']}</dd>"
            f"<dt>Influye en la persona</dt><dd>{x['influye']}</dd>"
            f"<dt>Lo perciben otros</dt><dd>{x['perciben']}</dd>"
            f"<dt>Referencia (cualitativa)</dt><dd>{x['ref']}</dd></dl></div>")
    return "".join(bloques)


# ---------------------------------------------------------------- tablas

def tabla_grupos():
    filas = []
    for g in GRUPOS_ORDEN:
        d = GRUPOS[g]
        savs = ", ".join(f"{k} ({v[0]}/{v[1]})" for k, v in d["savior"].items())
        filas.append(f"<tr><td>{g}</td><td class='texto'>{savs}</td><td>{d['inferior']}</td>"
                     f"<td class='texto'>{d['usan']}</td><td class='texto'>{d['tipos']}</td></tr>")
    return ("<div class='tabla-envoltura'><table><thead><tr><th>Grupo</th><th>Savior (ejemplo)</th>"
            "<th>Inferior</th><th>Animales que la usan</th><th>Tipos</th></tr></thead><tbody>"
            + "".join(filas) + "</tbody></table></div>")


def tabla_grupo(grupo):
    r15, r1, r2 = reparto(grupo, 1.5), reparto(grupo, 1.0), reparto(grupo, 2.0)
    filas = []
    for o in ordenes_grupo(grupo):
        k = o["orden"]
        filas.append(f"<tr><td>{etiqueta_orden(k)}</td><td>{o['savior']}</td><td>{num(o['uso'])}</td>"
                     f"<td>{NIVEL[o['d']]}</td><td>{num(r15[k])}</td><td>{num(r1[k])}</td>"
                     f"<td>{num(r2[k])}</td></tr>")
    return ("<div class='tabla-envoltura'><table><thead><tr><th>Orden</th><th>Savior</th>"
            "<th>Uso</th><th>Nivel</th><th>σ = 1,5</th><th>σ = 1</th><th>σ = 2</th></tr></thead><tbody>"
            + "".join(filas) + "</tbody></table></div>")


def tabla_ultimo():
    filas = []
    for t in ORDEN_TIPOS:
        u = ult[t]
        filas.append(f"<tr><td>{t}</td><td>{pct(u.get('S', 0))}</td><td>{pct(u.get('B', 0))}</td>"
                     f"<td>{pct(u.get('P', 0))}</td><td>{pct(u.get('C', 0))}</td>"
                     f"<td>{pct(u['_extremo_ultimo'])}</td></tr>")
    return ("<div class='tabla-envoltura'><table><thead><tr><th>Tipo</th><th>Sleep último</th>"
            "<th>Blast último</th><th>Play último</th><th>Consume último</th>"
            "<th>Extremo último</th></tr></thead><tbody>" + "".join(filas) +
            "</tbody></table></div>")


def tabla_extremos(lista):
    filas = []
    for c in lista:
        filas.append(f"<tr><td>{c['tipo']}</td><td>{c['pareja']}</td><td>{c['sexualidad']}</td>"
                     f"<td>{etiqueta_orden(c['orden'])}</td><td>{c['d']}</td>"
                     f"<td>{num(c['p']*N, 2)}</td></tr>")
    return ("<div class='tabla-envoltura'><table><thead><tr><th>Tipo</th><th>Pareja</th>"
            "<th>Sexualidad</th><th>Orden</th><th>d</th><th>Casos esperados en 424</th></tr></thead>"
            "<tbody>" + "".join(filas) + "</tbody></table></div>")


# ---------------------------------------------------------------- estilos

CSS = """
  :root {
    --bg: #f8f1de; --fg: #3d2e1e; --muted: #7a6a55; --line: #dccfb2; --panel: #f1e7cc;
    --accent: #8a5a00; --cero: #2b6e4f; --aviso: #8a3b1f;
    --c1: #2b6e4f; --c2: #8a5a00; --c3: #8a3b1f;
    --s1: #8a5a00; --s2: #b89b64; --s3: #2b6e4f; --s4: #73a98c;
  }
  @media (prefers-color-scheme: dark) {
    :root:not([data-theme="light"]) {
      --bg: #16171a; --fg: #e6e4df; --muted: #9a968e; --line: #33353b; --panel: #1f2024;
      --accent: #e3b560; --cero: #73d4a0; --aviso: #e8977a;
      --c1: #73d4a0; --c2: #e3b560; --c3: #e8977a;
      --s1: #e3b560; --s2: #c9a25a; --s3: #73d4a0; --s4: #a8d8bb;
    }
  }
  * { box-sizing: border-box; }
  html, body { margin: 0; padding: 0; }
  body { background: var(--bg); color: var(--fg); font-family: Georgia, "Times New Roman", serif;
    font-size: 17px; line-height: 1.65; }
  h1, h2, h3, h4, .sobretitulo, th, .etiqueta, nav, .marca, .valor-grafico, .etiqueta-grafico {
    font-family: system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; }
  .columna { max-width: 780px; margin: 0 auto; padding: 0 16px; }
  header.cabecera { border-bottom: 1px solid var(--line); padding: 40px 0 24px; }
  .sobretitulo { color: var(--muted); font-size: 13px; letter-spacing: 0.08em;
    text-transform: uppercase; margin: 0 0 8px; }
  h1 { font-size: 30px; line-height: 1.2; margin: 0 0 12px; color: var(--accent); }
  .subtitulo { color: var(--muted); margin: 0 0 18px; }
  nav.indice { display: flex; flex-wrap: wrap; gap: 8px 14px; font-size: 14px; }
  nav.indice a { color: var(--muted); text-decoration: none; border-bottom: 1px dotted var(--line); }
  nav.indice a:hover { color: var(--accent); }
  main { padding-bottom: 48px; }
  section { padding-top: 28px; border-bottom: 1px solid var(--line); margin-bottom: 8px; }
  section:last-child { border-bottom: none; }
  h2 { font-size: 22px; margin: 0 0 14px; line-height: 1.3; }
  h3 { font-size: 16px; margin: 24px 0 8px; }
  p { margin: 0 0 14px; }
  ul, ol { margin: 0 0 16px; padding-left: 22px; }
  li { margin-bottom: 6px; }
  .etiqueta { display: inline-block; font-size: 11px; letter-spacing: 0.06em;
    text-transform: uppercase; padding: 2px 8px; border-radius: 3px; border: 1px solid var(--line);
    color: var(--muted); vertical-align: middle; margin-left: 6px; }
  .etiqueta.derivado { color: var(--cero); border-color: var(--cero); }
  .etiqueta.hipotesis { color: var(--accent); border-color: var(--accent); }
  .etiqueta.abierto { color: var(--aviso); border-color: var(--aviso); }
  .bloque-destacado { background: var(--panel); border-left: 3px solid var(--accent);
    padding: 14px 18px; margin: 18px 0; }
  .bloque-destacado p:last-child { margin-bottom: 0; }
  .formula { font-family: ui-monospace, Menlo, Consolas, monospace; font-size: 15px;
    background: var(--panel); border: 1px solid var(--line); padding: 14px 18px; margin: 14px 0;
    overflow-x: auto; }
  dl.formula dt { color: var(--accent); }
  dl.formula dd { margin: 0 0 6px 0; font-family: Georgia, serif; font-size: 16px; }
  .formula-titulo { font-family: system-ui, sans-serif; font-size: 12px; text-transform: uppercase;
    letter-spacing: 0.06em; color: var(--muted); margin-bottom: 6px; }
  .figura { margin: 18px 0 22px; }
  .figura figcaption { font-family: system-ui, sans-serif; font-size: 13px; color: var(--muted);
    margin-top: 6px; }
  .grafico { width: 100%; height: auto; display: block; }
  .grafico .eje { stroke: var(--line); stroke-width: 1; }
  .grafico .trazo { stroke: var(--accent); stroke-width: 2.4; }
  .grafico .trazo-suave { stroke: var(--muted); stroke-width: 1.4; }
  .grafico .punto { stroke: var(--bg); stroke-width: 2; }
  .grafico .marca { font-size: 12px; fill: var(--muted); }
  .grafico .valor-grafico { font-size: 12px; fill: var(--fg); }
  .grafico .etiqueta-grafico { font-size: 13px; fill: var(--fg); }
  .tabla-envoltura { overflow-x: auto; margin: 14px 0 18px; }
  table { border-collapse: collapse; width: 100%; font-size: 15px; }
  th, td { padding: 7px 9px; border-bottom: 1px solid var(--line); text-align: right; white-space: nowrap; }
  th { font-size: 13px; color: var(--muted); font-weight: 600; }
  th:first-child, td:first-child { text-align: left; }
  td:first-child { font-family: ui-monospace, Menlo, Consolas, monospace; }
  td.texto { white-space: normal; text-align: left; }
  .fila-destacada td { background: var(--panel); }
  .orden { border-top: 1px solid var(--line); padding: 12px 0 8px; }
  .orden h4 { font-size: 15px; margin: 0 0 6px; color: var(--accent); }
  .orden dl { margin: 0; }
  .orden dt { font-family: system-ui, sans-serif; font-size: 12px; text-transform: uppercase;
    letter-spacing: 0.05em; color: var(--muted); margin-top: 6px; }
  .orden dd { margin: 0 0 2px 0; }
  footer { border-top: 1px solid var(--line); padding: 18px 0 40px; font-size: 13px; color: var(--muted); }
  @media (max-width: 720px) { body { font-size: 16px; } h1 { font-size: 25px; } }
  @media print {
    :root, :root[data-theme="dark"] { --bg: #ffffff; --fg: #000000; --muted: #444444; --line: #bbbbbb;
      --panel: #ffffff; --accent: #000000; --cero: #000000; --aviso: #000000; }
    body { background: #ffffff; color: #000000; }
    nav.indice { display: none; }
    section { break-inside: avoid-page; }
    .tabla-envoltura { overflow: visible; }
  }
"""


# ---------------------------------------------------------------- documento

def cuerpo():
    d0, d1, d2 = pct(dist[0]), pct(dist[1]), pct(dist[2])
    ej1_n = num(ej1["p"] * N, 2)
    ej2_n = num(ej2["p"] * N, 2)
    c = {g: num(suma_nivel(g, 0), 0) for g in GRUPOS_ORDEN}
    return f"""
<header class="cabecera">
  <div class="columna">
    <p class="sobretitulo">Entendimiento del sistema · Probabilidades</p>
    <h1>Cuán probable es cada configuración</h1>
    <p class="subtitulo">Inferencia a partir de la lógica del sistema. La muestra del canal solo sirve de referencia. Notas de Claude, 14 de noviembre de 2026.</p>
    <nav class="indice" aria-label="Índice">
      <a href="#breve">En breve</a>
      <a href="#datos">1. Datos</a>
      <a href="#lectura">2. Cómo se lee</a>
      <a href="#validez">3. Validez e inferior</a>
      <a href="#uso">4. Uso de la inferior</a>
      <a href="#hardware">5. Lectura de hardware</a>
      <a href="#normal">6. Curva normal</a>
      <a href="#grupos">7. Ocho órdenes por grupo</a>
      <a href="#observaciones">8. Observaciones por grupo</a>
      <a href="#tipo">9. Último animal por tipo</a>
      <a href="#prob">10. Probabilidad</a>
      <a href="#ejemplos">11. Tus dos ejemplos</a>
      <a href="#extremos">12. Más y menos probables</a>
      <a href="#limites">13. Límites</a>
    </nav>
  </div>
</header>

<main class="columna">

<section id="breve">
  <h2>En breve</h2>
  <ul>
    <li>Las probabilidades salen de la lógica del sistema, no de contar la muestra. Cada orden de animales se mide por cuánto usa el tipo su función inferior en las primeras posiciones, y esa medida cae en una curva normal.</li>
    <li>Hay cuatro grupos por letra: IxxP, ExxP, IxxJ y ExxJ. Cada uno tiene ocho órdenes válidos, y el reparto de esos ocho en 100 sale de la misma regla.</li>
    <li>Del total de configuraciones, los órdenes centrales pesan {d0} %, los medios {d1} % y los extremos {d2} %.</li>
    <li>Sexualidad fijada: FF 38 %, MF 35 %, MM 20 % y FM 7 %.</li>
    <li>Tus dos ejemplos de INFJ tienen la misma probabilidad en el modelo: unos {ej1_n} casos cada uno en 424 títulos.</li>
  </ul>
</section>

<section id="datos">
  <h2>1. Datos <span class="etiqueta derivado">referencia</span></h2>
  <p>La muestra tiene {N} títulos con código completo, de entrevistas que el canal eligió. No es una muestra de la población, por tres razones:</p>
  <ul>
    <li>El canal entrevista a unos tipos mucho más que a otros. ESFP tiene 60 títulos y ENFJ 8.</li>
    <li>Algunos casos llaman más la atención. Los lagartos de cristal de INFJ, por ejemplo, son un tema que el propio cuaderno destaca.</li>
    <li>Un título de la carpeta ENFP trae código ISFP (Fi-Se). El título dice "Interviewed by ENFP Male", y eso indica el entrevistador, no el tipo de la persona.</li>
  </ul>
  <p>Por eso ningún número de este documento sale de la muestra. Sirve para entender el sistema y para saber qué probar con datos sin sesgo (sección 13).</p>
</section>

<section id="lectura">
  <h2>2. Cómo se lee una configuración <span class="etiqueta derivado">derivado</span></h2>
  <p>Así se lee la notación de los títulos, con el ejemplo <code>FM-Ni/Ti-SC/P(B)</code>:</p>
  <dl class="formula">
    <dt>FM</dt><dd>Sexualidad. Hay cuatro: FF, FM, MF y MM. La modalidad es otra cosa (Tester, Visual, Audio, Kinesthetic).</dd>
    <dt>Ni/Ti</dt><dd>Pareja de Savior: las dos primeras funciones. Ni y Ti son ambas introvertidas, así que es un jumper.</dd>
    <dt>SC/P(B)</dt><dd>Orden de animales: los dos primeros, luego el tercero, y entre paréntesis el último.</dd>
  </dl>
  <p>Una configuración tiene tres partes: la pareja de Savior (32 posibles), la sexualidad (4) y el orden de animales (4 válidos por pareja). Son 512 combinaciones en total.</p>
</section>

<section id="validez">
  <h2>3. Validez e inferior <span class="etiqueta hipotesis">hipótesis</span> <span class="etiqueta derivado">derivado</span></h2>
  <p>El primer animal es siempre el que forman las dos Savior. Los dos siguientes deben ser uno de Sleep o Play y uno de Consume o Blast. Esto deja cuatro órdenes válidos por cada Savior. Cada grupo por letra tiene dos Savior posibles, así que ocho órdenes.</p>
  <p>La función inferior siempre queda en cuarta posición. La orientación del animal que la contiene define el grupo:</p>
  {tabla_grupos()}
</section>

<section id="uso">
  <h2>4. Uso de la inferior <span class="etiqueta hipotesis">hipótesis</span></h2>
  <p>Un animal usa la inferior si la contiene. Usarla pronto pesa, y usarla al final no:</p>
  <div class="tabla-envoltura">
    <table>
      <thead><tr><th>Posición del animal</th><th>Peso del uso</th></tr></thead>
      <tbody>
        <tr class="fila-destacada"><td>2º</td><td>1</td></tr>
        <tr><td>3º</td><td>0,5</td></tr>
        <tr><td>4º</td><td>0</td></tr>
      </tbody>
    </table>
  </div>
  <p>El uso de un orden es la suma de esos pesos. La distancia es d = 2 · (uso − uso mínimo de la pareja), así que hay tres niveles: 0 (central), 1 (medio) y 2 (extremo).</p>
  <div class="bloque-destacado">
    <p>En un ExxP con inferior Oi, por ejemplo ENFP, Sleep o Blast último (CPSB, CPBS) es central. PB/C(S) o CS/P(B) pesan medio, porque Sleep o Blast queda en 2º. Play o Consume último (CSBP) es extremo, porque la inferior ocupa 2º y 3º.</p>
  </div>
</section>

<section id="hardware">
  <h2>5. Lectura de hardware <span class="etiqueta hipotesis">hipótesis</span></h2>
  <p>Una forma de pensar el sistema es tomar las funciones como componentes de una máquina. La analogía sirve para separar tres cosas que el modelo mezcla: capacidad, configuración y uso.</p>
  <div class="tabla-envoltura">
    <table>
      <thead><tr><th>En el sistema</th><th>En hardware</th></tr></thead>
      <tbody>
        <tr><td class="texto">Función dominante (90 %)</td><td class="texto">Procesador principal</td></tr>
        <tr><td class="texto">Inferior (10 %)</td><td class="texto">Componente de bajo tope: lento, no roto</td></tr>
        <tr><td class="texto">Pila de cuatro posiciones</td><td class="texto">Prioridad de ejecución: 1, 2, 3, 4</td></tr>
        <tr><td class="texto">Pareja de Savior</td><td class="texto">Arquitectura de la máquina; estándar y jumper son dos placas con los mismos componentes y distinto cableado</td></tr>
        <tr><td class="texto">Observer y Decider</td><td class="texto">Sensores (N, S) y unidades de decisión (T, F)</td></tr>
        <tr><td class="texto">Animal</td><td class="texto">Bus que conecta un sensor con una unidad de decisión</td></tr>
        <tr><td class="texto">Uso temprano de la inferior</td><td class="texto">Componente lento en la ruta crítica: el sistema rinde peor</td></tr>
        <tr><td class="texto">Sombra de la inferior</td><td class="texto">Sobrecalentamiento: sostener el cuello de botella lo estrangula</td></tr>
        <tr><td class="texto">Crianza</td><td class="texto">Configuración de fábrica y de usuario, que no cambia el silicio</td></tr>
      </tbody>
    </table>
  </div>
  <p>Con esta lectura, la penalización del modelo tiene sentido: poner el componente lento en la ruta crítica empeora el resultado. La rareza tampoco necesita que alguien la elija. Si una configuración así se sostiene mal, quedan menos máquinas de ese diseño en pie. Es un efecto de selección, no una ley.</p>
  <p>La pregunta P4 se puede reformular con dos conceptos. La frecuencia base es la capacidad del componente. El throughput efectivo es lo que rinde en la práctica, y puede subir con entrenamiento sin que suba la base. Así, P4 sería: ¿el uso sube el throughput de la inferior sin tocar su base?</p>
  <div class="bloque-destacado">
    <p><strong>Dónde se rompe la analogía.</strong> Un humano no es una máquina con configuración fija: elige, se adapta y se cansa. En hardware, uso y carga son lo mismo; en personas, la presión puede venir de la crianza y no de la estructura. Esa parte no cabe en la analogía, y por eso queda abierta.</p>
  </div>
</section>

<section id="normal">
  <h2>6. Curva normal <span class="etiqueta hipotesis">hipótesis</span></h2>
  <p>La rareza crece con la distancia d desde el centro, y los pesos siguen una normal:</p>
  <div class="formula">
    <div class="formula-titulo">Peso de un orden dentro de su pareja</div>
    peso(d) = exp(−d² / (2σ²)) &nbsp;&nbsp; P(orden | pareja) = peso(d) / Σ pesos de los 4 órdenes
  </div>
  <p>Con σ = 1,5 (valor de partida), los órdenes centrales pesan {d0} %, los medios {d1} % y los extremos {d2} %.</p>
  <figure class="figura">
    {grafico_curva()}
    <figcaption>Figura 1. Curva normal de la distancia d, con σ = 1,5 como línea sólida. Las bandas marcan las tres categorías.</figcaption>
  </figure>
  <p>σ no sale de los datos: es la amplitud de la curva y se elige. Con σ = 1 los extremos bajan a {pct(sens[1.0][2])} %; con σ = 2 suben a {pct(sens[2.0][2])} %. Se toma σ = 1,5 como punto medio, con un rango de 1 a 2.</p>
  <figure class="figura">
    {grafico_categorias()}
    <figcaption>Figura 2. Peso de cada categoría según σ.</figcaption>
  </figure>
</section>

<section id="grupos">
  <h2>7. Los ocho órdenes de cada grupo <span class="etiqueta hipotesis">hipótesis</span> <span class="etiqueta derivado">derivado</span></h2>
  <p>Cada grupo tiene dos familias de Savior con el mismo peso, así que sus ocho órdenes suman 100. Las tablas muestran ese reparto con σ = 1,5, y como referencia con σ = 1 y σ = 2.</p>

  <h3>IxxP</h3>
  <p>Inferior De, que usan Play y Blast. Centrales: {c['IxxP']} % del reparto.</p>
  {tabla_grupo('IxxP')}

  <h3>ExxP</h3>
  <p>Inferior Oi, que usan Sleep y Blast. Centrales: {c['ExxP']} % del reparto.</p>
  {tabla_grupo('ExxP')}

  <h3>IxxJ</h3>
  <p>Inferior Oe, que usan Play y Consume. Centrales: {c['IxxJ']} % del reparto.</p>
  {tabla_grupo('IxxJ')}

  <h3>ExxJ</h3>
  <p>Inferior Di, que usan Sleep y Consume. Centrales: {c['ExxJ']} % del reparto.</p>
  {tabla_grupo('ExxJ')}
</section>

<section id="observaciones">
  <h2>8. Observaciones por grupo <span class="etiqueta hipotesis">hipótesis</span> <span class="etiqueta derivado">referencia</span></h2>
  <p>Para cada grupo, las ocho combinaciones válidas ordenadas de central a extremo. El nivel y la posición de la inferior salen del modelo. Las cuatro lecturas son hipótesis: “Lo perciben otros” sale de la sección “cómo se ve desde afuera” de las guías de tipo (ISTP, ENFP, INFJ, ESTJ) y de las notas de los casos, no de cada entrevista. Donde un caso no encaja con el nivel, lo marco como tensión.</p>
  <h3>8.1 IxxP</h3>
  {tabla_observaciones('IxxP')}
  <h3>8.2 ExxP</h3>
  {tabla_observaciones('ExxP')}
  <h3>8.3 IxxJ</h3>
  {tabla_observaciones('IxxJ')}
  <h3>8.4 ExxJ</h3>
  {tabla_observaciones('ExxJ')}
</section>

<section id="tipo">
  <h2>9. Último animal por tipo <span class="etiqueta hipotesis">hipótesis</span> <span class="etiqueta derivado">derivado</span></h2>
  <p>Cada tipo tiene dos parejas (estándar y jumper), con el mismo peso. La distribución de cada tipo es el promedio de sus dos parejas. El extremo sale igual de probable en todos los tipos ({d2} %), porque cada pareja tiene el mismo reparto de niveles. Lo que cambia es qué animal queda último, según cuál es la inferior.</p>
  <figure class="figura">
    {grafico_ultimo()}
    <figcaption>Figura 3. Probabilidad del último animal por tipo (modelo con σ = 1,5). En un ExxP dominan Sleep y Blast; en un IxxJ, Play y Consume. En tipos con inferior Decider el par cambia.</figcaption>
  </figure>
  {tabla_ultimo()}
</section>

<section id="prob">
  <h2>10. Probabilidad de una configuración <span class="etiqueta hipotesis">inferencia</span></h2>
  <p>La sexualidad sigue los objetivos fijados: FF 38 %, MF 35 %, MM 20 % y FM 7 %. Se supone independiente del tipo y del orden.</p>
  <p>Cada tipo tiene dos parejas (estándar y jumper), con 1/32 cada una. La muestra no sirve para decidir ese reparto.</p>
  <div class="formula">
    <div class="formula-titulo">Probabilidad de una configuración</div>
    P(configuración) = (1/32) × P(sexualidad) × P(orden | pareja)
  </div>
  <div class="formula">
    <div class="formula-titulo">Casos esperados en N títulos</div>
    esperados = N × P(configuración)
  </div>
  <p>Son 512 configuraciones, y suman 1. Cada probabilidad es una inferencia: sale del supuesto de la curva, no de contar casos. Si aparece una fuente sin sesgo, la probabilidad se puede actualizar con ella.</p>
  <p>El modelo está en <code>workflow/02 - Entendimiento del sistema/modelo_probabilidades.py</code>, y este documento se genera con <code>generar_probabilidades_html.py</code>. Reproduce todas las cifras.</p>
</section>

<section id="ejemplos">
  <h2>11. Tus dos ejemplos <span class="etiqueta derivado">derivado</span></h2>
  <div class="tabla-envoltura">
    <table>
      <thead><tr><th>Configuración</th><th>Uso</th><th>Nivel</th><th>Casos esperados en 424</th></tr></thead>
      <tbody>
        <tr><td>FM Ni/Ti SC/P(B)</td><td>{num(ej1['uso'])}</td><td>{NIVEL[ej1['d']]}</td><td>{ej1_n}</td></tr>
        <tr><td>FM Ni/Fe BP/C(S)</td><td>{num(ej2['uso'])}</td><td>{NIVEL[ej2['d']]}</td><td>{ej2_n}</td></tr>
      </tbody>
    </table>
  </div>
  <p>Las dos tienen uso 1,5, el máximo, y sexualidad FM. En el modelo son iguales. Con 512 configuraciones y 424 títulos, cada una espera menos de un caso, así que ninguna se puede separar con los datos que hay.</p>
</section>

<section id="extremos">
  <h2>12. Más y menos probables <span class="etiqueta hipotesis">hipótesis</span></h2>
  <p>Las más probables son órdenes centrales con sexualidad FF:</p>
  {tabla_extremos(top)}
  <p>Las menos probables son órdenes con mucho uso temprano de la inferior y sexualidad FM:</p>
  {tabla_extremos(bottom)}
  <div class="bloque-destacado">
    <p>Con σ = 1,5, la categoría central pesa unas {dist[0]/dist[2]:.1f} veces más que la extrema. Los números absolutos son pequeños; lo que importa es el orden relativo.</p>
  </div>
</section>

<section id="limites">
  <h2>13. Límites y preguntas abiertas <span class="etiqueta abierto">abierto</span></h2>
  <ol>
    <li><strong>σ no es un dato.</strong> El rango de 1 a 2 es una elección. Con σ = 4 o más, la curva se aplana y todos los órdenes pesan casi igual.</li>
    <li><strong>Pesos iguales.</strong> Cada tipo pesa 1/16 y cada pareja 1/32, sin prevalencias reales.</li>
    <li><strong>Independencia.</strong> La sexualidad se supone independiente del tipo y del orden.</li>
    <li><strong>La regla del uso de la inferior es una hipótesis.</strong> Sale de la lógica del sistema y de los ejemplos que señalaste. No está confirmada por una fuente sin sesgo.</li>
    <li><strong>Peso por tipo.</strong> Cada pareja tiene el mismo reparto de niveles, así que el modelo no distingue tipos por cuánto usan su inferior. Si se quiere un peso distinto por tipo, hay que definirlo.</li>
    <li><strong>Animales con el mismo uso.</strong> Dos órdenes con el mismo uso reciben el mismo peso, aunque el animal sea distinto (por ejemplo CP/S(B) y CP/B(S)). El modelo no los distingue.</li>
    <li><strong>Crianza.</strong> Si usar la inferior pronto produce presión sin desarrollo (pregunta P4 del cuaderno), la crianza puede pesar en cuánto se usa la inferior. Queda abierto: el modelo no distingue entre estructura y crianza.</li>
    <li><strong>Muestra.</strong> No entra en ningún número. Para afinar σ o probar la regla de uso de la inferior, hace falta una fuente que el canal no haya elegido.</li>
    <li><strong>Cuaderno.</strong> La definición de lagarto de cristal del cuaderno <a href="entendimiento.md">entendimiento.md</a> sigue en términos de la familia 1+3. Convendría actualizarla con la regla de uso de la inferior.</li>
  </ol>
</section>

</main>

<footer>
  <div class="columna">
    Modelo: <code>workflow/02 - Entendimiento del sistema/modelo_probabilidades.py</code>. Generador: <code>generar_probabilidades_html.py</code>. Los gráficos son SVG dentro de este archivo; no hay recursos externos. Documento de trabajo, no publicado.
  </div>
</footer>
"""


def html():
    return re.sub(r'fill="(var\([^"]+\))"', r'style="fill:\1"', f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Probabilidades de las configuraciones OPS</title>
<style>{CSS}</style>
</head>
<body>
{cuerpo()}
</body>
</html>
""")


if __name__ == "__main__":
    (RUTA / "probabilidades.html").write_text(html(), encoding="utf-8")
    print("escrito:", RUTA / "probabilidades.html")
