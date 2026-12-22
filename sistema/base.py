"""Base de conocimiento: carga las reglas (CLIPS) y los textos (JSON)."""

import json
import re
from dataclasses import dataclass, field
from pathlib import Path

CARPETA = Path(__file__).resolve().parent.parent / "conocimiento"
ARCHIVOS_CLP = [
    "plantillas.clp",
    "reglas_localizacion.clp",
    "reglas_averias.clp",
    "reglas_control.clp",
]


def _leer_json(nombre):
    return json.loads((CARPETA / nombre).read_text(encoding="utf-8"))


PREGUNTAS = _leer_json("preguntas.json")
AVERIAS = _leer_json("averias.json")
TRAMOS = _leer_json("tramos.json")
CONSEJOS = _leer_json("consejos.json")
FUENTES = _leer_json("fuentes.json")

HECHOS = {
    (p["variable"], o["valor"]): o["hecho"] for p in PREGUNTAS for o in p["opciones"]
}


# --- Lectura de los archivos .clp -------------------------------------------------


def _sin_comentarios(texto):
    """Quita los comentarios ';' respetando los que van dentro de comillas."""
    return re.sub(r'("(?:[^"\\]|\\.)*")|;[^\n]*', lambda m: m.group(1) or "", texto)


def construcciones(archivo):
    """Devuelve cada construcción de CLIPS (defrule, deftemplate...) como texto."""
    texto = _sin_comentarios((CARPETA / archivo).read_text(encoding="utf-8"))
    partes, nivel, inicio, en_comillas = [], 0, 0, False
    for i, c in enumerate(texto):
        if c == '"':
            en_comillas = not en_comillas
        elif en_comillas:
            continue
        elif c == "(":
            if nivel == 0:
                inicio = i
            nivel += 1
        elif c == ")":
            nivel -= 1
            if nivel == 0:
                partes.append(texto[inicio : i + 1])
    return partes


def leer_expresion(texto):
    """Convierte una expresión de CLIPS en listas anidadas de Python."""
    pila = [[]]
    for t in re.findall(r'"(?:[^"\\]|\\.)*"|[()]|[^\s()]+', texto):
        if t == "(":
            pila.append([])
        elif t == ")":
            lista = pila.pop()
            pila[-1].append(lista)
        else:
            pila[-1].append(t)
    return pila[0][0]


@dataclass
class Regla:
    """Una regla de producción, leída del archivo .clp para mostrarla y comprobarla."""

    nombre: str
    texto: str
    fuentes: list
    respuestas: list = field(default_factory=list)  # [(variable, [valores])]
    tramos: list = field(default_factory=list)  # tramos que necesita
    efectos: list = field(default_factory=list)  # [(plantilla, nombre, fc)]

    @property
    def tipo(self):
        return {
            "L": "Localiza el tramo",
            "N": "Descarta",
            "D": "Diagnostica la avería",
            "K": "Comprueba la coherencia",
            "C": "Combina y decide",
            "E": "Aconseja",
        }[self.nombre[0]]


def _leer_regla(construccion):
    _, nombre, comentario, *resto = leer_expresion(construccion)
    texto, fuentes = re.fullmatch(r'"(.*?)\s*\[([^\]]+)\]"', comentario).groups()
    regla = Regla(nombre, texto, [f.strip() for f in fuentes.split(",")])
    corte = resto.index("=>")
    for patron in resto[:corte]:
        if not isinstance(patron, list):
            continue
        campos = {c[0]: c[1:] for c in patron[1:] if isinstance(c, list)}
        if patron[0] == "respuesta" and "variable" in campos:
            valores = campos.get("valor", [""])[0].split("|")
            regla.respuestas.append((campos["variable"][0], valores))
        elif patron[0] == "tramo" and "nombre" in campos:
            regla.tramos.append(campos["nombre"][0])
    for accion in resto[corte + 1 :]:
        if accion[0] != "assert":
            continue
        hecho = accion[1]
        campos = {c[0]: c[1:] for c in hecho[1:] if isinstance(c, list)}
        if hecho[0] in ("tramo", "averia") and campos["fc"][0][0] == "fc-regla":
            fc = float(campos["fc"][0][1])
            regla.efectos.append((hecho[0], campos["nombre"][0], fc))
    return regla


REGLAS = {
    r.nombre: r
    for archivo in ARCHIVOS_CLP
    for r in map(_leer_regla, [c for c in construcciones(archivo) if c.startswith("(defrule")])
}


# --- Cuestionario -----------------------------------------------------------------


def procede(pregunta, respuestas):
    """Indica si una pregunta tiene sentido según lo respondido hasta ahora.

    En las condiciones, null significa «no se sabe o no se ha preguntado».
    """
    return any(
        all(respuestas.get(variable) in valores for variable, valores in condicion.items())
        for condicion in pregunta["mostrar_si"]
    )


def siguiente_pregunta(respuestas):
    """Primera pregunta pendiente que procede, o None si ya no queda ninguna."""
    for pregunta in PREGUNTAS:
        if pregunta["variable"] not in respuestas and procede(pregunta, respuestas):
            return pregunta
    return None


def limpiar(respuestas):
    """Quita las respuestas que dejan de tener sentido al cambiar una anterior."""
    validas = {}
    for pregunta in PREGUNTAS:
        variable = pregunta["variable"]
        if variable in respuestas and procede(pregunta, validas):
            validas[variable] = respuestas[variable]
    return validas
