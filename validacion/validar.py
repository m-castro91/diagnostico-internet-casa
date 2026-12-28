"""Valida el sistema experto y guarda el informe en validacion/resultados.md.

    python -m validacion.validar            validación completa (menos de un minuto)
    python -m validacion.validar --rapido   sin el análisis de sensibilidad

1. Base de conocimiento: comprueba que las reglas son coherentes entre sí.
2. Casos diseñados: compara cada conclusión con la esperada.
3. Casos reales: averías contadas en foros, con la causa ya conocida.
4. Contraste con el experto: los 12 síntomas de la entrevista.
5. Recorridos: responde al cuestionario de todas las formas posibles.
6. Sensibilidad: cambia certezas, umbral y respuestas para ver cuánto aguanta.
"""

import json
import random
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from sistema.base import AVERIAS, FUENTES, PREGUNTAS, REGLAS, TRAMOS, siguiente_pregunta
from sistema.motor import SistemaExperto

CARPETA = Path(__file__).parent
CASOS = json.loads((CARPETA / "casos.json").read_text(encoding="utf-8"))
REALES = json.loads((CARPETA / "casos_reales.json").read_text(encoding="utf-8"))
EXPERTO = json.loads((CARPETA / "casos_experto.json").read_text(encoding="utf-8"))
REPETICIONES = 100

# Respuestas que no activan ninguna regla a propósito: solo sirven para descartar preguntas.
NEUTRAS = {
    ("wifi-dispositivo", "si"), ("wifi-visible", "si"), ("acceso-wifi", "conecta"),
    ("direccion-ip", "valida"), ("error-navegador", "otro"), ("interferencias", "no"),
    ("reinicio", "no-probado"), ("vpn", "no"), ("cambio-reciente", "nada"), ("duracion", "menos-6h"),
    ("luz-internet", "correcta"),
}


# --- 1. Base de conocimiento ------------------------------------------------------


def comprobar_base():
    """Devuelve [(comprobación, lista de problemas)]. Sin problemas, la lista va vacía."""
    opciones = {(p["variable"], o["valor"]) for p in PREGUNTAS for o in p["opciones"]}
    usadas = {
        (variable, valor)
        for r in REGLAS.values()
        for variable, valores in r.respuestas
        for valor in valores
        if not variable.startswith("?")
    }
    concluidas = {(p, n) for r in REGLAS.values() for p, n, fc in r.efectos if fc > 0}
    citadas = {f for r in REGLAS.values() for f in r.fuentes}

    firmas = Counter(
        (str(sorted((v, tuple(sorted(x))) for v, x in r.respuestas)), tuple(r.tramos), efecto[:2])
        for r in REGLAS.values() if r.nombre[0] in "LND" for efecto in r.efectos
    )
    return [
        ("Las reglas solo usan respuestas que existen en el cuestionario", sorted(usadas - opciones)),
        ("Todas las respuestas sirven para algo", sorted(opciones - usadas - NEUTRAS)),
        ("Todos los tramos tienen alguna regla que los señala",
         [t for t in TRAMOS if ("tramo", t) not in concluidas]),
        ("Todas las averías tienen alguna regla que las concluye",
         [a for a in AVERIAS if ("averia", a) not in concluidas]),
        ("Las reglas no concluyen nada que no esté en las fichas",
         [n for p, n in concluidas if n not in (TRAMOS if p == "tramo" else AVERIAS)]),
        ("No hay reglas duplicadas", [f for f, n in firmas.items() if n > 1]),
        ("Todas las fuentes citadas existen y todas se usan", sorted(citadas ^ set(FUENTES))),
        ("Todas las averías dicen qué hacer", [a for a, d in AVERIAS.items() if not d["que_hacer"]]),
    ]


# --- 2 y 3. Casos -----------------------------------------------------------------


def acierta(caso, resultado, umbral=0.4):
    espera = caso["espera"]
    certezas = dict(resultado.averias)
    return (
        (resultado.tipo, resultado.nombre) == (espera["tipo"], espera["nombre"])
        and all(certezas.get(otra, 0) >= umbral for otra in caso.get("tambien", []))
        and caso.get("contradiccion") in [None, *(regla for regla, _ in resultado.contradicciones)]
    )


