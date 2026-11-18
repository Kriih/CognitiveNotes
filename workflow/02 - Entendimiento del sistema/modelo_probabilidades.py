#!/usr/bin/env python3
"""Modelo de probabilidades de las configuraciones OPS.

No cuenta la muestra. Los números salen de la lógica del sistema y de los
supuestos que se listan abajo; la muestra del canal solo sirve de referencia.
Lo que hace:

1. Cada tipo pesa lo mismo (1/16) y cada uno tiene dos parejas de Savior
   (estándar y jumper), con peso 1/32 cada una.
2. Sexualidad: distribución fija (FF 38%, MF 35%, MM 20%, FM 7%), independiente
   del resto.
3. Orden de animales: el primer animal es siempre el de las dos Savior. Los
   otros tres se miden por cuánto usan la función inferior (cuarta) en las
   posiciones tempranas: un animal que contiene la inferior en 2º pesa 1, y
   en 3º pesa 0,5. Un animal en 4º no cuenta: la inferior ahí no se usa.
   Menos uso temprano es más central; más uso, más extremo. Así, en un ExxP
   con Oi inferior, PB/C(S) o CS/P(B) (Oi en 2º) quedan más raros que los
   órdenes con Sleep o Blast último, y Play o Consume último queda en el
   extremo.
   d = 2 · (uso − uso mínimo) toma valores 0, 1 o 2 (central, medio, extremo).
   Los órdenes siguen una normal en d: peso = exp(-d^2 / (2 sigma^2)).

Uso:
  python3 modelo_probabilidades.py            resumen en consola
  python3 modelo_probabilidades.py --sigma 2  otro sigma
"""
import argparse
import collections
import math

SIGMA_DEFAULT = 1.5
LAMBDA = 2.0  # escala de d respecto del uso de la inferior
PESO_POSICION = {1: 1.0, 2: 0.5}  # índice 1 = 2º animal, índice 2 = 3º animal
SEXUALIDADES = {"FF": 0.38, "MF": 0.35, "MM": 0.20, "FM": 0.07}
NOMBRE_TIPO = {
    ("Se", "Fi", "Te", "Ni"): "ESFP", ("Ne", "Fi", "Te", "Si"): "ENFP",
    ("Ni", "Te", "Fi", "Se"): "INTJ", ("Ti", "Se", "Ni", "Fe"): "ISTP",
    ("Ne", "Ti", "Fe", "Si"): "ENTP", ("Ti", "Ne", "Si", "Fe"): "INTP",
    ("Te", "Ni", "Se", "Fi"): "ENTJ", ("Se", "Ti", "Fe", "Ni"): "ESTP",
    ("Te", "Si", "Ne", "Fi"): "ESTJ", ("Ni", "Fe", "Ti", "Se"): "INFJ",
    ("Fi", "Se", "Ni", "Te"): "ISFP", ("Si", "Te", "Fi", "Ne"): "ISTJ",
    ("Fi", "Ne", "Si", "Te"): "INFP", ("Si", "Fe", "Ti", "Ne"): "ISFJ",
    ("Fe", "Si", "Ne", "Ti"): "ESFJ", ("Fe", "Ni", "Se", "Ti"): "ENFJ",
}
ANIMAL = {"S": ("Oi", "Di"), "P": ("Oe", "De"), "C": ("Oe", "Di"), "B": ("Oi", "De")}
CLASE = {"S": 0, "P": 0, "C": 1, "B": 1}  # un animal de cada clase en las dos primeras
ETIQUETA_D = {0: "central", 1: "medio", 2: "extremo"}


def opuesta(f):
    return {"N": "S", "S": "N", "F": "T", "T": "F"}[f[0]] + ("e" if f[1] == "i" else "i")


def stack(s1, s2):
    """Pila de cuatro funciones; el jumper tiene las Savior en 1ª y 3ª."""
    if s1[1] == s2[1]:
        return (s1, opuesta(s2), s2, opuesta(s1))
    return (s1, s2, opuesta(s2), opuesta(s1))


def parejas():
    """Las 32 parejas ordenadas de Savior: un Observer y un Decider."""
    out = []
    for obs in ("Ni", "Si", "Ne", "Se"):
        for dec in ("Fi", "Fe", "Ti", "Te"):
            out.append((obs, dec))
            out.append((dec, obs))
    return out


def animales_inferiores(par):
    """Los dos animales que contienen la función inferior (cuarta) de la pareja."""
    inf = stack(*par)[3]
    if inf[0] in "NS":
        clave = ("O" + inf[1], 0)
    else:
        clave = ("D" + inf[1], 1)
    return {k for k, v in ANIMAL.items() if v[clave[1]] == clave[0]}


