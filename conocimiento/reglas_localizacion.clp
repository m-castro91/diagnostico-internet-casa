;;; NIVEL 1. De las respuestas al tramo de la conexión donde está el problema.
;;; L: reglas que apuntan a un tramo.  N: reglas que lo descartan (certeza negativa).
;;; Entre corchetes, la fuente (ver fuentes.json). [EXP] = entrevista al experto.
;;; [DED] = deducción a partir del esquema de red.

;;; --- Router ------------------------------------------------------------------

(defrule L01 "Si el router no tiene ninguna luz encendida, el problema está en el router. [F2, EXP]"
  (declare (salience 100))
  (respuesta (variable router-encendido) (valor no) (fc ?a))
  =>
  (assert (tramo (nombre router) (fc (fc-regla 0.95 ?a)) (reglas L01))))

(defrule L02 "Si la luz de Internet está roja y fija, el router tiene un fallo o no logra registrarse en la red. [F1]"
  (declare (salience 100))
  (respuesta (variable luz-internet) (valor roja-fija) (fc ?a))
  =>
  (assert (tramo (nombre router) (fc (fc-regla 0.8 ?a)) (reglas L02))))

(defrule L03 "Si falla en todos los dispositivos y el router no responde al ping, el problema está en el router. [F3, EXP]"
  (declare (salience 100))
  (respuesta (variable alcance) (valor todos) (fc ?a))
  (respuesta (variable ping-router) (valor no-responde) (fc ?b))
  =>
  (assert (tramo (nombre router) (fc (fc-regla 0.75 ?a ?b)) (reglas L03))))

(defrule L04 "Si un dispositivo no consigue una dirección IP, el router no se la está dando. [F3, F4, EXP]"
  (declare (salience 100))
  (respuesta (variable direccion-ip) (valor autoasignada) (fc ?a))
  =>
  (assert (tramo (nombre router) (fc (fc-regla 0.95 ?a)) (reglas L04))))

(defrule L05 "Si al reiniciar el router funciona un tiempo, el problema está en el router. [F2]"
  (declare (salience 100))
  (respuesta (variable reinicio) (valor mejora) (fc ?a))
  =>
  (assert (tramo (nombre router) (fc (fc-regla 0.8 ?a)) (reglas L05))))

(defrule L30 "Si el router se reinicia solo cuando se corta, el problema está en el router. [EXP]"
  (declare (salience 100))
  (respuesta (variable luces-corte) (valor si) (fc ?a))
  =>
  (assert (tramo (nombre router) (fc (fc-regla 0.75 ?a)) (reglas L30))))

;;; --- Línea del operador ------------------------------------------------------

(defrule L06 "Si la luz de Internet parpadea en rojo, la señal de fibra no llega bien. [F1, EXP]"
  (declare (salience 100))
  (respuesta (variable luz-internet) (valor roja-parpadea) (fc ?a))
  =>
  (assert (tramo (nombre acceso) (fc (fc-regla 0.95 ?a)) (reglas L06))))

(defrule L07 "Si el router está encendido pero la luz de Internet está apagada, no le llega la conexión. [F1, EXP]"
  (declare (salience 100))
  (respuesta (variable router-encendido) (valor si) (fc ?a))
  (respuesta (variable luz-internet) (valor apagada) (fc ?b))
  =>
  (assert (tramo (nombre acceso) (fc (fc-regla 0.85 ?a ?b)) (reglas L07))))

(defrule L29 "Si se corta y la luz de Internet se queda apagada, la línea pierde la señal. [F1, EXP]"
  (declare (salience 100))
  (respuesta (variable problema) (valor cortes) (fc ?a))
  (respuesta (variable luz-internet) (valor apagada) (fc ?b))
  (not (respuesta (variable luces-corte) (valor si)))
  =>
  (assert (tramo (nombre acceso) (fc (fc-regla 0.85 ?a ?b)) (reglas L29))))

