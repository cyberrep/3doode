# 🔧 Firmware TADEU — historial de versiones

[← Volver al inicio](../README.es.md) · [English](FIRMWARE.md) · [Português](FIRMWARE.pt.md) · **Español**

El firmware TADEU es el programa que corre en el Pico de la placa de la ODE. Nació del [SataTo3DO, de FCare](https://github.com/FCare/SataTo3DO), y hoy tiene **dos líneas**:

| Línea | Placa | Versión actual | Para quién |
|---|---|:---:|---|
| 🟣 **TADEU 1.0.9** | **Todas las placas con el Raspberry Pi Pico** (RP2040, **sin Wi-Fi**) | **1.0.9** | Quien deja la placa como está. Sin radio, con todas las correcciones. |
| 🔵 **TADEU 2.0** | **Todas las placas con el Raspberry Pi Pico 2 W** (RP2350, **con Wi-Fi**) | **2.0** | Quien quiere Bluetooth, Wi-Fi, Homebrew, página del ODE y descargas. |

**Son dos archivos, uno para cada Pico.** Cada uno sirve en todas las placas de ese Pico (original o clon, solo ODE u ODE + CD-ROM, FZ-1, FZ-10, GoldStar y Sanyo) y descubre la placa por sí mismo. El firmware de un Pico no funciona en el otro, y el menú no deja grabar el archivo equivocado.

Las dos salen del mismo código de lectura de disco: **toda corrección hecha en una línea pasa a la otra**. El historial del menú está en el [CHANGELOG](../CHANGELOG.es.md).

- [2.0 — la línea nueva, para el Pico 2 W](#20---la-línea-nueva-para-el-pico-2-w)
- [1.0.9 — lo que cambió de la 1.0.8 a la 1.0.9](#109---lo-que-cambió-de-la-108-a-la-109)
- [1.0.8 y anteriores](#108---un-solo-firmware-para-todas-las-placas-con-el-pico-normal)

---

## 2.0 — 🔵 la línea nueva, para el Pico 2 W

> 🚀 **La ODE de la 3DO con Bluetooth y Wi-Fi.** El TADEU 2.0 es **un solo archivo para todas las placas con el Raspberry Pi Pico 2 W**, colocado en lugar del Pico de la placa. Parte de la 1.0.8 (el firmware único, que descubre la placa por sí mismo), lleva todas las correcciones de la 1.0.9 y añade todo lo que hay abajo. La numeración sigue la del menú: firmware 2.0.x para el menú 2.0.

### 🎮 Mandos Bluetooth

- **Hasta 4 mandos Bluetooth**, con la biblioteca **Bluepad32**: DualSense, DualShock 4, Xbox, Switch Pro, 8BitDo y otros. Los emparejamientos quedan guardados en el Pico y no se pierden al actualizar el firmware.
- **Entran por el puerto de mando de la 3DO**, por dos cables (reloj y dato), igual que un mando de verdad. Por eso funcionan en **todos los juegos**, sin cambiar nada en la consola ni en el juego.
- **De cable y Bluetooth juntos**: el Pico lee su propia línea de dato y descubre solo si hay un mando de cable. Si lo hay, ese es el jugador 1 y los Bluetooth van después. Al quitar el mando de cable, el Bluetooth vuelve a ser el jugador 1.
- **Filtro de ruido en el cable del reloj**: sin él los botones salían cambiados. Con el filtro, la conexión no necesita resistencia.
- **Mapa de botones**, por mando o para todos, con los nombres de los botones de cada marca.
- **Turbo** por botón, con la velocidad elegida, y un botón para activarlo y desactivarlo.
- **Ratón y palanca de la 3DO emulados** por un mando Bluetooth, con la velocidad del ratón. La emulación solo vale dentro del juego: en el menú el mando sigue normal.
- **Combinación para volver al menú**, con los botones y el tiempo elegidos por el usuario.
- **Batería de cada mando** informada al menú.
- **Convive con el mod de reset desde el mando (IGR).**
- Todo queda guardado en el archivo `3docontroller.ode`, en el pendrive.

### 📶 Wi-Fi

- **Buscar redes y conectar**, con la red guardada en las opciones del menú.
- **Conexión al encender**, con 3 intentos, y reconexión cuando la señal se cae.
- **Wi-Fi sin ahorro de energía** (más estable) y **callado durante el juego**, para no estorbar la lectura del disco.
- **Señal, canal, IP, máscara, puerta de enlace, DNS y MAC** informados al menú, y las pruebas de ping, de nombres y de velocidad.
- **Hora por internet (NTP)** con zona horaria, grabada en el reloj DS3231.

### ⬇️ Descargas

- **http y https** (TLS 1.2), con redirecciones y enlaces largos: descarga de GitHub (incluidos los *Releases*) y de archive.org.
- **Directo al pendrive**, en cualquier carpeta que pida el menú. El archivo se descarga en una zona de espera (`.3do/temp`) y solo va a su sitio cuando llega entero.
- **Tamaño antes de descargar**, para que el menú compruebe el espacio.
- **La descarga que se cortó continúa desde donde se quedó.**
- **Archivos del sistema protegidos**: una descarga no puede grabar encima del menú, de las opciones ni del registro de diagnóstico.
- **Portadas, capturas y vídeos de tus juegos**: la ODE compara los juegos del pendrive con la biblioteca del proyecto y descarga solo lo que falta.
- **Unir en el paquete (.pak)** las portadas y las capturas descargadas, por la propia ODE.
- **Actualización del menú (`boot.iso`) por internet**, comprobada por CRC antes del cambio. El menú anterior queda guardado: si el menú nuevo no abre, la ODE **vuelve sola al anterior**.

### 🌐 Página del ODE

- **Un sitio servido por el propio Pico**, en tu red, para abrir en el móvil o en el ordenador.
- **Estado de la consola**: firmware, espacio del USB y de la NVRAM, Wi-Fi y mandos.
- **Todas las opciones del menú**, en los 6 idiomas, con la vista previa de la pantalla principal. Mientras la página está abierta, es ella la que manda en las opciones, y el menú la sigue.
- **Portadas y capturas**: muestra la que el juego ya tiene (suelta o de dentro del paquete) y recibe otra.
- **Borrar juegos**, también dentro de carpetas.
- **Clave de 4 números mostrada en la tele** y la opción de prohibir grabaciones desde la página.
- **Descargar el registro de diagnóstico** desde el navegador.

### 🛡️ Actualización del firmware

- **Dos ranuras (A/B), opcional** (mira la primera instalación, abajo): el firmware en uso nunca se toca; el nuevo va a la otra ranura. Después de grabar, el Pico se reinicia con el firmware nuevo **a prueba** y solo lo confirma cuando el menú abre y habla con él. Si el firmware nuevo se cuelga, si el menú no abre en 2 minutos o si se va la luz, **vuelve solo a la ranura anterior**.
- **Rechazo con motivo**: tamaño, archivo incompleto, CRC, firmware de otro chip, firmware demasiado antiguo para las ranuras, archivo que no es firmware o error al grabar.
- **Protección de chip**: el firmware informa al menú de qué Pico es (RP2350, Pico 2 W), y un archivo de otra placa no se acepta.
- **La consola se reinicia sola** al final de la actualización.
- **Grabación más rápida**: 6 bytes por comando en vez de 4, y la radio se queda callada mientras se graba el firmware.
- **Copia del firmware** solo hasta el final del firmware: archivo más pequeño y copia más rápida.

### 🔌 Primera instalación (por cable)

En un **Pico 2 W nuevo**: mantén el **BOOTSEL**, conecta el cable al ordenador y arrastra **`TADEU_PICO2W_2.0.uf2`**. Con eso funciona todo (juegos, Wi-Fi, Bluetooth, página y actualización desde el menú).

**Opcional: protección extra (dos ranuras, A/B).** Sigue esta etapa solo si quieres la protección extra; sin ella, si se va la luz en mitad de una actualización, puede hacer falta grabar el firmware otra vez por cable. Una sola vez, antes del firmware:

1. Mantén el **BOOTSEL**, conecta el cable y arrastra **`TADEU_PICO2W_2.0_STEP1_TABLE_AB.uf2`**.
2. El Pico se reinicia y vuelve solo como unidad. Si no vuelve, mantén el BOOTSEL y conéctalo de nuevo.
3. Arrastra **`TADEU_PICO2W_2.0.uf2`**.

| Archivo | Para qué sirve |
|---|---|
| `TADEU_PICO2W_2.0.uf2` | El firmware. Es también el archivo de las actualizaciones. |
| `TADEU_PICO2W_2.0_STEP1_TABLE_AB.uf2` | Opcional. Prepara las dos ranuras (A/B), antes del firmware. |
| `TADEU_PICO2W_2.0_UNDO_TABLE_AB.uf2` | Deshace las dos ranuras y devuelve el Pico al formato normal. |

### 📁 Archivos y carpetas

- **Comandos de archivo para el menú**: mover, borrar, crear carpeta, consultar y añadir al final de un archivo. Es lo que permite la carpeta `.3do`, la migración automática del pendrive antiguo y que el juego descargado entre en la lista sin volver a leer el USB.
- **Carpeta `.3do`**: el firmware lee las opciones y los mandos de `.3do/config` cuando la carpeta existe.
- **Formato del pendrive** (FAT32 o exFAT) informado al menú.
- **Turno en el pendrive**: la radio, la página y las descargas solo tocan el pendrive cuando la lectura del juego o de la lista no lo está usando. Uno no pisa al otro.

### 🐞 Correcciones (las mismas de la 1.0.9, y además estas)

- **Portadas con defecto por una carrera entre los dos núcleos** del RP2350, en la copia de los datos del USB.
- **Respuesta a la consola perdida** en algunos comandos, cuando la rutina de respuesta corría desde la flash: pasó a la RAM.
- ***Solo nuevos* no encontraba el juego nuevo**: la lista del pendrive venía vacía cuando el menú pedía la raíz dos veces seguidas.
- **Borrar un juego dentro de una carpeta desde la página** respondía "no encontrado".
- **Quitar el mando de cable** con el Bluetooth conectado no devolvía el puesto de jugador 1.
- **Bloqueo en "Lista guardada"** al volver de un juego: el núcleo del USB queda fuera del pendrive mientras el otro lista las carpetas.
- **Mando de cable contado incluso con el `wired_bytes` fijo** en `3docontroller.ode` (antes venía 0 y el icono desaparecía). Déjalo en `auto`, el valor por defecto; con un valor fijo distinto del puerto, el registro de depuración avisa.

### 🔧 Chequeo y reloj

- **Chequeo de los pines**: el firmware prueba los cables del reloj, la plaquita de los mandos y el botón de expulsar, y dice la función de cada pin. El menú lo muestra todo dibujado en *Opciones → Dispositivo ODE → Diagnóstico → Chequeo del Pico*.
- **Indicador de la plaquita de los mandos (BSS138)** en *Recursos*.
- **Reloj buscado con más paciencia**: ~200 ms al encender y de nuevo cada 10 s durante el primer minuto. Encuentra el módulo sin pila que tarda en despertar, sin reiniciar la consola.
- **Comando desconocido respondido**: un menú más nuevo nunca se cuelga preguntando algo que este firmware no tiene.

### 🧾 Diagnóstico

- **`TADEU_DEBUG.TXT`**: un registro único en el pendrive, activado desde el menú cuando el soporte lo pida. Anota el arranque, el pendrive, los comandos del menú, el Wi-Fi, las descargas, las actualizaciones, el botón EJECT, los cambios de disco y los resets de la consola. Al principio vienen el **chequeo de los pines** y la **configuración de los mandos** (`wired_bytes` auto o fijo, y lo que midió el puerto).

---

## 1.0.9 — 🟣 lo que cambió de la 1.0.8 a la 1.0.9

> 🛠️ **Una versión de estabilidad para el Pico normal.** Nada cambia en pantalla: la 1.0.9 arregla lo que se encontró durante el desarrollo de la 2.0. Varios de esos defectos venían del firmware original y existían en todas las versiones anteriores. **Si tu pendrive o HDD a veces no se leía, esta es la versión.**

### 💾 Lectura del USB

| Lo que pasaba | La causa | Lo que hace la 1.0.9 |
|---|---|---|
| **Pantalla negra después del logo, en bucle** (negro, logo, negro...), con un pendrive o HDD que antes funcionaba. Empeoraba después de cambiar la `boot.iso` unas cuantas veces; formatear lo "arreglaba" por un tiempo. La gente apagaba y encendía varias veces hasta que arrancaba. | Al montar el pendrive, los dos núcleos del Pico intentaban cargar el menú a la vez. A veces uno borraba la petición del otro, y el firmware quedaba "listo" sin haber cargado nada. | Comprueba que el menú se cargó de verdad y, si no, lo pide de nuevo (hasta 3 veces). |
| **Después de varios juegos seguidos sin apagar**, el juego siguiente o el menú no abría. | El archivo del juego anterior nunca se cerraba. La biblioteca de archivos tiene un límite de archivos abiertos, y se desbordaba. | Cierra el archivo y la carpeta anteriores antes de abrir los siguientes. También desaparecieron dos pequeñas fugas de memoria en cada vuelta al menú. |
| **Menú parado en "Lista guardada..."** después de salir de un juego con el reset. | Al lanzar el juego, el firmware se olvidaba de poner a cero en qué punto de la carpeta estaba el listado; a la vuelta seguía desde un sitio que ya no existía. | La posición del listado se pone a cero al lanzar el juego y al cargar el menú, y la lectura de carpeta ya no se queda atascada cuando el pendrive desaparece. |
| **Las lecturas y grabaciones grandes** podían salir mal. | El número de sectores por petición se guardaba en un número demasiado pequeño (hasta 255). | Las peticiones se dividen en trozos de 32 KB. |
| **Basura al final de un archivo** leído por el menú. | Cuando el archivo terminaba antes del bloque de 2 KB, el resto venía con sobras de la lectura anterior. | El resto del bloque viene a cero. |

### 📚 Biblioteca de archivos nueva: FatFs R0.16

- La biblioteca que lee FAT32 y exFAT pasó de la **R0.13a** a la **R0.16**, con las correcciones de seguridad publicadas en 2026.
- Entra **sin ningún cambio**. Lo que es de la ODE (el acceso al USB, la búsqueda de archivos por nombre, la fecha y la hora del reloj) queda en una capa aparte, y cambiar de versión en el futuro será cambiar una carpeta.
- El uso de la biblioteca se revisó punto por punto: toda carpeta y todo archivo abiertos se cierran, y solo un núcleo del Pico toca el pendrive cada vez.

### 🔌 Conversación con la consola

- **Cambio de dirección de los pines de datos** en la respuesta a la consola: el orden del cambio estaba mal y podía causar fallos de lectura. Corregido.
- **El botón EJECT de la placa en mitad del juego**: no volvía al menú, porque el aviso a la consola era demasiado corto para verse durante el juego. Ahora vuelve; en los juegos de varios discos, pasa al disco siguiente.
- **Pedir la raíz estando en la raíz** reabre la carpeta: el menú puede recuperarse sin volver a leerlo todo.
- **Límites comprobados** en los comandos de lectura y grabación de archivo del menú: una petición mayor que el bloque no escribe fuera del área.

### 🔄 Actualización y copia

- **La consola se reinicia sola** después de actualizar el firmware desde el menú. Ya no hay que apagar y encender.
- **Copia del firmware** solo hasta el final del firmware: antes, lo que sobraba de versiones antiguas en la memoria iba detrás, y el archivo quedaba grande y la copia lenta.

### 🧾 Diagnóstico

- **`TADEU_DEBUG.TXT`**, el mismo registro del Pico 2 W, grabado en `.3do/logs`, activado desde el menú (en *Probar el ODE y el USB*, manteniendo L + R durante 10 segundos) cuando el soporte lo pida. Anota el arranque, el pendrive, los listados, el botón EJECT, los cambios de disco y los resets. Al principio vienen el **chequeo de los pines** y si se encontró el reloj.

### 🔧 Chequeo, reloj e información de la placa

- **Chequeo de los pines**, el mismo del Pico 2 W: el menú muestra el Pico dibujado en *Opciones → Dispositivo ODE → Diagnóstico → Chequeo del Pico*.
- **Información de la placa** (chip, revisión y memoria) igual que en el Pico 2 W.
- **Reloj buscado de nuevo durante el primer minuto** después de encender.
- **Comando desconocido respondido**: un menú más nuevo nunca se cuelga preguntando algo que este firmware no tiene.
- **Recursos informados al menú** en un byte propio: el menú sabe qué tiene cada versión sin depender del número.

### Lo que no cambia

- **Un solo archivo para todas las placas con el Pico normal (RP2040, sin Wi-Fi)**, como en la 1.0.8: el firmware descubre la placa por sí mismo, y el ajuste que aprendió sigue valiendo después de actualizar.
- **Se actualiza desde el menú**, desde cualquier TADEU.
- El reloj DS3231, el Optimizar USB, la lectura directa y los paquetes de portadas siguen igual.

---

## 1.0.8 — ⭐ un solo firmware para todas las placas con el Pico normal

> 🏆 **Ningún otro firmware de ODE de 3DO hace esto.** Se acabó la duda "¿mi placa es DIR-HIGH o DIR-LOW?" y se acabó grabar el archivo equivocado y quedarse en pantalla negra. **Un solo archivo: el firmware descubre la placa por sí mismo.**

- 🧠 **Aprende la placa por sí mismo.** Las placas del ODE usan uno de dos chips de dirección de datos, que funcionan con la señal invertida uno respecto al otro. Antes había un archivo para cada uno (DIR alto y DIR bajo). Ahora, en el primer encendido, el firmware prueba, descubre cuál es tu placa y guarda el ajuste dentro del Pico. Ocurre una sola vez.
- 📦 **Un archivo para todo: `TADEU_1.0.8_HIBRIDA.uf2`.** Sirve en FZ-1, FZ-10, GoldStar y Sanyo; en placas solo con el ODE y en placas ODE + CD-ROM con interruptor físico; en Pico de 2 MB o de 4 MB.
- 🔁 **GoldStar / Sanyo: se acabó el logo repitiéndose.** Con el pendrive ya conectado al encender, el logo quedaba en bucle. El USB ahora arranca 1 segundo después del ODE (antes eran 0,5 s).
- 🕐 **Placas con tres 74LVC4245 (dual)**: el reloj solo se inicia después del ODE y del USB, y el arranque queda igual al del firmware original.
- 💾 **El ajuste no se pierde.** Actualizar el firmware después, desde el menú o por BOOTSEL, mantiene lo que aprendió. En otra placa, de tipo distinto, el Pico aprende de nuevo.

> ⚠️ **¿Pantalla negra la primera vez? ¡Es normal!**
> 1. **No apagues todavía.**
> 2. Espera a que el **LED del Pico parpadee rápido** (10 a 30 segundos).
> 3. Apaga la consola, espera 5 segundos y enciéndela de nuevo.
> 4. El menú abre. El ajuste quedó guardado y **esto no se repite**.
>
> LED parpadeando **despacio** = no pudo guardar. Apaga, enciende y repite.

**Cómo instalar**
- **Ya tienes el TADEU**: graba la tarjeta con la página web (o con el generador) y usa *Opciones → Dispositivo ODE → Actualizar firmware* en el menú.
- **No tienes el TADEU**: haz antes la copia del firmware original; después mantén BOOTSEL, conecta el Pico al PC y arrastra `TADEU_1.0.8_HIBRIDA.uf2`.

Ningún comando del firmware cambió: los menús 1.6 y 1.7 funcionan con la 1.0.8 sin cambios.

## 1.0.7
- ⚠️ **Antes de instalar el TADEU por primera vez, haz una copia del firmware original** con `picotool` (paso a paso en el README). El TADEU todavía no se probó en las placas dual de la FZ-10, ni en GoldStar y Sanyo.
- ⚡ **Optimizar USB: las carpetas de medios van al principio.**
  - **El problema.** Una tarjeta guarda los nombres de los archivos en una lista, en el orden en que se grabaron. Para abrir una portada, el ODE lee esa lista desde el principio hasta encontrar la carpeta `covers`. Cuando copias primero los juegos y después los medios, la carpeta queda al final, detrás de cientos de juegos, y cada portada cuesta esa lectura entera. En un disco duro con 650 elementos eso daba cerca de 0,2 segundo por portada solo para encontrar la carpeta.
  - **Por qué el ordenador no lo resuelve.** En el formato exFAT, Windows siempre graba lo nuevo al final de la lista. Renombrar, mover o copiar de nuevo desde el PC no cambia la posición.
  - **Lo que hace el firmware.** El propio ODE reorganiza la lista: saca las carpetas `covers`, `screenshots`, `videos` y `.config` de donde están y las vuelve a colocar en las primeras posiciones. Son unas 20 operaciones de cambio de nombre. **No se copia ni se borra ningún juego ni ninguna portada.**
  - **El resultado.** En las pruebas, con 650 juegos en la raíz, encontrar la carpeta de portadas bajó de unas 290 lecturas de la tarjeta a 3, en exFAT y en FAT32.
  - **Cuánto tarda.** Comprobar si la tarjeta lo necesita lleva un instante y se hace cada vez que se enciende la consola. Optimizar tarda de 10 a 30 segundos y solo hace falta **una vez por tarjeta** (de nuevo solo si la formateas o recreas las carpetas).
  - **Si se va la luz a medias**, la próxima vez el firmware detecta lo que quedó a medio hacer y termina el trabajo.
  - Necesita el menú **1.6** o más nuevo, que es quien pregunta y manda optimizar.
- 🎯 **Lectura directa dentro de un archivo (*seek*).** El firmware ahora salta a cualquier punto de un archivo abierto, en vez de leerlo todo desde el principio. Con eso el menú busca la descripción de un juego yendo directo a su texto, y queda abierto el camino para guardar todas las portadas en un solo archivo.
- 📦 **Archivos: `TADEU_1.0.7_DIR-HIGH` y `TADEU_1.0.7_DIR-LOW`**, uno para cada tipo de placa (mira la explicación en la 1.0.6).

### ⏱️ Tiempos: de fábrica, TADEU hasta 1.0.6 y TADEU 1.0.7

| | De fábrica | TADEU hasta 1.0.6 | TADEU 1.0.7 |
|---|:---:|:---:|:---:|
| Abrir un juego del final del USB | ~30 s | 2 a 4 s | 2 a 4 s |
| Encontrar la carpeta de portadas, en cada portada (≈650 elementos en la raíz, carpeta al final) | ~175 ms ¹ | ~175 ms | ~8 ms ² |
| Lecturas de la tarjeta para encontrar la carpeta de portadas | ~290 ¹ | ~290 | 3 |
| Buscar la descripción de un juego | lee el archivo desde el principio | lee el archivo desde el principio | va directo al texto |
| Comprobar si la tarjeta está optimizada | — | — | ~2 ms |
| Optimizar (una vez por tarjeta) | — | — | 10 a 30 s |

¹ No medido por separado: el firmware de fábrica abre archivos igual que el TADEU hasta 1.0.6. ² Después de optimizar; valor medido con la carpeta al principio de la raíz. Los tiempos cambian con la tarjeta y con la cantidad de juegos.

## 1.0.6
- 🕒 **El reloj se protege solo.** Al encender, el firmware busca el chip del reloj (DS3231). Si la placa no lo tiene, los dos pines del reloj se liberan y las funciones de fecha y hora quedan desactivadas, en vez de estorbar al resto.
- 📦 **Dos archivos, uno para cada tipo de placa: `TADEU_1.0.6_DIR-HIGH` y `TADEU_1.0.6_DIR-LOW`.**

**¿Qué archivo usar: DIR-HIGH o DIR-LOW?**

Las placas del ODE tienen un chip que controla el sentido de los datos entre el ODE y la consola. Hay dos modelos de ese chip, y funcionan con la señal de dirección invertida uno respecto al otro. El firmware tiene que ser el de tu placa.

- **`TADEU_1.0.6_DIR-LOW`**: placa original Waveshare (chip 74HC245).
- **`TADEU_1.0.6_DIR-HIGH`**: placas clon, como tzmwx y TaiHu (chip 74LVC4245).

**Si grabas el equivocado:** la consola muestra el logo de 3DO y luego la pantalla queda negra. No se daña nada: pon el Pico en modo BOOTSEL (mantén el botón al conectarlo al ordenador) y graba el otro archivo.

## 1.0.5
- **Reloj de tiempo real (DS3231)**: fecha, hora, temperatura y estado de la pila.
- **Archivos grabados con la fecha y la hora** correctas.
- Ajuste del reloj desde la consola.

## 1.0.4
- **Espacio del USB**: tamaño total y espacio libre informados al menú.

## 1.0.3
- **Una sola base de código para las dos placas** (la original y la clon con un Pico común), elegida al compilar.

## 1.0.2
- **Marcador de versión** dentro del firmware, que el menú lee y muestra.

## 1.0 y 1.0.1
- **Lista rápida por extensión**: los juegos se reconocen por `.cue` e `.iso` sin abrir cada archivo. Lanzar un juego del final del USB bajó de unos 30 s a entre 2 y 4 s.
- **Paginación incremental** de la lista.
- **Creación de carpetas** desde la consola.
- **Copia del firmware** desde la consola, verificada byte a byte.
- **Actualización desde el menú**, con zona de espera, comprobación por CRC y verificación de cada bloque grabado. El firmware en uso nunca se sobrescribe antes de la comprobación.
- **Actualización a prueba de fallos al encender**: comprueba antes y después de copiar; si algo falla, entra en modo de recuperación en vez de arrancar roto.
- **Número de serie del chip.**
- Apertura de archivos corregida: leer un archivo que no existe ya no crea un archivo vacío.
- Mapa de la memoria flash ajustado para chips de 2 MB.
- Recuperación siempre posible por BOOTSEL.

---
