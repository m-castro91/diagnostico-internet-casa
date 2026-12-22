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

## Casos diseñados: 53 de 53

| Caso | Situación | Esperado | Obtenido | Certeza | Acierta |
|---|---|---|---|---|---|
| T01 | El router está totalmente apagado | El router no recibe corriente | El router no recibe corriente | 0,90 | Sí |
| T02 | El router no contesta y al reiniciarlo vuelve un rato | El router se ha bloqueado | El router se ha bloqueado | 0,95 | Sí |
| T03 | El router no contesta ni después de reiniciarlo | El router está averiado | El router está averiado | 0,76 | Sí |
| T04 | Ningún dispositivo consigue dirección IP | El router no reparte direcciones IP | El router no reparte direcciones IP | 0,76 | Sí |
| T05 | Luz de Internet roja y fija | El router no consigue registrarse en la red del operador | El router no consigue registrarse en la red del operador | 0,76 | Sí |
| T06 | Luz de Internet roja y parpadeando | La fibra está desconectada o dañada | La fibra está desconectada o dañada | 0,90 | Sí |
| T07 | Luz roja parpadeando, pero hay una incidencia en la zona | Hay una avería general de tu operador | Hay una avería general de tu operador | 0,95 | Sí |
| T08 | Incidencia en la zona con el router normal | Hay una avería general de tu operador | Hay una avería general de tu operador | 0,87 | Sí |
| T09 | El router contesta, Internet no | Hay una avería en tu línea | Hay una avería en tu línea | 0,53 | Sí |
| T10 | Router encendido con la luz de Internet apagada | Hay una avería en tu línea | Hay una avería en tu línea | 0,64 | Sí |
| T11 | Lento a cualquier hora, también por cable | Hay una avería en tu línea | Hay una avería en tu línea | 0,64 | Sí |
| T12 | Se corta en toda la casa, también por cable, y reiniciar no ayuda | Hay una avería en tu línea | Hay una avería en tu línea | 0,48 | Sí |
| T13 | Lento por la noche, también por cable | La red de tu operador se satura en hora punta | La red de tu operador se satura en hora punta | 0,64 | Sí |
| T14 | Hay conexión, pero no se encuentra ninguna web | Falla el servidor DNS | Falla el servidor DNS | 0,93 | Sí |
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
| T25 | Un portátil deja de navegar tras una actualización | Falla el controlador de red del dispositivo | Falla el controlador de red del dispositivo | 0,64 | Sí |
| T26 | Un aparato antiguo no ve la red y los demás sí | El dispositivo no admite la banda de tu wifi | El dispositivo no admite la banda de tu wifi | 0,64 | Sí |
| T27 | Un portátil dice que el reloj está adelantado | El dispositivo tiene mal la fecha o la hora | El dispositivo tiene mal la fecha o la hora | 0,91 | Sí |
| T28 | Un portátil con VPN no navega | Una VPN, un proxy o un cortafuegos bloquea la conexión | Una VPN, un proxy o un cortafuegos bloquea la conexión | 0,48 | Sí |
| T29 | Una web va con datos, pero no en casa, y hay VPN | Una VPN, un proxy o un cortafuegos bloquea la conexión | Una VPN, un proxy o un cortafuegos bloquea la conexión | 0,80 | Sí |
| T30 | Solo un ordenador va lento | El dispositivo está sobrecargado | El dispositivo está sobrecargado | 0,64 | Sí |
| T31 | Solo un portátil pierde el wifi cada poco | El ahorro de energía apaga la tarjeta de red | El ahorro de energía apaga la tarjeta de red | 0,48 | Sí |
| T32 | Una web no abre ni con los datos del móvil | La web o la aplicación está caída | La web o la aplicación está caída | 0,93 | Sí |
| T33 | Va lento cuando alguien descarga o ve vídeo | Se usa demasiado la conexión a la vez | Se usa demasiado la conexión a la vez | 0,76 | Sí |
| T34 | Una web va con datos, pero no en casa, sin VPN | Falla el servidor DNS | Falla el servidor DNS | 0,57 | Sí |
| T35 | Un portátil no encuentra ninguna web | Falla el servidor DNS | Falla el servidor DNS | 0,57 | Sí |
| I01 | No se ha probado el cable y nadie ve la red wifi | El wifi del router está desactivado | El wifi del router está desactivado | 0,76 | Sí |
| I02 | Solo se sabe que por cable funciona | Tramo: Wifi | Tramo: Wifi | 0,95 | Sí |
| I03 | Va lento y mejora cerca del router; sin test por cable | Falta cobertura wifi | Falta cobertura wifi | 0,76 | Sí |
| I04 | Solo falla un dispositivo y no se sabe nada más | Tramo: Dispositivo | Tramo: Dispositivo | 0,80 | Sí |
| I05 | Falla todo, no se hacen pruebas técnicas y reiniciar ayuda | El router se ha bloqueado | El router se ha bloqueado | 0,64 | Sí |
| I06 | El router está apagado y no se sabe dónde falla | El router no recibe corriente | El router no recibe corriente | 0,90 | Sí |
| I07 | Solo falla una web y no se ha probado con datos | La web o la aplicación está caída | La web o la aplicación está caída | 0,57 | Sí |
| I08 | Va lento y no se sabe nada más | Sin diagnóstico | Sin diagnóstico | 0,00 | Sí |
| X01 | No se responde a nada | Sin diagnóstico | Sin diagnóstico | 0,00 | Sí |
| X02 | Se contradice: la fibra falla, pero por cable funciona | Tramo: Wifi | Tramo: Wifi | 0,95 | Sí |
| X03 | Se contradice: el router está apagado, pero responde | El router no recibe corriente | El router no recibe corriente | 0,90 | Sí |
| X04 | Se contradice: no tiene IP válida, pero llega a Internet | Sin diagnóstico | Sin diagnóstico | 0,00 | Sí |
| X05 | Dos averías a la vez: poca cobertura y mucho uso | Falta cobertura wifi | Falta cobertura wifi | 0,91 | Sí |
| X06 | El router ignora los ping, pero Internet responde | Falla el servidor DNS | Falla el servidor DNS | 0,93 | Sí |
| X07 | Luz roja parpadeando, pero el usuario no está seguro | La fibra está desconectada o dañada | La fibra está desconectada o dañada | 0,63 | Sí |
| X08 | Todo responde y aun así no navega | Falla el servidor DNS | Falla el servidor DNS | 0,57 | Sí |
| X09 | Cortes en toda la casa que se van al reiniciar | El router se ha bloqueado | El router se ha bloqueado | 0,64 | Sí |
| X10 | Cortes con la luz roja parpadeando | La fibra está desconectada o dañada | La fibra está desconectada o dañada | 0,90 | Sí |

