;;; NIVEL 2. Del tramo sospechoso y las respuestas a la avería concreta.
;;; D: reglas de diagnóstico.  N: reglas que descartan una avería (certeza negativa).

;;; --- Averías del router ------------------------------------------------------

(defrule D01 "Router sin ninguna luz: lo más probable es que no le llegue corriente. [F2, EXP]"
  (declare (salience 50))
  (tramo (nombre router) (fc ?t&:(> ?t ?*umbral-tramo*)))
  (respuesta (variable router-encendido) (valor no) (fc ?a))
  =>
  (assert (averia (nombre router-sin-corriente) (fc (fc-regla 0.85 ?t ?a)) (reglas D01))))

(defrule D32 "Un router sin ninguna luz también puede estar averiado. [EXP]"
  (declare (salience 50))
  (tramo (nombre router) (fc ?t&:(> ?t ?*umbral-tramo*)))
  (respuesta (variable router-encendido) (valor no) (fc ?a))
  =>
  (assert (averia (nombre router-averiado) (fc (fc-regla 0.4 ?t ?a)) (reglas D32))))

(defrule D02 "Si el router falla y reiniciarlo lo arregla un tiempo, se está bloqueando. [F2]"
  (declare (salience 50))
  (tramo (nombre router) (fc ?t&:(> ?t ?*umbral-tramo*)))
  (respuesta (variable reinicio) (valor mejora) (fc ?a))
  =>
  (assert (averia (nombre router-bloqueado) (fc (fc-regla 0.8 ?t ?a)) (reglas D02))))

(defrule D03 "Si el router está encendido pero no responde al ping, puede estar bloqueado. [F2, F3]"
  (declare (salience 50))
  (tramo (nombre router) (fc ?t&:(> ?t ?*umbral-tramo*)))
  (respuesta (variable ping-router) (valor no-responde) (fc ?a))
  =>
  (assert (averia (nombre router-bloqueado) (fc (fc-regla 0.8 ?t ?a)) (reglas D03))))

(defrule D04 "Si el router no responde al ping ni después de reiniciarlo, está averiado. [F3]"
  (declare (salience 50))
  (tramo (nombre router) (fc ?t&:(> ?t ?*umbral-tramo*)))
  (respuesta (variable ping-router) (valor no-responde) (fc ?a))
  (respuesta (variable reinicio) (valor igual) (fc ?b))
  =>
  (assert (averia (nombre router-averiado) (fc (fc-regla 0.95 ?t ?a ?b)) (reglas D04))))

(defrule D05 "Si el router no da direcciones IP, falla su servidor DHCP o se le han agotado. [F3, F4, EXP]"
  (declare (salience 50))
  (tramo (nombre router) (fc ?t&:(> ?t ?*umbral-tramo*)))
  (respuesta (variable direccion-ip) (valor autoasignada) (fc ?a))
  =>
  (assert (averia (nombre dhcp) (fc (fc-regla 0.95 ?t ?a)) (reglas D05))))

(defrule D06 "Con la luz de Internet roja y fija, el router no logra registrarse en la red del operador. [F1]"
  (declare (salience 50))
  (tramo (nombre router) (fc ?t&:(> ?t ?*umbral-tramo*)))
  (respuesta (variable luz-internet) (valor roja-fija) (fc ?a))
  =>
  (assert (averia (nombre fallo-registro) (fc (fc-regla 0.95 ?t ?a)) (reglas D06))))

(defrule D36 "Si el router se reinicia solo, le falla la alimentación o se calienta demasiado. [EXP]"
  (declare (salience 50))
  (tramo (nombre router) (fc ?t&:(> ?t ?*umbral-tramo*)))
  (respuesta (variable luces-corte) (valor si) (fc ?a))
  =>
  (assert (averia (nombre router-inestable) (fc (fc-regla 0.95 ?t ?a)) (reglas D36))))