def pasar(casos, sistema):
    return [(caso, sistema.diagnosticar(caso["respuestas"])) for caso in casos]


# --- 4. Contraste con el experto --------------------------------------------------


def contraste():
    """Compara el sistema con el experto. Devuelve [(síntoma, resultado, ¿coincide?)].

    «Va lento» y «se corta» son demasiado generales para un diagnóstico. En esos dos se
    comprueba que el sistema sabe llegar a todas las causas que citó el experto.
    """
    sistema, filas = SistemaExperto(), []
    resueltos = [c for c, r in pasar(CASOS, sistema) if acierta(c, r)]
    for sintoma in EXPERTO:
        if "faltaban" in sintoma["antes"]:
            problema = sintoma["respuestas"]["problema"]
            alcanza = {c["espera"]["nombre"] for c in resueltos if c["respuestas"]["problema"] == problema}
            filas.append((sintoma, None, set(sintoma["averias"]) <= alcanza))
        else:
            resultado = sistema.diagnosticar(sintoma["respuestas"])
            filas.append((sintoma, resultado, resultado.nombre in sintoma["averias"]))
    return filas


# --- 5. Recorridos ----------------------------------------------------------------


def recorridos():
    """Responde al cuestionario de todas las formas posibles y cuenta cómo acaba cada una."""
    sistema, cuenta, pendientes = SistemaExperto(), Counter(), [{}]
    while pendientes:
        respuestas = pendientes.pop()
        pregunta = siguiente_pregunta(respuestas)
        if pregunta:
            pendientes += [{**respuestas, pregunta["variable"]: o["valor"]} for o in pregunta["opciones"]]
        else:
            cuenta[sistema.diagnosticar(respuestas).tipo] += 1
    return cuenta


# --- 6. Sensibilidad --------------------------------------------------------------


def _comparar(caso, resultado):
    if acierta(caso, resultado):
        return "misma"
    return "otra" if resultado.tipo == "averia" else "menos concreta"


def _con_ruido(argumentos):
    """Cambia al azar la certeza de todas las reglas, hasta un ±variación, y repite los casos."""
    variacion, semilla = argumentos
    azar = random.Random(semilla)

    def cambiar(_, fc):
        return max(-0.99, min(0.99, fc * azar.uniform(1 - variacion, 1 + variacion)))

    sistema = SistemaExperto(transformar_fc=cambiar)
    return Counter(_comparar(c, r) for c, r in pasar(CASOS, sistema))


def ruido(variaciones=(0.1, 0.2, 0.3)):
    filas = []
    with ProcessPoolExecutor() as procesos:
        for v in variaciones:
            cuentas = procesos.map(_con_ruido, [(v, s) for s in range(REPETICIONES)], chunksize=5)
            suma = sum(cuentas, Counter())
            total = REPETICIONES * len(CASOS)
            filas.append([v] + [suma[k] / total for k in ("misma", "menos concreta", "otra")])
    return filas


def umbrales(valores=(0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8)):
    return [
        (u, sum(acierta(c, r) for c, r in pasar(CASOS, SistemaExperto(parametros={"umbral": u}))))
        for u in valores
    ]


def quitar_respuestas():
    """Quita las respuestas de una en una en los casos típicos y ve qué pasa."""
    sistema, cuenta = SistemaExperto(), Counter()
    for caso in CASOS:
        if caso["grupo"] != "tipico":
            continue
        for variable in caso["respuestas"]:
            resto = {k: v for k, v in caso["respuestas"].items() if k != variable}
            cuenta[_comparar(caso, sistema.diagnosticar(resto))] += 1
    return cuenta


# --- Informe ----------------------------------------------------------------------


def _numero(x):
    return f"{x:.2f}".replace(".", ",")


def _tabla(cabecera, filas):
    lineas = ["| " + " | ".join(cabecera) + " |", "|" + "---|" * len(cabecera)]
    return "\n".join(lineas + ["| " + " | ".join(map(str, f)) + " |" for f in filas])


def _nombre(tipo, nombre):
    if tipo == "ninguna":
        return "Sin diagnóstico"
    return AVERIAS[nombre]["titulo"] if tipo == "averia" else f"Tramo: {TRAMOS[nombre]['titulo']}"


