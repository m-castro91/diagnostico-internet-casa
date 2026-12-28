# Resultados de la validación

Informe generado por `python -m validacion.validar`.

## Base de conocimiento

| Comprobación | Resultado |
|---|---|
| Las reglas solo usan respuestas que existen en el cuestionario | Correcto |
| Todas las respuestas sirven para algo | Correcto |
| Todos los tramos tienen alguna regla que los señala | Correcto |
| Todas las averías tienen alguna regla que las concluye | Correcto |
| Las reglas no concluyen nada que no esté en las fichas | Correcto |
| No hay reglas duplicadas | Correcto |
| Todas las fuentes citadas existen y todas se usan | Correcto |
| Todas las averías dicen qué hacer | Correcto |

## Casos diseñados: 64 de 64

| Caso | Situación | Esperado | Obtenido | Certeza | Acierta |
|---|---|---|---|---|---|
| T01 | El router está totalmente apagado | El router no recibe corriente | El router no recibe corriente | 0,81 | Sí |
| T02 | El router no contesta y al reiniciarlo vuelve un rato | El router se ha bloqueado | El router se ha bloqueado | 0,94 | Sí |
| T03 | El router no contesta ni después de reiniciarlo | El router está averiado | El router está averiado | 0,71 | Sí |
| T04 | Ningún dispositivo consigue dirección IP | El router no reparte direcciones IP | El router no reparte direcciones IP | 0,90 | Sí |
| T05 | Luz de Internet roja y fija | El router no consigue registrarse en la red del operador | El router no consigue registrarse en la red del operador | 0,76 | Sí |
| T06 | Luz de Internet roja y parpadeando | La fibra está desconectada o dañada | La fibra está desconectada o dañada | 0,90 | Sí |
| T07 | Luz roja parpadeando, pero hay una incidencia en la zona | Hay una avería general de tu operador | Hay una avería general de tu operador | 0,95 | Sí |
| T08 | Incidencia en la zona con el router normal | Hay una avería general de tu operador | Hay una avería general de tu operador | 0,90 | Sí |
| T09 | El router contesta, Internet no | Hay una avería en tu línea | Hay una avería en tu línea | 0,81 | Sí |
| T10 | Router encendido con la luz de Internet apagada | Hay una avería en tu línea | Hay una avería en tu línea | 0,81 | Sí |
| T11 | Lento a cualquier hora, también por cable | Hay una avería en tu línea | Hay una avería en tu línea | 0,64 | Sí |
| T12 | Se corta en toda la casa, también por cable, y reiniciar no ayuda | Hay una avería en tu línea | Hay una avería en tu línea | 0,89 | Sí |
| T13 | Lento por la noche, también por cable | La red de tu operador se satura en hora punta | La red de tu operador se satura en hora punta | 0,64 | Sí |
| T14 | Hay conexión, pero no se encuentra ninguna web | Falla el servidor DNS | Falla el servidor DNS | 0,95 | Sí |
| T15 | Por cable funciona y nadie ve la red wifi | El wifi del router está desactivado | El wifi del router está desactivado | 0,94 | Sí |
| T16 | Se cambió la contraseña y la red la rechaza en todos | La contraseña del wifi no es la correcta | La contraseña del wifi no es la correcta | 1,00 | Sí |
| T17 | Un móvil no entra: contraseña incorrecta | La contraseña del wifi no es la correcta | La contraseña del wifi no es la correcta | 0,76 | Sí |
| T18 | Lento por wifi y mejora junto al router | Falta cobertura wifi | Falta cobertura wifi | 0,91 | Sí |
| T19 | Un portátil se corta lejos del router | Falta cobertura wifi | Falta cobertura wifi | 0,76 | Sí |
| T20 | Cortes por wifi con un microondas al lado del router | El wifi tiene interferencias | El wifi tiene interferencias | 0,78 | Sí |
| T21 | Contratados 600 Mbps y por cable se clava en 95 | El cable o la tarjeta de red limitan la velocidad a 100 Mbps | El cable o la tarjeta de red limitan la velocidad a 100 Mbps | 0,90 | Sí |
| T22 | Solo el ordenador de mesa, por cable, se clava en 95 | El cable o la tarjeta de red limitan la velocidad a 100 Mbps | El cable o la tarjeta de red limitan la velocidad a 100 Mbps | 0,93 | Sí |
| T23 | Solo falla el ordenador que va por cable | El cable de red o el puerto fallan | El cable de red o el puerto fallan | 0,57 | Sí |
| T24 | Un móvil en modo avión | El dispositivo tiene el wifi apagado o el modo avión activado | El dispositivo tiene el wifi apagado o el modo avión activado | 0,76 | Sí |
| T25 | Un portátil deja de navegar tras una actualización | Falla la tarjeta de red del dispositivo o su controlador | Falla la tarjeta de red del dispositivo o su controlador | 0,64 | Sí |
| T26 | Un aparato antiguo no ve la red y los demás sí | El dispositivo no admite la banda de tu wifi | El dispositivo no admite la banda de tu wifi | 0,64 | Sí |
| T27 | Un portátil dice que el reloj está adelantado | El dispositivo tiene mal la fecha o la hora | El dispositivo tiene mal la fecha o la hora | 0,91 | Sí |
| T28 | Un portátil con VPN no navega | Una VPN, un proxy o un cortafuegos bloquea la conexión | Una VPN, un proxy o un cortafuegos bloquea la conexión | 0,48 | Sí |
| T29 | Una web va con datos, pero no en casa, y hay VPN | Una VPN, un proxy o un cortafuegos bloquea la conexión | Una VPN, un proxy o un cortafuegos bloquea la conexión | 0,80 | Sí |
| T30 | Solo un ordenador va lento | El dispositivo está sobrecargado | El dispositivo está sobrecargado | 0,64 | Sí |
| T31 | Solo un portátil pierde el wifi cada poco | El ahorro de energía apaga la tarjeta de red | El ahorro de energía apaga la tarjeta de red | 0,48 | Sí |
| T32 | Una web no abre ni con los datos del móvil | La web o la aplicación está caída | La web o la aplicación está caída | 0,94 | Sí |
| T33 | Va lento cuando alguien descarga o ve vídeo | Se usa demasiado la conexión a la vez | Se usa demasiado la conexión a la vez | 0,76 | Sí |
| T34 | Una web va con datos, pero no en casa, sin VPN | Falla el servidor DNS | Falla el servidor DNS | 0,57 | Sí |
| T35 | Un portátil no encuentra ninguna web | Falla el servidor DNS | Falla el servidor DNS | 0,57 | Sí |
| T36 | El router se reinicia solo cada vez que se corta | El router se reinicia solo | El router se reinicia solo | 0,71 | Sí |
| T37 | Un portátil entra en el wifi, pero no llega al router | La configuración de red del dispositivo no es correcta | La configuración de red del dispositivo no es correcta | 0,72 | Sí |
| T38 | Un móvil no consigue dirección IP y los demás sí | El router no reparte direcciones IP | El router no reparte direcciones IP | 0,83 | Sí |
| T39 | Un portátil solo navega si desconecta la VPN | Una VPN, un proxy o un cortafuegos bloquea la conexión | Una VPN, un proxy o un cortafuegos bloquea la conexión | 0,90 | Sí |
| T40 | Se corta con la luz de Internet apagada y reiniciar no ayuda | Hay una avería en tu línea | Hay una avería en tu línea | 0,99 | Sí |
| T41 | Lento por wifi, con muchas redes de vecinos | El wifi tiene interferencias | El wifi tiene interferencias | 0,74 | Sí |
| T42 | Solo se corta el ordenador que va por cable | El cable de red o el puerto fallan | El cable de red o el puerto fallan | 0,57 | Sí |
| I01 | No se ha probado el cable y nadie ve la red wifi | El wifi del router está desactivado | El wifi del router está desactivado | 0,76 | Sí |
| I02 | Solo se sabe que por cable funciona | Tramo: Wifi | Tramo: Wifi | 0,95 | Sí |
| I03 | Va lento y mejora cerca del router; sin test por cable | Falta cobertura wifi | Falta cobertura wifi | 0,76 | Sí |
| I04 | Solo falla un dispositivo y no se sabe nada más | Tramo: Dispositivo | Tramo: Dispositivo | 0,80 | Sí |
| I05 | Falla todo, no se hacen pruebas técnicas y reiniciar ayuda | El router se ha bloqueado | El router se ha bloqueado | 0,64 | Sí |
| I06 | El router está apagado y no se sabe dónde falla | El router no recibe corriente | El router no recibe corriente | 0,81 | Sí |
| I07 | Solo falla una web y no se ha probado con datos | La web o la aplicación está caída | La web o la aplicación está caída | 0,71 | Sí |
| I08 | Va lento y no se sabe nada más | Sin diagnóstico | Sin diagnóstico | 0,00 | Sí |
| X01 | No se responde a nada | Sin diagnóstico | Sin diagnóstico | 0,00 | Sí |
| X02 | Se contradice: la fibra falla, pero por cable funciona | Tramo: Wifi | Tramo: Wifi | 0,95 | Sí |
| X03 | Se contradice: el router está apagado, pero responde | El router no recibe corriente | El router no recibe corriente | 0,81 | Sí |
| X04 | Se contradice: no tiene IP válida, pero llega a Internet | Sin diagnóstico | Sin diagnóstico | 0,00 | Sí |
| X05 | Dos averías a la vez: poca cobertura y mucho uso | Falta cobertura wifi | Falta cobertura wifi | 0,91 | Sí |
| X06 | El router ignora los ping, pero Internet responde | Falla el servidor DNS | Falla el servidor DNS | 0,95 | Sí |
| X07 | Luz roja parpadeando, pero el usuario no está seguro | La fibra está desconectada o dañada | La fibra está desconectada o dañada | 0,63 | Sí |
| X08 | Todo responde y aun así no navega | Falla el servidor DNS | Falla el servidor DNS | 0,90 | Sí |
| X09 | Cortes en toda la casa que se van al reiniciar | El router se ha bloqueado | El router se ha bloqueado | 0,64 | Sí |
| X10 | Cortes con la luz roja parpadeando | La fibra está desconectada o dañada | La fibra está desconectada o dañada | 0,90 | Sí |
| X11 | La luz de Internet se apaga, pero es el router el que se reinicia | El router se reinicia solo | El router se reinicia solo | 0,71 | Sí |
| X12 | Incidencia en la zona con la luz de Internet apagada | Hay una avería general de tu operador | Hay una avería general de tu operador | 0,94 | Sí |
| X13 | El navegador se queja del certificado, pero sin la VPN funciona | Una VPN, un proxy o un cortafuegos bloquea la conexión | Una VPN, un proxy o un cortafuegos bloquea la conexión | 0,90 | Sí |
| X14 | El router contesta, Internet no, y al reiniciar vuelve un rato | El router se ha bloqueado | El router se ha bloqueado | 0,64 | Sí |

