# ¿Qué le pasa a mi Internet?

Sistema experto que diagnostica averías de la conexión a Internet en casa. Hace unas preguntas, dice qué falla, qué hacer para arreglarlo y por qué ha llegado a esa conclusión.

Práctica 2 de Ingeniería del Conocimiento, Grado en Ingeniería Informática, UCAM, curso 2026/27.
Autor: Manuel Castro López.

## Cómo se ejecuta

Necesita Python 3.11 o posterior. Descarga el proyecto y abre una terminal en su carpeta.

En Mac y Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

En Windows, desde el símbolo del sistema:

```bat
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

Se abre en el navegador, en `http://localhost:8501`. En la barra lateral hay ocho casos de ejemplo.

## Cómo razona

```
respuestas del usuario  ->  tramo que falla  ->  avería concreta  ->  qué hacer y por qué
   (23 preguntas)            (8 tramos)          (25 averías)
```

1. Las reglas `L` y `N` localizan en qué tramo de la conexión está el fallo o lo descartan.
2. Las reglas `D` concretan la avería dentro de ese tramo.
3. Las reglas `C` combinan las evidencias, resuelven los empates y eligen la conclusión.
4. Las reglas `K` avisan de respuestas que se contradicen y las `E` añaden consejos.

Cada regla tiene un factor de certeza entre -1 y 1 y cita la fuente de la que sale. El motor es CLIPS, con encadenamiento hacia delante.

## Archivos

| Ruta | Contenido |
|---|---|
| `app.py` | Interfaz en Streamlit |
| `conocimiento/*.clp` | Plantillas y 81 reglas en CLIPS |
| `conocimiento/*.json` | Preguntas, averías, tramos, consejos y fuentes |
| `sistema/motor.py` | Ejecuta CLIPS y lee su traza |
| `sistema/explicacion.py` | Módulo de explicación |
| `sistema/base.py` | Carga de la base de conocimiento y cuestionario |
| `validacion/` | Casos de prueba, validación y resultados |
| `tests/` | Pruebas automáticas |

## Validación

Con el entorno activado:

```bash
python -m validacion.validar
pytest
```

El primer comando resuelve todos los casos y escribe el informe en `validacion/resultados.md`. El segundo pasa las pruebas automáticas.

Acierta los 53 casos diseñados y los 8 casos reales recogidos en foros. Los detalles están en [`validacion/resultados.md`](validacion/resultados.md).

## Cómo añadir una regla

Escríbela en `conocimiento/reglas_localizacion.clp` o `reglas_averias.clp`:

```clips
(defrule L06 "Si la luz de Internet parpadea en rojo, la señal de fibra no llega bien. [F1]"
  (declare (salience 100))
  (respuesta (variable luz-internet) (valor roja-parpadea) (fc ?a))
  =>
  (assert (tramo (nombre acceso) (fc (fc-regla 0.95 ?a)) (reglas L06))))
```

El texto entre comillas es el que se muestra al usuario, y el código entre corchetes, la fuente (`conocimiento/fuentes.json`). No hay que tocar el código de Python. Después, ejecuta `pytest`.

## Límites

El sistema se basa en documentación pública, sobre todo de conexiones de fibra en España. No mide nada por su cuenta: depende de lo que responda el usuario.
