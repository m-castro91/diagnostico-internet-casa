;;; Estructura de los hechos, parámetros y cálculo de la certeza.

;;; --- Parámetros ajustables ---------------------------------------------------

(defglobal
  ?*umbral-tramo* = 0.2    ; por debajo, un tramo no se tiene en cuenta (como en MYCIN)
  ?*umbral* = 0.4          ; certeza mínima para dar una avería como conclusión
  ?*margen* = 0.05)        ; diferencia por debajo de la cual dos averías empatan

;;; --- Hechos ------------------------------------------------------------------

(deftemplate respuesta "Hecho base: algo que ha contado el usuario"
  (slot variable (type SYMBOL))
  (slot valor (type SYMBOL))
  (slot fc (type FLOAT) (range 0.0 1.0) (default 1.0)))

(deftemplate tramo "Hipótesis intermedia: parte de la conexión donde está el problema"
  (slot nombre (type SYMBOL)
    (allowed-values router acceso wifi cableado dispositivo dns servicio-externo uso-interno))
  (slot fc (type FLOAT) (range -1.0 1.0))
  (multislot reglas (type SYMBOL)))

(deftemplate averia "Diagnóstico: avería concreta"
  (slot nombre (type SYMBOL))
  (slot fc (type FLOAT) (range -1.0 1.0))
  (multislot reglas (type SYMBOL)))

(deftemplate ficha "Datos fijos de cada avería, para desempatar y aconsejar"
  (slot averia (type SYMBOL))
  (slot resuelve (type SYMBOL) (allowed-values usuario operador tercero))
  (slot esfuerzo (type INTEGER) (range 1 3)))

(deftemplate conclusion "Resultado final"
  (slot tipo (type SYMBOL) (allowed-values averia tramo ninguna))
  (slot nombre (type SYMBOL) (default nil))
  (slot fc (type FLOAT) (default 0.0)))

(deftemplate contradiccion "Dos respuestas que no pueden ser ciertas a la vez"
  (slot regla (type SYMBOL))
  (multislot variables (type SYMBOL)))

(deftemplate consejo "Recomendación añadida a la conclusión"
  (slot nombre (type SYMBOL))
  (slot regla (type SYMBOL)))

;;; --- Cálculo de la certeza ---------------------------------------------------

(deffunction fc-regla "FC(conclusión) = min(FC de las condiciones) x FC de la regla"
  (?fc-regla $?condiciones)
  (bind ?minimo 1.0)
  (foreach ?c ?condiciones
    (if (< ?c ?minimo) then (bind ?minimo ?c)))
  (* ?minimo ?fc-regla))

(deffunction fc-combinar "Une dos evidencias sobre la misma conclusión (modelo de MYCIN)"
  (?a ?b)
  (if (and (>= ?a 0) (>= ?b 0)) then (return (- (+ ?a ?b) (* ?a ?b))))
  (if (and (< ?a 0) (< ?b 0)) then (return (+ ?a ?b (* ?a ?b))))
  (bind ?divisor (- 1.0 (min (abs ?a) (abs ?b))))
  (if (= ?divisor 0.0) then (return 0.0))
  (/ (+ ?a ?b) ?divisor))