(defrule N09 "Si al reiniciar sigue igual, no era un bloqueo del router. [F2]"
  (declare (salience 50))
  (respuesta (variable reinicio) (valor igual) (fc ?a))
  =>
  (assert (averia (nombre router-bloqueado) (fc (fc-regla -0.8 ?a)) (reglas N09))))

;;; --- Averías de la línea del operador ----------------------------------------

(defrule D07 "Con la luz de Internet roja y parpadeando, la fibra está desconectada, doblada o dañada. [F1, EXP]"
  (declare (salience 50))
  (tramo (nombre acceso) (fc ?t&:(> ?t ?*umbral-tramo*)))
  (respuesta (variable luz-internet) (valor roja-parpadea) (fc ?a))
  =>
  (assert (averia (nombre fibra-danada) (fc (fc-regla 0.95 ?t ?a)) (reglas D07))))

(defrule D08 "Si falla la línea y hay una incidencia en la zona, la causa es esa incidencia. [F2]"
  (declare (salience 50))
  (tramo (nombre acceso) (fc ?t&:(> ?t ?*umbral-tramo*)))
  (respuesta (variable incidencia-zona) (valor si) (fc ?a))
  =>
  (assert (averia (nombre incidencia-operador) (fc (fc-regla 0.95 ?t ?a)) (reglas D08))))

(defrule N10 "Si hay una incidencia en la zona, es menos probable que la avería sea solo tuya. [DED]"
  (declare (salience 50))
  (respuesta (variable incidencia-zona) (valor si) (fc ?a))
  =>
  (assert (averia (nombre fibra-danada) (fc (fc-regla -0.8 ?a)) (reglas N10)))
  (assert (averia (nombre averia-linea) (fc (fc-regla -0.8 ?a)) (reglas N10))))

(defrule N13 "Si al reiniciar el router funciona un tiempo, es menos probable que falle la línea. [DED]"
  (declare (salience 50))
  (respuesta (variable reinicio) (valor mejora) (fc ?a))
  =>
  (assert (averia (nombre averia-linea) (fc (fc-regla -0.8 ?a)) (reglas N13))))

(defrule D09 "Si falla la línea, no hay incidencia en la zona e Internet no responde, la avería es de tu línea. [F2, F3, EXP]"
  (declare (salience 50))
  (tramo (nombre acceso) (fc ?t&:(> ?t ?*umbral-tramo*)))
  (respuesta (variable incidencia-zona) (valor no) (fc ?a))
  (respuesta (variable ping-exterior) (valor no-responde) (fc ?b))
  =>
  (assert (averia (nombre averia-linea) (fc (fc-regla 0.95 ?t ?a ?b)) (reglas D09))))

(defrule D10 "Si falla la línea y la luz de Internet está apagada, la avería es de tu línea. [F1, EXP]"
  (declare (salience 50))
  (tramo (nombre acceso) (fc ?t&:(> ?t ?*umbral-tramo*)))
  (respuesta (variable luz-internet) (valor apagada) (fc ?a))
  =>
  (assert (averia (nombre averia-linea) (fc (fc-regla 0.95 ?t ?a)) (reglas D10))))

(defrule D11 "Si se corta y reiniciar el router no cambia nada, la avería es de tu línea. [F2]"
  (declare (salience 50))
  (tramo (nombre acceso) (fc ?t&:(> ?t ?*umbral-tramo*)))
  (respuesta (variable problema) (valor cortes) (fc ?a))
  (respuesta (variable reinicio) (valor igual) (fc ?b))
  =>
  (assert (averia (nombre averia-linea) (fc (fc-regla 0.8 ?t ?a ?b)) (reglas D11))))

(defrule D37 "Si se corta sin que el router se reinicie, la línea pierde la señal a ratos. [EXP]"
  (declare (salience 50))
  (tramo (nombre acceso) (fc ?t&:(> ?t ?*umbral-tramo*)))
  (respuesta (variable problema) (valor cortes) (fc ?a))
  (respuesta (variable luces-corte) (valor no) (fc ?b))
  =>
  (assert (averia (nombre averia-linea) (fc (fc-regla 0.95 ?t ?a ?b)) (reglas D37))))

