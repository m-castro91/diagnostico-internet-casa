"""Pruebas automáticas. Se ejecutan con: pytest"""

import random
from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

from sistema import explicacion as ex
from sistema.base import PREGUNTAS, limpiar, siguiente_pregunta
from sistema.motor import SistemaExperto
from validacion.validar import CASOS, REALES, acierta, comprobar_base, contraste, recorridos

RAIZ = Path(__file__).parent.parent


@pytest.fixture(scope="module")
def sistema():
    return SistemaExperto()


# --- Cálculo de la certeza --------------------------------------------------------


@pytest.mark.parametrize(
    "expresion, esperado",
    [
        ("(fc-regla 0.8 1.0)", 0.8),
        ("(fc-regla 0.8 0.5 0.9)", 0.4),  # manda la condición menos segura
        ("(fc-regla -0.95 0.7)", -0.665),
        ("(fc-combinar 0.8 0.8)", 0.96),  # dos a favor se refuerzan
        ("(fc-combinar -0.8 -0.5)", -0.9),  # dos en contra, también
        ("(fc-combinar 0.8 -0.4)", 0.6666667),  # una de cada: se compensan
        ("(fc-combinar 0.95 -0.95)", 0.0),
    ],
)
def test_calculo_de_certeza(sistema, expresion, esperado):
    assert sistema.env.eval(expresion) == pytest.approx(esperado)


def test_el_orden_de_las_respuestas_no_importa(sistema):
    for caso in CASOS:
        original = sistema.diagnosticar(caso["respuestas"])
        al_reves = sistema.diagnosticar(dict(reversed(caso["respuestas"].items())))
        assert (al_reves.tipo, al_reves.nombre) == (original.tipo, original.nombre)
        assert al_reves.fc == pytest.approx(original.fc)


# --- Base de conocimiento y casos -------------------------------------------------


@pytest.mark.parametrize("texto, fallos", comprobar_base())
def test_base_de_conocimiento(texto, fallos):
    assert not fallos, texto


@pytest.mark.parametrize("caso", CASOS + REALES, ids=lambda c: c["id"])
def test_casos(sistema, caso):
    resultado = sistema.diagnosticar(caso["respuestas"])
    assert acierta(caso, resultado), f"{resultado.tipo} {resultado.nombre} {resultado.fc:.2f}"


@pytest.mark.parametrize("sintoma, resultado, coincide", contraste(), ids=lambda x: x["id"] if isinstance(x, dict) else "")
def test_contraste_con_el_experto(sintoma, resultado, coincide):
    assert coincide, sintoma["sintoma"]


# --- Cuestionario y explicación ---------------------------------------------------


def test_todos_los_recorridos_acaban_en_una_conclusion():
    """Quien responde a todo sin decir «No lo sé» siempre obtiene, al menos, el tramo que falla."""
    assert recorridos()["ninguna"] == 0


@pytest.mark.parametrize("caso", [c for c in CASOS if c["grupo"] == "tipico"], ids=lambda c: c["id"])
def test_el_cuestionario_hace_las_preguntas_del_caso(caso):
    respuestas, saltadas = {}, []
    while pregunta := siguiente_pregunta(respuestas):
        variable = pregunta["variable"]
        if variable not in caso["respuestas"]:
            saltadas.append(variable)
        respuestas[variable] = caso["respuestas"].get(variable)
    assert set(caso["respuestas"]) <= set(respuestas)
    assert not saltadas


def test_consultas_al_azar(sistema):
    """Cualquier recorrido termina, da una conclusión y se puede explicar."""
    azar = random.Random(7)
    for _ in range(400):
        respuestas = {}
        while pregunta := siguiente_pregunta(respuestas):
            valores = [o["valor"] for o in pregunta["opciones"]] + [None]
            respuestas[pregunta["variable"]] = azar.choice(valores)
        assert len(respuestas) <= len(PREGUNTAS)
        assert limpiar(respuestas) == respuestas
        resultado = sistema.diagnosticar(respuestas)
        assert resultado.tipo in ("averia", "tramo", "ninguna")
        assert not resultado.contradicciones  # el cuestionario no deja contradecirse
        assert ex.explicar(resultado)
        assert ex.tabla_traza(resultado)
        assert ex.grafo(resultado).startswith("digraph")


def test_la_explicacion_cita_las_reglas_y_los_hechos(sistema):
    caso = next(c for c in CASOS if c["id"] == "T06")
    texto = ex.explicar(sistema.diagnosticar(caso["respuestas"]))
    for fragmento in ("La luz de Internet parpadea en rojo", "L06", "D07", "Movistar", "= 0,90"):
        assert fragmento in texto


@pytest.mark.parametrize("caso, sobra", [("T05", "Reinicia el router"), ("T39", "Desconecta la VPN")])
def test_no_pide_repetir_lo_que_ya_se_ha_probado(sistema, caso, sobra):
    respuestas = next(c for c in CASOS if c["id"] == caso)["respuestas"]
    pasos = ex.que_hacer(sistema.diagnosticar(respuestas), respuestas)
    assert pasos and not any(p.startswith(sobra) for p in pasos)


# --- Interfaz ---------------------------------------------------------------------


def pulsar(app, texto):
    next(b for b in app.button if b.label == texto).click()
    app.run()
    assert not app.exception
    return app


def test_consulta_completa_en_la_interfaz():
    app = AppTest.from_file(str(RAIZ / "app.py"), default_timeout=20).run()
    assert not app.exception
    for respuesta in ("No funciona nada", "En todos los dispositivos de casa", "Sí", "Roja y parpadeando", "No hay ningún aviso", "Más de 6 horas"):
        pulsar(app, respuesta)
    assert "La fibra está desconectada o dañada" in [h.value for h in app.header]
    assert any("compensación" in i.value for i in app.info)


def test_cambiar_una_respuesta_y_ejemplos():
    app = AppTest.from_file(str(RAIZ / "app.py"), default_timeout=20).run()
    pulsar(app, "Dos averías a la vez: poca cobertura y mucho uso")
    assert "Falta cobertura wifi" in [h.value for h in app.header]
    pulsar(app, "Empezar de nuevo")
    assert "¿Qué te pasa con Internet?" in [s.value for s in app.subheader]