## Casos reales: 8 de 8

| Caso | Situación | Esperado | Obtenido | Certeza | Acierta |
|---|---|---|---|---|---|
| R01 | Tarifa de 600 Mbps: por cable no pasa de 95 y por wifi llega a 400-500 | El cable o la tarjeta de red limitan la velocidad a 100 Mbps | El cable o la tarjeta de red limitan la velocidad a 100 Mbps | 0,93 | Sí |
| R02 | Cinco días sin servicio con la luz de Internet parpadeando en rojo | La fibra está desconectada o dañada | La fibra está desconectada o dañada | 0,90 | Sí |
| R03 | Las descargas siguen en marcha, pero las webs no cargan en ningún ordenador | Falla el servidor DNS | Falla el servidor DNS | 0,90 | Sí |
| R04 | El ping responde, pero todas las webs llevan a una página del router | Falla el servidor DNS | Falla el servidor DNS | 0,90 | Sí |
| R05 | Una web no se encuentra en casa y con 4G sí | Falla el servidor DNS | Falla el servidor DNS | 0,57 | Sí |
| R06 | Tarifa de 600 Mbps: por cable, entre 90 y 95 | El cable o la tarjeta de red limitan la velocidad a 100 Mbps | El cable o la tarjeta de red limitan la velocidad a 100 Mbps | 0,90 | Sí |
| R07 | Router de Digi: por cable se queda en 95 Mbps | El cable o la tarjeta de red limitan la velocidad a 100 Mbps | El cable o la tarjeta de red limitan la velocidad a 100 Mbps | 0,90 | Sí |
| R08 | Tarifa de 1 Gbps y solo llegan 100 Mbps | El cable o la tarjeta de red limitan la velocidad a 100 Mbps | El cable o la tarjeta de red limitan la velocidad a 100 Mbps | 0,90 | Sí |