(defrule D12 "Si la línea va lenta a cualquier hora, hay una avería en tu línea. [F2]"
  (declare (salience 50))
  (tramo (nombre acceso) (fc ?t&:(> ?t ?*umbral-tramo*)))
  (respuesta (variable problema) (valor lenta) (fc ?a))
  (respuesta (variable momento) (valor siempre) (fc ?b))
  =>
  (assert (averia (nombre averia-linea) (fc (fc-regla 0.8 ?t ?a ?b)) (reglas D12))))

(defrule D13 "Si la línea va lenta sobre todo por la noche, la red del operador se satura en hora punta. [F9]"
  (declare (salience 50))
  (tramo (nombre acceso) (fc ?t&:(> ?t ?*umbral-tramo*)))
  (respuesta (variable problema) (valor lenta) (fc ?a))
  (respuesta (variable momento) (valor noche) (fc ?b))
  =>
  (assert (averia (nombre congestion-operador) (fc (fc-regla 0.8 ?t ?a ?b)) (reglas D13))))

;;; --- Averías del wifi --------------------------------------------------------

(defrule D14 "Si el problema es el wifi y ningún dispositivo ve la red, el wifi del router está desactivado. [F1]"
  (declare (salience 50))
  (tramo (nombre wifi) (fc ?t&:(> ?t ?*umbral-tramo*)))
  (respuesta (variable alcance) (valor todos) (fc ?a))
  (respuesta (variable wifi-visible) (valor no) (fc ?b))
  =>
  (assert (averia (nombre wifi-apagado) (fc (fc-regla 0.95 ?t ?a ?b)) (reglas D14))))

(defrule D15 "Si la red rechaza la contraseña, la clave guardada no es la correcta. [F3, EXP]"
  (declare (salience 50))
  (tramo (nombre wifi) (fc ?t&:(> ?t ?*umbral-tramo*)))
  (respuesta (variable acceso-wifi) (valor clave-rechazada) (fc ?a))
  =>
  (assert (averia (nombre clave-wifi) (fc (fc-regla 0.95 ?t ?a)) (reglas D15))))

(defrule D16 "Si además se cambió hace poco la contraseña del wifi, el dispositivo sigue usando la antigua. [F2, F3]"
  (declare (salience 50))
  (respuesta (variable acceso-wifi) (valor clave-rechazada) (fc ?a))
  (respuesta (variable cambio-reciente) (valor clave) (fc ?b))
  =>
  (assert (averia (nombre clave-wifi) (fc (fc-regla 0.95 ?a ?b)) (reglas D16))))

(defrule D17 "Si el problema es el wifi y mejora cerca del router, falta cobertura. [F6]"
  (declare (salience 50))
  (tramo (nombre wifi) (fc ?t&:(> ?t ?*umbral-tramo*)))
  (respuesta (variable mejora-cerca) (valor si) (fc ?a))
  =>
  (assert (averia (nombre cobertura) (fc (fc-regla 0.95 ?t ?a)) (reglas D17))))

(defrule N11 "Si va igual de mal al lado del router, no es falta de cobertura. [F6]"
  (declare (salience 50))
  (respuesta (variable mejora-cerca) (valor no) (fc ?a))
  =>
  (assert (averia (nombre cobertura) (fc (fc-regla -0.8 ?a)) (reglas N11))))

(defrule D18 "Si el problema es el wifi y hay aparatos que interfieren, la señal tiene interferencias. [F2, F3, F6, EXP]"
  (declare (salience 50))
  (tramo (nombre wifi) (fc ?t&:(> ?t ?*umbral-tramo*)))
  (respuesta (variable interferencias) (valor si) (fc ?a))
  =>
  (assert (averia (nombre interferencias) (fc (fc-regla 0.8 ?t ?a)) (reglas D18))))

