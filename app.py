"""Interfaz del sistema experto. Se abre con: streamlit run app.py"""

import json
from pathlib import Path

import streamlit as st

from sistema import explicacion as ex
from sistema.base import (
    AVERIAS,
    CONSEJOS,
    FUENTES,
    HECHOS,
    PREGUNTAS,
    REGLAS,
    TRAMOS,
    limpiar,
    siguiente_pregunta,
)
from sistema.motor import SistemaExperto

CERTEZA_DUDOSA = 0.7
CASOS = json.loads((Path(__file__).parent / "validacion" / "casos.json").read_text(encoding="utf-8"))
EJEMPLOS = {c["descripcion"]: c["respuestas"] for c in CASOS if c["id"] in
            ("T06", "T07", "T14", "T18", "T21", "T27", "X05", "I04")}
QUIEN = {
    "usuario": "Lo puedes arreglar tú",
    "operador": "Tiene que arreglarlo tu operador",
    "tercero": "No depende de ti ni de tu operador",
}

st.set_page_config(page_title="¿Qué le pasa a mi Internet?", page_icon=":material/router:", layout="wide")


# --- Estado de la consulta --------------------------------------------------------


def empezar(respuestas=None, terminar=False):
    st.session_state.respuestas = dict(respuestas or {})
    st.session_state.terminar = terminar


def responder(variable, valor):
    if valor is not None and st.session_state.get("dudo"):
        valor = (valor, CERTEZA_DUDOSA)
    st.session_state.respuestas[variable] = valor
    st.session_state.respuestas = limpiar_todo(st.session_state.respuestas)
    st.session_state.dudo = False


def cambiar(variable):
    """Vuelve a hacer una pregunta ya respondida."""
    st.session_state.respuestas.pop(variable)
    st.session_state.terminar = False


def terminar():
    st.session_state.terminar = True


def valores(respuestas):
    """Respuestas sin la certeza, para decidir qué preguntar."""
    return {k: v[0] if isinstance(v, (tuple, list)) else v for k, v in respuestas.items()}


def limpiar_todo(respuestas):
    return {k: respuestas[k] for k in limpiar(valores(respuestas))}


if "respuestas" not in st.session_state:
    empezar()
if "sistema" not in st.session_state:
    st.session_state.sistema = SistemaExperto()


# --- Partes de la pantalla --------------------------------------------------------


def mostrar_pregunta(pregunta):
    variable = pregunta["variable"]
    with st.container(border=True):
        st.caption(f"Pregunta {len(st.session_state.respuestas) + 1}")
        st.subheader(pregunta["texto"], anchor=False)
        if pregunta["ayuda"]:
            st.markdown(pregunta["ayuda"])
        for opcion in pregunta["opciones"]:
            st.button(
                opcion["etiqueta"],
                key=f"{variable}-{opcion['valor']}",
                on_click=responder,
                args=(variable, opcion["valor"]),
                width="stretch",
            )
        st.button("No lo sé", key=f"{variable}-ns", on_click=responder, args=(variable, None), type="tertiary")
        st.checkbox("No estoy del todo seguro de lo que voy a responder", key="dudo")
    if st.session_state.respuestas:
        st.button("Ver el diagnóstico con lo que hay", on_click=terminar)


def mostrar_diagnostico(resultado):
    for regla, _ in resultado.contradicciones:
        st.warning(f"Tus respuestas se contradicen. {REGLAS[regla].texto} Revísalas.", icon=":material/warning:")

    if resultado.tipo == "ninguna":
        st.header("No puedo dar un diagnóstico", anchor=False)
        st.write("Con estas respuestas no hay pruebas suficientes. Las que más ayudan son conectar un "
                 "ordenador por cable al router y mirar la luz de Internet.")
        return

    datos = AVERIAS[resultado.nombre] if resultado.tipo == "averia" else TRAMOS[resultado.nombre]
    if resultado.tipo == "averia":
        st.header(datos["titulo"], anchor=False)
        st.markdown(f"**{QUIEN[datos['resuelve']]}** · Certeza {ex.numero(resultado.fc)} ({ex.confianza(resultado.fc)})")
        st.write(datos["descripcion"])
    else:
        st.header(f"El problema está en: {datos['titulo'].lower()}", anchor=False)
        st.markdown(f"Certeza {ex.numero(resultado.fc)} ({ex.confianza(resultado.fc)})")
        st.write("Sé en qué parte está el fallo, pero me faltan datos para concretar la avería.")

    st.subheader("Qué hacer", anchor=False)
    pasos = ex.que_hacer(resultado, valores(st.session_state.respuestas))
    st.markdown("\n".join(f"{i}. {paso}" for i, paso in enumerate(pasos, 1)))
    for consejo in resultado.consejos:
        st.info(CONSEJOS[consejo], icon=":material/call:" if consejo == "llamar-operador" else ":material/gavel:")

    otras = ex.alternativas(resultado)
    if otras:
        st.subheader("Si no es eso", anchor=False)
        st.markdown("\n".join(f"- {AVERIAS[n]['titulo']} (certeza {ex.numero(fc)})" for n, fc in otras))

    mostrar_porque(resultado)