## Contraste con el experto: 12 de 12

| Síntoma | Descripción | Causa según el experto | Certeza del experto | Antes de la entrevista | Ahora | Coincide |
|---|---|---|---|---|---|---|
| S01 | El router no tiene ninguna luz | Alimentación: enchufe, regleta, adaptador o fuente | 0,80 | El router no recibe corriente (0,90) | El router no recibe corriente (0,81) | Sí |
| S02 | La luz de línea está roja o apagada | Pérdida de señal en la línea del operador, o un cable mal | 0,80 | Hay una avería en tu línea (0,64) | Hay una avería en tu línea (0,81) | Sí |
| S03 | Un equipo no ve la wifi, pero los demás sí | Tarjeta wifi, controladores o banda incompatible | 0,80 | El dispositivo no admite la banda de tu wifi (0,64) | El dispositivo no admite la banda de tu wifi (0,64) | Sí |
| S04 | Ve la wifi, pero no consigue conectarse | Contraseña incorrecta o mal guardada, o seguridad incompatible | 0,70 | La contraseña del wifi no es la correcta (0,76) | La contraseña del wifi no es la correcta (0,76) | Sí |
| S05 | Conecta, pero sin IP o con una 169.254.x.x | El DHCP del router falla o ha agotado sus direcciones | 0,90 | Tramo: Dispositivo (0,80) | El router no reparte direcciones IP (0,83) | Sí |
| S06 | Tiene IP, pero no responde el ping al router | Puerta de enlace o máscara mal, aislamiento o cortafuegos | 0,70 | Tramo: Dispositivo (0,80) | La configuración de red del dispositivo no es correcta (0,72) | Sí |
| S07 | Llega al router, pero no a una IP externa | Salida a Internet del router o conexión del operador | 0,80 | Hay una avería en tu línea (0,53) | Hay una avería en tu línea (0,81) | Sí |
| S08 | Llega a una IP externa, pero no abre ninguna web | DNS | 0,90 | Falla el servidor DNS (0,57) | Falla el servidor DNS (0,90) | Sí |
| S09 | Falla una sola web o servicio | Una incidencia en ese servicio o en su dominio | 0,70 | La web o la aplicación está caída (0,57) | La web o la aplicación está caída (0,71) | Sí |
| S10 | Solo falla con la VPN activa | Rutas, DNS o políticas de la VPN | 0,90 | Una VPN, un proxy o un cortafuegos bloquea la conexión (0,48) | Una VPN, un proxy o un cortafuegos bloquea la conexión (0,90) | Sí |
| S11 | Funciona, pero va lento | Saturación, interferencias, mucho consumo o límites del equipo | 0,70 | Todas las causas | Todas las causas | Sí |
| S12 | Se corta a ratos | Pérdida de señal, interferencias, cableado o reinicios del router | 0,70 | Faltaba: El router se reinicia solo | Todas las causas | Sí |

## Recorridos completos del cuestionario: 259

| Acaban en | Recorridos |
|---|---|
| Una avería concreta | 252 |
| Solo el tramo | 7 |
| Sin conclusión | 0 |

## Sensibilidad

Certeza de todas las reglas cambiada al azar, 100 veces por nivel:

| Variación | Misma conclusión | Menos concreta | Otra avería |
|---|---|---|---|
| ±10% | 98,6% | 0,0% | 1,3% |
| ±20% | 96,8% | 1,0% | 2,3% |
| ±30% | 93,9% | 2,9% | 3,2% |

Umbral mínimo para dar una avería:

| Umbral | Aciertos |
|---|---|
| 0,20 | 64 de 64 |
| 0,30 | 64 de 64 |
| 0,40 | 64 de 64 |
| 0,50 | 62 de 64 |
| 0,60 | 58 de 64 |
| 0,70 | 49 de 64 |
| 0,80 | 35 de 64 |

Casos típicos con una respuesta menos (293 pruebas):

| Conclusión | Pruebas | Porcentaje |
|---|---|---|
| Misma | 222 | 76% |
| Menos concreta | 64 | 22% |
| Otra | 7 | 2% |