;;; --- Averías del cable de red ------------------------------------------------

(defrule D19 "Una velocidad clavada cerca de 95 Mbps es el tope de un enlace de 100 Mbps. [F5]"
  (declare (salience 50))
  (tramo (nombre cableado) (fc ?t&:(> ?t ?*umbral-tramo*)))
  (respuesta (variable velocidad-cable) (valor tope-95) (fc ?a))
  =>
  (assert (averia (nombre enlace-100) (fc (fc-regla 0.95 ?t ?a)) (reglas D19))))

(defrule D20 "Si solo falla el equipo conectado por cable, lo primero de lo que sospechar es el cable o el puerto. [DED, EXP]"
  (declare (salience 50))
  (tramo (nombre cableado) (fc ?t&:(> ?t ?*umbral-tramo*)))
  (respuesta (variable conexion) (valor cable) (fc ?a))
  (respuesta (variable problema) (valor sin-conexion|cortes) (fc ?b))
  =>
  (assert (averia (nombre cable-red) (fc (fc-regla 0.95 ?t ?a ?b)) (reglas D20))))

;;; --- Averías del dispositivo -------------------------------------------------

(defrule D21 "Si el wifi del dispositivo está apagado o en modo avión, no puede conectarse. [F3, EXP]"
  (declare (salience 50))
  (tramo (nombre dispositivo) (fc ?t&:(> ?t ?*umbral-tramo*)))
  (respuesta (variable wifi-dispositivo) (valor no) (fc ?a))
  =>
  (assert (averia (nombre adaptador-desactivado) (fc (fc-regla 0.95 ?t ?a)) (reglas D21))))

(defrule D22 "Si dejó de funcionar tras una actualización, puede fallar el controlador de red. [F3]"
  (declare (salience 50))
  (tramo (nombre dispositivo) (fc ?t&:(> ?t ?*umbral-tramo*)))
  (respuesta (variable cambio-reciente) (valor actualizacion) (fc ?a))
  =>
  (assert (averia (nombre controlador-red) (fc (fc-regla 0.8 ?t ?a)) (reglas D22))))

(defrule D23 "Si solo un dispositivo no ve la red wifi, puede que no admita su banda de frecuencia. [F3, EXP]"
  (declare (salience 50))
  (tramo (nombre dispositivo) (fc ?t&:(> ?t ?*umbral-tramo*)))
  (respuesta (variable wifi-visible) (valor no) (fc ?a))
  =>
  (assert (averia (nombre banda-incompatible) (fc (fc-regla 0.8 ?t ?a)) (reglas D23))))

(defrule D33 "Si solo un dispositivo no ve la red wifi, puede fallar su tarjeta wifi o el controlador. [EXP]"
  (declare (salience 50))
  (tramo (nombre dispositivo) (fc ?t&:(> ?t ?*umbral-tramo*)))
  (respuesta (variable wifi-visible) (valor no) (fc ?a))
  =>
  (assert (averia (nombre controlador-red) (fc (fc-regla 0.6 ?t ?a)) (reglas D33))))

(defrule D35 "Si solo un dispositivo tiene IP pero no llega al router, su configuración de red no es correcta. [EXP]"
  (declare (salience 50))
  (tramo (nombre dispositivo) (fc ?t&:(> ?t ?*umbral-tramo*)))
  (respuesta (variable ping-router) (valor no-responde) (fc ?a))
  =>
  (assert (averia (nombre config-ip) (fc (fc-regla 0.9 ?t ?a)) (reglas D35))))