(defrule L08 "Si el operador avisa de una incidencia en la zona, el problema está en su red. [F2]"
  (declare (salience 100))
  (respuesta (variable incidencia-zona) (valor si) (fc ?a))
  =>
  (assert (tramo (nombre acceso) (fc (fc-regla 0.95 ?a)) (reglas L08))))

(defrule L09 "Si el router responde al ping pero Internet no, el fallo está más allá del router. [F3, EXP]"
  (declare (salience 100))
  (respuesta (variable ping-router) (valor responde) (fc ?a))
  (respuesta (variable ping-exterior) (valor no-responde) (fc ?b))
  =>
  (assert (tramo (nombre acceso) (fc (fc-regla 0.85 ?a ?b)) (reglas L09))))

(defrule L10 "Si va lento también por cable, el problema está en la línea. [F2]"
  (declare (salience 100))
  (respuesta (variable problema) (valor lenta) (fc ?a))
  (respuesta (variable velocidad-cable) (valor baja) (fc ?b))
  =>
  (assert (tramo (nombre acceso) (fc (fc-regla 0.8 ?a ?b)) (reglas L10))))

(defrule L11 "Si se corta en todos los dispositivos y también por cable, puede ser la línea. [DED, EXP]"
  (declare (salience 100))
  (respuesta (variable problema) (valor cortes) (fc ?a))
  (respuesta (variable alcance) (valor todos) (fc ?b))
  (respuesta (variable cable) (valor falla) (fc ?c))
  (not (respuesta (variable luces-corte) (valor si)))
  =>
  (assert (tramo (nombre acceso) (fc (fc-regla 0.75 ?a ?b ?c)) (reglas L11))))

;;; --- Wifi --------------------------------------------------------------------

(defrule L12 "Si falla en todos los dispositivos pero por cable funciona, el problema es el wifi. [F3, EXP]"
  (declare (salience 100))
  (respuesta (variable alcance) (valor todos) (fc ?a))
  (respuesta (variable cable) (valor funciona) (fc ?b))
  =>
  (assert (tramo (nombre wifi) (fc (fc-regla 0.95 ?a ?b)) (reglas L12))))

(defrule L13 "Si va lento pero por cable se alcanza la velocidad contratada, el problema es el wifi. [F2, EXP]"
  (declare (salience 100))
  (respuesta (variable problema) (valor lenta) (fc ?a))
  (respuesta (variable velocidad-cable) (valor contratada) (fc ?b))
  =>
  (assert (tramo (nombre wifi) (fc (fc-regla 0.8 ?a ?b)) (reglas L13))))

(defrule L14 "Si mejora al acercarse al router, el problema es el wifi. [F6]"
  (declare (salience 100))
  (respuesta (variable mejora-cerca) (valor si) (fc ?a))
  =>
  (assert (tramo (nombre wifi) (fc (fc-regla 0.8 ?a)) (reglas L14))))

(defrule L15 "Si hay aparatos que interfieren cerca del router, el wifi puede ir lento o cortarse. [F2, F6, EXP]"
  (declare (salience 100))
  (respuesta (variable problema) (valor lenta|cortes) (fc ?a))
  (respuesta (variable interferencias) (valor si) (fc ?b))
  =>
  (assert (tramo (nombre wifi) (fc (fc-regla 0.6 ?a ?b)) (reglas L15))))

(defrule L16 "Si ningún dispositivo ve la red wifi, el problema es el wifi del router. [F1]"
  (declare (salience 100))
  (respuesta (variable alcance) (valor todos) (fc ?a))
  (respuesta (variable wifi-visible) (valor no) (fc ?b))
  =>
  (assert (tramo (nombre wifi) (fc (fc-regla 0.8 ?a ?b)) (reglas L16))))

(defrule L17 "Si la red rechaza la contraseña, el problema es el acceso al wifi. [F3, EXP]"
  (declare (salience 100))
  (respuesta (variable acceso-wifi) (valor clave-rechazada) (fc ?a))
  =>
  (assert (tramo (nombre wifi) (fc (fc-regla 0.8 ?a)) (reglas L17))))

;;; --- Cable de red ------------------------------------------------------------