def ordenes(par):
    """Los 4 órdenes de una pareja, con su uso de la inferior y su d."""
    s1, s2 = par
    obs = s1 if s1[0] in "NS" else s2
    dec = s2 if obs == s1 else s1
    o_sav, d_sav = "O" + obs[1], "D" + dec[1]
    sav = next(k for k, v in ANIMAL.items() if v == (o_sav, d_sav))
    resto = [k for k in ANIMAL if k != sav]
    otra = 1 - CLASE[sav]
    inf = animales_inferiores(par)
    salida = []
    for a2 in [k for k in resto if CLASE[k] == otra]:
        for a3 in [k for k in resto if k != a2]:
            a4 = next(k for k in resto if k not in (a2, a3))
            orden = (sav, a2, a3, a4)
            uso = sum(PESO_POSICION[i] for i in (1, 2) if orden[i] in inf)
            salida.append({"orden": "".join(orden), "uso": uso})
    umin = min(o["uso"] for o in salida)
    for o in salida:
        o["d"] = round(LAMBDA * (o["uso"] - umin))
    return salida


def pesos_orden(par, sigma):
    """P(orden | pareja) con pesos normales en d."""
    ords = ordenes(par)
    w = [math.exp(-(o["d"] ** 2) / (2 * sigma ** 2)) for o in ords]
    tot = sum(w)
    for o, wi in zip(ords, w):
        o["p"] = wi / tot
    return ords


def modelo(sigma=SIGMA_DEFAULT):
    """Devuelve las configuraciones con su probabilidad y los agregados."""
    configs = []
    por_tipo = collections.defaultdict(list)
    for par in parejas():
        st = stack(*par)
        tipo_nombre = NOMBRE_TIPO.get(st)
        if tipo_nombre is None:
            continue  # pareja que no corresponde a ninguno de los 16 tipos
        ords = pesos_orden(par, sigma)
        por_tipo[tipo_nombre].append((par, ords))
        for sex, ps in SEXUALIDADES.items():
            for o in ords:
                configs.append({
                    "tipo": tipo_nombre,
                    "pareja": f"{par[0]}/{par[1]}",
                    "sexualidad": sex,
                    "orden": o["orden"],
                    "uso": o["uso"],
                    "d": o["d"],
                    "p": (1 / 32) * ps * o["p"],
                })
    return configs, por_tipo


def ultimo_animal(configs):
    """P(último animal = X) por tipo, promediando sus dos parejas."""
    out = {}
    for tipo_nombre in NOMBRE_TIPO.values():
        sub = [c for c in configs if c["tipo"] == tipo_nombre]
        ult = collections.defaultdict(float)
        tot = 0.0
        for c in sub:
            ult[c["orden"][-1]] += c["p"]
            tot += c["p"]
        out[tipo_nombre] = {k: v / tot for k, v in ult.items()}
        out[tipo_nombre]["_extremo_ultimo"] = sum(
            c["p"] for c in sub if c["d"] == 2) / tot
    return out


def distancia(configs):
    tot = sum(c["p"] for c in configs)
    return {d: sum(c["p"] for c in configs if c["d"] == d) / tot for d in (0, 1, 2)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sigma", type=float, default=SIGMA_DEFAULT)
    args = ap.parse_args()
    configs, _ = modelo(args.sigma)
    tot = sum(c["p"] for c in configs)
    print(f"sigma = {args.sigma}  ·  configuraciones = {len(configs)}  ·  suma = {tot:.4f}")
    print("Distancia d (0 central, 1 medio, 2 extremo):",
          {d: round(p * 100, 1) for d, p in distancia(configs).items()})
    print("Sexualidad:", {m: round(sum(c["p"] for c in configs if c["sexualidad"] == m) * 100, 1)
                         for m in SEXUALIDADES})
    print("\nÚltimo animal por tipo (%):")
    ult = ultimo_animal(configs)
    for t_ in sorted(ult):
        u = ult[t_]
        print(f"  {t_}: S {u.get('S', 0)*100:4.1f}  B {u.get('B', 0)*100:4.1f}  "
              f"P {u.get('P', 0)*100:4.1f}  C {u.get('C', 0)*100:4.1f}  "
              f"| extremo último {u['_extremo_ultimo']*100:4.1f}")
    print("Ejemplos INFJ:")
    for c in configs:
        if c["tipo"] == "INFJ" and c["sexualidad"] == "FM" and c["orden"] in ("SCPB", "BPCS"):
            print(f"  FM {c['pareja']} {c['orden']}: uso {c['uso']}, d {c['d']}, "
                  f"p = {c['p']:.5f}  x424 = {c['p']*424:.3f}")


if __name__ == "__main__":
    main()