(defrule D24 "Si el navegador da error de certificado, la fecha o la hora del dispositivo están mal. [F7]"
  (declare (salience 50))
  (tramo (nombre dispositivo) (fc ?t&:(> ?t ?*umbral-tramo*)))
  (respuesta (variable error-navegador) (valor certificado) (fc ?a))
  (not (respuesta (variable vpn) (valor solo-con-ella)))
  =>
  (assert (averia (nombre reloj) (fc (fc-regla 0.95 ?t ?a)) (reglas D24))))

(defrule D25 "Si solo falla un dispositivo y usa VPN, proxy o cortafuegos, puede estar bloqueando la conexión. [F3, F8]"
  (declare (salience 50))
  (tramo (nombre dispositivo) (fc ?t&:(> ?t ?*umbral-tramo*)))
  (respuesta (variable vpn) (valor si) (fc ?a))
  =>
  (assert (averia (nombre vpn-cortafuegos) (fc (fc-regla 0.6 ?t ?a)) (reglas D25))))

(defrule D26 "Si una web solo falla en casa y hay VPN, proxy o cortafuegos, puede estar bloqueándola. [F3, F8]"
  (declare (salience 50))
  (respuesta (variable alcance) (valor una-web) (fc ?a))
  (respuesta (variable web-con-datos) (valor si) (fc ?b))
  (respuesta (variable vpn) (valor si) (fc ?c))
  =>
  (assert (averia (nombre vpn-cortafuegos) (fc (fc-regla 0.8 ?a ?b ?c)) (reglas D26))))

(defrule D34 "Si al desconectar la VPN, el proxy o el cortafuegos funciona, la causa es esa. [EXP]"
  (declare (salience 50))
  (respuesta (variable vpn) (valor solo-con-ella) (fc ?a))
  =>
  (assert (averia (nombre vpn-cortafuegos) (fc (fc-regla 0.9 ?a)) (reglas D34))))

(defrule D27 "Si solo un dispositivo va lento, está sobrecargado o descargando en segundo plano. [F2, F3, EXP]"
  (declare (salience 50))
  (tramo (nombre dispositivo) (fc ?t&:(> ?t ?*umbral-tramo*)))
  (respuesta (variable problema) (valor lenta) (fc ?a))
  =>
  (assert (averia (nombre equipo-cargado) (fc (fc-regla 0.8 ?t ?a)) (reglas D27))))

(defrule D28 "Si solo se corta un dispositivo con wifi, puede ser el ahorro de energía de su tarjeta de red. [F3]"
  (declare (salience 50))
  (tramo (nombre dispositivo) (fc ?t&:(> ?t ?*umbral-tramo*)))
  (respuesta (variable problema) (valor cortes) (fc ?a))
  (respuesta (variable conexion) (valor wifi) (fc ?b))
  =>
  (assert (averia (nombre ahorro-energia) (fc (fc-regla 0.6 ?t ?a ?b)) (reglas D28))))

;;; --- DNS, servicios externos y uso en casa -----------------------------------

(defrule D29 "Si falla la traducción de nombres, el servidor DNS no responde o está mal configurado. [F3, F8, EXP]"
  (declare (salience 50))
  (tramo (nombre dns) (fc ?t&:(> ?t ?*umbral-tramo*)))
  =>
  (assert (averia (nombre servidor-dns) (fc (fc-regla 0.95 ?t)) (reglas D29))))

(defrule D30 "Si el fallo es del servicio externo, la web o la aplicación está caída. [F3, EXP]"
  (declare (salience 50))
  (tramo (nombre servicio-externo) (fc ?t&:(> ?t ?*umbral-tramo*)))
  =>
  (assert (averia (nombre web-caida) (fc (fc-regla 0.95 ?t)) (reglas D30))))

(defrule D31 "Si el problema es el uso en casa, la conexión se satura. [F2, F3, EXP]"
  (declare (salience 50))
  (tramo (nombre uso-interno) (fc ?t&:(> ?t ?*umbral-tramo*)))
  =>
  (assert (averia (nombre saturacion-casa) (fc (fc-regla 0.95 ?t)) (reglas D31))))