(defrule L18 "Si por cable la velocidad se clava cerca de 95 Mbps, el enlace de red está limitado a 100 Mbps. [F5]"
  (declare (salience 100))
  (respuesta (variable velocidad-cable) (valor tope-95) (fc ?a))
  =>
  (assert (tramo (nombre cableado) (fc (fc-regla 0.95 ?a)) (reglas L18))))

(defrule L19 "Si solo falla un dispositivo y está conectado por cable, puede ser el cable o el puerto. [DED]"
  (declare (salience 100))
  (respuesta (variable alcance) (valor un-dispositivo) (fc ?a))
  (respuesta (variable conexion) (valor cable) (fc ?b))
  =>
  (assert (tramo (nombre cableado) (fc (fc-regla 0.6 ?a ?b)) (reglas L19))))

;;; --- Dispositivo -------------------------------------------------------------

(defrule L20 "Si solo falla un dispositivo y los demás funcionan, el problema está en ese dispositivo. [F3, EXP]"
  (declare (salience 100))
  (respuesta (variable alcance) (valor un-dispositivo) (fc ?a))
  =>
  (assert (tramo (nombre dispositivo) (fc (fc-regla 0.8 ?a)) (reglas L20))))

(defrule L21 "Si el navegador se queja del certificado o del reloj, el problema está en el dispositivo. [F7]"
  (declare (salience 100))
  (respuesta (variable error-navegador) (valor certificado) (fc ?a))
  =>
  (assert (tramo (nombre dispositivo) (fc (fc-regla 0.8 ?a)) (reglas L21))))

;;; --- DNS, servicios externos y uso en casa -----------------------------------

(defrule L22 "Si Internet responde al ping pero el navegador no encuentra las webs, falla el DNS. [F8, EXP]"
  (declare (salience 100))
  (respuesta (variable ping-exterior) (valor responde) (fc ?a))
  (respuesta (variable error-navegador) (valor servidor-no-encontrado) (fc ?b))
  =>
  (assert (tramo (nombre dns) (fc (fc-regla 0.95 ?a ?b)) (reglas L22))))

(defrule L23 "Si solo un dispositivo no encuentra las webs, puede tener mal el DNS. [F3, F8]"
  (declare (salience 100))
  (respuesta (variable alcance) (valor un-dispositivo) (fc ?a))
  (respuesta (variable error-navegador) (valor servidor-no-encontrado) (fc ?b))
  =>
  (assert (tramo (nombre dns) (fc (fc-regla 0.6 ?a ?b)) (reglas L23))))

(defrule L24 "Si una web falla en casa pero va con los datos del móvil, puede ser el DNS de casa. [F8]"
  (declare (salience 100))
  (respuesta (variable alcance) (valor una-web) (fc ?a))
  (respuesta (variable web-con-datos) (valor si) (fc ?b))
  =>
  (assert (tramo (nombre dns) (fc (fc-regla 0.6 ?a ?b)) (reglas L24))))

(defrule L28 "Si Internet responde al ping pero no se abre ninguna web, lo más probable es que falle el DNS. [F8, F13, EXP]"
  (declare (salience 100))
  (respuesta (variable problema) (valor sin-conexion) (fc ?a))
  (respuesta (variable alcance) (valor todos) (fc ?b))
  (respuesta (variable ping-exterior) (valor responde) (fc ?c))
  (not (respuesta (variable direccion-ip) (valor autoasignada)))
  =>
  (assert (tramo (nombre dns) (fc (fc-regla 0.95 ?a ?b ?c)) (reglas L28))))

(defrule L25 "Si solo falla una web, lo normal es que el fallo sea de esa web. [F3, EXP]"
  (declare (salience 100))
  (respuesta (variable alcance) (valor una-web) (fc ?a))
  =>
  (assert (tramo (nombre servicio-externo) (fc (fc-regla 0.75 ?a)) (reglas L25))))

(defrule L26 "Si esa web tampoco funciona con los datos del móvil, el fallo es de la web. [DED, EXP]"
  (declare (salience 100))
  (respuesta (variable alcance) (valor una-web) (fc ?a))
  (respuesta (variable web-con-datos) (valor no) (fc ?b))
  =>
  (assert (tramo (nombre servicio-externo) (fc (fc-regla 0.95 ?a ?b)) (reglas L26))))

