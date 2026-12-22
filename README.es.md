# 🎮 3DO ODE — Menú, Firmware y Medios

[English](README.md) · [Português](README.pt.md) · **Español**

Menú (`boot.iso`), firmware y herramientas para la **ODE SataTo3DO** de la 3DO, por **Rodrigo Tadeu "CyberRep"**. El menú está en **6 idiomas** (Español, English, Português, Français, Italiano, Deutsch), funciona en **NTSC y PAL** y en **cualquier placa**: con el firmware de fábrica, con nuestro **TADEU** en el Raspberry Pi Pico y, ahora, con el **TADEU 2.0 en el Raspberry Pi Pico 2 W**.

> 🚀🔥 **NUEVO EN LA 2.0 — ¡LA 3DO YA TIENE BLUETOOTH Y WI-FI!** Cambia el Pico de tu placa por un **Raspberry Pi Pico 2 W** y la consola pasa a tener **mandos inalámbricos** (DualSense, Xbox, Switch Pro, 8BitDo...), **Wi-Fi**, **descarga de Homebrew directo en la consola**, **página de configuración desde el móvil** y **actualización del menú y del firmware por internet**. Ninguna otra ODE de 3DO hace esto. [Verlo todo](#-novedad-de-la-20-el-pico-2-w).

> 🕹️ **Homebrew: descarga y juega.** Una caja nueva en la pantalla principal abre la lista de los juegos hechos por la comunidad, con portada, ficha y código QR del proyecto. Pulsa **A** y el juego va a tu USB. [Cómo funciona](#️-homebrew-descarga-y-juega).

> 💿 **EXCLUSIVO — ¡JUEGA TUS CDs ORIGINALES CON EL XPORT CONECTADO, DIRECTO DESDE EL MENÚ!** Quien usa la placa de expansión (Xport) siempre tuvo que **apagar la consola y quitar la placa** para jugar un disco de verdad: el menú de fábrica del Xport no lo hace. Ahora el menú muestra una caja **CD** en la pantalla principal: pulsa **A**, abre y cierra la tapa, y la 3DO **se reinicia sola en tu disco**. Sin desmontar nada. [Cómo funciona](#-cd-de-verdad-en-el-xport-sin-quitar-la-placa).

> ⏰ **La primera ODE de 3DO del mundo con reloj de tiempo real (RTC).** Con un módulo DS3231 muy barato soldado en 4 puntos, tu 3DO muestra la fecha, la hora y la temperatura, y guarda cuándo se jugó cada juego. [Mira cómo instalarlo](docs/RTC.es.md).

> 🌐 **Empieza por aquí — prepara tu USB / SD desde el navegador, sin instalar nada:** **[https://cyberrep.github.io/3doode/](https://cyberrep.github.io/3doode/)** (Chrome o Edge en el ordenador). 📖 [Manual de la página](docs/SITE.es.md)

> **¿Prefieres hacerlo en el PC, o necesitas convertir juegos?** Ejecuta **`generate_usb.py`** — un **único archivo** que hace todo lo demás: descarga el arte, convierte carátulas, capturas y vídeos, arma los textos de los juegos y **copia el `boot.iso` (el menú)** al USB.

**Versiones actuales:** menú **2.0** · firmware **TADEU 2.0** (Pico 2 W) y **TADEU 1.0.9** (Pico) · [historial del menú](CHANGELOG.es.md) · [historial del firmware](docs/FIRMWARE.es.md)

> ⭐ **Dos firmwares, uno para cada Pico.** **TADEU 1.0.9** para todas las placas con el **Pico normal** (RP2040, sin Wi-Fi) y **TADEU 2.0** para todas las placas con el **Pico 2 W** (con Wi-Fi). Cada uno descubre tu placa por sí mismo, en el primer encendido: ya no hay que elegir DIR-HIGH o DIR-LOW. [Saber más](#-un-firmware-para-cada-pico-sin-elegir-la-placa)

> 🟣 **TADEU** — este sello marca, en todo el texto, lo que **solo existe con el firmware TADEU**. Todo lo que no lleva el sello funciona también con el firmware de fábrica. El menú descubre por sí solo lo que tiene tu ODE y **solo muestra lo que funciona**: nada aparece a medias ni falla por falta de una función.

> 🔵 **PICO 2 W** — este sello marca lo que necesita el **Raspberry Pi Pico 2 W** con el firmware **TADEU 2.0**: Bluetooth, Wi-Fi, Homebrew, página del ODE y descargas. Quien tiene el Pico 2 W tiene también todo lo que lleva el sello 🟣.

---

## ✨ Lo más destacado

| | |
|---|---|
| 🎮 **Mandos Bluetooth** 🔵 **PICO 2 W** | Hasta 4 mandos inalámbricos, junto con los de cable. Mapa de botones, turbo, ratón, palanca y vuelta al menú desde el mando. [Ver](#-mandos-bluetooth). |
| 📶 **Wi-Fi** 🔵 **PICO 2 W** | Red guardada, conexión al encender, hora por internet y señal en la pantalla principal. [Ver](#-wi-fi). |
| 🕹️ **Homebrew** 🔵 **PICO 2 W** | La lista de los juegos de la comunidad en la consola: elige, descarga y juega. [Ver](#️-homebrew-descarga-y-juega). |
| 🌐 **Página del ODE** 🔵 **PICO 2 W** | Las opciones del menú, las portadas y los juegos desde el navegador del móvil, con una clave mostrada en la tele. [Ver](#-la-página-del-ode-en-el-navegador). |
| ⬇️ **Actualización por internet** 🔵 **PICO 2 W** | Menú, firmware, portadas, capturas y vídeos descargados por la propia consola. [Ver](#️-actualizaciones-y-medios-por-internet). |
| 💿🔥 **CD de verdad en el Xport** | **Exclusivo de este menú.** Con la placa de expansión conectada, aparece una caja **CD** en la pantalla principal que lleva la consola al disco del lector, sin quitar la placa. [Ver](#-cd-de-verdad-en-el-xport-sin-quitar-la-placa). |
| ⏰ **Reloj de tiempo real** 🟣 **TADEU** | Fecha, hora y temperatura en pantalla y el "jugado el" de cada juego. El reloj se **detecta solo**: sin el módulo, nada aparece y nada cambia. [Instalación del DS3231](docs/RTC.es.md). |
| 🎨 **Totalmente personalizable** | Tú armas tu menú: 6 modos de vista, 9 fondos, qué aparece en cada pantalla, el orden de la lista, la pantalla en la que arranca la consola. [Ver todo](#-a-tu-manera). |
| 🕹️ **Reconoce tu consola** | Lee la BIOS y muestra la foto de tu aparato: Panasonic FZ-1, FZ-10, GoldStar o Sanyo TRY, con región y NTSC/PAL. |
| 🔌 **Funciona en cualquier placa** | No hace falta cambiar el firmware ni la placa para usar el menú. Con TADEU es más rápido y gana las funciones con el sello 🟣; con el Pico 2 W, las del sello 🔵. |
| 🧩 **Un menú para los dos Pico** | El **mismo `boot.iso` 2.0** funciona en el **Pico normal (RP2040)** y en el **Pico 2 W (RP2350)**. El menú descubre solo cuál es y muestra solo lo que tiene tu placa. Solo cambia el firmware: **TADEU 1.0.9** en el Pico normal, **TADEU 2.0** en el Pico 2 W. |
| 🌍 **6 idiomas** | Español, English, Português, Français, Italiano y Deutsch. |
| 💿 **Un `boot.iso` para todo** | El mismo archivo sirve a la ODE interna y a la placa de expansión (Xport), en NTSC y PAL. |

### 🟣 Lo que solo hace el firmware TADEU

| | |
|---|---|
| ⚡ **Lista de juegos rápida** | Los juegos se reconocen sin abrir cada archivo. Un juego del final del USB arranca en 2 a 4 s, en vez de unos 30 s. |
| 📊 **Espacio del USB o la SD** | Tamaño y espacio libre del medio, en barra, en el menú principal. |
| 📁 **Creación de carpetas** | La consola crea sola las carpetas que necesita (`.config`, `saves`, `roms`, `firmware`). |
| ⏰ **Reloj de tiempo real** | Fecha, hora y temperatura, con el módulo DS3231. Detectado solo. |
| 🗓️ **Archivos con fecha y hora** | Todo lo que la consola graba en el USB sale con la fecha correcta. |
| 💾 **Copia de seguridad del firmware** | Copia el firmware de la ODE al USB, desde el menú. |
| 🔄 **Actualización desde el menú** | Graba el firmware nuevo sin abrir la consola y sin PC, verificándolo antes de aplicarlo. |
| 🚀 **Optimizar USB** | Pone las carpetas de portadas, capturas y vídeos al principio de la tarjeta, donde el ODE las encuentra al instante. Las portadas abren mucho más rápido en tarjetas con muchos juegos. Tarda hasta 30 s, una sola vez, y no copia ni borra nada. (firmware 1.0.7) |
| 🎯 **Lectura directa (*seek*)** | El ODE salta a cualquier punto de un archivo abierto. El menú va directo al texto del juego, sin leer el archivo de descripciones desde el principio. (firmware 1.0.7) |
| 📦 **Portadas y capturas en paquete** | Todas las portadas en un solo archivo, y las capturas en otro: el menú va directo a la imagen. Generado por la página web. (firmware 1.0.7) |
| ⭐ **Un firmware para todas las placas de tu Pico** | Un archivo para el Pico normal y uno para el Pico 2 W: el firmware descubre la placa por sí mismo en el primer encendido y guarda el ajuste. Se acabó elegir DIR-HIGH o DIR-LOW. (desde el firmware 1.0.8) |
| 🛠️ **Lectura del USB corregida** | Biblioteca de archivos nueva (FatFs R0.16) y fin de la pantalla negra en bucle con un pendrive o HDD que antes funcionaba. (firmware 1.0.9) |
| 🔁 **Reinicio automático** | Después de actualizar el firmware desde el menú, la consola se reinicia sin que la apagues. (firmware 1.0.9 y 2.0) |
| 🔧 **Chequeo del Pico** | El Pico dibujado en pantalla, cada pin en verde, azul o rojo: encuentra cables sueltos y soldaduras frías en el reloj, la plaquita de los mandos y el botón de expulsar, sin multímetro. Graba el resultado en `checkup.txt`. (firmware 1.0.9 y 2.0) |
| 🛟 **Siempre recuperable** | Si algo sale mal, el BOOTSEL y un `.uf2` lo resuelven. |

### 🔵 Lo que solo hace el Pico 2 W

| | |
|---|---|
| 🎮 **Mandos Bluetooth** | Hasta 4, por el puerto de mando de la consola: funcionan en **todos los juegos**. |
| 🖱️ **Ratón y palanca** | Un mando Bluetooth puede jugar como ratón o palanca de la 3DO. |
| 🗺️ **Mapa de botones y turbo** | Por botón, con la velocidad del turbo que tú elijas. |
| ↩️ **Volver al menú con el mando** | Una combinación de botones te saca del juego. **Tú eliges los botones** y cuántos segundos mantenerlos. |
| 🔋 **Batería de los mandos** | En la pantalla principal, con aviso de batería baja. |
| 📶 **Wi-Fi** | Buscar, conectar, guardar la red y conectar al encender. |
| 🕐 **Hora por internet** | El reloj DS3231 se pone en hora solo, con zona horaria. |
| 🕹️ **Homebrew** | Lista, ficha, código QR y descarga de los juegos de la comunidad. |
| ⬇️ **Descargas** | Actualización del menú y del firmware, y las portadas, capturas y vídeos de tus juegos. |
| 🌐 **Página del ODE** | Opciones, portadas y juegos desde el navegador, con clave en la tele. |
| 🛡️ **Firmware en dos ranuras (A/B), opcional** | Una actualización que vuelve sola al firmware anterior si algo sale mal. |
| 📁 **Carpeta `.3do`** | Todo lo del menú en una sola carpeta; la raíz del USB queda para los juegos. |

El menú muestra lo que tiene tu ODE en *Opciones → Dispositivo ODE → Recursos*:

<table>
<tr>
<td align="center"><b>Con el firmware TADEU</b><br><img src="github/17-recursos-tadeu.png" width="380"></td>
<td align="center"><b>Con el firmware de fábrica</b><br><img src="github/19-recursos-fabrica.png" width="380"></td>
</tr>
</table>

## 📋 Todo lo que hace

| | |
|---|---|
| 🖼️ **6 modos de vista** | Lista, Portadas, Carrusel, Carrusel FX, Vitrina y Tira. |
| 🎬 **Vista previa en vídeo** | Vídeo en **Cinepak**, en la lista, en la descripción y a pantalla completa. |
| ⭐ **Favoritos, Recientes y Estadísticas** | Ranking de los más jugados y contador de partidas. Con el reloj, también la fecha y la hora de cada partida. |
| 🔎 **Filtro y orden** | Filtra por género y país; ordena por nombre, año, género, desarrollador o más jugados. |
| 💿 **Multidisco automático** | Inicia el disco 1 y los demás entran solos en la cola. |
| 📊 **Espacio del USB o la SD** 🟣 **TADEU** | Barra con el tamaño y el espacio libre del medio en el menú principal, junto a la barra de la NVRAM. |
| 🔀 **USB o SD, solo** | En la placa de expansión (Xport), el menú descubre si el medio es un pendrive o una tarjeta microSD y cambia todos los textos: "USB" pasa a ser "SD". |
| 💾 **Partidas guardadas** | Gestor de partidas consola ↔ USB, copia y restauración de toda la NVRAM. |
| 🧰 **Herramientas de la consola** | Prueba de hasta 8 mandos, ajuste de imagen, extracción de ROM y RAM, información completa. |
| 🔄 **Firmware desde la consola** 🟣 **TADEU** | Copia de seguridad y actualización del firmware de la ODE sin abrir el aparato y sin PC. |
| 🎵 **Sonido** | Efectos de sonido, 10 músicas de fondo y volumen en barra. |
| 🌍 **6 idiomas** | Español, English, Português, Français, Italiano y Deutsch, cambiados al instante. |
| 🧭 **Asistente de configuración** | En el primer encendido pregunta lo principal: idioma, cómo ver los juegos, lista o carpetas, pantalla al encender, música, efectos y fondo. 🔵 En el Pico 2 W, también el **Wi-Fi**, la zona horaria y, por último, el mando Bluetooth. |
| 🩺 **Prueba del ODE y del USB** | Dice en lenguaje sencillo qué está bien, qué merece atención y qué hacer. |
| 🎮 **Mandos en la pantalla principal** | Un icono por mando conectado: de cable en cualquier placa, Bluetooth con la batería en el Pico 2 W. |
| 🛠️ **Un solo archivo para preparar el USB** | `generate_usb.py` descarga el arte, lo convierte todo y copia el menú. |

---

## 📸 Pantallas

<table>
<tr>
<td align="center"><b>Menú principal</b><br><img src="github/01-menu-principal.png" width="380"></td>
<td align="center"><b>Descripción del juego</b><br><img src="github/08-descricao.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Lista</b><br><img src="github/02-lista.png" width="380"></td>
<td align="center"><b>Portadas</b><br><img src="github/03-capas.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Carrusel</b><br><img src="github/04-carrossel.png" width="380"></td>
<td align="center"><b>Carrusel FX</b><br><img src="github/05-carrossel-fx.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Vitrina</b><br><img src="github/06-vitrine.png" width="380"></td>
<td align="center"><b>Tira</b><br><img src="github/07-faixa.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Opciones</b><br><img src="github/09-opcoes.png" width="380"></td>
<td align="center"><b>Filtro</b><br><img src="github/10-filtro.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Estadísticas</b><br><img src="github/11-estatisticas.png" width="380"></td>
<td align="center"><b>Información de la consola</b><br><img src="github/13-info-console.png" width="380"></td>
</tr>
</table>

Las pantallas de arriba están en portugués; el menú las muestra en el idioma que elijas.

### Nuevas en la 2.0

<table>
<tr>
<td align="center"><b>Pantalla principal: Homebrew, Wi-Fi y mandos</b><br><img src="github/30-home-2.0.png" width="380"></td>
<td align="center"><b>Homebrew</b><br><img src="github/31-homebrew-lista.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Ficha del Homebrew</b><br><img src="github/32-homebrew-ficha.png" width="380"></td>
<td align="center"><b>Descargando el juego</b><br><img src="github/34-homebrew-baixando.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Wi-Fi: buscar redes</b><br><img src="github/36-wifi-redes.png" width="380"></td>
<td align="center"><b>Mandos Bluetooth</b><br><img src="github/39-bt-controles.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Asistente de configuración</b><br><img src="github/49-assistente.png" width="380"></td>
<td align="center"><b>Probar el ODE y el USB</b><br><img src="github/50-diagnostico.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Chequeo del Pico</b><br><img src="github/54-checkup-pico2w.png" width="380"></td>
<td align="center"><b>Recursos: reloj y plaquita BSS138</b><br><img src="github/56-recursos-bss138.png" width="380"></td>
</tr>
</table>

---

## 🎨 A tu manera

El menú es **totalmente personalizable**. Cada persona deja la 3DO con el aspecto que quiera, y todo se guarda solo en el USB.

| Lo que eliges | Opciones |
|---|---|
| **Cómo ver los juegos** | 6 modos: Lista, Portadas, Carrusel, Carrusel FX, Vitrina, Tira. |
| **El fondo de las pantallas** | 9 fondos: Predeterminado, Fibra de carbono, Acero cepillado, Panal, Rayas, Rejilla, Chapa, Viñeta, Puntos. |
| **Qué aparece en el menú principal** | Favoritos, Recientes, Estadísticas y Último juego: en el menú, dentro de Juegos, en los dos o en ninguno. |
| **La información en pantalla** | Hora, fecha, temperatura, espacio del USB, espacio de la NVRAM, mandos, Wi-Fi y la caja Homebrew: cada una se puede mostrar u ocultar. |
| **Dónde arranca la consola** | Menú principal, Juegos, Favoritos o Recientes. |
| **El orden de la lista** | Nombre, año, género, desarrollador o más jugados; con o sin el artículo delante; recordando o no la última posición. |
| **Qué aparece junto a la lista** | Nada, la portada, la captura o el vídeo del juego. |
| **Qué muestra la descripción** | 10 combinaciones de portada, captura y vídeo. |
| **Los textos** | MAYÚSCULAS, minúsculas o Primera mayúscula; 5 velocidades para los nombres largos; 6 idiomas. |
| **El sonido** | Efectos activados o no, 10 músicas o una al azar, volumen en barra. |
| **El descanso** | Protector de pantalla a los 1, 3, 5 o 10 minutos, o desactivado. |
| **El reloj** | 12 o 24 horas. |

Y para no perder nada: **copia y restauración** de la configuración, los favoritos, los recientes y las estadísticas, y un botón para **volver a los valores predeterminados**.

---

## 🚀 Novedad de la 2.0: el Pico 2 W

La ODE SataTo3DO usa un **Raspberry Pi Pico** para hablar con la 3DO. El **Pico 2 W** tiene el mismo tamaño y los mismos pines, con un chip más nuevo (RP2350) y una **radio Bluetooth y Wi-Fi**. Con él en lugar del Pico y el firmware **TADEU 2.0**, el menú activa todo lo que hay en esta sección.

**Lo que necesitas:**

| Elemento | Para qué |
|---|---|
| **Raspberry Pi Pico 2 W** | En lugar del Pico de la placa de la ODE. Es el cambio que activa el Wi-Fi, el Homebrew, la página y las descargas. |
| **Plaquita conversora de nivel** (BSS138, 4 canales) y 7 cables | Solo para los **mandos Bluetooth**: conecta el Pico al puerto de mando de la consola. [Manual, con el dibujo de los pines](docs/BLUETOOTH.es.md). |
| **Reloj DS3231** (opcional) | Para la fecha, la hora y la hora por internet. [Manual](docs/RTC.es.md). |

Sin la plaquita, todo lo demás funciona: solo los mandos Bluetooth quedan fuera. Y quien sigue con el Pico normal **no pierde nada**: el menú 2.0 funciona igual, solo sin las funciones del sello 🔵.

### 🎮 Mandos Bluetooth

🔵 **PICO 2 W**, con la [plaquita conversora](docs/BLUETOOTH.es.md).

<table>
<tr>
<td align="center"><b>Mandos conectados</b><br><img src="github/39-bt-controles.png" width="380"></td>
<td align="center"><b>Emparejar un mando nuevo</b><br><img src="github/40-bt-parear.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Mapear botones</b><br><img src="github/42-bt-mapear.png" width="380"></td>
<td align="center"><b>Turbo</b><br><img src="github/43-bt-turbo.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Mando, ratón o palanca</b><br><img src="github/44-bt-modo.png" width="380"></td>
<td align="center"><b>Volver al menú con el mando</b><br><img src="github/45-bt-voltar.png" width="380"></td>
</tr>
</table>

- **Hasta 4 mandos** a la vez: DualSense, DualShock 4, Xbox, Switch Pro, 8BitDo y otros.
- **Funcionan en todos los juegos.** El Pico entra por el puerto de mando de la consola, igual que un mando de cable: el juego no nota la diferencia.
- **De cable y Bluetooth juntos**: el mando de cable es el jugador 1 y los Bluetooth van después. Sin mando de cable, el Bluetooth es el jugador 1. El cambio es automático.
- **Emparejar**: *Opciones → Dispositivo ODE → Mandos Bluetooth → Emparejar un mando nuevo*, y pon el mando en modo de emparejamiento (DualSense y DualShock 4: **Share + PS**; Xbox: botón de emparejar; Switch Pro: botón sync). Una vez emparejado, basta con encender el mando.
- **Mapear botones**: para todos los mandos o para uno solo. La pantalla muestra los nombres de los botones de tu mando.
- **Turbo**: Normal o Turbo para cada botón, velocidad en pulsaciones por segundo y un botón del mando para activar y desactivar el turbo.
- **Modo**: Mando, **Ratón** o **Palanca**, por mando, con la velocidad del ratón. Vale en los juegos que aceptan ratón y palanca; en el menú el mando sigue normal.
- **Volver al menú**: la combinación es **personalizable**. Tú eliges los botones (por defecto A + B + C + P + X) y cuántos segundos mantenerlos.
- **Batería**: el icono de cada mando en la pantalla principal muestra la carga, y el **aviso de batería baja** aparece en el valor que elijas (10%, 20% o 30%).

<p align="center"><img src="github/48-bateria.png" width="420" alt="Aviso de batería baja"></p>

### 📶 Wi-Fi

🔵 **PICO 2 W**

<table>
<tr>
<td align="center"><b>Buscar redes</b><br><img src="github/36-wifi-redes.png" width="380"></td>
<td align="center"><b>Contraseña con el teclado en pantalla</b><br><img src="github/37-wifi-teclado.png" width="380"></td>
</tr>
</table>
<p align="center"><img src="github/38-wifi-detalhes.png" width="420" alt="Detalles de la conexión"></p>

- *Opciones → Dispositivo ODE → Wi-Fi*: busca las redes, muestra la señal de cada una y abre el teclado para la contraseña.
- **La red queda guardada** y la consola **se conecta sola al encender** (*Conectar al encender: Sí / No*).
- **Detalles de la conexión**: red, señal, canal, IP, máscara, puerta de enlace, DNS y MAC, y las pruebas de ping, de nombres y de hora.
- **Hora por internet**: con el [reloj DS3231](docs/RTC.es.md) instalado, elige la **zona horaria** y deja activada la *Sincronización automática*.
- La señal del Wi-Fi aparece en la barra de abajo de la pantalla principal.

### 🕹️ Homebrew: descarga y juega

🔵 **PICO 2 W**

<table>
<tr>
<td align="center"><b>La lista</b><br><img src="github/52-homebrew-lista2.png" width="380"></td>
<td align="center"><b>La ficha del juego</b><br><img src="github/53-homebrew-ficha2.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>LINK: el código QR del proyecto</b><br><img src="github/33-homebrew-qr.png" width="380"></td>
<td align="center"><b>La descarga que se cortó continúa</b><br><img src="github/35-homebrew-continuar.png" width="380"></td>
</tr>
</table>

La 3DO tiene una comunidad que sigue haciendo juegos y ports. La caja **Homebrew** de la pantalla principal trae esos juegos a la consola.

1. Abre **Homebrew**. El menú descarga la lista del GitHub del proyecto (la **X** actualiza la lista).
2. Recorre la lista: la portada aparece al lado. **C** abre la **ficha**, con editora, género, año, categoría, tamaño y la descripción en el idioma del menú. ◄ ► pasa de un juego a otro.
3. **A** descarga. El menú comprueba que el juego cabe en el USB y muestra el porcentaje y la velocidad. Si la conexión se corta, la próxima vez pregunta si sigue desde donde se quedó.
4. El juego va a la carpeta `homebrew/` del USB y **ya aparece en tu lista de juegos**, con portada y descripción.
5. En la ficha, **C (LINK)** muestra un código QR con la página del proyecto.

**¿Quieres tu juego en la lista?** La lista es un archivo de texto en el repositorio ([`homebrew/homebrew.txt`](homebrew/homebrew.txt)). Envía un *pull request* o abre una [incidencia](../../issues) con el nombre, el enlace del `.iso`, la portada y la descripción.

Solo entran juegos que sus propios autores distribuyen gratis. **No se proporcionan juegos comerciales ni BIOS.**

### 🌐 La página del ODE en el navegador

🔵 **PICO 2 W**

Con el Wi-Fi conectado, abre en el navegador del móvil o del ordenador la **dirección IP** que el menú muestra en *Opciones → Dispositivo ODE → Wi-Fi*. La página la sirve la propia ODE, en tu red.

- **Opciones del menú**, en los 6 idiomas, con una vista previa de la pantalla principal que cambia mientras las tocas.
- **Portadas y capturas**: mira la que tiene cada juego y envía otra.
- **Juegos**: mira la lista y borra lo que ya no quieres.
- **Estado de la consola**: firmware, espacio del USB y de la NVRAM, Wi-Fi y mandos.

<p align="center"><img src="github/46-senha-pagina.png" width="420" alt="Clave de la página mostrada en la tele"></p>

**Seguridad.** Con *Generar contraseña de acceso: Sí*, la página pide una clave de 4 números que aparece **en la tele**, en cualquier pantalla del menú: solo entra quien está delante de la consola. *Permitir grabar desde la página* activa y desactiva el envío y el borrado de archivos.

### ⬇️ Actualizaciones y medios por internet

🔵 **PICO 2 W**

- **Actualizaciones** (*Opciones → Dispositivo ODE → Actualizaciones*): el menú busca la versión nueva del **menú** y del **firmware**, la descarga, la comprueba y la instala. Con *Buscar al conectar: Sí*, avisa cuando sale una versión.
- **Medios de tus juegos** (*Descargar medios ahora*): el menú mira los juegos de tu USB y descarga sus portadas, capturas y vídeos. Para cada tipo: *Faltantes*, *Actualizar*, *Todas* o *No*.
- **Unir en el paquete**: une las portadas y las capturas descargadas en el `.pak`, que abre más rápido en un USB con muchos juegos.

### 🛡️ Una actualización del firmware que no te deja tirado

<p align="center"><img src="github/47-fw-gravado.png" width="420" alt="Firmware grabado"></p>

- **La consola se reinicia sola** al final (firmware 1.0.9 y 2.0).
- 🔵 **PICO 2 W** — **Dos ranuras (A/B), opcional**: el firmware nuevo va a la ranura que no está en uso. ¿Se fue la luz a la mitad? La ODE arranca con el firmware de antes. ¿El firmware nuevo no funcionó? **Vuelve solo.** *Información del ODE* muestra en qué ranura está el firmware.
- 🔵 **PICO 2 W** — si el archivo se rechaza, el menú **dice el motivo**.
- El menú comprueba que el archivo es de tu placa antes de grabarlo.

### 🔌 Primera instalación en el Pico 2 W

En un **Pico 2 W nuevo**, la primera instalación es por cable USB:

1. Mantén el **BOOTSEL** y conecta el cable al ordenador. Aparece una unidad.
2. Arrastra **`TADEU_PICO2W_2.0.uf2`** a ella. Listo.

Con eso funciona todo: juegos, Wi-Fi, Bluetooth, página y actualización desde el menú.

**Opcional: protección extra (firmware en dos ranuras, A/B).** Sigue esta etapa solo si quieres la protección extra. Con ella, si una actualización falla o se va la luz a la mitad, el ODE vuelve solo a la versión anterior. Sin ella, en ese caso puede hacer falta grabar el firmware otra vez por cable. Se hace una sola vez, **antes** del firmware:

1. Mantén el **BOOTSEL**, conecta el cable y arrastra **`TADEU_PICO2W_2.0_STEP1_TABLE_AB.uf2`**.
2. El Pico se reinicia y **vuelve solo como unidad**. Si no vuelve, mantén el BOOTSEL y conéctalo de nuevo.
3. Arrastra **`TADEU_PICO2W_2.0.uf2`**.

Después de la primera instalación, **actualiza solo desde el menú**.

---

## ⏰ Reloj de tiempo real (RTC)

🟣 **TADEU** 1.0.5 o más nuevo (o 🔵 2.0), con el módulo DS3231.

La 3DO nunca tuvo reloj. Con el firmware **TADEU 1.0.5** y un módulo **DS3231** conectado al Pico de la ODE, pasa a tener:

- **Fecha, hora y temperatura** en el menú principal (cada una se puede ocultar en Opciones).
- **"Jugado: dd/mm/aaaa - hh:mm"** en el panel del último juego, en Recientes y en Estadísticas.
- **Archivos con la fecha correcta** en el USB: las copias de la NVRAM llevan la fecha y la hora en el nombre.
- **Ajuste desde la propia consola**, en *Opciones → Dispositivo ODE → Fecha y hora*, en 12 o 24 horas.
- 🔵 **PICO 2 W** — **Ajuste por internet**, solo al conectar el Wi-Fi, con la zona horaria que elijas.
- **Aviso de pila baja**: si el reloj perdió la hora, el menú avisa al encender y ofrece ajustarla.
- **Formato por idioma**: día/mes/año y °C en español y portugués; mes/día/año y °F en inglés.

Son **4 cables** en el Pico. El paso a paso, con el dibujo de los pines, está en **[docs/RTC.es.md](docs/RTC.es.md)**.

<p align="center"><img src="github/rtc-ds3231-pinos.png" width="560" alt="Conexión del DS3231 en el Pico"></p>

### Detección automática del reloj

Al encender, el menú pregunta a la ODE si existe un reloj y si tiene la hora correcta.

- **Con el módulo instalado**: aparecen la fecha, la hora y la temperatura, y las opciones del reloj entran en el menú.
- **Sin el módulo** (o con el firmware de fábrica): **nada aparece y nada cambia**. No hay reloj a cero, mensaje de error ni opción muerta: el menú queda exactamente como siempre.
- **Con el módulo y la pila baja**: el menú avisa una vez, al encender, y ofrece ajustar la hora.

Para comprobarlo: *Opciones → Dispositivo ODE → Recursos* muestra **Reloj (DS3231): Sí** o **No**.

---

## 🎮 Mandos Bluetooth: la plaquita (BSS138)

🔵 **PICO 2 W**, con una plaquita conversora de nivel de 4 canales (BSS138).

El Pico 2 W habla Bluetooth, pero el puerto de mando de la 3DO trabaja a 5 V y el Pico a 3,3 V. Una **plaquita conversora de nivel**, muy barata, hace de puente entre los dos. Con ella la consola pasa a tener:

- **Hasta 4 mandos Bluetooth**, en todos los juegos, junto con los mandos de cable.
- **Mapa de botones, turbo, ratón y palanca.**
- **Vuelta al menú con el mando**, con la combinación de botones que elijas.
- **Batería de cada mando** en la pantalla principal, con aviso de batería baja.

Son **7 cables**: 5 de la plaquita al Pico (que también da los 3,3 V, los 5 V y la masa) y 2 al puerto de mando. El paso a paso, con el dibujo de los pines, está en **[docs/BLUETOOTH.es.md](docs/BLUETOOTH.es.md)**.

<p align="center"><img src="github/bt-plaquinha-pinos.es.png" width="640" alt="Conexión de la plaquita BSS138 al Pico 2 W y al puerto de mando"></p>

### Sin la plaquita, nada se rompe

- **Con la plaquita**: los mandos Bluetooth emparejados entran por el puerto de mando y juegan.
- **Sin la plaquita**: el menú, el Wi-Fi, el Homebrew, la página y las descargas funcionan con normalidad. Solo los mandos Bluetooth no llegan a la consola.
- **Sin ningún mando Bluetooth conectado**: el Pico no toca el puerto, y el mando de cable funciona como siempre.

---

## 🕹️ Detección automática de la consola

Al encender, el menú lee un tramo de 256 bytes de la BIOS, calcula su firma y descubre en qué aparato está funcionando. Es instantáneo (leer la BIOS entera llevaría unos 8 segundos).

| Consola | Regiones reconocidas |
|---|---|
| **Panasonic FZ-1** | EE. UU., Japón, Europa (PAL), unidades de desarrollo |
| **Panasonic FZ-10** | EE. UU., Japón, Europa (PAL) |
| **GoldStar** | EE. UU. |
| **Sanyo TRY** | Japón |

Con eso el menú:

- muestra la **foto de tu consola** arriba en el menú principal y en la pantalla de éxito de la actualización del firmware;
- informa de consola, región, firma de la BIOS, sistema de vídeo, chips, memoria libre, mandos conectados y módulo FMV en *Opciones → Consola 3DO → Información de la consola*;
- solo ofrece la extracción de la **ROM del FMV** si el módulo existe.

**NTSC o PAL** se pregunta al sistema, y la pantalla se ajusta sola. Una revisión de BIOS que aún no está en la tabla aparece como "Desconocido" y el menú funciona con normalidad, solo que sin la foto.

---

## 🔌 Los firmwares

> [!CAUTION]
> # ⚠️ HAZ UNA COPIA DEL FIRMWARE ORIGINAL ANTES DE INSTALAR EL TADEU
>
> El firmware TADEU se probó en la **Panasonic FZ-1** y en la **FZ-10** con ODE. **En las placas dual (ODE + CD-ROM) de la FZ-10, en GoldStar y en Sanyo todavía se probó poco.** Si algo no funciona en tu consola, la copia es lo que devuelve tu placa a como estaba.
>
> **Guarda una copia del firmware que tiene tu placa hoy. Lleva 5 minutos y solo hay que hacerlo una vez.**
>
> 1. **Descarga `picotool`**, el programa oficial de Raspberry Pi para el Pico (hay versiones listas para Windows, macOS y Linux en el repositorio [pico-sdk-tools](https://github.com/raspberrypi/pico-sdk-tools/releases)).
> 2. **Pon el Pico en modo BOOTSEL**: mantén pulsado el botón BOOTSEL y conecta el cable USB al ordenador. Aparece la unidad **RPI-RP2**.
> 3. **Solo en Windows — instala el controlador con [Zadig](https://zadig.akeo.ie/)**: abre Zadig, elige **RP2 Boot (Interface 1)** en la lista (si no aparece, marca *Options → List All Devices*), selecciona **WinUSB** y haz clic en **Install Driver**. Sin eso `picotool` no ve la placa.
> 4. **Guarda toda la memoria de la placa** (en el Símbolo del sistema, en la carpeta de `picotool`):
>    ```
>    picotool save -a firmware_original.uf2
>    ```
> 5. **Guarda el archivo `firmware_original.uf2` en un lugar seguro**, fuera de la tarjeta del ODE.
>
> **Para volver al firmware original:** pon el Pico en BOOTSEL y arrastra `firmware_original.uf2` a la unidad **RPI-RP2** (o ejecuta `picotool load firmware_original.uf2`).
>
> La *Copia del firmware* que hay en el menú solo funciona **después** de instalar el TADEU. No guarda el firmware de fábrica.

La ODE SataTo3DO tiene un firmware en el Pico de la placa. El menú funciona con tres:

- **De fábrica** — el que ya viene en la placa.
- 🟣 **TADEU 1.0.9** — el nuestro, para el **Raspberry Pi Pico** normal. Opcional. Lo hace todo **mucho más rápido** y activa las funciones con el sello 🟣.
- 🔵 **TADEU 2.0** — el nuestro, para el **Raspberry Pi Pico 2 W**. Hace todo lo que hace el 1.0.9 y activa el Bluetooth, el Wi-Fi y lo que depende de ellos.

El **menú funciona con los tres**: al encender, pregunta a la ODE qué firmware y qué versión hay, y solo muestra lo que ese firmware sabe hacer. Nada se cuelga por falta de una función.

| Función | De fábrica | 🟣 TADEU 1.0.9 (Pico) | 🔵 TADEU 2.0 (Pico 2 W) |
|---|:---:|:---:|:---:|
| Menú completo, 6 vistas, vídeo, favoritos, estadísticas, partidas, 6 idiomas | ✅ | ✅ | ✅ |
| Icono de los mandos de cable en la pantalla principal | ✅ | ✅ | ✅ |
| Lista de juegos rápida (un juego del final del USB abre en 2–4 s en vez de ~30 s) | — | ✅ | ✅ |
| Crear carpetas en el USB desde la consola | — | ✅ | ✅ |
| Espacio libre del USB en el menú | — | ✅ | ✅ |
| Copia y actualización del firmware desde el menú | — | ✅ | ✅ |
| La consola se reinicia sola después de actualizar | — | ✅ | ✅ |
| Reloj, fecha, hora y temperatura (con el DS3231) | — | ✅ | ✅ |
| Optimizar USB, lectura directa (*seek*), portadas y capturas en paquete (.pak) | — | ✅ | ✅ |
| Un solo archivo para todas las placas del mismo Pico (descubre la placa por sí mismo) | — | ✅ Pico normal | ✅ Pico 2 W |
| Mandos Bluetooth, mapa de botones, turbo, ratón y palanca | — | — | ✅ |
| Wi-Fi y hora por internet | — | — | ✅ |
| Homebrew: lista, ficha y descarga | — | — | ✅ |
| Actualización del menú y del firmware por internet | — | — | ✅ |
| Descarga de las portadas, capturas y vídeos de tus juegos | — | — | ✅ |
| Página del ODE en el navegador | — | — | ✅ |
| Firmware en dos ranuras (A/B, opcional), con vuelta automática | — | — | ✅ |
| Carpeta `.3do` | — | — | ✅ |

Comprueba lo que tiene tu ODE en *Opciones → Dispositivo ODE → Recursos*. Todo lo que depende del TADEU está marcado con el sello 🟣 en este documento, y lo que depende del Pico 2 W, con el sello 🔵.

<table>
<tr>
<td align="center"><b>Información del ODE — TADEU</b><br><img src="github/16-ode-tadeu.png" width="380"></td>
<td align="center"><b>Información del ODE — de fábrica</b><br><img src="github/18-ode-fabrica.png" width="380"></td>
</tr>
</table>

### 🟣 Lo que TADEU cambia por dentro

- **Lista por extensión**: los juegos se reconocen por `.cue` y `.iso` sin abrir cada archivo. La comprobación de verdad queda para el momento de jugar.
- **Paginación incremental**: avanzar en la lista continúa desde donde se quedó, en vez de reiniciar la carpeta en cada página.
- **Creación de carpetas** (`.config/`, `saves/`, `roms/`, `firmware/`).
- **Copia de seguridad del firmware**: copia la flash del Pico al USB, verificada byte a byte.
- **Actualización a prueba de fallos**: el firmware nuevo va a una zona de espera, se verifica por CRC y solo entonces se aplica. Si algo sale mal, el firmware actual sigue ahí.
- **Siempre recuperable**: mantén BOOTSEL, conecta el Pico al PC y arrastra un `.uf2`.
- **Número de serie del chip**: el firmware sabe informar el identificador único del Pico.
- **Espacio del USB** (tamaño y libre).
- **Reloj DS3231**: fecha, hora, temperatura y estado de la pila.
- **Un código fuente para las dos placas**: la original (RP2040-Plus, 4 MB) y la clon con un Pico común (2 MB).
- **Un solo archivo para todas las placas del mismo Pico** (desde la 1.0.8): el firmware descubre por sí mismo la dirección de los datos de la placa, en el primer encendido, y guarda el ajuste en la flash del Pico. Actualizar después no lo borra.
- **Optimizar USB o SD** (1.0.7): el ODE comprueba en un instante si las carpetas `covers`, `screenshots`, `videos` y `.config` están al principio de la raíz y, cuando el menú lo pide, las pone todas ahí solo cambiando nombres. No se copia ningún archivo.
- **Lectura directa (*seek*)** (1.0.7): el comando de saltar dentro de un archivo abierto ahora funciona de verdad. El menú lo usa para buscar la descripción del juego; es la base para guardar todas las portadas en un solo archivo.

### 🛠️ Lo que arreglaron la 1.0.9 y la 2.0

Durante el desarrollo de la 2.0 se encontraron defectos antiguos, algunos heredados del firmware original. Todos se corrigieron **en las dos líneas**:

- **Pendrive o HDD que dejaba de leerse** (pantalla negra después del logo, en bucle, hasta apagar y encender varias veces o formatear): era una carrera entre los dos núcleos del Pico al cargar el menú.
- **Biblioteca de archivos nueva, la FatFs R0.16**, con las correcciones de seguridad de 2026.
- **Varios juegos seguidos sin apagar**: los archivos de los juegos anteriores no se cerraban y, después de unos cuantos, ya no abría nada.
- **Menú parado en "Lista guardada..."** después de salir de un juego con el reset.
- **El botón EJECT de la placa en mitad del juego** ahora vuelve al menú y cambia de disco en los juegos de varios discos.

Cada corrección, con lo que pasaba y la causa, está en el **[historial del firmware](docs/FIRMWARE.es.md)**.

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

### ⭐ Un firmware para cada Pico, sin elegir la placa

| Firmware | Sirve en |
|---|---|
| 🟣 **TADEU 1.0.9** | **Todas las placas con el Raspberry Pi Pico normal** (RP2040, **sin Wi-Fi**). |
| 🔵 **TADEU 2.0** | **Todas las placas con el Raspberry Pi Pico 2 W** (**con Wi-Fi**). |

El firmware de un Pico no funciona en el otro, y el menú no deja grabar el archivo equivocado.

> 🆕 **La versión actual para el Pico normal es la TADEU 1.0.9.** Mantiene el firmware único, que llegó en la 1.0.8, y trae las correcciones de lectura del USB: la biblioteca de archivos nueva (FatFs R0.16), el fin de la pantalla negra en bucle con pendrive o HDD y los demás defectos listados en [Lo que arreglaron la 1.0.9 y la 2.0](#️-lo-que-arreglaron-la-109-y-la-20). Quien está en la 1.0.8 puede actualizar desde el menú.

> 🏆 **Ningún otro firmware de ODE de 3DO hace esto.** Ya no existen "DIR-HIGH" y "DIR-LOW": dentro de cada línea el archivo es uno solo, y el firmware descubre tu placa por sí mismo.

Las placas del ODE usan uno de dos chips de dirección de datos (74HC245 en la original Waveshare, 74LVC4245 en las clon como tzmwx y TaiHu), y funcionan con la señal invertida uno respecto al otro. Hasta la 1.0.7 había un archivo para cada uno, y grabar el equivocado dejaba la pantalla negra. La 1.0.8 prueba en el primer encendido, descubre la placa y guarda el ajuste en el Pico. Ocurre **una sola vez**, y actualizar el firmware después no borra el ajuste.

> ⚠️ **¿Pantalla negra la primera vez? ¡Es normal!**
> 1. **No apagues todavía.**
> 2. Espera a que el **LED del Pico parpadee rápido** (10 a 30 segundos).
> 3. Apaga la consola, espera 5 segundos y enciéndela de nuevo.
> 4. El menú abre. El ajuste quedó guardado y **esto no se repite**.
>
> LED parpadeando **despacio** = no pudo guardar. Apaga, enciende y repite.

Compatible con FZ-1, FZ-10, GoldStar y Sanyo; placas solo con el ODE y placas ODE + CD-ROM con interruptor físico; Pico de 2 MB o de 4 MB.

### Solo ODE u ODE + CD-ROM

El menú detecta solo cuántas unidades existen y lo muestra en *Información del ODE* como **"Solo ODE"** u **"ODE + CD-ROM"**. El firmware es el mismo para las dos.

### Placa de expansión (Xport)

El **mismo `boot.iso`** funciona en la ODE del puerto de expansión. El menú reconoce la placa y aplica el ajuste de memoria que necesita.

**USB o SD, solo:** la placa acepta pendrive y tarjeta microSD. El menú descubre cuál de los dos está en uso y cambia los textos de todo el sistema: "Leyendo el USB" pasa a ser "Leyendo la SD", "Información del USB" pasa a ser "Información de la SD", y así sucesivamente.

### 💿 CD de verdad en el Xport, sin quitar la placa

> **El gran destacado de esta versión.** El Xport va en el puerto de expansión y el lector de CD de la consola sigue ahí, pero la consola siempre arranca por el Xport. Hasta ahora, para jugar un disco original había que apagar todo y quitar la placa: el menú de fábrica del Xport no tiene esa función. **Este menú sí.**

<p align="center"><img src="github/20-xport-cd.png" width="820"></p>

Cómo funciona:

1. Con el Xport conectado, la pantalla principal gana la caja **CD**, encima de **Juegos**. Es **gris oscura** cuando no hay disco en el lector y **azul clara** cuando lo hay. (En la ODE interna la caja no aparece: allí no hay lector de CD.)
2. Elige la caja y pulsa **A**. El menú guarda tus listas, para la música y saca el Xport del puerto.
3. **Panasonic FZ-10 (tapa):** la pantalla pide **"Abre la tapa del CD"** y luego **"Cierra la tapa del CD"**. Puedes aprovechar para cambiar el disco.
   **Consolas con bandeja (FZ-1, GoldStar, Sanyo):** el menú ordena al lector abrir y cerrar la bandeja solo; si el lector no obedece, la pantalla pide pulsar el botón de la bandeja.
4. La pantalla muestra **"Cargando el CD..."** y la consola **se reinicia sola en el juego del disco**.

**B** cancela en cualquier paso. Si el disco no arranca, el Xport vuelve al puerto y el menú sigue con normalidad. Para volver al menú después de jugar el CD, apaga y enciende la consola.

> **Estado de las pruebas:** el cambio fue confirmado en consola real en la **Panasonic FZ-10** (abrir y cerrar la tapa lleva la consola al disco). La apertura automática de la **bandeja** en los otros modelos y esta primera versión dentro del menú siguen en pruebas: si algo no funciona en tu consola, [avisa](../../issues).

### Descripción del juego: tú eliges lo que aparece

El **nombre del juego va en la barra de arriba** (si es más largo que la barra, se desplaza despacio). Debajo va la **ficha del juego**: "Jugado: 2x - Última 10/11/2026", **desarrolladora**, **productora**, género, año, país y discos (un icono por disco). En *Opciones > Apariencia > Descripción* cada dato se puede **mostrar u ocultar**. El texto más largo que el espacio **se desplaza solo**, y desplazar la descripción no detiene el vídeo.

La disposición sigue las imágenes elegidas en *Medios > Descripción*: con **una imagen**, queda a la izquierda y la ficha a la derecha; con **dos**, ambas van a la izquierda y la ficha y el texto a la derecha; con **tres** (carátula, captura y vídeo), las imágenes van arriba.

<p align="center"><img src="github/21-descricao-arrumacoes.png" width="820"></p>

---

## 📺 El menú

### Menú principal

Cinco cajas: **Favoritos**, **Juegos**, **Estadísticas**, **Recientes** y **Opciones**, y debajo el panel del **Último juego**, con la portada, el nombre y cuándo se jugó. 🔵 **PICO 2 W** Con el Wi-Fi, entra la sexta caja: **Homebrew**.

- Arriba: la foto de la consola y la barra de espacio de la **NVRAM** (las partidas de la consola).
- 🟣 **TADEU** Al lado, la barra de **espacio del USB o la SD**, con el tamaño y el espacio libre.
- 🟣 **TADEU** Abajo: **fecha, hora y temperatura** (con el reloj instalado).
- En la barra de abajo: un **icono por mando** conectado (negro = de cable; 🔵 azul = Bluetooth, con la batería) y 🔵 la **señal del Wi-Fi**.
- En el panel del último juego: **A** abre la descripción, **P** juega directamente.
- Favoritos, Recientes, Estadísticas y Último juego pueden aparecer en el menú, dentro de Juegos, en los dos o en ninguno.
- Se puede elegir en qué pantalla arranca la consola: Menú principal, Juegos, Favoritos o Recientes.

### 🖼️ Los 6 modos de vista

Elige en *Opciones → Apariencia → Juegos → Vista*.

| Modo | Cómo es |
|---|---|
| **Lista** | Nombres a la izquierda; a la derecha la portada, la captura o el **vídeo** del juego, con año, país, discos y favorito. |
| **Portadas** | Cuadrícula de portadas, la seleccionada con borde rojo. |
| **Carrusel** | Portada grande en el centro y las vecinas más pequeñas a los lados. |
| **Carrusel FX** | El carrusel en perspectiva, con reflejo en el suelo y animación. |
| **Vitrina** | Portada grande a la izquierda y, al lado, editor, desarrollador, género, año, país y la **descripción** entera. |
| **Tira** | La **captura del juego** y la descripción arriba; abajo, una fila de portadas que se desliza. |

En todos: una franja translúcida en la portada con un icono por disco y la estrella de favorito, y un CD en lugar de la portada que falte.

### Botones

| Dónde | Botones |
|---|---|
| **Menú principal** | La cruceta elige · **A** abre · **P** juega el último juego |
| **Juegos** | **A** descripción · **B** vuelve · **C** favorito · **P** juega · **X** filtro · **L / R** salta a la letra anterior / siguiente |
| **Vitrina y Tira** | ◄ ► cambia de juego · ▲ ▼ desplaza la descripción |
| **Descripción** | **P** juega · **B** vuelve · **C** favorito · **X** vídeo o captura a pantalla completa · ◄ ► juego anterior / siguiente · ▲ ▼ desplaza el texto |
| **Favoritos** | **A** descripción · **B** vuelve · **C** quita de favoritos · **P** juega |
| **Recientes y Estadísticas** | Igual que Juegos, con **X** para limpiar la lista |
| **Filtro** | **A** marca · **C** limpia · **B** aplica y vuelve |
| **Opciones** | ▲ ▼ mueve · ◄ ► o **A** cambia · **B** vuelve |

Mantener la cruceta acelera el desplazamiento.

### La lista de juegos

- **Una sola lista o por carpetas**: por defecto, los juegos en subcarpetas (hasta 3 niveles) entran en una sola lista en orden alfabético. La nueva opción **Mostrar juegos: Carpetas** permite navegar por las carpetas de la tarjeta (entra con **A**, vuelve con **B**); una carpeta con un solo juego se vuelve ese juego.
- **Orden**: por nombre, año, género, desarrollador o más jugados. **L / R** salta de grupo en grupo (letra, año, género…).
- **Artículo delante**: muestra "The Need for Speed" en vez de "Need for Speed, The".
- **Multidisco**: los discos de un juego son una sola entrada (hasta 6 iconos, por número o por letra). Al jugar, todos entran en la cola de la ODE.
- **Hasta 800 juegos** en el mismo USB.
- **Recordar la posición**: al abrir Juegos, la selección vuelve al último juego jugado.
- **Lista guardada**: el menú puede guardar la lista de juegos y arrancar mucho más rápido (*Leer al encender*: Sí, Solo si hay nuevos, No).
- **Los nombres largos** se desplazan solos, en 5 velocidades.
- **Formatos de juego**: `.iso` y `.cue` + `.bin`. El generador convierte `.chd` en el PC.

### Descripción del juego

Portada, captura y vídeo del juego (eliges la combinación entre 10), género, año, país, desarrollador y la descripción completa. **X** abre el vídeo o la captura a pantalla completa.

### Juego iniciando

Al pulsar **P** aparece la tarjeta del juego: portada, nombre, género, año y país, cuántas veces se jugó y, en juegos de varios discos, "N discos añadidos a la cola".

### ⭐ Favoritos, 🕑 Recientes y 📊 Estadísticas

- **Favoritos**: **C** marca y desmarca, con la animación y el sonido de la estrella.
- **Recientes**: los últimos juegos. 🟣 **TADEU** Con el reloj, también la fecha y la hora de cada uno.
- **Estadísticas**: ranking de los más jugados, con el total de juegos y de partidas.
- Todo se guarda en el USB, en `.config/`, y entra en la copia de la configuración.

### 🔎 Filtro

**X** en la lista de juegos abre dos columnas, **Género** y **País**. Marca los que quieras en cada una; abajo aparece cuántos juegos pasan el filtro.

---

## ⚙ Opciones — el menú entero

Haz clic en cada sección para abrirla. Todo se guarda solo en el USB (`.config/3doconfig.ode`).

<details>
<summary><b>🎨 Apariencia</b></summary>

En la consola, esta sección es un acordeón: abre un grupo cada vez.

<details>
<summary>Menú principal</summary>

| Opción | Valores | Qué hace |
|---|---|---|
| Favoritos | Menú y Juegos · Menú Principal · Juegos · Desactivado | Dónde aparece la entrada de Favoritos. |
| Recientes | ídem | Dónde aparecen los Recientes. |
| Estadísticas | ídem | Dónde aparecen las Estadísticas. |
| Último jugado | ídem | Panel del último juego en el menú y entrada "Último" arriba en Juegos. |
| Hora | Mostrar · Ocultar | 🟣 **TADEU** Solo aparece con el reloj. |
| Fecha | Mostrar · Ocultar | 🟣 **TADEU** Solo aparece con el reloj. |
| Temperatura | Mostrar · Ocultar | 🟣 **TADEU** Solo aparece con el reloj. |
| Espacio del USB | Mostrar · Ocultar | 🟣 **TADEU** 1.0.4 o más nuevo. |
| Espacio de la NVRAM | Mostrar · Ocultar | Memoria de partidas de la consola. |
| Controles | Mostrar · Ocultar | Los iconos de los mandos conectados, en la barra de abajo. En todas las placas. |
| Wi-Fi | Mostrar · Ocultar | 🔵 **PICO 2 W** La señal del Wi-Fi en la barra de abajo. |
| Homebrew | Mostrar · Ocultar | 🔵 **PICO 2 W** La caja Homebrew. |
| Pantalla al encender | Menú principal · Juegos · Favoritos · Recientes | Dónde empieza la consola. |

</details>

<details>
<summary>Juegos</summary>

| Opción | Valores | Qué hace |
|---|---|---|
| Vista | Lista · Portadas · Carrusel · Carrusel FX · Vitrina · Tira | El modo de ver los juegos. |
| Ordenar por | Nombre · Año · Género · Desarrollador · Más jugados | El orden de la lista. |
| Recordar la posición | Activado · Desactivado | Abre Juegos en el último juego jugado. |
| Artículo delante | Activado · Desactivado | "The Need for Speed" en vez de "Need for Speed, The". |
| Velocidad del nombre | Muy lenta · Lenta · Normal · Rápida · Muy rápida | Desplazamiento de los nombres largos. |
| Letras | MAYÚSCULAS · minúsculas · Primera mayúscula | Cómo se escriben los textos. |

</details>

<details>
<summary>Medios</summary>

| Opción | Valores | Qué hace |
|---|---|---|
| Lista | Desactivado · Portada · Captura · Vídeo | Qué aparece junto a la lista (solo en el modo Lista). |
| Descripción | Desactivado · Portada · Portada + Captura · Portada + Captura + Vídeo · Portada + Captura / Vídeo · Portada + Vídeo · Captura · Captura + Vídeo · Captura / Vídeo · Vídeo | Qué muestra la pantalla de descripción. |
| Formato de las portadas | Original · Ambilight · Fondo negro · Estirada | Cómo aparece la portada que no tiene la proporción de la caja (long box, caja de CD). Ver [Formato de las portadas](#formato-de-las-portadas). |

</details>

<details>
<summary>Pantalla</summary>

| Opción | Valores | Qué hace |
|---|---|---|
| Tema | 3DO | El tema de colores. |
| Fondo | Predeterminado · Fibra de carbono · Acero cepillado · Panal · Rayas · Rejilla · Chapa · Viñeta · Puntos | El fondo de todas las pantallas. |
| Protector de pantalla | Desactivado · 1 · 3 · 5 · 10 minutos | El logo de 3DO y las consolas paseando por la pantalla. |

</details>

</details>

<details>
<summary><b>🎵 Audio</b></summary>

| Opción | Valores | Qué hace |
|---|---|---|
| Efectos de sonido | Activado · Desactivado | Sonidos al moverse, volver, marcar favorito. |
| Música de fondo | Desactivada · Órbita · Pixel Rush · Neon Drive · Nebulosa · Arcade · Deserto · Templo · Horizonte · Caravana · Aurora · Aleatoria | 10 pistas, o una al azar cada vez que enciendes. |
| Volumen de la música | Barra de 0 a 10 | Cambia al instante, con la música sonando. |

</details>

<details>
<summary><b>💾 Almacenamiento y Partidas</b></summary>

| Elemento | Qué hace |
|---|---|
| **Gestor de almacenamiento** | Dos pestañas, **Consola (NVRAM)** y **USB (saves/)**. Copia una partida o todas de un lado al otro y borra partidas de la consola. **L / R** cambia de pestaña. |
| **Copia de seguridad de la NVRAM** | Copia toda la memoria de partidas (32 KB) a `saves/`. 🟣 **TADEU** Con el reloj, el archivo lleva la fecha y la hora en el nombre. |
| **Restaurar la copia de la NVRAM** | Devuelve la última copia a la consola. |
| **Diagnóstico de la NVRAM** | Espacio usado, partidas y si la memoria está formateada. |

</details>

<details>
<summary><b>🔌 Dispositivo ODE</b></summary>

| Elemento | Qué hace |
|---|---|
| **Información del ODE** | Firmware, versión, placa, tipo (Solo ODE u ODE + CD-ROM), reloj, temperatura y portadas en memoria. |
| **Recursos** | Dice "Sí" o "No" para cada función de tu ODE: reloj, temperatura, espacio del USB, lista rápida, copia y actualización. |
| **Información del USB** | Juegos, discos y velocidad de lectura. 🟣 **TADEU** También el tamaño y el espacio libre. |
| **Leer el USB de nuevo** | Vuelve a leer la lista de juegos. |
| **Leer al encender** | Sí · Solo si hay nuevos · No. Con la lista guardada la consola arranca más rápido. |
| **Optimizar USB** 🟣 **TADEU 1.0.7** | Revisar al inicio · Apagado. Con microSD el menú muestra "Optimizar SD". Al encender, el menú comprueba si las carpetas de medios están al principio de la tarjeta; si no, pregunta si puede optimizar. |
| **Optimizar ahora** 🟣 **TADEU 1.0.7** | Hace la optimización al momento: mueve las carpetas de medios al principio de la tarjeta y vuelve a leer la lista de juegos. Tarda hasta 30 s. |
| **Copia de seguridad del firmware** 🟣 **TADEU** | Copia el firmware de la ODE a `firmware/` en el USB. |
| **Actualizar firmware** 🟣 **TADEU** | Graba `firmware/update.ode` (o `.uf2`, o `.3do`), muestra la **versión actual** y la **versión nueva** antes de grabar, después el porcentaje y la velocidad; **B** cancela antes de aplicar. Al final la consola **se reinicia sola** (firmware 1.0.9 y 2.0). 🔵 En el Pico 2 W el firmware va a la otra ranura (A/B) y vuelve solo si no funciona. |
| **Fecha y hora** 🟣 **TADEU** | Solo aparece con el reloj. Ajusta la fecha y la hora y elige 12 o 24 horas. |
| **Probar el ODE y el USB** | Una línea por elemento (firmware, juegos, velocidad, formato, espacio, portadas, NVRAM, Wi-Fi), en verde, amarillo o rojo, con lo que hay que hacer. **C** muestra los detalles técnicos; graba un informe en el USB. |
| **Mandos Bluetooth** 🔵 | Lista de los conectados, emparejar, prueba de botones y olvidar los mandos. |
| **Aviso de batería baja** 🔵 | Apagado · 10% · 20% · 30%. |
| **Mapear botones** · **Turbo** · **Modo y ratón** · **Volver al menú con el mando** 🔵 | Los ajustes de los mandos Bluetooth. [Ver](#-mandos-bluetooth). |
| **Wi-Fi** 🔵 | Buscar redes, conectar, detalles y pruebas. |
| **Conectar al encender** 🔵 | Sí · No. |
| **Generar contraseña de acceso** 🔵 | No · Sí. La página del ODE pide la clave que aparece en la tele. |
| **Permitir grabar desde la página** 🔵 | Sí · No. |
| **Actualizaciones** 🔵 | Busca, descarga e instala el menú y el firmware nuevos. |
| **Buscar al conectar** 🔵 | Sí · No. |
| **Portadas** · **Pantallas** · **Videos** 🔵 | Faltantes · Actualizar · Todas · No: lo que trae *Descargar medios ahora*. |
| **Unir en el .pak** 🔵 | Automático · Sí · No. |
| **Descargar medios ahora** · **Unir en el paquete ahora** 🔵 | Lo hacen al momento. |
| **Zona horaria** · **Sincronización automática** 🔵 | La hora por internet (con el DS3231). |

</details>

<details>
<summary><b>🕹️ Consola 3DO</b></summary>

| Elemento | Qué hace |
|---|---|
| **Información de la consola** | Consola, región, firma de la BIOS, vídeo, procesador, chips (MADAM, CLIO y el encoder de vídeo: Brooktree BT9101/BT9103, ANVIL o VP536), DRAM, VRAM, NVRAM, mandos conectados y módulo FMV. |
| **Ajuste de imagen** | Patrón de prueba con cuadrícula, barras de color y el borde del área visible. |
| **Prueba del control** | Foto del mando; cada botón se enciende con el color de quien lo pulsó. **Hasta 8 mandos**, cada uno con su color, de cable o Bluetooth. Mantén A + B + C durante 5 s para salir. |
| **ROM del sistema** | Graba la BIOS de la consola en `roms/`. |
| **ROM de la fuente** | Graba la ROM de fuentes en `roms/`. |
| **ROM del FMV** | Solo aparece si el módulo FMV está conectado. |
| **Memoria RAM** | Graba la RAM en `roms/`. |

Las grabaciones muestran el porcentaje en la barra y, al final, el tamaño y el tiempo empleado.

</details>

<details>
<summary><b>🌐 General</b></summary>

| Elemento | Qué hace |
|---|---|
| **Idioma** | Español · English · Português · Français · Italiano · Deutsch. Cambia al instante. |
| **Acerca de** | Versión del menú, firmware y versión de la ODE y los agradecimientos. |
| **Copia de seguridad de la configuración** | Guarda en el USB una copia de la configuración, los recientes, los favoritos y las estadísticas. |
| **Restaurar la copia** | Recupera la copia guardada. |
| **Restaurar los valores predeterminados** | Devuelve las opciones a sus valores. Favoritos, recientes y estadísticas no cambian. |
| **Asistente de configuración** | Abre de nuevo el asistente del primer encendido. |

</details>

---

## 🎬 Medios: portadas, capturas y vídeo

Todo se prepara en el PC con `generate_usb.py` y queda **en la raíz del USB**, con el mismo nombre que el archivo del juego.

| Carpeta | Formato | Tamaño | Dónde aparece |
|---|---|---|---|
| `covers/small/` | CEL de 16 bits | hasta 56 × 78 | Cuadrícula de Portadas y panel del último juego |
| `covers/large/` | CEL de 16 bits | hasta 100 × 140 | Lista, carruseles, Vitrina, Tira y descripción |
| `screenshots/medium/` | CEL de 16 bits | hasta 120 × 90 | Lista, Tira y descripción |
| `screenshots/large/` | CEL de 16 bits | hasta 304 × 228 | Pantalla completa (X en la descripción) |
| `videos/` | **Cinepak** (`.cvd`) | de 80 × 60 a 320 × 240 | Lista, descripción y pantalla completa |

### Formato de las portadas

Las portadas se graban **en la proporción de la propia portada**: una long box queda cerca de 76 × 140, una caja de CD cerca de 100 × 87, y la portada común ocupa los 100 × 140 enteros. En *Opciones → Apariencia → Medios → Formato de las portadas* eliges cómo muestra el menú las que no ocupan toda la caja:

| Formato | Cómo queda |
|---|---|
| **Original** (predeterminado) | La portada en su proporción, con el marco alrededor. |
| **Ambilight** | La portada en el centro y un brillo en los colores de la propia portada llenando el resto. |
| **Fondo negro** | La portada en el centro y el resto en negro. |
| **Estirada** | La portada estirada a toda la caja, como era hasta la 1.3. |

<p align="center"><img src="github/22-formato-das-capas.png" width="820" alt="Los cuatro formatos de las portadas"></p>

Vale en todas las pantallas (Lista, Portadas, carruseles, Vitrina, Tira, descripción y la portada pequeña del menú principal). En la Lista, la portada siempre empieza a la altura de la primera línea de juegos. Las imágenes se reducen con la media de toda el área de la imagen original, con nitidez leve y sin tramado.

### Vídeo en Cinepak

La vista previa en vídeo usa **Cinepak**, el mismo códec de los juegos de 3DO, con un decodificador propio dentro del menú.

- **Tamaños**: `mini` 80 × 60 · `box` 128 × 96 · `small` 160 × 120 (predeterminado) · `medium` 240 × 180 · `large` 320 × 240.
- **Predeterminado**: 15 fotogramas por segundo, 20 segundos, calidad 4 (de 1 a 31; menor es mejor y más grande).
- **Ya listos**: los vídeos de este repositorio ya están convertidos con esos valores; el generador solo los copia. Quien convierta sus propios vídeos elige el tamaño, los fotogramas por segundo y la duración.
- **Sin sonido**, leído de principio a fin directamente del USB.
- La conversión la hace el generador con **ffmpeg**, un vídeo por núcleo del PC a la vez.
- El vídeo se reproduce en la caja de la lista, en la descripción y a pantalla completa. Cualquier botón lo detiene.

### Textos de los juegos

`.config/3dogamesdetails.ode` contiene el año, el género, el desarrollador, el editor y la descripción de cada juego. Año, género y desarrollador se leen una vez al encender; la descripción se lee cuando se muestra.

---

## 🛠️ Preparar el USB / SD

### Desde el navegador (recomendado)

Abre **[https://cyberrep.github.io/3doode/](https://cyberrep.github.io/3doode/)**, elige tu USB / SD y la página copia el menú, las portadas, las capturas, los vídeos y los textos de tus juegos, ya listos. Funciona en Chrome y Edge en el ordenador, y la propia página tiene el botón **Cómo usar**. 📖 **[Manual de la página, paso a paso](docs/SITE.es.md)**

Para convertir juegos (`.chd`, `.iso`), convertir tus propios vídeos o usar otro navegador, usa el generador de abajo.

### Con el generador (avanzado)


Descargas **un único archivo**. Hace todo lo demás con un asistente paso a paso (la primera pregunta es el idioma):

- **descarga el arte que falte** y genera las **portadas** y las **capturas** en los dos tamaños;
- convierte los **vídeos** a Cinepak;
- genera los **textos de los juegos** (año, género, desarrollador, editor, descripción);
- convierte **`.chd` → `.bin/.cue`** y, si quieres, **`.iso` → `.bin/.cue`**;
- renombra discos con nombre genérico y **organiza** los juegos (en la raíz o en carpetas por letra);
- **copia el `boot.iso`** a la raíz del USB;
- crea el archivo de opciones ya en tu idioma;
- pregunta **qué Pico tienes** (normal o Pico 2 W) y **descarga y prepara el firmware** correcto.

**Nunca borra** tus archivos.

### Requisitos

- **Python** y, para convertir vídeos, **FFmpeg**. El [manual del generador](docs/MANUAL.es.md) trae los comandos listos para copiar y pegar en PowerShell.

### Paso a paso

1. Ejecuta `py generate_usb.py` y sigue el asistente.
2. Pon el USB en la ODE y enciende la consola.
3. (Opcional) Para instalar el **firmware TADEU** por primera vez: mantén BOOTSEL, conecta el Pico al PC y arrastra el `.uf2` de tu Pico a la unidad que aparece. En el **Pico 2 W** hay una etapa opcional de protección extra ([Primera instalación en el Pico 2 W](#-primera-instalación-en-el-pico-2-w)). Después, las actualizaciones se hacen desde el menú (y, en el Pico 2 W, por internet). ⚠️ **Antes, haz la copia del firmware original** (mira el aviso en *Los firmwares*).
4. (Opcional) Instala el **[reloj DS3231](docs/RTC.es.md)**.
5. (Opcional, Pico 2 W) Instala la **[plaquita de los mandos Bluetooth](docs/BLUETOOTH.es.md)**.

El manual completo del generador está en **[docs/MANUAL.es.md](docs/MANUAL.es.md)**.

---

## 📂 Cómo queda el USB / SD

### 🔵 Estructura nueva: la carpeta `.3do`

En el **Pico 2 W** (firmware TADEU 2.0), todo lo que es del menú queda dentro de **una sola carpeta, la `.3do`**. La raíz del pendrive queda limpia: solo la `boot.iso` y tus juegos.

```
boot.iso                 el menú
Juego (USA).iso          tus juegos (.iso o .cue + .bin), en la raíz o en carpetas
homebrew/                los juegos descargados desde la pantalla Homebrew
.3do/                    la carpeta principal del menú
├── config/
├── covers/
├── screenshots/
├── videos/
├── saves/
├── roms/
├── firmware/
└── temp/
```

| Carpeta | Qué guarda |
|---|---|
| **`.3do/`** | **La carpeta principal.** Todo lo que el menú lee y graba está aquí dentro. |
| `.3do/config/` | Tus opciones (`3doconfig.ode`), los ajustes de los mandos (`3docontroller.ode`), favoritos, recientes, estadísticas, los textos de los juegos, la lista de juegos guardada, la lista del Homebrew y las copias de seguridad. |
| `.3do/covers/` | Las portadas: `small/` (hasta 56 × 78), `large/` (hasta 100 × 140) y los paquetes `.pak`, incluido el de las portadas del Homebrew. |
| `.3do/screenshots/` | Las capturas de los juegos: `medium/` y `large/` (pantalla completa). |
| `.3do/videos/` | Las vistas previas en vídeo (Cinepak, `.cvd`). |
| `.3do/saves/` | Las partidas copiadas de la consola y las copias de la NVRAM. |
| `.3do/roms/` | La BIOS, la ROM de fuentes, la ROM del FMV y la RAM extraídas de la consola. |
| `.3do/firmware/` | La copia del firmware de la ODE y el archivo de actualización. |
| `.3do/temp/` | Las descargas en curso. Una descarga que se cortó continúa desde aquí. |

**El cambio es automático.** En el primer encendido con el Pico 2 W, el menú crea la `.3do` y mueve dentro las carpetas antiguas de la raíz (`.config`, `covers`, `screenshots`, `videos`, `saves`, `roms` y `firmware`). Es instantáneo: no se copia ni se borra nada, y tus opciones, favoritos y partidas siguen valiendo.

La página web y el generador ya graban en este formato cuando el pendrive es de un Pico 2 W.

### Estructura de las otras placas

En las **otras placas** (firmware de fábrica y TADEU 1.0.x):

```
boot.iso                 el menú
Juego (USA).iso          tus juegos (.iso o .cue + .bin), en la raíz o en carpetas
covers/small/            portadas hasta 56x78
covers/large/            portadas hasta 100x140
screenshots/medium/      capturas pequeñas
screenshots/large/       capturas grandes (pantalla completa)
videos/                  vistas previas en Cinepak (.cvd)
.config/                 opciones, favoritos, recientes, estadísticas, textos de los juegos,
                         lista guardada y las copias de seguridad (.bak)
saves/                   partidas copiadas de la consola y copias de la NVRAM
roms/                    ROM y RAM extraídas de la consola
firmware/                copia del firmware y el archivo de actualización
```

## 📦 Qué hay en este repositorio

```
boot/        el menú (boot.iso) — siempre la última versión
firmware/    el firmware TADEU (.uf2): 1.0.9 para el Pico normal (sin Wi-Fi) y 2.0 para el Pico 2 W (con Wi-Fi)
media/       portadas, capturas y vídeos ya convertidos para la tarjeta, y la base de textos de los juegos
homebrew/    la lista de los juegos de la pantalla Homebrew (homebrew.txt)
tools/       el generador (generate_usb.py) y las herramientas del PC
docs/        los manuales (página web, generador, reloj DS3231, mandos Bluetooth) y el historial del firmware
```

---

## 🙏 Créditos

Hecho sobre el trabajo de dos personas, a quienes agradezco:

- **[Fixel](https://github.com/fixelsan/3do-ode-firmware)** — la placa ODE y el driver de la ODE.
- **[FCare / SataTo3DO](https://github.com/FCare/SataTo3DO)** — el firmware base, del que nació TADEU.

🏆 **Un agradecimiento especial a MNEMO**, que creó la **primera ODE de la 3DO** y abrió el camino para todas las demás.

También usamos:

- **[Bluepad32](https://github.com/ricardoquesada/bluepad32)**, de Ricardo Quesada — los mandos Bluetooth del firmware TADEU 2.0.
- **Los autores de los homebrews** de la lista, que siguen haciendo juegos para la 3DO, y **[archive.org](https://archive.org/)**, que aloja los archivos.
- **[libretro-thumbnails](https://github.com/libretro-thumbnails/The_3DO_Company_-_3DO)** — parte de las portadas y capturas que descarga el generador.
- **[3do-devkit](https://github.com/trapexit/3do-devkit)**, de trapexit — el kit de desarrollo con el que se compila el menú.
- **[FFmpeg](https://ffmpeg.org/)** — la conversión de los vídeos a Cinepak.
- **[Pillow](https://python-pillow.org/)** y **[NumPy](https://numpy.org/)** — las imágenes y la conversión de discos en el generador.
- **chdman** (del proyecto MAME) — la conversión de los juegos en `.chd`.
- **Wikipedia** — el editor de cada juego.

### 🧪 Probadores

Gracias a quienes probaron cada versión en una consola de verdad:

- **[NandoGames](https://www.youtube.com/@NandoGamesBrasil)**
- **Luiz Ganso**
- **Otávio Augusto**

El menú se desarrolla desde el **10 de octubre de 2026**. La versión 1.0 se reescribió desde cero en noviembre de 2026.

Los juegos y la BIOS **no** se incluyen.

## 📝 Historial

El historial del menú y de las herramientas está en **[CHANGELOG.es.md](CHANGELOG.es.md)**, y el del firmware, en **[docs/FIRMWARE.es.md](docs/FIRMWARE.es.md)**.

---

## 💛 Sobre el proyecto

**Hecho con cariño** por uno de los mayores coleccionistas de 3DO de Brasil — años metido en la consola, estudiando y probando cada detalle (con una ayudita de Claude por el camino).

🔧 También estoy trabajando para que funcione en la **ODE de MNEMO**.

☕ **¿Te gusta el proyecto? Puedes apoyarlo con una donación:**

- PayPal: `compras@rodrigotadeu.com.br`
- Pix (clave aleatoria): `7337eb1c-74f0-4d14-97bb-b49ff0265869`

## ⚖️ Licencia

**Uso personal y gratuito.** No está permitido modificar, descompilar, hacer ingeniería inversa, vender (ni entregar junto con un producto que se vende) o usar este proyecto para entrenar inteligencia artificial. El texto completo está en **[LICENSE.md](LICENSE.md)**; las partes hechas por otras personas y sus licencias están en **[THIRD-PARTY.md](THIRD-PARTY.md)**.

Los medios (portadas, capturas, vídeos) provienen de colecciones públicas y son para uso personal.

> ⚠️ **Firmware del Pico 2 W y Bluetooth:** la parte de Bluetooth usa **BTstack** (BlueKitchen), libre para uso personal y no comercial. **Vender placas con el firmware del Pico 2 W** depende de la licencia de BTstack: revísala antes de vender. Detalles en [THIRD-PARTY.md](THIRD-PARTY.md).