def _filas(pasados):
    return [
        (c["id"], c["descripcion"], _nombre(**c["espera"]), _nombre(r.tipo, r.nombre),
         _numero(r.fc), "Sí" if acierta(c, r) else "No")
        for c, r in pasados
    ]


def _filas_experto(comparados):
    filas = []
    for s, r, coincide in comparados:
        antes = s["antes"]
        if r is None:
            faltaban = "; ".join(AVERIAS[a]["titulo"] for a in antes["faltaban"])
            antes, ahora = f"Faltaba: {faltaban}" if faltaban else "Todas las causas", "Todas las causas"
        else:
            antes = f"{_nombre(antes['tipo'], antes['nombre'])} ({_numero(antes['certeza'])})"
            ahora = f"{_nombre(r.tipo, r.nombre)} ({_numero(r.fc)})"
        filas.append((s["id"], s["sintoma"], s["causa"], _numero(s["certeza"]), antes, ahora, "Sí" if coincide else "No"))
    return filas


def informe(rapido=False):
    sistema = SistemaExperto()
    base = comprobar_base()
    disenados, reales = pasar(CASOS, sistema), pasar(REALES, sistema)
    bien = sum(acierta(c, r) for c, r in disenados)
    bien_reales = sum(acierta(c, r) for c, r in reales)
    experto, finales = contraste(), recorridos()
    coinciden = sum(coincide for *_, coincide in experto)
    cabecera = ("Caso", "Situación", "Esperado", "Obtenido", "Certeza", "Acierta")

    partes = [
        "# Resultados de la validación",
        "Informe generado por `python -m validacion.validar`.",
        "## Base de conocimiento",
        _tabla(("Comprobación", "Resultado"),
               [(texto, "Correcto" if not fallos else f"Revisar: {fallos}") for texto, fallos in base]),
        f"## Casos diseñados: {bien} de {len(CASOS)}",
        _tabla(cabecera, _filas(disenados)),
        f"## Casos reales: {bien_reales} de {len(REALES)}",
        _tabla(cabecera, _filas(reales)),
        f"## Contraste con el experto: {coinciden} de {len(EXPERTO)}",
        _tabla(("Síntoma", "Descripción", "Causa según el experto", "Certeza del experto", "Antes de la entrevista", "Ahora", "Coincide"),
               _filas_experto(experto)),
        f"## Recorridos completos del cuestionario: {sum(finales.values())}",
        _tabla(("Acaban en", "Recorridos"),
               [("Una avería concreta", finales["averia"]), ("Solo el tramo", finales["tramo"]), ("Sin conclusión", finales["ninguna"])]),
    ]
    if not rapido:
        quitadas = quitar_respuestas()
        total = sum(quitadas.values())
        partes += [
            "## Sensibilidad",
            f"Certeza de todas las reglas cambiada al azar, {REPETICIONES} veces por nivel:",
            _tabla(("Variación", "Misma conclusión", "Menos concreta", "Otra avería"),
                   [(f"±{v:.0%}", *(f"{x:.1%}".replace(".", ",") for x in resto)) for v, *resto in ruido()]),
            "Umbral mínimo para dar una avería:",
            _tabla(("Umbral", "Aciertos"), [(_numero(u), f"{n} de {len(CASOS)}") for u, n in umbrales()]),
            f"Casos típicos con una respuesta menos ({total} pruebas):",
            _tabla(("Conclusión", "Pruebas", "Porcentaje"),
                   [(k.capitalize(), n, f"{n / total:.0%}") for k, n in quitadas.most_common()]),
        ]
    correcto = (
        all(not f for _, f in base) and bien == len(CASOS) and bien_reales == len(REALES)
        and coinciden == len(EXPERTO) and not finales["ninguna"]
    )
    return "\n\n".join(partes) + "\n", correcto


if __name__ == "__main__":
    texto, correcto = informe(rapido="--rapido" in sys.argv)
    if "--rapido" not in sys.argv:
        (CARPETA / "resultados.md").write_text(texto, encoding="utf-8")
    print(texto)
    sys.exit(0 if correcto else 1)
