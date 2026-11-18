#!/usr/bin/env python3
"""Regex de las configuraciones OPS, armada desde la lógica del modelo.

Formato: SEXUALIDAD-SAVIOR1/SAVIOR2-A1A2/A3(A4), por ejemplo FM-Ni/Ti-SC/P(B).

Validez (qué códigos existen):
  - Sexualidad: FF, MF, MM o FM.
  - Pareja: un Observer (Ni, Si, Ne, Se) y un Decider (Fi, Fe, Ti, Te), en
    cualquier orden. Las 32 parejas corresponden a los 16 tipos.
  - Primer animal: el de las dos Savior. Oi+Di = S, Oe+De = P, Oe+Di = C,
    Oi+De = B.
  - Segundo animal: de la otra clase (S y P son una clase, C y B la otra).
  - Tercero y cuarto: los dos que quedan, en cualquier orden.

Nivel (lo que en modelo_probabilidades.py es d = 0, 1, 2):
  Hay un animal que comparte con el Savior la letra de la primera función y
  no contiene la inferior. Si la primera función es Observer, es el que tiene
  la misma O: S con B, P con C. Si es Decider, el que tiene la misma D: S con
  C, P con B. Su posición da el nivel: 2º central, 3º medio, 4º extremo.

Uso:
  python3 regex_configuraciones.py             imprime las regex (PCRE / JS)
  python3 regex_configuraciones.py --probar    las prueba contra el modelo
  python3 regex_configuraciones.py CODIGO ...  dice si cada código es válido
                                               y su nivel
"""
import itertools
import re
import sys

OBS = r"[NS]"  # letra de un Observer
DEC = r"[FT]"  # letra de un Decider

# Pareja según la actitud de cada Savior -> primer animal.
PAREJA = {
    "S": (f"{OBS}i/{DEC}i", f"{DEC}i/{OBS}i"),
    "P": (f"{OBS}e/{DEC}e", f"{DEC}e/{OBS}e"),
    "C": (f"{OBS}e/{DEC}i", f"{DEC}i/{OBS}e"),
    "B": (f"{OBS}i/{DEC}e", f"{DEC}e/{OBS}i"),
}
OTRA_CLASE = {"S": "CB", "P": "CB", "C": "SP", "B": "SP"}
# Animal que marca el nivel, según si la primera función es Observer o Decider.
GEMELO = {
    "obs": {"S": "B", "B": "S", "P": "C", "C": "P"},
    "dec": {"S": "C", "C": "S", "P": "B", "B": "P"},
}


def animales_validos(sav):
    """Los cuatro órdenes de animales que empiezan por sav."""
    out = []
    for a2 in OTRA_CLASE[sav]:
        a3, a4 = (k for k in "SPCB" if k not in (sav, a2))
        out += [f"{sav}{a2}/{a3}\\({a4}\\)", f"{sav}{a2}/{a4}\\({a3}\\)"]
    return out


def regex_validez():
    ramas = []
    for sav, (par_obs, par_dec) in PAREJA.items():
        ramas.append(f"(?:{par_obs}|{par_dec})-(?:{'|'.join(animales_validos(sav))})")
    return f"^(?:FF|MF|MM|FM)-(?:{'|'.join(ramas)})$"


def regex_nivel():
    """Exige validez (lookahead) y captura el nivel en un grupo con nombre."""
    primera = {"obs": f"{OBS}./{DEC}.", "dec": f"{DEC}./{OBS}."}
    # El gemelo g del Savior s en 2º, 3º o 4º lugar.
    forma = {
        "central": lambda s, g: s + g + r"/.\(.\)",
        "medio": lambda s, g: s + r"./" + g + r"\(.\)",
        "extremo": lambda s, g: s + r"./.\(" + g + r"\)",
    }
    niveles = {n: [] for n in forma}
    for clave, pref in primera.items():
        for n, f in forma.items():
            alts = "|".join(f(s, GEMELO[clave][s]) for s in "SPCB")
            niveles[n].append(f"{pref}-(?:{alts})")
    cuerpo = "|".join(f"(?P<{n}>..-(?:{'|'.join(r)}))" for n, r in niveles.items())
    return f"^(?={regex_validez()[1:-1]}$)(?:{cuerpo})$"


def para_js(rx):
    """PCRE y JavaScript escriben los grupos con nombre como (?<nombre>...)."""
    return rx.replace("(?P<", "(?<")


VALIDEZ = re.compile(regex_validez())
NIVEL = re.compile(regex_nivel())


def clasificar(codigo):
    m = NIVEL.match(codigo)
    return m.lastgroup if m else None


def probar():
    sys.path.insert(0, __file__.rsplit("/", 1)[0])
    import modelo_probabilidades as mp

    configs, _ = mp.modelo()
    esperado = {}
    for c in configs:
        a = c["orden"]
        esperado[f"{c['sexualidad']}-{c['pareja']}-{a[0]}{a[1]}/{a[2]}({a[3]})"] = mp.ETIQUETA_D[c["d"]]
    assert len(esperado) == 512

    funciones = [l + a for l in "NSFT" for a in "ie"]
    probados = errores = 0
    for sex in ("FF", "MF", "MM", "FM", "XX"):
        for f1, f2 in itertools.product(funciones, repeat=2):
            for p in itertools.permutations("SPCB"):
                cod = f"{sex}-{f1}/{f2}-{p[0]}{p[1]}/{p[2]}({p[3]})"
                probados += 1
                valido = bool(VALIDEZ.match(cod))
                nivel = clasificar(cod)
                if valido != (cod in esperado) or nivel != esperado.get(cod):
                    errores += 1
                    print("FALLA", cod, valido, nivel, esperado.get(cod))
    for mal in ("FM-Ni/Ti-SC/P(B) ", "fm-Ni/Ti-SC/P(B)", "FM-Ni/Ti-SCPB", "FM-Ni-Ti-SC/P(B)", ""):
        probados += 1
        if VALIDEZ.match(mal) or NIVEL.match(mal):
            errores += 1
            print("FALLA (formato)", repr(mal))
    niveles = {n: list(esperado.values()).count(n) for n in ("central", "medio", "extremo")}
    print(f"{probados} códigos probados, {len(esperado)} válidos según el modelo, {errores} errores.")
    print("Válidos por nivel:", niveles)
    return errores == 0


def main():
    args = sys.argv[1:]
    if args == ["--probar"]:
        sys.exit(0 if probar() else 1)
    if args:
        for cod in args:
            nivel = clasificar(cod)
            print(f"{cod}: {nivel if nivel else 'no válido'}")
        return
    print("Validez:\n" + para_js(regex_validez()) + "\n")
    print("Validez y nivel (grupos central, medio, extremo):\n" + para_js(regex_nivel()))


if __name__ == "__main__":
    main()
