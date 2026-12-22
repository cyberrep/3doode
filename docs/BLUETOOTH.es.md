# 🎮 Mandos Bluetooth en la 3DO — instalación de la plaquita

[← Volver al inicio](../README.es.md) · [English](BLUETOOTH.md) · [Português](BLUETOOTH.pt.md) · **Español**

Con un **Raspberry Pi Pico 2 W** en la ODE, el firmware **TADEU 2.0** y una **plaquita conversora de nivel** muy barata, tu 3DO acepta **mandos Bluetooth**: DualSense, DualShock 4, Xbox, Switch Pro, 8BitDo y otros. Hasta **4 a la vez**, junto con los mandos de cable.

Son **7 cables**: 5 de la plaquita al Pico y 2 al puerto de mando. Quien instaló el reloj DS3231 puede hacerlo.

---

## Lo que ganas

- Mando inalámbrico en **todos los juegos**: el Pico entra por el puerto de mando de la consola, igual que un mando de cable.
- Mando de cable y Bluetooth **juntos**: el de cable es el jugador 1 y los Bluetooth van después. Sin mando de cable, el Bluetooth es el jugador 1.
- Mapa de botones, turbo, ratón y palanca de la 3DO.
- Volver al menú con el mando, sin levantarte.
- La batería de cada mando en la pantalla principal, con aviso de batería baja.

## Detección automática

No configuras nada. Al emparejar el primer mando, el Pico escucha el puerto de mando y descubre solo si hay un mando de cable conectado.

- **Sin la plaquita**: el menú, el Wi-Fi, el Homebrew y las descargas funcionan con normalidad. Solo los mandos Bluetooth no llegan a la consola.
- **Sin ningún mando Bluetooth conectado**: el Pico no toca el puerto. El mando de cable funciona como siempre.

## Lo que necesitas

| Elemento | Observación |
|---|---|
| **Raspberry Pi Pico 2 W** con el firmware **TADEU 2.0** | Ya instalado en lugar del Pico de la placa de la ODE. El Pico normal y el Pico 2 sin "W" no tienen radio. |
| **Plaquita conversora de nivel, 4 canales, con BSS138** | El módulo azul común, "bidireccional", con los pines **LV, HV, GND, LV1 a LV4 y HV1 a HV4**. El Pico trabaja a 3,3 V y el puerto de mando a 5 V: la plaquita hace de puente. |
| 7 cables finos | Mejor de colores distintos. |
| Soldador y estaño | Punta fina. |

---

## La conexión

<p align="center"><img src="../github/bt-plaquinha-pinos.es.png" width="760" alt="Conexión del Pico 2 W, de la plaquita y del puerto de mando"></p>

| Pin del Pico 2 W | Nombre | Plaquita | Va a |
|:---:|---|:---:|---|
| **22** | GP17 | **LV1 — HV1** | **Pin 7** del puerto de mando (reloj) |
| **25** | GP19 | **LV2 — HV2** | **Pin 9** del puerto de mando (dato) |
| **36** | 3V3 (OUT) | **LV** | — |
| **39** | VSYS (5 V) | **HV** | — |
| **23** | GND | **GND** | — |

Los canales 3 y 4 de la plaquita quedan sin conectar. **La alimentación de la plaquita viene toda del Pico** (3,3 V, 5 V y GND): en la consola sueldas solo los dos cables de señal.

**Cómo encontrar los pines del Pico:** mira el Pico desde arriba, con el conector USB hacia arriba. En el lado derecho, de arriba abajo, los pines son 40, **39**, 38, 37, **36**... hasta el 21 abajo del todo. El **39** es el segundo y el **36**, el quinto. El **22** es el penúltimo, el **23** queda justo encima y el **25**, dos más arriba.

**El puerto de mando** se conecta **por dentro de la consola**, en la soldadura del conector del mando 1: el **pin 7** es el reloj y el **pin 9** es el dato.

> ⚠️ **No cambies el LV por el HV.** El **LV** va al **3V3 (pin 36)** y el **HV** va a los **5 V (pin 39)**. Con 5 V en el lado LV, la plaquita manda 5 V a los pines del Pico y puede dañarlo.

> ⚠️ **No conectes el Pico directo al puerto de mando**, ni solo con resistencias. El puerto trabaja a 5 V.

> ℹ️ **Sin resistencia en serie.** El firmware tiene filtro de ruido y no necesita resistencia en los cables de reloj y de dato. Con resistencia, el mando de cable y el Bluetooth no funcionan juntos.

---

## Paso a paso