## Casos reales: 8 de 8

| Caso | Situación | Esperado | Obtenido | Certeza | Acierta |
|---|---|---|---|---|---|
| R01 | Tarifa de 600 Mbps: por cable no pasa de 95 y por wifi llega a 400-500 | El cable o la tarjeta de red limitan la velocidad a 100 Mbps | El cable o la tarjeta de red limitan la velocidad a 100 Mbps | 0,93 | Sí |
| R02 | Cinco días sin servicio con la luz de Internet parpadeando en rojo | La fibra está desconectada o dañada | La fibra está desconectada o dañada | 0,90 | Sí |
| R03 | Las descargas siguen en marcha, pero las webs no cargan en ningún ordenador | Falla el servidor DNS | Falla el servidor DNS | 0,57 | Sí |
| R04 | El ping responde, pero todas las webs llevan a una página del router | Falla el servidor DNS | Falla el servidor DNS | 0,57 | Sí |
| R05 | Una web no se encuentra en casa y con 4G sí | Falla el servidor DNS | Falla el servidor DNS | 0,57 | Sí |
| R06 | Tarifa de 600 Mbps: por cable, entre 90 y 95 | El cable o la tarjeta de red limitan la velocidad a 100 Mbps | El cable o la tarjeta de red limitan la velocidad a 100 Mbps | 0,90 | Sí |
| R07 | Router de Digi: por cable se queda en 95 Mbps | El cable o la tarjeta de red limitan la velocidad a 100 Mbps | El cable o la tarjeta de red limitan la velocidad a 100 Mbps | 0,90 | Sí |
| R08 | Tarifa de 1 Gbps y solo llegan 100 Mbps | El cable o la tarjeta de red limitan la velocidad a 100 Mbps | El cable o la tarjeta de red limitan la velocidad a 100 Mbps | 0,90 | Sí |

## Sensibilidad

Certeza de todas las reglas cambiada al azar, 100 veces por nivel:

| Variación | Misma conclusión | Menos concreta | Otra avería |
|---|---|---|---|
| ±10% | 98,9% | 0,2% | 0,9% |
| ±20% | 96,7% | 1,6% | 1,7% |
| ±30% | 93,1% | 4,4% | 2,5% |

Umbral mínimo para dar una avería:

| Umbral | Aciertos |
|---|---|
| 0,20 | 53 de 53 |
| 0,30 | 53 de 53 |
| 0,40 | 53 de 53 |
| 0,50 | 50 de 53 |
| 0,60 | 44 de 53 |
| 0,70 | 35 de 53 |
| 0,80 | 25 de 53 |

Casos típicos con una respuesta menos (233 pruebas):

| Conclusión | Pruebas | Porcentaje |
|---|---|---|
| Misma | 172 | 74% |
| Menos concreta | 54 | 23% |
| Otra | 7 | 3% |
