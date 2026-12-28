;;; CONTROL. Coherencia de las respuestas, combinación de evidencias,
;;; resolución de conflictos y consejos finales.

;;; --- Coherencia: avisan de respuestas incompatibles ---------------------------

(defrule K01 "Un router apagado no puede dar conexión por cable ni responder al ping. [DED]"
  (declare (salience 110))
  (respuesta (variable router-encendido) (valor no))
  (respuesta (variable ?v&cable|ping-router|ping-exterior) (valor funciona|responde))
  =>
  (assert (contradiccion (regla K01) (variables router-encendido ?v))))

(defrule K02 "Si la señal de fibra falla, no puede haber Internet por cable. [F1]"
  (declare (salience 110))
  (respuesta (variable luz-internet) (valor roja-parpadea))
  (respuesta (variable ?v&cable|ping-exterior) (valor funciona|responde))
  =>
  (assert (contradiccion (regla K02) (variables luz-internet ?v))))

(defrule K03 "Con una dirección 169.254 no se puede llegar a Internet. [F4]"
  (declare (salience 110))
  (respuesta (variable direccion-ip) (valor autoasignada))
  (respuesta (variable ping-exterior) (valor responde))
  =>
  (assert (contradiccion (regla K03) (variables direccion-ip ping-exterior))))

;;; --- Combinación: varias reglas sobre la misma conclusión --------------------

(defrule C01 "Une las evidencias sobre un mismo tramo. [F11]"
  (declare (salience 90))
  ?a <- (tramo (nombre ?n) (fc ?x) (reglas $?ra))
  ?b <- (tramo (nombre ?n) (fc ?y) (reglas $?rb))
  (test (< (fact-index ?a) (fact-index ?b)))
  =>
  (retract ?a ?b)
  (assert (tramo (nombre ?n) (fc (fc-combinar ?x ?y)) (reglas ?ra ?rb))))

(defrule C02 "Une las evidencias sobre una misma avería. [F11]"
  (declare (salience 40))
  ?a <- (averia (nombre ?n) (fc ?x) (reglas $?ra))
  ?b <- (averia (nombre ?n) (fc ?y) (reglas $?rb))
  (test (< (fact-index ?a) (fact-index ?b)))
  =>
  (retract ?a ?b)
  (assert (averia (nombre ?n) (fc (fc-combinar ?x ?y)) (reglas ?ra ?rb))))

;;; --- Resolución de conflictos ------------------------------------------------

(defrule C03 "Busca la certeza más alta entre las averías que superan el umbral. [F12]"
  (declare (salience 30))
  (averia (fc ?x&:(>= ?x ?*umbral*)))
  (not (averia (fc ?y&:(> ?y ?x))))
  =>
  (assert (certeza-maxima ?x)))

(defrule C04 "Elige la avería más probable; si varias empatan, la más fácil de comprobar. [F12, EXP]"
  (declare (salience 20))
  (certeza-maxima ?max)
  (averia (nombre ?n) (fc ?x&:(>= ?x (- ?max ?*margen*))))
  (ficha (averia ?n) (esfuerzo ?e))
  (not (and (averia (nombre ?m&~?n) (fc ?y&:(>= ?y (- ?max ?*margen*))))
            (ficha (averia ?m)
                   (esfuerzo ?f&:(or (< ?f ?e)
                                     (and (= ?f ?e) (> ?y ?x))
                                     (and (= ?f ?e) (= ?y ?x) (< (str-compare ?m ?n) 0)))))))
  =>
  (assert (conclusion (tipo averia) (nombre ?n) (fc ?x))))

(defrule C05 "Si ninguna avería llega al umbral, se queda en el tramo más sospechoso. [F12]"
  (declare (salience 10))
  (not (conclusion))
  (tramo (nombre ?n) (fc ?x&:(>= ?x ?*umbral*)))
  (not (tramo (nombre ?m&~?n) (fc ?y&:(or (> ?y ?x) (and (= ?y ?x) (< (str-compare ?m ?n) 0))))))
  =>
  (assert (conclusion (tipo tramo) (nombre ?n) (fc ?x))))

(defrule C06 "Si no hay evidencia suficiente, lo dice y no inventa un diagnóstico. [F12]"
  (declare (salience 5))
  (not (conclusion))
  =>
  (assert (conclusion (tipo ninguna))))

;;; --- Consejos según la conclusión --------------------------------------------

(defrule E01 "Si lo tiene que arreglar el operador, conviene llamarle con los datos preparados. [F2, EXP]"
  (declare (salience 0))
  (conclusion (tipo averia) (nombre ?n))
  (ficha (averia ?n) (resuelve operador))
  =>
  (assert (consejo (nombre llamar-operador) (regla E01))))

(defrule E02 "Más de 6 horas sin Internet entre las 8 y las 22 h por culpa del operador dan derecho a compensación automática. [F10]"
  (declare (salience 0))
  (conclusion (tipo averia) (nombre ?n))
  (ficha (averia ?n) (resuelve operador))
  (respuesta (variable problema) (valor sin-conexion))
  (respuesta (variable duracion) (valor mas-6h))
  =>
  (assert (consejo (nombre compensacion) (regla E02))))
