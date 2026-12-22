# 🎮 3DO ODE — Menu, Firmware and Media

**English** · [Português](README.pt.md) · [Español](README.es.md)

Menu (`boot.iso`), firmware and tools for the **SataTo3DO ODE** of the 3DO, by **Rodrigo Tadeu "CyberRep"**. The menu comes in **6 languages** (English, Português, Español, Français, Italiano, Deutsch), runs in **NTSC and PAL** and works on **any board**: with the factory firmware, with our **TADEU** on the Raspberry Pi Pico and, now, with **TADEU 2.0 on the Raspberry Pi Pico 2 W**.

> 🚀🔥 **NEW IN 2.0 — THE 3DO NOW HAS BLUETOOTH AND WI-FI!** Swap the Pico on your board for a **Raspberry Pi Pico 2 W** and the console gains **wireless controllers** (DualSense, Xbox, Switch Pro, 8BitDo...), **Wi-Fi**, **Homebrew downloads straight on the console**, a **settings page on your phone** and **menu and firmware updates over the internet**. No other 3DO ODE does this. [See everything](#-new-in-20-the-pico-2-w).

> 🕹️ **Homebrew: download and play.** A new tile on the main screen opens the list of games made by the community, with cover, details and a QR code of the project. Press **A** and the game goes to your USB. [How it works](#️-homebrew-download-and-play).

> 💿 **EXCLUSIVE — PLAY YOUR ORIGINAL CDs WITH THE XPORT PLUGGED IN, STRAIGHT FROM THE MENU!** Anyone using the expansion board (Xport) has always had to **power off and pull the board out** to play a real disc: the Xport factory menu cannot do it. Now the menu shows a **CD** tile on the main screen: press **A**, open and close the lid, and the 3DO **restarts by itself into your disc**. Nothing to unplug. [How it works](#-real-cds-on-the-xport-without-removing-the-board).

> ⏰ **The first 3DO ODE in the world with a real-time clock (RTC).** With a cheap DS3231 module soldered to 4 points, your 3DO shows the date, the time and the temperature, and remembers when each game was played. [See how to install it](docs/RTC.md).

> 🌐 **Start here — prepare your USB / SD in the browser, nothing to install:** **[https://cyberrep.github.io/3doode/](https://cyberrep.github.io/3doode/)** (Chrome or Edge on a computer). 📖 [Page manual](docs/SITE.md)

> **Prefer to do it on the PC, or need to convert games?** Run **`generate_usb.py`** — a **single file** that does everything else: it downloads the art, converts covers, screenshots and videos, builds the game texts and **copies `boot.iso` (the menu)** to the USB.

**Current versions:** menu **2.0** · firmware **TADEU 2.0** (Pico 2 W) and **TADEU 1.0.9** (Pico) · [menu history](CHANGELOG.md) · [firmware history](docs/FIRMWARE.md)

> ⭐ **Two firmwares, one for each Pico.** **TADEU 1.0.9** for every board with the **regular Pico** (RP2040, no Wi-Fi) and **TADEU 2.0** for every board with the **Pico 2 W** (with Wi-Fi). Each one finds out your board by itself, at the first power on: no more choosing DIR-HIGH or DIR-LOW. [Read more](#-one-firmware-for-each-pico-no-board-to-choose)

> 🟣 **TADEU** — this badge marks, throughout the text, what **only exists with the TADEU firmware**. Everything without the badge also works on the factory firmware. The menu finds out by itself what your ODE has and **only shows what works**: nothing appears half-done and nothing fails for lack of a feature.

> 🔵 **PICO 2 W** — this badge marks what needs the **Raspberry Pi Pico 2 W** with the **TADEU 2.0** firmware: Bluetooth, Wi-Fi, Homebrew, the ODE page and downloads. Whoever has the Pico 2 W also has everything with the 🟣 badge.

---

## ✨ Highlights

| | |
|---|---|
| 🎮 **Bluetooth controllers** 🔵 **PICO 2 W** | Up to 4 wireless controllers, together with the wired ones. Button mapping, turbo, mouse, flightstick and back to the menu from the controller. [See](#-bluetooth-controllers). |
| 📶 **Wi-Fi** 🔵 **PICO 2 W** | Saved network, connection at power on, time from the internet and signal on the main screen. [See](#-wi-fi). |
| 🕹️ **Homebrew** 🔵 **PICO 2 W** | The list of community games on the console: choose, download and play. [See](#️-homebrew-download-and-play). |
| 🌐 **ODE page** 🔵 **PICO 2 W** | The menu options, the covers and the games from your phone's browser, with an access code shown on the TV. [See](#-the-ode-page-in-your-browser). |
| ⬇️ **Updates over the internet** 🔵 **PICO 2 W** | Menu, firmware, covers, screenshots and videos downloaded by the console itself. [See](#️-updates-and-media-over-the-internet). |
| 💿🔥 **Real CDs on the Xport** | **Only in this menu.** With the expansion board plugged in, a **CD** tile shows up on the main screen and takes the console to the disc in the drive, without removing the board. [See](#-real-cds-on-the-xport-without-removing-the-board). |
| ⏰ **Real-time clock** 🟣 **TADEU** | Date, time and temperature on screen and "played on" for each game. The clock is **detected automatically**: without the module, nothing appears and nothing changes. [Installing the DS3231](docs/RTC.md). |
| 🎨 **Fully customizable** | You build your own menu: 6 view modes, 9 backgrounds, what appears on each screen, the list order, the screen the console starts on. [See everything](#-your-way). |
| 🕹️ **Recognizes your console** | Reads the BIOS and shows the picture of your machine: Panasonic FZ-1, FZ-10, GoldStar or Sanyo TRY, with region and NTSC/PAL. |
| 🔌 **Works on any board** | You do not need to change the firmware or the board to use the menu. With TADEU it gets faster and gains the features with the 🟣 badge; with the Pico 2 W, the ones with the 🔵 badge. |
| 🧩 **One menu for both Picos** | The **same `boot.iso` 2.0** runs on the **regular Pico (RP2040)** and on the **Pico 2 W (RP2350)**. The menu finds out which one it is and shows only what your board has. Only the firmware differs: **TADEU 1.0.9** on the regular Pico, **TADEU 2.0** on the Pico 2 W. |
| 🌍 **6 languages** | English, Português, Español, Français, Italiano and Deutsch. |
| 💿 **One `boot.iso` for everything** | The same file serves the internal ODE and the expansion board (Xport), in NTSC and PAL. |

### 🟣 What only the TADEU firmware does

| | |
|---|---|
| ⚡ **Fast game list** | Games are recognized without opening each file. A game at the end of the USB starts in 2 to 4 s instead of about 30 s. |
| 📊 **USB or SD space** | Size and free space of the media, as a bar, on the main menu. |
| 📁 **Folder creation** | The console creates the folders it needs by itself (`.config`, `saves`, `roms`, `firmware`). |
| ⏰ **Real-time clock** | Date, time and temperature, with the DS3231 module. Detected automatically. |
| 🗓️ **Files with date and time** | Everything the console writes to the USB gets the right date. |
| 💾 **Firmware backup** | Copies the ODE firmware to the USB, from the menu. |
| 🔄 **Update from the menu** | Writes the new firmware without opening the console and without a PC, checking it before applying. |
| 🚀 **Optimize USB** | Puts the cover, screenshot and video folders at the start of the card, where the ODE finds them at once. Covers open much faster on cards with many games. Takes up to 30 s, only once, and neither copies nor deletes anything. (firmware 1.0.7) |
| 🎯 **Direct reading (*seek*)** | The ODE jumps to any point of an open file. The menu goes straight to a game's text without reading the descriptions file from the start. (firmware 1.0.7) |
| 📦 **Covers and screenshots in a pack** | All covers in a single file, and the screenshots in another: the menu goes straight to the image. Built by the web page. (firmware 1.0.7) |
| ⭐ **One firmware for every board of your Pico** | One file for the regular Pico and one for the Pico 2 W: the firmware finds out the board by itself at the first power on and keeps the setting. No more choosing DIR-HIGH or DIR-LOW. (since firmware 1.0.8) |
| 🛠️ **USB reading fixed** | New file library (FatFs R0.16) and no more looping black screen with a USB drive or HDD that used to work. (firmware 1.0.9) |
| 🔁 **Restarts by itself** | After updating the firmware from the menu, the console restarts without you turning it off. (firmware 1.0.9 and 2.0) |
| 🔧 **Pico checkup** | The Pico drawn on screen, each pin in green, blue or red: finds loose wires and cold solder joints on the clock, the controller board and the eject button, without a multimeter. Saves the result to `checkup.txt`. (firmware 1.0.9 and 2.0) |
| 🛟 **Always recoverable** | If something goes wrong, BOOTSEL and a `.uf2` fix it. |

### 🔵 What only the Pico 2 W does

| | |
|---|---|
| 🎮 **Bluetooth controllers** | Up to 4, through the console's controller port: they work in **every game**. |
| 🖱️ **Mouse and flightstick** | A Bluetooth controller can play as the 3DO mouse or flightstick. |
| 🗺️ **Button mapping and turbo** | Per button, with the turbo speed you choose. |
| ↩️ **Back to the menu from the controller** | A button combination takes you out of the game. **You choose the buttons** and how many seconds to hold them. |
| 🔋 **Controller battery** | On the main screen, with a low battery warning. |
| 📶 **Wi-Fi** | Scan, connect, save the network and connect at power on. |
| 🕐 **Time from the internet** | The DS3231 clock is set by itself, with a time zone. |
| 🕹️ **Homebrew** | List, details, QR code and download of the community games. |
| ⬇️ **Downloads** | Menu and firmware updates, and the covers, screenshots and videos of your games. |
| 🌐 **ODE page** | Options, covers and games from the browser, with an access code on the TV. |
| 🛡️ **Firmware in two slots (A/B), optional** | An update that goes back by itself to the previous firmware if something goes wrong. |
| 📁 **`.3do` folder** | Everything of the menu in one folder; the root of the USB is left for the games. |

The menu shows what your ODE has in *Options → ODE Device → Features*:

<table>
<tr>
<td align="center"><b>With the TADEU firmware</b><br><img src="github/17-recursos-tadeu.png" width="380"></td>
<td align="center"><b>With the factory firmware</b><br><img src="github/19-recursos-fabrica.png" width="380"></td>
</tr>
</table>

## 📋 Everything it does

| | |
|---|---|
| 🖼️ **6 view modes** | List, Covers, Carousel, Carousel FX, Showcase and Strip. |
| 🎬 **Video preview** | **Cinepak** video, in the list, in the description and full screen. |
| ⭐ **Favorites, Recent and Statistics** | Ranking of the most played games and a play counter. With the clock, also the date and time of each play. |
| 🔎 **Filter and sorting** | Filter by genre and country; sort by name, year, genre, developer or most played. |
| 💿 **Automatic multi-disc** | Start disc 1 and the others are queued by themselves. |
| 📊 **USB or SD space** 🟣 **TADEU** | A bar with the size and free space of the media on the main menu, next to the NVRAM bar. |
| 🔀 **USB or SD, by itself** | On the expansion board (Xport), the menu finds out whether the media is a USB stick or a microSD card and changes every text: "USB" becomes "SD". |
| 💾 **Saves** | Save manager console ↔ USB, backup and restore of the whole NVRAM. |
| 🧰 **Console tools** | Test of up to 8 controllers, picture adjustment, ROM and RAM extraction, full information. |
| 🔄 **Firmware from the console** 🟣 **TADEU** | Backup and update of the ODE firmware without opening the machine and without a PC. |
| 🎵 **Sound** | Sound effects, 10 background tracks and a volume bar. |
| 🌍 **6 languages** | English, Português, Español, Français, Italiano and Deutsch, switched on the spot. |
| 🧭 **Setup wizard** | At the first power on it asks the essentials: language, how to view the games, list or folders, start screen, music, sound effects and background. 🔵 On the Pico 2 W, also the **Wi-Fi**, the time zone and, last, the Bluetooth controller. |
| 🩺 **ODE and USB test** | Tells you in plain language what is fine, what deserves attention and what to do. |
| 🎮 **Controllers on the main screen** | One icon per connected controller: wired on any board, Bluetooth with the battery on the Pico 2 W. |
| 🛠️ **A single file to prepare the USB** | `generate_usb.py` downloads the art, converts everything and copies the menu. |

---

## 📸 Screens

<table>
<tr>
<td align="center"><b>Main menu</b><br><img src="github/01-menu-principal.png" width="380"></td>
<td align="center"><b>Game description</b><br><img src="github/08-descricao.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>List</b><br><img src="github/02-lista.png" width="380"></td>
<td align="center"><b>Covers</b><br><img src="github/03-capas.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Carousel</b><br><img src="github/04-carrossel.png" width="380"></td>
<td align="center"><b>Carousel FX</b><br><img src="github/05-carrossel-fx.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Showcase</b><br><img src="github/06-vitrine.png" width="380"></td>
<td align="center"><b>Strip</b><br><img src="github/07-faixa.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Options</b><br><img src="github/09-opcoes.png" width="380"></td>
<td align="center"><b>Filter</b><br><img src="github/10-filtro.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Statistics</b><br><img src="github/11-estatisticas.png" width="380"></td>
<td align="center"><b>Console information</b><br><img src="github/13-info-console.png" width="380"></td>
</tr>
</table>

The screens above are in Portuguese; the menu shows them in the language you choose.

### New in 2.0

<table>
<tr>
<td align="center"><b>Main screen: Homebrew, Wi-Fi and controllers</b><br><img src="github/30-home-2.0.png" width="380"></td>
<td align="center"><b>Homebrew</b><br><img src="github/31-homebrew-lista.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Homebrew details</b><br><img src="github/32-homebrew-ficha.png" width="380"></td>
<td align="center"><b>Downloading the game</b><br><img src="github/34-homebrew-baixando.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Wi-Fi: scanning networks</b><br><img src="github/36-wifi-redes.png" width="380"></td>
<td align="center"><b>Bluetooth controllers</b><br><img src="github/39-bt-controles.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Setup wizard</b><br><img src="github/49-assistente.png" width="380"></td>
<td align="center"><b>Test the ODE and the USB</b><br><img src="github/50-diagnostico.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Pico checkup</b><br><img src="github/54-checkup-pico2w.png" width="380"></td>
<td align="center"><b>Features: clock and BSS138 board</b><br><img src="github/56-recursos-bss138.png" width="380"></td>
</tr>
</table>

---

## 🎨 Your way

The menu is **fully customizable**. Everyone makes the 3DO look the way they want, and everything is saved to the USB automatically.

| What you choose | Options |
|---|---|
| **How to see the games** | 6 modes: List, Covers, Carousel, Carousel FX, Showcase, Strip. |
| **The background** | 9 backgrounds: Default, Carbon fibre, Brushed steel, Honeycomb, Stripes, Grid, Plate, Vignette, Dots. |
| **What appears on the main menu** | Favorites, Recent, Statistics and Last game: on the menu, inside Games, in both or in neither. |
| **The information on screen** | Time, date, temperature, USB space, NVRAM space, controllers, Wi-Fi and the Homebrew tile: each can be shown or hidden. |
| **Where the console starts** | Main menu, Games, Favorites or Recent. |
| **The list order** | Name, year, genre, developer or most played; with or without the article in front; remembering the last position or not. |
| **What appears next to the list** | Nothing, the cover, the screenshot or the video of the game. |
| **What the description shows** | 10 combinations of cover, screenshot and video. |
| **The texts** | UPPERCASE, lowercase or Capitalized; 5 speeds for long names; 6 languages. |
| **The sound** | Effects on or off, 10 tracks or a random one, volume bar. |
| **The rest** | Screen saver after 1, 3, 5 or 10 minutes, or off. |
| **The clock** | 12 or 24 hours. |

And so you never lose anything: **backup and restore** of the settings, favorites, recent games and statistics, and a button to **restore the defaults**.

---

## 🚀 New in 2.0: the Pico 2 W

The SataTo3DO ODE uses a **Raspberry Pi Pico** to talk to the 3DO. The **Pico 2 W** has the same size and the same pins, with a newer chip (RP2350) and a **Bluetooth and Wi-Fi radio**. With it in place of the Pico and the **TADEU 2.0** firmware, the menu turns on everything in this section.

**What you need:**

| Item | What for |
|---|---|
| **Raspberry Pi Pico 2 W** | In place of the Pico on the ODE board. This swap is what turns on Wi-Fi, Homebrew, the page and the downloads. |
| **Level-shifter board** (BSS138, 4 channels) and 7 wires | Only for the **Bluetooth controllers**: it connects the Pico to the console's controller port. [Manual, with the pin drawing](docs/BLUETOOTH.md). |
| **DS3231 clock** (optional) | For the date, the time and the time from the internet. [Manual](docs/RTC.md). |

Without the level-shifter board, everything else works: only the Bluetooth controllers are left out. And whoever stays on the regular Pico **loses nothing**: menu 2.0 runs the same, just without the features with the 🔵 badge.

### 🎮 Bluetooth controllers

🔵 **PICO 2 W**, with the [level-shifter board](docs/BLUETOOTH.md).

<table>
<tr>
<td align="center"><b>Connected controllers</b><br><img src="github/39-bt-controles.png" width="380"></td>
<td align="center"><b>Pairing a new controller</b><br><img src="github/40-bt-parear.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Map buttons</b><br><img src="github/42-bt-mapear.png" width="380"></td>
<td align="center"><b>Turbo</b><br><img src="github/43-bt-turbo.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Controller, mouse or flightstick</b><br><img src="github/44-bt-modo.png" width="380"></td>
<td align="center"><b>Back to the menu from the controller</b><br><img src="github/45-bt-voltar.png" width="380"></td>
</tr>
</table>

- **Up to 4 controllers** at the same time: DualSense, DualShock 4, Xbox, Switch Pro, 8BitDo and others.
- **They work in every game.** The Pico goes into the console's controller port, just like a wired controller: the game cannot tell the difference.
- **Wired and Bluetooth together**: the wired controller is player 1 and the Bluetooth ones come after it. With no wired controller, Bluetooth is player 1. The switch is automatic.
- **Pairing**: *Options → ODE Device → Bluetooth controllers → Pair a new controller*, and put the controller in pairing mode (DualSense and DualShock 4: **Share + PS**; Xbox: the pairing button; Switch Pro: the sync button). Once paired, just turn the controller on.
- **Map buttons**: for all controllers or for a single one. The screen shows the names of the buttons of your controller.
- **Turbo**: Normal or Turbo for each button, the speed in presses per second and a controller button to turn turbo on and off.
- **Mode**: Controller, **Mouse** or **Flightstick**, per controller, with the mouse speed. It applies to games that accept the mouse and the flightstick; in the menu the controller stays normal.
- **Back to the menu**: the combination is **customizable**. You choose the buttons (the default is A + B + C + P + X) and how many seconds to hold them.
- **Battery**: the icon of each controller on the main screen shows the charge, and the **low battery warning** appears at the level you choose (10%, 20% or 30%).

<p align="center"><img src="github/48-bateria.png" width="420" alt="Low battery warning"></p>

### 📶 Wi-Fi

🔵 **PICO 2 W**

<table>
<tr>
<td align="center"><b>Scanning networks</b><br><img src="github/36-wifi-redes.png" width="380"></td>
<td align="center"><b>Password on the on-screen keyboard</b><br><img src="github/37-wifi-teclado.png" width="380"></td>
</tr>
</table>
<p align="center"><img src="github/38-wifi-detalhes.png" width="420" alt="Connection details"></p>

- *Options → ODE Device → Wi-Fi*: scans the networks, shows the signal of each one and opens the keyboard for the password.
- **The network is saved** and the console **connects by itself at power on** (*Connect at power on: Yes / No*).
- **Connection details**: network, signal, channel, IP, mask, gateway, DNS and MAC, and the ping, name and time tests.
- **Time from the internet**: with the [DS3231 clock](docs/RTC.md) installed, choose the **time zone** and leave *Automatic sync* on.
- The Wi-Fi signal appears on the bottom bar of the main screen.

### 🕹️ Homebrew: download and play

🔵 **PICO 2 W**

<table>
<tr>
<td align="center"><b>The list</b><br><img src="github/52-homebrew-lista2.png" width="380"></td>
<td align="center"><b>The game details</b><br><img src="github/53-homebrew-ficha2.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>LINK: the QR code of the project</b><br><img src="github/33-homebrew-qr.png" width="380"></td>
<td align="center"><b>A dropped download resumes</b><br><img src="github/35-homebrew-continuar.png" width="380"></td>
</tr>
</table>

The 3DO has a community that keeps making games and ports. The **Homebrew** tile on the main screen brings those games into the console.

1. Open **Homebrew**. The menu downloads the list from the project's GitHub (**X** refreshes the list).
2. Move through the list: the cover appears next to it. **C** opens the **details**, with publisher, genre, year, category, size and the description in the menu language. ◄ ► goes from one game to the next.
3. **A** downloads. The menu checks that the game fits on the USB and shows the percentage and the speed. If the connection drops, next time it asks whether to resume from where it stopped.
4. The game goes to the `homebrew/` folder on the USB and **shows up in your game list right away**, with cover and description.
5. In the details, **C (LINK)** shows a QR code with the project page.

**Want your game on the list?** The list is a text file in the repository ([`homebrew/homebrew.txt`](homebrew/homebrew.txt)). Send a *pull request* or open an [issue](../../issues) with the name, the link to the `.iso`, the cover and the description.

Only games that their own authors give away for free are listed. **Commercial games and BIOS files are not provided.**

### 🌐 The ODE page in your browser

🔵 **PICO 2 W**

With Wi-Fi connected, open in the browser of your phone or computer the **IP address** the menu shows in *Options → ODE Device → Wi-Fi*. The page is served by the ODE itself, on your network.

- **Menu options**, in the 6 languages, with a preview of the main screen that changes as you tweak them.
- **Covers and screenshots**: see the one each game has and send another.
- **Games**: see the list and delete what you no longer want.
- **Console status**: firmware, USB and NVRAM space, Wi-Fi and controllers.

<p align="center"><img src="github/46-senha-pagina.png" width="420" alt="Page access code shown on the TV"></p>

**Security.** With *Generate access code: Yes*, the page asks for a 4-digit code that appears **on the TV**, on any screen of the menu: only someone in front of the console gets in. *Allow writing from the web page* turns sending and deleting files on and off.

### ⬇️ Updates and media over the internet

🔵 **PICO 2 W**

- **Updates** (*Options → ODE Device → Updates*): the menu looks for the new version of the **menu** and of the **firmware**, downloads it, checks it and installs it. With *Check on connect: Yes*, it tells you when a version comes out.
- **Media for your games** (*Download media now*): the menu looks at the games on your USB and downloads their covers, screenshots and videos. For each kind: *Missing*, *Update*, *All* or *No*.
- **Pack**: packs the downloaded covers and screenshots into the `.pak`, which opens faster on a USB with many games.

### 🛡️ A firmware update that does not leave you stranded

<p align="center"><img src="github/47-fw-gravado.png" width="420" alt="Firmware written"></p>

- **The console restarts by itself** at the end (firmware 1.0.9 and 2.0).
- 🔵 **PICO 2 W** — **Two slots (A/B), optional**: the new firmware goes to the slot that is not in use. Power failed halfway? The ODE starts on the previous firmware. The new firmware did not work? **It goes back by itself.** *ODE information* shows which slot the firmware is in.
- 🔵 **PICO 2 W** — if the file is refused, the menu **tells you why**.
- The menu checks that the file is for your board before writing it.

### 🔌 First installation on the Pico 2 W

On a **new Pico 2 W**, the first installation is done by USB cable:

1. Hold **BOOTSEL** and plug the cable into the computer. A drive appears.
2. Drag **`TADEU_PICO2W_2.0.uf2`** onto it. Done.

That is all you need: games, Wi-Fi, Bluetooth, the page and updates from the menu all work.

**Optional: extra protection (firmware in two slots, A/B).** Follow this step only if you want the extra protection. With it, if an update fails or power goes out halfway, the ODE goes back to the previous version by itself. Without it, in that case you may need to write the firmware again by cable. It is done only once, **before** the firmware:

1. Hold **BOOTSEL**, plug the cable in and drag **`TADEU_PICO2W_2.0_STEP1_TABLE_AB.uf2`**.
2. The Pico restarts and **comes back by itself as a drive**. If it does not, hold BOOTSEL and plug it in again.
3. Drag **`TADEU_PICO2W_2.0.uf2`**.

After the first installation, **update only from the menu**.

---

## ⏰ Real-time clock (RTC)

🟣 **TADEU** 1.0.5 or newer (or 🔵 2.0), with the DS3231 module.

The 3DO never had a clock. With the **TADEU 1.0.5** firmware and a **DS3231** module wired to the ODE's Pico, it gets:

- **Date, time and temperature** on the main menu (each can be hidden in Options).
- **"Played: mm/dd/yyyy - hh:mm"** on the last game panel, in Recent and in Statistics.
- **Files with the right date** on the USB: NVRAM backups get the date and time in their name.
- **Setting the clock on the console itself**, in *Options → ODE Device → Date and time*, in 12 or 24 hours.
- 🔵 **PICO 2 W** — **Set from the internet**, by itself when Wi-Fi connects, with the time zone you choose.
- **Low battery warning**: if the clock lost the time, the menu tells you at power-on and offers to set it.
- **Format per language**: month/day/year and °F in English; day/month/year and °C in Portuguese and Spanish.

It takes **4 wires** on the Pico. The step by step, with the pin drawing, is in **[docs/RTC.md](docs/RTC.md)**.

<p align="center"><img src="github/rtc-ds3231-pinos.png" width="560" alt="DS3231 wiring on the Pico"></p>

### Automatic clock detection

At power-on, the menu asks the ODE whether a clock exists and whether it has the right time.

- **With the module installed**: date, time and temperature appear, and the clock options show up in the menu.
- **Without the module** (or on the factory firmware): **nothing appears and nothing changes**. No zeroed clock, no error message, no dead option: the menu stays exactly as it always was.
- **With the module and a low battery**: the menu warns once, at power-on, and offers to set the time.

To check: *Options → ODE Device → Features* shows **Clock (DS3231): Yes** or **No**.

---

## 🎮 Bluetooth controllers: the level-shifter board (BSS138)

🔵 **PICO 2 W**, with a 4-channel level-shifter board (BSS138).

The Pico 2 W speaks Bluetooth, but the 3DO controller port works at 5 V and the Pico at 3.3 V. A cheap **level-shifter board** bridges the two. With it the console gains:

- **Up to 4 Bluetooth controllers**, in every game, together with the wired controllers.
- **Button mapping, turbo, mouse and flightstick.**
- **Back to the menu from the controller**, with the button combination you choose.
- **The battery of each controller** on the main screen, with a low battery warning.

There are **7 wires**: 5 from the board to the Pico (which also supplies the 3.3 V, the 5 V and the ground) and 2 to the controller port. The step by step, with the pin drawing, is in **[docs/BLUETOOTH.md](docs/BLUETOOTH.md)**.

<p align="center"><img src="github/bt-plaquinha-pinos.en.png" width="640" alt="Wiring of the BSS138 board to the Pico 2 W and the controller port"></p>

### Without the board, nothing breaks

- **With the board**: paired Bluetooth controllers enter the controller port and play.
- **Without the board**: the menu, Wi-Fi, Homebrew, the page and the downloads work normally. Only the Bluetooth controllers do not reach the console.
- **With no Bluetooth controller connected**: the Pico does not touch the port, and the wired controller works as always.

---

## 🕹️ Automatic console detection

At power-on, the menu reads a 256-byte slice of the BIOS, computes its signature and finds out which machine it is running on. It is instant (reading the whole BIOS would take about 8 seconds).

| Console | Recognized regions |
|---|---|
| **Panasonic FZ-1** | USA, Japan, Europe (PAL), development units |
| **Panasonic FZ-10** | USA, Japan, Europe (PAL) |
| **GoldStar** | USA |
| **Sanyo TRY** | Japan |

With that the menu:

- shows the **picture of your console** at the top of the main menu and on the firmware update success screen;
- reports console, region, BIOS signature, video system, chips, free memory, connected controllers and FMV module in *Options → 3DO Console → Console information*;
- only offers the **FMV ROM** extraction if the module exists.

**NTSC or PAL** is asked from the system, and the screen adjusts by itself. A BIOS revision that is not in the table yet appears as "Unknown" and the menu works normally, just without the picture.

---

## 🔌 The firmwares

> [!CAUTION]
> # ⚠️ BACK UP THE ORIGINAL FIRMWARE BEFORE INSTALLING TADEU
>
> The TADEU firmware was tested on the **Panasonic FZ-1** and on the **FZ-10** with an ODE. **On the dual boards (ODE + CD-ROM) for the FZ-10, on GoldStar and on Sanyo it has had little testing so far.** If something does not work on your console, the backup is what brings your board back to what it was.
>
> **Keep a copy of the firmware that is on your board today. It takes 5 minutes and only has to be done once.**
>
> 1. **Download `picotool`**, Raspberry Pi's official program for the Pico (ready-made builds for Windows, macOS and Linux are in the [pico-sdk-tools](https://github.com/raspberrypi/pico-sdk-tools/releases) repository).
> 2. **Put the Pico in BOOTSEL mode**: hold the BOOTSEL button and plug the USB cable into the computer. The **RPI-RP2** drive shows up.
> 3. **Windows only — install the driver with [Zadig](https://zadig.akeo.ie/)**: open Zadig, pick **RP2 Boot (Interface 1)** in the list (if it is not there, tick *Options → List All Devices*), select **WinUSB** and click **Install Driver**. Without it `picotool` cannot see the board.
> 4. **Save the board's whole memory** (in the Command Prompt, inside the `picotool` folder):
>    ```
>    picotool save -a firmware_original.uf2
>    ```
> 5. **Keep the `firmware_original.uf2` file somewhere safe**, off the ODE card.
>
> **To go back to the original firmware:** put the Pico in BOOTSEL and drag `firmware_original.uf2` to the **RPI-RP2** drive (or run `picotool load firmware_original.uf2`).
>
> The *Firmware backup* in the menu only works **after** TADEU is installed. It does not save the factory firmware.

The SataTo3DO ODE has a firmware on the Pico of the board. The menu runs with three:

- **Factory** — the one that comes on the board.
- 🟣 **TADEU 1.0.9** — ours, for the regular **Raspberry Pi Pico**. Optional. Makes everything **much faster** and turns on the features with the 🟣 badge.
- 🔵 **TADEU 2.0** — ours, for the **Raspberry Pi Pico 2 W**. Does everything 1.0.9 does and turns on Bluetooth, Wi-Fi and what depends on them.

The **menu runs on all three**: at power-on it asks the ODE which firmware and version is there, and only shows what that firmware can do. Nothing hangs for lack of a feature.

| Feature | Factory | 🟣 TADEU 1.0.9 (Pico) | 🔵 TADEU 2.0 (Pico 2 W) |
|---|:---:|:---:|:---:|
| Full menu, 6 views, video, favorites, statistics, saves, 6 languages | ✅ | ✅ | ✅ |
| Wired controller icons on the main screen | ✅ | ✅ | ✅ |
| Fast game list (a game at the end of the USB opens in 2–4 s instead of ~30 s) | — | ✅ | ✅ |
| Create folders on the USB from the console | — | ✅ | ✅ |
| Free USB space in the menu | — | ✅ | ✅ |
| Firmware backup and update from the menu | — | ✅ | ✅ |
| Console restarts by itself after updating | — | ✅ | ✅ |
| Clock, date, time and temperature (with the DS3231) | — | ✅ | ✅ |
| Optimize USB, direct read (*seek*), covers and screenshots in a pack (.pak) | — | ✅ | ✅ |
| One file for every board of the same Pico (finds out the board by itself) | — | ✅ regular Pico | ✅ Pico 2 W |
| Bluetooth controllers, button mapping, turbo, mouse and flightstick | — | — | ✅ |
| Wi-Fi and time from the internet | — | — | ✅ |
| Homebrew: list, details and download | — | — | ✅ |
| Menu and firmware updates over the internet | — | — | ✅ |
| Download of the covers, screenshots and videos of your games | — | — | ✅ |
| ODE page in the browser | — | — | ✅ |
| Firmware in two slots (A/B, optional), going back automatically | — | — | ✅ |
| `.3do` folder | — | — | ✅ |

Check what your ODE has in *Options → ODE Device → Features*. Everything that depends on TADEU is marked with the 🟣 badge in this document, and what depends on the Pico 2 W, with the 🔵 badge.

<table>
<tr>
<td align="center"><b>ODE information — TADEU</b><br><img src="github/16-ode-tadeu.png" width="380"></td>
<td align="center"><b>ODE information — factory</b><br><img src="github/18-ode-fabrica.png" width="380"></td>
</tr>
</table>

### 🟣 What TADEU changes inside

- **List by extension**: games are recognized by `.cue` and `.iso` without opening each file. The real check is left for when you play.
- **Incremental paging**: moving through the list continues from where it stopped, instead of restarting the folder on every page.
- **Folder creation** (`.config/`, `saves/`, `roms/`, `firmware/`).
- **Firmware backup**: copies the Pico flash to the USB, verified byte by byte.
- **Fail-safe update**: the new firmware goes to a staging area, is verified by CRC and only then applied. If anything goes wrong, the current firmware is still there.
- **Always recoverable**: hold BOOTSEL, plug the Pico into a PC and drag a `.uf2`.
- **Chip serial number**: the firmware can report the Pico's unique identifier.
- **USB space** (size and free).
- **DS3231 clock**: date, time, temperature and battery state.
- **One source code for both boards**: the original (RP2040-Plus, 4 MB) and the clone with a regular Pico (2 MB).
- **One file for every board of the same Pico** (since 1.0.8): the firmware finds out by itself the data direction of the board, at the first power on, and keeps the setting in the Pico's flash. Updating later does not erase it.
- **Optimize USB or SD** (1.0.7): the ODE checks in an instant whether the `covers`, `screenshots`, `videos` and `.config` folders are at the start of the root and, when the menu asks, puts them all there by renaming only. No file is copied.
- **Direct reading (*seek*)** (1.0.7): the command that jumps inside an open file now really works. The menu uses it to fetch a game's description; it is the base for keeping all covers in a single file.

### 🛠️ What 1.0.9 and 2.0 fixed

While 2.0 was being developed, old defects were found, some of them inherited from the original firmware. All were fixed **in both lines**:

- **USB drive or HDD that stopped being read** (black screen after the logo, in a loop, until you turned the console off and on several times or formatted the drive): it was a race between the two cores of the Pico while loading the menu.
- **New file library, FatFs R0.16**, with the 2026 security fixes.
- **Several games in a row without powering off**: the files of the previous games were never closed and, after a few, nothing else would open.
- **Menu stuck at "Saved list..."** after leaving a game with reset.
- **The board's EJECT button in the middle of a game** now returns to the menu and changes disc in multi-disc games.

Each fix, with what used to happen and the cause, is in the **[firmware history](docs/FIRMWARE.md)**.

### ⏱️ Timings: factory, TADEU up to 1.0.6 and TADEU 1.0.7

| | Factory | TADEU up to 1.0.6 | TADEU 1.0.7 |
|---|:---:|:---:|:---:|
| Opening a game from the end of the USB | ~30 s | 2 to 4 s | 2 to 4 s |
| Finding the covers folder, for every cover (≈650 items in the root, folder at the end) | ~175 ms ¹ | ~175 ms | ~8 ms ² |
| Card reads to find the covers folder | ~290 ¹ | ~290 | 3 |
| Fetching a game's description | reads the file from the start | reads the file from the start | goes straight to the text |
| Checking whether the card is optimized | — | — | ~2 ms |
| Optimizing (once per card) | — | — | 10 to 30 s |

¹ Not measured separately: the factory firmware opens files the same way TADEU up to 1.0.6 does. ² After optimizing; value measured with the folder at the start of the root. Timings change with the card and with the number of games.

### ⭐ One firmware for each Pico, no board to choose

| Firmware | Works on |
|---|---|
| 🟣 **TADEU 1.0.9** | **Every board with the regular Raspberry Pi Pico** (RP2040, **no Wi-Fi**). |
| 🔵 **TADEU 2.0** | **Every board with the Raspberry Pi Pico 2 W** (**with Wi-Fi**). |

The firmware of one Pico does not work on the other, and the menu does not let you write the wrong file.

> 🆕 **The current version for the regular Pico is TADEU 1.0.9.** It keeps the single firmware that arrived in 1.0.8 and brings the USB reading fixes: the new file library (FatFs R0.16), no more looping black screen with a USB drive or HDD, and the other defects listed under [What 1.0.9 and 2.0 fixed](#️-what-109-and-20-fixed). If you are on 1.0.8 you can update from the menu.

> 🏆 **No other 3DO ODE firmware does this.** There is no "DIR-HIGH" and "DIR-LOW" any more: within each line there is a single file, and the firmware finds out your board by itself.

ODE boards use one of two data-direction chips (74HC245 on the original Waveshare, 74LVC4245 on clones such as tzmwx and TaiHu), and they work with the signal inverted from each other. Up to 1.0.7 there was one file for each, and flashing the wrong one gave a black screen. 1.0.8 tests at the first power on, finds out the board and keeps the setting in the Pico. It happens **only once**, and updating the firmware later does not erase the setting.

> ⚠️ **Black screen the first time? It is normal!**
> 1. **Do not turn off yet.**
> 2. Wait for the **Pico LED to blink fast** (10 to 30 seconds).
> 3. Turn the console off, wait 5 seconds and turn it on again.
> 4. The menu opens. The setting is saved and **this does not happen again**.
>
> LED blinking **slowly** = it could not save. Turn off, turn on and repeat.

Works on FZ-1, FZ-10, GoldStar and Sanyo; ODE-only boards and ODE + CD-ROM boards with a physical switch; a 2 MB or a 4 MB Pico.

### ODE only or ODE + CD-ROM

The menu detects by itself how many drives exist and shows it in *ODE information* as **"ODE only"** or **"ODE + CD-ROM"**. The firmware is the same for both.

### Expansion board (Xport)

The **same `boot.iso`** works on the expansion-port ODE. The menu recognizes the board and applies the memory fix it needs.

**USB or SD, by itself:** the board takes a USB stick or a microSD card. The menu finds out which one is in use and changes the texts of the whole system: "Reading the USB" becomes "Reading the SD", "USB information" becomes "SD information", and so on.

### 💿 Real CDs on the Xport, without removing the board

> **The big highlight of this version.** The Xport sits on the expansion port and the console's CD drive is still there, but the console always boots from the Xport. Until now, playing an original disc meant powering off and pulling the board out: the Xport factory menu has no such function. **This menu does.**

<p align="center"><img src="github/20-xport-cd.png" width="820"></p>

How it works:

1. With the Xport plugged in, the main screen gains the **CD** tile, above **Games**. It is **dark gray** when the drive is empty and **light blue** when there is a disc. (On the internal ODE the tile does not appear: there is no CD drive there.)
2. Select the tile and press **A**. The menu saves your lists, stops the music and takes the Xport off the port.
3. **Panasonic FZ-10 (lid):** the screen asks **"Open the CD lid"** and then **"Close the CD lid"**. You can swap the disc at that moment.
   **Tray consoles (FZ-1, GoldStar, Sanyo):** the menu tells the drive to open and close the tray by itself; if the drive does not obey, the screen asks you to press the tray button.
4. The screen shows **"Loading the CD..."** and the console **restarts by itself into the game on the disc**.

**B** cancels at any step. If the disc does not start, the Xport goes back on the port and the menu carries on. To return to the menu after playing the CD, power the console off and on.

> **Test status:** the switch was confirmed on real hardware on the **Panasonic FZ-10** (opening and closing the lid takes the console to the disc). Automatic **tray** opening on the other models and this first in-menu version are still being tested: if something does not work on your console, [let me know](../../issues).

### Game description: you choose what is shown

The **game name sits on the top bar** (it scrolls slowly when longer than the bar). Below comes the **game sheet**: "Played: 2x - Last 10/11/2026", **developer**, **publisher**, genre, year, country and discs (one icon per disc). In *Options > Appearance > Description* each of these can be **shown or hidden**. Text longer than the space **scrolls by itself**, and scrolling the description does not stop the video.

The layout follows the images chosen in *Media > Description*: with **one image**, it sits on the left and the sheet on the right; with **two**, both go to the left and the sheet and text to the right; with **three** (cover, screenshot and video), the images go on top.

<p align="center"><img src="github/21-descricao-arrumacoes.png" width="820"></p>

---

## 📺 The menu

### Main menu

Five tiles: **Favorites**, **Games**, **Statistics**, **Recent** and **Options**, and below them the **Last game** panel, with the cover, the name and when it was played. 🔵 **PICO 2 W** With Wi-Fi, a sixth tile comes in: **Homebrew**.

- At the top: the console picture and the **NVRAM** space bar (the console's saves).
- 🟣 **TADEU** Next to it, the **USB or SD space** bar, with size and free space.
- 🟣 **TADEU** At the bottom: **date, time and temperature** (with the clock installed).
- On the bottom bar: one **icon per connected controller** (black = wired; 🔵 blue = Bluetooth, with the battery) and 🔵 the **Wi-Fi signal**.
- On the last game panel: **A** opens the description, **P** plays right away.
- Favorites, Recent, Statistics and Last game can appear on the menu, inside Games, in both or in neither.
- You can choose which screen the console starts on: Main menu, Games, Favorites or Recent.

### 🖼️ The 6 view modes

Choose in *Options → Appearance → Games → View*.

| Mode | What it looks like |
|---|---|
| **List** | Names on the left; on the right the cover, the screenshot or the **video** of the game, with year, country, discs and favorite. |
| **Covers** | A grid of covers, the selected one with a red border. |
| **Carousel** | A large cover in the centre and smaller neighbours on the sides. |
| **Carousel FX** | The carousel in perspective, with a floor reflection and animation. |
| **Showcase** | A large cover on the left and, next to it, publisher, developer, genre, year, country and the whole **description**. |
| **Strip** | The **game screenshot** and the description on top; below, a sliding row of covers. |

In all of them: a translucent strip on the cover with one icon per disc and the favorite star, and a CD in place of a missing cover.

### Buttons

| Where | Buttons |
|---|---|
| **Main menu** | D-pad selects · **A** opens · **P** plays the last game |
| **Games** | **A** description · **B** back · **C** favorite · **P** play · **X** filter · **L / R** jump to the previous / next letter |
| **Showcase and Strip** | ◄ ► change game · ▲ ▼ scroll the description |
| **Description** | **P** play · **B** back · **C** favorite · **X** video or screenshot full screen · ◄ ► previous / next game · ▲ ▼ scroll the text |
| **Favorites** | **A** description · **B** back · **C** remove from favorites · **P** play |
| **Recent and Statistics** | Same as Games, with **X** to clear the list |
| **Filter** | **A** tick · **C** clear · **B** apply and go back |
| **Options** | ▲ ▼ move · ◄ ► or **A** change · **B** back |

Holding the D-pad speeds up scrolling.

### The game list

- **A single list or by folders**: by default, games in subfolders (up to 3 levels) go into one alphabetical list. The new **Show games: Folders** option lets you browse the card's folders instead (enter with **A**, back with **B**); a folder with a single game becomes that game.
- **Sorting**: by name, year, genre, developer or most played. **L / R** jumps from group to group (letter, year, genre…).
- **Article in front**: shows "The Need for Speed" instead of "Need for Speed, The".
- **Multi-disc**: the discs of a game become a single entry (up to 6 icons, by number or by letter). When you play, all of them are queued on the ODE.
- **Up to 800 games** on the same USB.
- **Remember the position**: when opening Games, the selection returns to the last game played.
- **Saved list**: the menu can keep the game list and start much faster (*Read at power-on*: Yes, Only if there are new ones, No).
- **Long names** scroll by themselves, at 5 speeds.
- **Game formats**: `.iso` and `.cue` + `.bin`. The generator converts `.chd` on the PC.

### Game description

Cover, screenshot and video of the game (you choose the combination among 10), genre, year, country, developer and the full description. **X** opens the video or the screenshot full screen.

### Game starting

When you press **P** the game card appears: cover, name, genre, year and country, how many times it was played and, for multi-disc games, "N discs added to the queue".

### ⭐ Favorites, 🕑 Recent and 📊 Statistics

- **Favorites**: **C** marks and unmarks, with the star animation and sound.
- **Recent**: the latest games. 🟣 **TADEU** With the clock, also the date and time of each one.
- **Statistics**: ranking of the most played, with the total of games and plays.
- Everything is kept on the USB, in `.config/`, and is part of the settings backup.

### 🔎 Filter

**X** on the game list opens two columns, **Genre** and **Country**. Tick as many as you like in each; the bottom shows how many games pass the filter.

---

## ⚙ Options — the whole menu

Click each section to open it. Everything is saved to the USB automatically (`.config/3doconfig.ode`).

<details>
<summary><b>🎨 Appearance</b></summary>

On the console this section is an accordion: open one group at a time.

<details>
<summary>Main menu</summary>

| Option | Values | What it does |
|---|---|---|
| Favorites | Menu and Games · Main Menu · Games · Off | Where the Favorites entry appears. |
| Recent | same | Where Recent appears. |
| Statistics | same | Where Statistics appears. |
| Last played | same | The last game panel on the menu and the "Last" entry at the top of Games. |
| Time | Show · Hide | 🟣 **TADEU** Only appears with the clock. |
| Date | Show · Hide | 🟣 **TADEU** Only appears with the clock. |
| Temperature | Show · Hide | 🟣 **TADEU** Only appears with the clock. |
| USB space | Show · Hide | 🟣 **TADEU** 1.0.4 or newer. |
| NVRAM space | Show · Hide | The console's save memory. |
| Controllers | Show · Hide | The icons of the connected controllers, on the bottom bar. On every board. |
| Wi-Fi | Show · Hide | 🔵 **PICO 2 W** The Wi-Fi signal on the bottom bar. |
| Homebrew | Show · Hide | 🔵 **PICO 2 W** The Homebrew tile. |
| Start screen | Main menu · Games · Favorites · Recent | Where the console starts. |

</details>

<details>
<summary>Games</summary>

| Option | Values | What it does |
|---|---|---|
| View | List · Covers · Carousel · Carousel FX · Showcase · Strip | How the games are shown. |
| Sort by | Name · Year · Genre · Developer · Most played | The list order. |
| Remember the position | On · Off | Opens Games on the last game played. |
| Article in front | On · Off | "The Need for Speed" instead of "Need for Speed, The". |
| Name speed | Very slow · Slow · Normal · Fast · Very fast | Scrolling of long names. |
| Letters | UPPERCASE · lowercase · Capitalized | How texts are written. |

</details>

<details>
<summary>Media</summary>

| Option | Values | What it does |
|---|---|---|
| List | Off · Cover · Screenshot · Video | What appears next to the list (List mode only). |
| Description | Off · Cover · Cover + Screenshot · Cover + Screenshot + Video · Cover + Screenshot / Video · Cover + Video · Screenshot · Screenshot + Video · Screenshot / Video · Video | What the description screen shows. |
| Cover format | Original · Ambilight · Black background · Stretched | How a cover that does not have the box proportion is shown (long box, CD jewel case). See [Cover format](#cover-format). |

</details>

<details>
<summary>Screen</summary>

| Option | Values | What it does |
|---|---|---|
| Theme | 3DO | The colour theme. |
| Background | Default · Carbon fibre · Brushed steel · Honeycomb · Stripes · Grid · Plate · Vignette · Dots | The background of every screen. |
| Screen saver | Off · 1 · 3 · 5 · 10 minutes | The 3DO logo and the consoles drifting across the screen. |

</details>

</details>

<details>
<summary><b>🎵 Audio</b></summary>

| Option | Values | What it does |
|---|---|---|
| Sound effects | On · Off | Sounds for moving, going back, favoriting. |
| Background music | Off · Órbita · Pixel Rush · Neon Drive · Nebulosa · Arcade · Deserto · Templo · Horizonte · Caravana · Aurora · Random | 10 tracks, or one picked at random each time you power on. |
| Music volume | Bar from 0 to 10 | Changes on the spot, with the music playing. |

</details>

<details>
<summary><b>💾 Storage and Saves</b></summary>

| Item | What it does |
|---|---|
| **Storage manager** | Two tabs, **Console (NVRAM)** and **USB (saves/)**. Copies one save or all of them from one side to the other and deletes saves from the console. **L / R** switches tabs. |
| **Back up the NVRAM** | Copies the whole save memory (32 KB) to `saves/`. 🟣 **TADEU** With the clock, the file gets the date and time in its name. |
| **Restore the NVRAM backup** | Puts the last backup back into the console. |
| **NVRAM diagnostics** | Space used, saves and whether the memory is formatted. |

</details>

<details>
<summary><b>🔌 ODE Device</b></summary>

| Item | What it does |
|---|---|
| **ODE information** | Firmware, version, board, type (ODE only or ODE + CD-ROM), clock, temperature and covers in memory. |
| **Features** | Says "Yes" or "No" for each feature of your ODE: clock, temperature, USB space, fast list, backup and update. |
| **USB information** | Games, discs and read speed. 🟣 **TADEU** Also the size and free space. |
| **Read the USB again** | Reads the game list again. |
| **Read at power-on** | Yes · Only if there are new ones · No. With the saved list the console starts faster. |
| **Optimize USB** 🟣 **TADEU 1.0.7** | Check at power on · Off. With a microSD the menu shows "Optimize SD". At power on, the menu checks whether the media folders are at the start of the card; if not, it asks whether it may optimize. |
| **Optimize now** 🟣 **TADEU 1.0.7** | Does the optimization right away: moves the media folders to the start of the card and reads the game list again. Takes up to 30 s. |
| **Firmware backup** 🟣 **TADEU** | Copies the ODE firmware to `firmware/` on the USB. |
| **Update firmware** 🟣 **TADEU** | Writes `firmware/update.ode` (or `.uf2`, or `.3do`), shows the **current version** and the **new version** before writing, then the percentage and the speed; **B** cancels before applying. At the end the console **restarts by itself** (firmware 1.0.9 and 2.0). 🔵 On the Pico 2 W the firmware goes to the other slot (A/B) and goes back by itself if it does not work. |
| **Date and time** 🟣 **TADEU** | Only appears with the clock. Sets the date and time and chooses 12 or 24 hours. |
| **Test the ODE and the USB** | One line per item (firmware, games, speed, format, space, covers, NVRAM, Wi-Fi), in green, yellow or red, with what to do. **C** shows the technical details; writes a report to the USB. |
| **Bluetooth controllers** 🔵 | List of the connected ones, pairing, button test and forgetting the controllers. |
| **Low battery warning** 🔵 | Off · 10% · 20% · 30%. |
| **Map buttons** · **Turbo** · **Mode and mouse** · **Back to menu from controller** 🔵 | The settings of the Bluetooth controllers. [See](#-bluetooth-controllers). |
| **Wi-Fi** 🔵 | Scan networks, connect, details and tests. |
| **Connect at power on** 🔵 | Yes · No. |
| **Generate access code** 🔵 | No · Yes. The ODE page asks for the code that appears on the TV. |
| **Allow writing from the web page** 🔵 | Yes · No. |
| **Updates** 🔵 | Looks for, downloads and installs the new menu and firmware. |
| **Check on connect** 🔵 | Yes · No. |
| **Covers** · **Screens** · **Videos** 🔵 | Missing · Update · All · No: what *Download media now* brings. |
| **Pack into .pak** 🔵 | Automatic · Yes · No. |
| **Download media now** · **Pack now** 🔵 | Do it right away. |
| **Time zone** · **Automatic sync** 🔵 | The time from the internet (with the DS3231). |

</details>

<details>
<summary><b>🕹️ 3DO Console</b></summary>

| Item | What it does |
|---|---|
| **Console information** | Console, region, BIOS signature, video, processor, chips (MADAM, CLIO and the video encoder: Brooktree BT9101/BT9103, ANVIL or VP536), DRAM, VRAM, NVRAM, connected controllers and FMV module. |
| **Picture adjustment** | Test pattern with a grid, colour bars and the border of the visible area. |
| **Controller test** | A picture of the controller; each button lights up in the colour of whoever pressed it. **Up to 8 controllers**, each with its own colour, wired or Bluetooth. Hold A + B + C for 5 s to leave. |
| **System ROM** | Saves the console BIOS to `roms/`. |
| **Font ROM** | Saves the font ROM to `roms/`. |
| **FMV ROM** | Only appears if the FMV module is connected. |
| **RAM** | Saves the RAM to `roms/`. |

Saving shows the percentage on the bar and, at the end, the size and the time taken.

</details>

<details>
<summary><b>🌐 General</b></summary>

| Item | What it does |
|---|---|
| **Language** | English · Português · Español · Français · Italiano · Deutsch. Switches on the spot. |
| **About** | Menu version, ODE firmware and version, and the acknowledgements. |
| **Back up the settings** | Saves to the USB a copy of the settings, recent games, favorites and statistics. |
| **Restore the backup** | Brings the saved copy back. |
| **Restore the defaults** | Returns the options to their defaults. Favorites, recent games and statistics do not change. |
| **Setup wizard** | Opens the first-power-on wizard again. |

</details>

---

## 🎬 Media: covers, screenshots and video

Everything is prepared on the PC by `generate_usb.py` and lives **in the root of the USB**, with the same name as the game file.

| Folder | Format | Size | Where it appears |
|---|---|---|---|
| `covers/small/` | 16-bit CEL | up to 56 × 78 | Covers grid and last game panel |
| `covers/large/` | 16-bit CEL | up to 100 × 140 | List, carousels, Showcase, Strip and description |
| `screenshots/medium/` | 16-bit CEL | up to 120 × 90 | List, Strip and description |
| `screenshots/large/` | 16-bit CEL | up to 304 × 228 | Full screen (X on the description) |
| `videos/` | **Cinepak** (`.cvd`) | 80 × 60 to 320 × 240 | List, description and full screen |

### Cover format

Covers are written **in the cover's own proportion**: a long box ends up near 76 × 140, a CD jewel case near 100 × 87, and a regular cover fills the whole 100 × 140. In *Options → Appearance → Media → Cover format* you choose how the menu shows the ones that do not fill the box:

| Format | How it looks |
|---|---|
| **Original** (default) | The cover in its own proportion, with the frame around it. |
| **Ambilight** | The cover in the middle and a glow in the cover's own colors filling the rest. |
| **Black background** | The cover in the middle and the rest black. |
| **Stretched** | The cover stretched to the whole box, as it was up to 1.3. |

<p align="center"><img src="github/22-formato-das-capas.png" width="820" alt="The four cover formats"></p>

It applies to every screen (List, Covers, carousels, Showcase, Strip, description and the small cover on the main menu). In the List, the cover always starts at the height of the first game row. Images are shrunk by averaging the whole area of the original image, with light sharpening and no dithering.

### Cinepak video

The video preview uses **Cinepak**, the same codec as 3DO games, with its own decoder inside the menu.

- **Sizes**: `mini` 80 × 60 · `box` 128 × 96 · `small` 160 × 120 (default) · `medium` 240 × 180 · `large` 320 × 240.
- **Default**: 15 frames per second, 20 seconds, quality 4 (from 1 to 31; lower is better and bigger).
- **Ready-made**: the videos in this repository are already converted with these defaults; the generator only copies them. If you convert your own videos, you choose the size, frames per second and length.
- **No sound**, read from start to end straight from the USB.
- Conversion is done by the generator with **ffmpeg**, one video per PC core at a time.
- The video plays in the list box, in the description and full screen. Any button stops it.

### Game texts

`.config/3dogamesdetails.ode` holds the year, genre, developer, publisher and description of each game. Year, genre and developer are read once at power-on; the description is read when it is shown.

---

## 🛠️ Preparing the USB / SD

### In the browser (recommended)

Open **[https://cyberrep.github.io/3doode/](https://cyberrep.github.io/3doode/)**, choose your USB / SD and the page copies the menu, covers, screenshots, videos and texts for your games, ready to use. It works in Chrome and Edge on a computer, and the page itself has a **How to use** button. 📖 **[Page manual, step by step](docs/SITE.md)**

To convert games (`.chd`, `.iso`), convert your own videos or use another browser, use the generator below.

### With the generator (advanced)


You download **a single file**. It does everything else with a step-by-step wizard (the first question is the language):

- **downloads the missing art** and builds the **covers** and **screenshots** in both sizes;
- converts the **videos** to Cinepak;
- builds the **game texts** (year, genre, developer, publisher, description);
- converts **`.chd` → `.bin/.cue`** and, if you want, **`.iso` → `.bin/.cue`**;
- renames discs with generic names and **organizes** the games (in the root or in folders by letter);
- **copies `boot.iso`** to the root of the USB;
- creates the options file already in your language;
- asks **which Pico you have** (regular or Pico 2 W) and **downloads and prepares the right firmware**.

It **never deletes** your files.

### Requirements

- **Python** and, to convert videos, **FFmpeg**. The [generator manual](docs/MANUAL.md) has the commands ready to copy and paste into PowerShell.

### Step by step

1. Run `py generate_usb.py` and follow the wizard.
2. Put the USB in the ODE and turn the console on.
3. (Optional) To install the **TADEU firmware** for the first time: hold BOOTSEL, plug the Pico into the PC and drag the `.uf2` for your Pico onto the drive that appears. On the **Pico 2 W** there is an optional step for extra protection ([First installation on the Pico 2 W](#-first-installation-on-the-pico-2-w)). After that, updates are done from the menu (and, on the Pico 2 W, over the internet). ⚠️ **Back up the original firmware first** (see the warning under *The firmwares*).
4. (Optional) Install the **[DS3231 clock](docs/RTC.md)**.
5. (Optional, Pico 2 W) Install the **[Bluetooth controller board](docs/BLUETOOTH.md)**.

The full generator manual is in **[docs/MANUAL.md](docs/MANUAL.md)**.

---

## 📂 What the USB / SD looks like

### 🔵 New structure: the `.3do` folder

On the **Pico 2 W** (TADEU 2.0 firmware), everything that belongs to the menu lives inside **a single folder, `.3do`**. The root of the USB drive stays clean: only `boot.iso` and your games.

```
boot.iso                 the menu
Game (USA).iso           your games (.iso or .cue + .bin), in the root or in folders
homebrew/                the games downloaded from the Homebrew screen
.3do/                    the main folder of the menu
├── config/
├── covers/
├── screenshots/
├── videos/
├── saves/
├── roms/
├── firmware/
└── temp/
```

| Folder | What it holds |
|---|---|
| **`.3do/`** | **The main folder.** Everything the menu reads and writes is in here. |
| `.3do/config/` | Your options (`3doconfig.ode`), the controller settings (`3docontroller.ode`), favorites, recent, statistics, the game texts, the saved game list, the Homebrew list and the backup copies. |
| `.3do/covers/` | The covers: `small/` (up to 56 × 78), `large/` (up to 100 × 140) and the `.pak` packs, including the one with the Homebrew covers. |
| `.3do/screenshots/` | The game screenshots: `medium/` and `large/` (full screen). |
| `.3do/videos/` | The video previews (Cinepak, `.cvd`). |
| `.3do/saves/` | The saves copied from the console and the NVRAM backups. |
| `.3do/roms/` | The BIOS, the font ROM, the FMV ROM and the RAM extracted from the console. |
| `.3do/firmware/` | The backup of the ODE firmware and the update file. |
| `.3do/temp/` | Downloads in progress. A dropped download resumes from here. |

**The change is automatic.** At the first power on with the Pico 2 W, the menu creates `.3do` and moves the old folders from the root into it (`.config`, `covers`, `screenshots`, `videos`, `saves`, `roms` and `firmware`). It is instant: nothing is copied or deleted, and your options, favorites and saves stay valid.

The web page and the generator already write in this layout when the USB drive belongs to a Pico 2 W.

### Structure on the other boards

On the **other boards** (factory firmware and TADEU 1.0.x):

```
boot.iso                 the menu
Game (USA).iso           your games (.iso or .cue + .bin), in the root or in folders
covers/small/            covers up to 56x78
covers/large/            covers up to 100x140
screenshots/medium/      small screenshots
screenshots/large/       large screenshots (full screen)
videos/                  Cinepak previews (.cvd)
.config/                 options, favorites, recent, statistics, game texts,
                         saved list and the backup copies (.bak)
saves/                   saves copied from the console and NVRAM backups
roms/                    ROMs and RAM extracted from the console
firmware/                firmware backup and the update file
```

## 📦 What is in this repository

```
boot/        the menu (boot.iso) — always the latest version
firmware/    the TADEU firmware (.uf2): 1.0.9 for the regular Pico (no Wi-Fi) and 2.0 for the Pico 2 W (with Wi-Fi)
media/       covers, screenshots and videos already converted for the card, and the game text database
homebrew/    the list of games of the Homebrew screen (homebrew.txt)
tools/       the generator (generate_usb.py) and the PC tools
docs/        the manuals (web page, generator, DS3231 clock, Bluetooth controllers) and the firmware history
```

---

## 🙏 Credits

Built on the work of two people, whom I thank:

- **[Fixel](https://github.com/fixelsan/3do-ode-firmware)** — the ODE board and the ODE driver.
- **[FCare / SataTo3DO](https://github.com/FCare/SataTo3DO)** — the base firmware, from which TADEU was born.

🏆 **A special thank you to MNEMO**, who created the **first ODE for the 3DO** and opened the way for all the others.

We also use:

- **[Bluepad32](https://github.com/ricardoquesada/bluepad32)**, by Ricardo Quesada — the Bluetooth controllers of the TADEU 2.0 firmware.
- **The authors of the homebrews** on the list, who keep making games for the 3DO, and the **[archive.org](https://archive.org/)**, which hosts the files.
- **[libretro-thumbnails](https://github.com/libretro-thumbnails/The_3DO_Company_-_3DO)** — part of the covers and screenshots the generator downloads.
- **[3do-devkit](https://github.com/trapexit/3do-devkit)**, by trapexit — the development kit the menu is built with.
- **[FFmpeg](https://ffmpeg.org/)** — converting videos to Cinepak.
- **[Pillow](https://python-pillow.org/)** and **[NumPy](https://numpy.org/)** — images and disc conversion in the generator.
- **chdman** (from the MAME project) — converting `.chd` games.
- **Wikipedia** — the publisher of each game.

### 🧪 Testers

Thanks to those who tested every version on a real console:

- **[NandoGames](https://www.youtube.com/@NandoGamesBrasil)**
- **Luiz Ganso**
- **Otávio Augusto**

The menu has been in development since **October 10, 2026**. Version 1.0 was rewritten from scratch in November 2026.

Games and BIOS are **not** provided.

## 📝 History

The history of the menu and of the tools is in **[CHANGELOG.md](CHANGELOG.md)**, and the firmware history in **[docs/FIRMWARE.md](docs/FIRMWARE.md)**.

---

## 💛 About the project

**Made with love** by one of the biggest 3DO collectors in Brazil — years deep into the console, studying and testing every detail (with a little help from Claude along the way).

🔧 I am also working on running it on **MNEMO's ODE**.

☕ **Enjoying the project? You can support it with a donation:**

- PayPal: `compras@rodrigotadeu.com.br`
- Pix (random key): `7337eb1c-74f0-4d14-97bb-b49ff0265869`

## ⚖️ License

**Free for personal use.** You may not modify, decompile, reverse engineer, sell (or ship with a product that is sold) or use this project to train artificial intelligence. The full text is in **[LICENSE.md](LICENSE.md)**; the parts made by other people and their licenses are in **[THIRD-PARTY.md](THIRD-PARTY.md)**.

The media (covers, screenshots, videos) comes from public collections and is for personal use.

> ⚠️ **Pico 2 W firmware and Bluetooth:** the Bluetooth part uses **BTstack** (BlueKitchen), free for personal and non-commercial use. **Selling boards with the Pico 2 W firmware** depends on the BTstack license: check it before selling. Details in [THIRD-PARTY.md](THIRD-PARTY.md).