1. **Desenchufa la consola** y ábrela hasta llegar a la placa de la ODE y a la soldadura del conector del mando.
2. **Comprueba el firmware**: en *Opciones → Dispositivo ODE → Información del ODE* debe aparecer **TADEU 2.0** y, en la línea *Radio*, **Bluetooth + Wi-Fi**.
3. **Suelda los cables a la plaquita**: LV, HV, GND, LV1, LV2, HV1 y HV2.
4. **Suelda al Pico**: LV1 al pin 22, LV2 al pin 25, LV al pin 36, HV al pin 39 y GND al pin 23.
5. **Suelda a la consola**: HV1 al pin 7 del puerto de mando y HV2 al pin 9.
6. **Comprueba con el multímetro**, con la consola encendida en el menú y sin mando de cable: el cable del **pin 9** debe marcar cerca de **5 V**. Si marca cero, faltan los 5 V en el pin HV (revisa el cable del pin 39).
7. **Aísla la plaquita** con cinta y sujétala donde no toque nada de metal.
8. **Cierra la consola y enciéndela.**

## Emparejar el primer mando

1. Abre *Opciones → Dispositivo ODE → Mandos Bluetooth → Emparejar un mando nuevo*.
2. Pon el mando en modo de emparejamiento:

| Mando | Cómo |
|---|---|
| **DualSense / DualShock 4** | Mantén **Share (Create) + PS** hasta que la luz parpadee rápido. |
| **Xbox** | Mantén el botón de emparejar, arriba del mando. |
| **Switch Pro** | Mantén el botón **sync**, arriba del mando. |
| **8BitDo** | Mira el manual del mando (usa el modo que imita a uno de los de arriba). |

3. La pantalla muestra **"¡Mando conectado!"**. El emparejamiento queda guardado: la próxima vez basta con encender el mando.
4. Abre *Prueba de botones* y pulsa todo: cada botón se enciende en la línea de tu mando.

El orden de conexión es el orden de los jugadores. Con un mando de cable en el puerto, ese es el jugador 1.

## Ajustes

Todos están en *Opciones → Dispositivo ODE*, en el grupo **CONTROLES**:

| Elemento | Qué hace |
|---|---|
| **Mapear botones** | Para todos los mandos o para uno solo: elige la línea (A, B, C, L, R, P, X) y pulsa el botón de tu mando. |
| **Turbo** | Normal o Turbo para cada botón, la velocidad (pulsaciones por segundo) y un botón del mando para activarlo y desactivarlo. |
| **Modo y ratón** | Mando, Ratón o Palanca, por mando, y la velocidad del ratón. Vale en los juegos que aceptan ratón y palanca. |
| **Volver al menú con el mando** | La combinación de botones (por defecto A + B + C + P + X) y cuántos segundos mantenerla. |
| **Aviso de batería baja** | Apagado, 10%, 20% o 30%. El aviso aparece en la pantalla principal y se repite a la mitad del valor. |

Los ajustes quedan en el archivo `3docontroller.ode`, en el pendrive.

---

## Si algo no funciona

| Qué pasa | Qué mirar |
|---|---|
| El mando se empareja, aparece el icono azul, pero **nada responde** | El cable del reloj (pin 7 → HV1 → LV1 → pin 22). Sin él, la consola no ve los mandos Bluetooth. |
| **Botones cambiados o que se pulsan solos** | HV1 y HV2 invertidos, o resistencia en serie en los cables. |
| No sabes si la plaquita está conectada | *Opciones → Dispositivo ODE → Recursos*: **Controlador (BSS138)** dice Sí o No. El *Chequeo del Pico* (en *Diagnóstico*) muestra los pines 22 y 25. |
| Cable y Bluetooth juntos se estorban (la B solo funciona pulsando en los dos) | Deja `wired_bytes=auto` en `3docontroller.ode`. Un valor fijo equivocado pone el Bluetooth encima del mando de cable. |
| Solo funciona **con un mando de cable conectado** | Faltan los 5 V en el pin HV de la plaquita (cable del pin 39 del Pico). Mide el pin 9: tiene que dar cerca de 5 V. |
| El **mando de cable dejó de funcionar** después de la instalación | Corto entre los pines 7 y 9, o la plaquita conectada al revés (LV y HV cambiados). |
| La consola **se reinicia sola** y tienes un mod de reset desde el mando (IGR) | Actualiza el firmware: las versiones actuales conviven con el IGR. |
| El mando **no aparece** para emparejar | Comprueba que está de verdad en modo de emparejamiento y que no está ya emparejado con otro aparato cercano. |

<p align="center"><img src="../github/56-recursos-bss138.png" width="380" alt="Recursos: Controlador (BSS138) Sí"> <img src="../github/54-checkup-pico2w.png" width="380" alt="Chequeo del Pico 2 W: el reloj con un cable suelto"></p>

Para quitarlo todo: *Mandos Bluetooth → Olvidar todos los mandos* borra los emparejamientos. Sin ningún mando Bluetooth conectado, el Pico no toca el puerto de mando.
