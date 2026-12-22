"""Motor de inferencia: encadenamiento hacia delante con CLIPS.

CLIPS decide qué reglas se disparan. Aquí se cargan los hechos, se ejecuta el motor con
su traza activada (watch) y se convierte esa traza en datos para poder explicarla.
"""

import re
from dataclasses import dataclass, field

import clips

from .base import ARCHIVOS_CLP, AVERIAS, construcciones, leer_expresion


@dataclass
class Hecho:
    """Un hecho de CLIPS tal como estaba cuando se creó."""

    indice: int
    plantilla: str
    datos: dict


@dataclass
class Paso:
    """Una regla disparada: qué hechos usó y qué hechos creó."""

    numero: int
    regla: str
    usa: list
    crea: list = field(default_factory=list)


@dataclass
class Resultado:
    tipo: str  # "averia", "tramo" o "ninguna"
    nombre: str
    fc: float
    averias: list = field(default_factory=list)  # [(nombre, fc)] de mayor a menor
    tramos: list = field(default_factory=list)
    contradicciones: list = field(default_factory=list)  # [(regla, [variables])]
    consejos: list = field(default_factory=list)
    traza: list = field(default_factory=list)  # [Paso]
    registro: str = ""  # traza original de CLIPS


class _Captura(clips.Router):
    """Guarda en memoria lo que CLIPS escribe al ejecutarse."""

    def __init__(self):
        super().__init__("captura", 40)
        self.texto = ""

    def query(self, canal):
        return canal == "stdout"

    def write(self, canal, mensaje):
        self.texto += mensaje


class SistemaExperto:
    """Carga la base de conocimiento una vez y resuelve tantas consultas como se quiera.

    parametros: cambia los valores globales, por ejemplo {"umbral": 0.5}.
    transformar_fc: función (regla, fc) -> fc. Sirve para el análisis de sensibilidad.
    """

    def __init__(self, parametros=None, transformar_fc=None):
        self.parametros = parametros or {}
        self.env = clips.Environment()
        self.captura = _Captura()
        self.env.add_router(self.captura)
        for archivo in ARCHIVOS_CLP:
            for construccion in construcciones(archivo):
                if transformar_fc and construccion.startswith("(defrule"):
                    construccion = self._cambiar_fc(construccion, transformar_fc)
                self.env.build(construccion)
        self.env.eval("(watch rules)")
        self.env.eval("(watch facts)")

    @staticmethod
    def _cambiar_fc(construccion, transformar_fc):
        regla = construccion.split()[1]
        return re.sub(
            r"\(fc-regla (-?[\d.]+)",
            lambda m: f"(fc-regla {transformar_fc(regla, float(m.group(1))):.4f}",
            construccion,
        )

    def diagnosticar(self, respuestas):
        """respuestas: {variable: valor} o {variable: (valor, certeza)}. None = no se sabe."""
        self.env.reset()
        self.captura.texto = ""
        for nombre, valor in self.parametros.items():
            self.env.eval(f"(bind ?*{nombre}* {float(valor)})")
        self._cargar_hechos(respuestas)
        self.env.run()
        return self._leer_registro(self.captura.texto)

    def _cargar_hechos(self, respuestas):
        ficha = self.env.find_template("ficha")
        for nombre, datos in AVERIAS.items():
            ficha.assert_fact(
                averia=clips.Symbol(nombre),
                resuelve=clips.Symbol(datos["resuelve"]),
                esfuerzo=datos["esfuerzo"],
            )
        respuesta = self.env.find_template("respuesta")
        for variable, valor in respuestas.items():
            if valor is None:
                continue
            valor, fc = valor if isinstance(valor, (tuple, list)) else (valor, 1.0)
            respuesta.assert_fact(
                variable=clips.Symbol(variable), valor=clips.Symbol(valor), fc=float(fc)
            )

    @staticmethod
    def _leer_hecho(indice, texto):
        """De '(tramo (nombre wifi) (fc 0.95) (reglas L12))' obtiene un Hecho."""
        plantilla, *campos = leer_expresion(texto)
        datos = {}
        for campo in campos:
            if not isinstance(campo, list):  # hecho sin ranuras, como (certeza-maxima 0.9)
                datos["valor"] = campo
            elif campo[0] in ("reglas", "variables"):
                datos[campo[0]] = campo[1:]
            elif campo[0] == "fc":
                datos["fc"] = float(campo[1])
            else:
                datos[campo[0]] = campo[1]
        return Hecho(indice, plantilla, datos)

    def _leer_registro(self, registro):
        """Convierte la traza de CLIPS en pasos y obtiene la conclusión.

        FIRE  1 L06: f-28     se dispara L06 con el hecho 28
        ==> f-31 (tramo ...)  se crea el hecho 31
        <== f-31 (tramo ...)  se retira el hecho 31
        """
        creados, vigentes, traza = {}, {}, []
        for linea in registro.splitlines():
            if m := re.match(r"FIRE\s+(\d+)\s+(\S+):\s*(.*)", linea):
                numero, regla, usados = m.groups()
                usa = [creados[int(i)] for i in re.findall(r"f-(\d+)", usados)]
                traza.append(Paso(int(numero), regla, usa))
            elif m := re.match(r"==> f-(\d+)\s+(.*)", linea):
                hecho = self._leer_hecho(int(m.group(1)), m.group(2))
                creados[hecho.indice] = vigentes[hecho.indice] = hecho
                if traza:
                    traza[-1].crea.append(hecho)
            elif m := re.match(r"<== f-(\d+)", linea):
                del vigentes[int(m.group(1))]

        def buscar(plantilla):
            return [h.datos for h in vigentes.values() if h.plantilla == plantilla]

        def ordenar(plantilla):
            pares = [(d["nombre"], d["fc"]) for d in buscar(plantilla)]
            return sorted(pares, key=lambda p: (-p[1], p[0]))

        final = buscar("conclusion")[0]
        return Resultado(
            tipo=final["tipo"],
            nombre=final["nombre"],
            fc=final["fc"],
            averias=ordenar("averia"),
            tramos=ordenar("tramo"),
            contradicciones=[(d["regla"], d["variables"]) for d in buscar("contradiccion")],
            consejos=[d["nombre"] for d in buscar("consejo")],
            traza=traza,
            registro=registro,
        )
