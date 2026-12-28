"""Módulo de explicación: responde a «¿por qué?» a partir de la traza del motor."""

import textwrap
from dataclasses import dataclass

from .base import AVERIAS, FUENTES, HECHOS, REGLAS, TRAMOS


@dataclass
class Apoyo:
    """Lo que aporta una regla a una conclusión, a favor o en contra."""

    regla: object
    fc: float
    respuestas: list
    tramo: object  # hecho del tramo que usó la regla, o None


def numero(x):
    return f"{x:.2f}".replace(".", ",").replace("-", "−")


def confianza(fc):
    return "alta" if fc >= 0.8 else "media" if fc >= 0.6 else "baja"


def titulo(plantilla, nombre):
    catalogo = {"averia": AVERIAS, "tramo": TRAMOS}[plantilla]
    return catalogo[nombre]["titulo"]


def frase(hecho):
    """Cuenta con palabras una respuesta del usuario."""
    texto = HECHOS[(hecho.datos["variable"], hecho.datos["valor"])]
    fc = hecho.datos["fc"]
    return texto if fc == 1.0 else f"{texto} (seguridad {numero(fc)})"


def fuentes(regla):
    return ", ".join(dict.fromkeys(FUENTES[f]["autor"] for f in regla.fuentes))


def apoyos(resultado, plantilla, nombre):
    """Reglas que aportaron evidencia a un tramo o a una avería, en orden de disparo."""
    lista = []
    for paso in resultado.traza:
        if paso.regla[0] == "C":  # las de control combinan, no aportan evidencia nueva
            continue
        for hecho in paso.crea:
            if hecho.plantilla == plantilla and hecho.datos["nombre"] == nombre:
                respuestas = [h for h in paso.usa if h.plantilla == "respuesta"]
                tramo = next((h for h in paso.usa if h.plantilla == "tramo"), None)
                lista.append(Apoyo(REGLAS[paso.regla], hecho.datos["fc"], respuestas, tramo))
    return lista


def cuenta(apoyo):
    """Escribe la operación de la certeza: mín(condiciones) x certeza de la regla."""
    condiciones = [h.datos["fc"] for h in apoyo.respuestas]
    if apoyo.tramo:
        condiciones.insert(0, apoyo.tramo.datos["fc"])
    minimo = min(condiciones)
    izquierda = f"mín({'; '.join(map(numero, condiciones))})" if len(condiciones) > 1 else numero(minimo)
    return f"{izquierda} × {numero(apoyo.fc / minimo)} = {numero(apoyo.fc)}"


def tramos_usados(resultado):
    """Tramos en los que se apoya la conclusión, sin repetir."""
    if resultado.tipo == "tramo":
        return [resultado.nombre]
    if resultado.tipo == "averia":
        nombres = [a.tramo.datos["nombre"] for a in apoyos(resultado, "averia", resultado.nombre) if a.tramo]
        return list(dict.fromkeys(nombres))
    return []


def descartes(resultado):
    """Tramos con certeza negativa y las reglas que los descartan."""
    usados = tramos_usados(resultado)
    return [
        (nombre, fc, [a for a in apoyos(resultado, "tramo", nombre) if a.fc < 0])
        for nombre, fc in sorted(resultado.tramos, key=lambda t: t[1])
        if fc < 0 and nombre not in usados
    ]


def alternativas(resultado, minimo=0.2, maximo=3):
    """Otras averías posibles, de más a menos probable."""
    otras = [(n, fc) for n, fc in resultado.averias if fc >= minimo and n != resultado.nombre]
    return otras[:maximo]


# Pasos que sobran cuando el usuario ya ha contado que los ha probado.
YA_PROBADO = {
    ("reinicio", "igual"): ("Reinicia el router",),
    ("vpn", "solo-con-ella"): ("Desconecta la VPN", "Desactiva un momento el cortafuegos"),
}


def que_hacer(resultado, respuestas):
    """Pasos para arreglarlo, sin repetir los que el usuario ya ha probado."""
    catalogo = AVERIAS if resultado.tipo == "averia" else TRAMOS
    sobran = tuple(p for hecho, pasos in YA_PROBADO.items() if hecho in respuestas.items() for p in pasos)
    return [p for p in catalogo[resultado.nombre]["que_hacer"] if not p.startswith(sobran)]


def explicar(resultado):
    """Explicación completa en texto, para leerla o guardarla."""
    lineas = []
    for aviso, variables in resultado.contradicciones:
        lineas.append(f"Atención, tus respuestas se contradicen. {REGLAS[aviso].texto} ({aviso})")
    if resultado.tipo == "ninguna":
        lineas.append("No tengo datos suficientes para dar un diagnóstico.")
        return "\n".join(lineas)

    lineas.append(f"Conclusión: {titulo(resultado.tipo, resultado.nombre)} (certeza {numero(resultado.fc)}).")
    paso = 1
    for nombre in tramos_usados(resultado):
        fc = dict(resultado.tramos)[nombre]
        lineas.append(f"{paso}. El problema está en: {titulo('tramo', nombre)} (certeza {numero(fc)}).")
        lineas += _detalle(apoyos(resultado, "tramo", nombre))
        paso += 1
    if resultado.tipo == "averia":
        lineas.append(f"{paso}. La avería más probable es: {titulo('averia', resultado.nombre)}.")
        lineas += _detalle(apoyos(resultado, "averia", resultado.nombre))
    for nombre, fc, en_contra in descartes(resultado):
        motivos = " ".join(f"{a.regla.texto} ({a.regla.nombre})" for a in en_contra)
        lineas.append(f"Descartado: {titulo('tramo', nombre)} (certeza {numero(fc)}). {motivos}")
    return "\n".join(lineas)