(defrule L27 "Si va mal cuando alguien descarga, juega o ve vídeo, el problema es el uso en casa. [F2, F3, EXP]"
  (declare (salience 100))
  (respuesta (variable momento) (valor uso) (fc ?a))
  =>
  (assert (tramo (nombre uso-interno) (fc (fc-regla 0.8 ?a)) (reglas L27))))

;;; --- Descartes ---------------------------------------------------------------

(defrule N01 "Si por cable funciona, la línea y el router están bien. [F3]"
  (declare (salience 100))
  (respuesta (variable cable) (valor funciona) (fc ?a))
  =>
  (assert (tramo (nombre acceso) (fc (fc-regla -0.95 ?a)) (reglas N01)))
  (assert (tramo (nombre router) (fc (fc-regla -0.8 ?a)) (reglas N01))))

(defrule N02 "Si los demás dispositivos funcionan, la línea y el router están bien. [F3, EXP]"
  (declare (salience 100))
  (respuesta (variable alcance) (valor un-dispositivo) (fc ?a))
  =>
  (assert (tramo (nombre acceso) (fc (fc-regla -0.95 ?a)) (reglas N02)))
  (assert (tramo (nombre router) (fc (fc-regla -0.6 ?a)) (reglas N02))))

(defrule N03 "Si las demás webs funcionan, la conexión de casa está bien. [F3]"
  (declare (salience 100))
  (respuesta (variable alcance) (valor una-web) (fc ?a))
  =>
  (assert (tramo (nombre acceso) (fc (fc-regla -0.95 ?a)) (reglas N03)))
  (assert (tramo (nombre router) (fc (fc-regla -0.8 ?a)) (reglas N03)))
  (assert (tramo (nombre wifi) (fc (fc-regla -0.8 ?a)) (reglas N03))))

(defrule N05 "Si Internet responde al ping, la línea y el router están bien, aunque el router no conteste. [F8, EXP]"
  (declare (salience 100))
  (respuesta (variable ping-exterior) (valor responde) (fc ?a))
  =>
  (assert (tramo (nombre acceso) (fc (fc-regla -0.95 ?a)) (reglas N05)))
  (assert (tramo (nombre router) (fc (fc-regla -0.95 ?a)) (reglas N05))))

(defrule N06 "Si por cable también falla en toda la casa, el wifi no es la causa. [DED, EXP]"
  (declare (salience 100))
  (respuesta (variable alcance) (valor todos) (fc ?a))
  (respuesta (variable cable) (valor falla) (fc ?b))
  =>
  (assert (tramo (nombre wifi) (fc (fc-regla -0.8 ?a ?b)) (reglas N06))))

(defrule N12 "Si falla en todos los dispositivos, es poco probable que la causa sea uno de ellos. [EXP]"
  (declare (salience 100))
  (respuesta (variable alcance) (valor todos) (fc ?a))
  =>
  (assert (tramo (nombre dispositivo) (fc (fc-regla -0.8 ?a)) (reglas N12))))

(defrule N07 "Si por cable se alcanza la velocidad contratada, la línea y el cable están bien. [F2]"
  (declare (salience 100))
  (respuesta (variable velocidad-cable) (valor contratada) (fc ?a))
  =>
  (assert (tramo (nombre acceso) (fc (fc-regla -0.95 ?a)) (reglas N07)))
  (assert (tramo (nombre cableado) (fc (fc-regla -0.95 ?a)) (reglas N07))))

(defrule N08 "Si la web funciona con los datos del móvil, la web no está caída. [F8]"
  (declare (salience 100))
  (respuesta (variable alcance) (valor una-web) (fc ?a))
  (respuesta (variable web-con-datos) (valor si) (fc ?b))
  =>
  (assert (tramo (nombre servicio-externo) (fc (fc-regla -0.95 ?a ?b)) (reglas N08))))