def mostrar_porque(resultado):
    st.subheader("Por qué lo creo", anchor=False)
    st.graphviz_chart(ex.grafo(resultado), width="stretch")
    st.caption("De izquierda a derecha: lo que me has contado, el tramo que falla y la avería. "
               "Cada flecha lleva la regla y la certeza que aporta. En rojo y a trazos, lo que va en contra.")

    grupos = [("tramo", n) for n in ex.tramos_usados(resultado)]
    if resultado.tipo == "averia":
        grupos.append(("averia", resultado.nombre))
    for plantilla, nombre in grupos:
        with st.expander(ex.titulo(plantilla, nombre), expanded=True):
            for a in ex.apoyos(resultado, plantilla, nombre):
                st.markdown(f"**{a.regla.nombre}.** {a.regla.texto}")
                hechos = [ex.frase(h) for h in a.respuestas]
                if a.tramo:
                    hechos.insert(0, f"Sospecho de: {ex.titulo('tramo', a.tramo.datos['nombre']).lower()}")
                st.caption(f"Se activa porque: {'; '.join(hechos)}.  \nCerteza: {ex.cuenta(a)}. Fuente: {ex.fuentes(a.regla)}.")

    descartados = ex.descartes(resultado)
    if descartados:
        with st.expander("Lo que he descartado"):
            for nombre, _, en_contra in descartados:
                motivos = " ".join(f"{a.regla.texto} ({a.regla.nombre})" for a in en_contra)
                st.markdown(f"**{ex.titulo('tramo', nombre)}.** {motivos}")
    with st.expander("Traza completa del motor"):
        st.dataframe(ex.tabla_traza(resultado), hide_index=True, width="stretch")
        st.code(resultado.registro[resultado.registro.find("FIRE"):], language=None, wrap_lines=True)


def mostrar_lateral(resultado):
    sospechas = [(n, fc) for n, fc in resultado.tramos if fc > 0.2]
    st.markdown("#### Lo que sospecho")
    if not sospechas:
        st.caption("Todavía nada. Cada respuesta puede activar reglas nuevas.")
    for nombre, fc in sospechas:
        st.progress(min(fc, 1.0), text=f"{TRAMOS[nombre]['titulo']} · {ex.numero(fc)}")
    fuera = [TRAMOS[n]["titulo"].lower() for n, fc in resultado.tramos if fc <= -0.5]
    if fuera:
        st.caption(f"Casi descartado: {', '.join(fuera)}.")

    st.markdown("#### Lo que me has contado")
    if not st.session_state.respuestas:
        st.caption("Aún no has respondido a nada.")
    for variable, valor in st.session_state.respuestas.items():
        texto, boton = st.columns([5, 2], vertical_alignment="center")
        if valor is None:
            pregunta = next(p for p in PREGUNTAS if p["variable"] == variable)
            texto.markdown(f":gray[No lo sabes: {pregunta['texto']}]")
        else:
            duda = isinstance(valor, (tuple, list))
            texto.markdown(HECHOS[(variable, valor[0] if duda else valor)] + (" :gray[(con dudas)]" if duda else ""))
        boton.button("Cambiar", key=f"cambiar-{variable}", on_click=cambiar, args=(variable,), type="tertiary")


def mostrar_base():
    propias = [r for r in REGLAS.values() if r.nombre[0] in "LND"]
    a, b, c, d = st.columns(4)
    a.metric("Preguntas", len(PREGUNTAS))
    b.metric("Tramos", len(TRAMOS))
    c.metric("Averías", len(AVERIAS))
    d.metric("Reglas", len(REGLAS), help=f"{len(propias)} sobre averías y {len(REGLAS) - len(propias)} de control")

    st.subheader("Reglas", anchor=False)
    tipos = list(dict.fromkeys(r.tipo for r in REGLAS.values()))
    elegidos = st.pills("Tipo", tipos, selection_mode="multi", default=tipos[:1], label_visibility="collapsed")
    filas = []
    for r in REGLAS.values():
        if r.tipo in elegidos:
            efectos = "; ".join(f"{ex.titulo(p, n)} ({ex.numero(fc)})" for p, n, fc in r.efectos)
            filas.append({"Regla": r.nombre, "Qué dice": r.texto, "Conclusión y certeza": efectos, "Fuente": ex.fuentes(r)})
    st.dataframe(filas, hide_index=True, width="stretch")

    st.subheader("Fuentes", anchor=False)
    st.markdown("\n".join(
        f"- **{clave}.** {f['autor'].rstrip('.')}. " + (f"[{f['titulo']}]({f['url']})" if f["url"] else f["titulo"]) + f". {f['aporta']}."
        for clave, f in FUENTES.items()
    ))


# --- Pantalla ---------------------------------------------------------------------

with st.sidebar:
    st.button("Empezar de nuevo", on_click=empezar, icon=":material/restart_alt:", width="stretch")
    st.subheader("Casos de ejemplo", anchor=False)
    for nombre, respuestas in EJEMPLOS.items():
        st.button(nombre, on_click=empezar, args=(respuestas, True), width="stretch", type="tertiary")

st.title("¿Qué le pasa a mi Internet?", anchor=False)
st.write("Responde a unas preguntas y te digo qué falla, qué puedes hacer y por qué lo creo.")

consulta, base = st.tabs(["Consulta", "Base de conocimiento"])
with consulta:
    resultado = st.session_state.sistema.diagnosticar(st.session_state.respuestas)
    pregunta = siguiente_pregunta(valores(st.session_state.respuestas))
    izquierda, derecha = st.columns([5, 3], gap="large")
    with izquierda:
        if pregunta and not st.session_state.terminar:
            mostrar_pregunta(pregunta)
        else:
            mostrar_diagnostico(resultado)
    with derecha:
        mostrar_lateral(resultado)
with base:
    mostrar_base()