def _detalle(lista):
    return [
        f"   - {'; '.join(frase(h) for h in a.respuestas) or titulo('tramo', a.tramo.datos['nombre'])}"
        f" -> {a.regla.texto} [{a.regla.nombre}, {fuentes(a.regla)}; {cuenta(a)}]"
        for a in lista
    ]


def tabla_traza(resultado):
    """Todas las reglas disparadas, en orden, para la tabla de la interfaz."""
    filas = []
    for paso in resultado.traza:
        creado = "; ".join(filter(None, map(_describir, paso.crea)))
        filas.append(
            {
                "Paso": paso.numero,
                "Regla": paso.regla,
                "Qué hace": REGLAS[paso.regla].tipo,
                "Con qué hechos": "; ".join(filter(None, map(_describir, paso.usa))),
                "Qué concluye": creado,
            }
        )
    return filas


def _describir(hecho):
    d = hecho.datos
    if hecho.plantilla == "respuesta":
        return frase(hecho)
    if hecho.plantilla in ("tramo", "averia"):
        return f"{titulo(hecho.plantilla, d['nombre'])} ({numero(d['fc'])})"
    if hecho.plantilla == "conclusion":
        return "Conclusión: " + ("sin datos suficientes" if d["tipo"] == "ninguna" else titulo(d["tipo"], d["nombre"]))
    if hecho.plantilla == "certeza-maxima":
        return f"Certeza más alta: {numero(float(d['valor']))}"
    if hecho.plantilla == "contradiccion":
        return "Respuestas incompatibles"
    if hecho.plantilla == "consejo":
        return f"Consejo: {d['nombre'].replace('-', ' ')}"
    return ""  # las fichas de averías son datos internos


COLORES = {
    "respuesta": ("#F1F5F4", "#51615E", "#1F2A28"),
    "tramo": ("#D5EBE7", "#0F766E", "#0B3B37"),
    "averia": ("#0F766E", "#0F766E", "#FFFFFF"),
}


def grafo(resultado):
    """Red de inferencia en formato DOT: respuestas -> tramo -> avería."""
    nodos, aristas = {}, []

    def nodo(clave, texto, clase):
        nodos[clave] = (texto, clase)

    def flecha(origen, destino, apoyo):
        color, estilo = ("#0F766E", "solid") if apoyo.fc > 0 else ("#B4532A", "dashed")
        etiqueta = f"{apoyo.regla.nombre}  {numero(apoyo.fc)}"
        aristas.append(f'"{origen}" -> "{destino}" [label="{etiqueta}", color="{color}", style={estilo}, fontcolor="{color}"]')

    def desde_respuestas(lista, destino):
        for a in lista:
            for h in a.respuestas:
                clave = h.datos["variable"]
                nodo(clave, frase(h), "respuesta")
                flecha(clave, destino, a)

    for nombre in tramos_usados(resultado):
        nodo(f"tramo-{nombre}", f"{titulo('tramo', nombre)}\\n{numero(dict(resultado.tramos)[nombre])}", "tramo")
        desde_respuestas(apoyos(resultado, "tramo", nombre), f"tramo-{nombre}")
    if resultado.tipo == "averia":
        destino = f"averia-{resultado.nombre}"
        nodo(destino, f"{titulo('averia', resultado.nombre)}\\n{numero(resultado.fc)}", "averia")
        lista = apoyos(resultado, "averia", resultado.nombre)
        desde_respuestas(lista, destino)
        for a in lista:
            if a.tramo:
                flecha(f"tramo-{a.tramo.datos['nombre']}", destino, a)

    lineas = [
        "digraph {",
        'rankdir=LR; bgcolor="transparent"; nodesep=0.3; ranksep=0.75;',
        'node [shape=box, style="rounded,filled", fontname="Helvetica", fontsize=14, margin="0.16,0.10"];',
        'edge [fontname="Helvetica", fontsize=12, arrowsize=0.7];',
    ]
    for clave, (texto, clase) in nodos.items():
        relleno, borde, letra = COLORES[clase]
        texto = "\\n".join(l for parte in texto.split("\\n") for l in textwrap.wrap(parte, 21))
        lineas.append(f'"{clave}" [label="{texto}", fillcolor="{relleno}", color="{borde}", fontcolor="{letra}"];')
    return "\n".join(lineas + aristas + ["}"])
