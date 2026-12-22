# 🔧 TADEU firmware — version history

[← Back to start](../README.md) · **English** · [Português](FIRMWARE.pt.md) · [Español](FIRMWARE.es.md)

The TADEU firmware is the program that runs on the Pico of the ODE board. It was born from [SataTo3DO, by FCare](https://github.com/FCare/SataTo3DO), and today it has **two lines**:

| Line | Board | Current version | Who it is for |
|---|---|:---:|---|
| 🟣 **TADEU 1.0.9** | **Every board with the Raspberry Pi Pico** (RP2040, **no Wi-Fi**) | **1.0.9** | Whoever keeps the board as it is. No radio, with all the fixes. |
| 🔵 **TADEU 2.0** | **Every board with the Raspberry Pi Pico 2 W** (RP2350, **with Wi-Fi**) | **2.0** | Whoever wants Bluetooth, Wi-Fi, Homebrew, the ODE page and downloads. |

**There are two files, one for each Pico.** Each one works on every board of that Pico (original or clone, ODE only or ODE + CD-ROM, FZ-1, FZ-10, GoldStar and Sanyo) and finds out the board by itself. The firmware of one Pico does not work on the other, and the menu does not let you write the wrong file.

Both come from the same disc-reading code: **every fix made in one line goes to the other**. The menu history is in the [CHANGELOG](../CHANGELOG.md).

- [2.0 — the new line, for the Pico 2 W](#20---the-new-line-for-the-pico-2-w)
- [1.0.9 — what changed from 1.0.8 to 1.0.9](#109---what-changed-from-108-to-109)
- [1.0.8 and earlier](#108---one-firmware-for-every-board-with-the-regular-pico)

---

## 2.0 — 🔵 the new line, for the Pico 2 W

> 🚀 **The 3DO ODE with Bluetooth and Wi-Fi.** TADEU 2.0 is **one file for every board with the Raspberry Pi Pico 2 W**, fitted in place of the board's Pico. It starts from 1.0.8 (the single firmware, which finds out the board by itself), carries all the 1.0.9 fixes and adds everything below. The numbering follows the menu: firmware 2.0.x for menu 2.0.

### 🎮 Bluetooth controllers

- **Up to 4 Bluetooth controllers**, with the **Bluepad32** library: DualSense, DualShock 4, Xbox, Switch Pro, 8BitDo and others. Pairings are kept in the Pico and are not lost when the firmware is updated.
- **They enter through the 3DO controller port**, on two wires (clock and data), just like a real controller. That is why they work in **every game**, with nothing changed in the console or in the game.
- **Wired and Bluetooth together**: the Pico reads its own data line and finds out by itself whether a wired controller is there. If so, it is player 1 and the Bluetooth ones come after. Unplug the wired controller and Bluetooth is player 1 again.
- **Noise filter on the clock wire**: without it the buttons came out swapped. With the filter, the wiring needs no resistor.
- **Button mapping**, per controller or for all, with the button names of each brand.
- **Turbo** per button, with the chosen speed, and a button to turn it on and off.
- **3DO mouse and flightstick emulated** by a Bluetooth controller, with the mouse speed. The emulation only applies inside the game: in the menu the controller stays normal.
- **Combination to go back to the menu**, with the buttons and the time chosen by the user.
- **Battery of each controller** reported to the menu.
- **Lives alongside the controller-reset mod (IGR).**
- Everything is kept in the `3docontroller.ode` file, on the USB drive.

### 📶 Wi-Fi

- **Scan networks and connect**, with the network saved in the menu options.
- **Connection at power on**, with 3 attempts, and reconnection when the signal drops.
- **Wi-Fi without power saving** (more stable) and **quiet during the game**, so it does not disturb disc reading.
- **Signal, channel, IP, mask, gateway, DNS and MAC** reported to the menu, and the ping, name and speed tests.
- **Time from the internet (NTP)** with a time zone, written to the DS3231 clock.

### ⬇️ Downloads

- **http and https** (TLS 1.2), with redirects and long links: it downloads from GitHub (including *Releases*) and from archive.org.
- **Straight to the USB drive**, into any folder the menu asks for. The file is downloaded to a holding area (`.3do/temp`) and only goes to its place when it has arrived complete.
- **Size before downloading**, so the menu can check the space.
- **A dropped download resumes from where it stopped.**
- **System files protected**: a download cannot overwrite the menu, the options or the diagnostic log.
- **Covers, screenshots and videos of your games**: the ODE compares the games on the drive with the project library and downloads only what is missing.
- **Packing (.pak)** of the downloaded covers and screenshots, by the ODE itself.
- **Menu (`boot.iso`) update over the internet**, checked by CRC before the swap. The previous menu is kept: if the new menu does not open, the ODE **goes back by itself to the previous one**.

### 🌐 The ODE page

- **A site served by the Pico itself**, on your network, to open on your phone or computer.
- **Console status**: firmware, USB and NVRAM space, Wi-Fi and controllers.
- **All the menu options**, in the 6 languages, with the preview of the main screen. While the page is open, it is the page that rules the options, and the menu follows.
- **Covers and screenshots**: shows the one the game already has (loose or from inside the pack) and receives another.
- **Delete games**, including inside folders.
- **4-digit access code shown on the TV** and the option to forbid writing from the page.
- **Download the diagnostic log** from the browser.

### 🛡️ Firmware update

- **Two slots (A/B), optional** (see the first installation, below): the firmware in use is never touched; the new one goes to the other slot. After writing, the Pico restarts on the new firmware **on trial** and only confirms it when the menu opens and talks to it. If the new firmware hangs, if the menu does not open within 2 minutes or if power fails, **it goes back by itself to the previous slot**.
- **Refusal with a reason**: size, incomplete file, CRC, firmware for another chip, firmware too old for the slots, a file that is not a firmware, or a write error.
- **Chip protection**: the firmware tells the menu which Pico it is (RP2350, Pico 2 W), and a file for another board is not accepted.
- **The console restarts by itself** at the end of the update.
- **Faster writing**: 6 bytes per command instead of 4, and the radio stays quiet while the firmware is written.
- **Firmware backup** only up to the end of the firmware: smaller file and faster copy.

### 🔌 First installation (by cable)

On a **new Pico 2 W**: hold **BOOTSEL**, plug the cable into the computer and drag **`TADEU_PICO2W_2.0.uf2`**. That is all you need (games, Wi-Fi, Bluetooth, the page and updates from the menu).

**Optional: extra protection (two slots, A/B).** Follow this step only if you want the extra protection; without it, if power fails in the middle of an update, you may need to write the firmware again by cable. Only once, before the firmware:

1. Hold **BOOTSEL**, plug the cable in and drag **`TADEU_PICO2W_2.0_STEP1_TABLE_AB.uf2`**.
2. The Pico restarts and comes back by itself as a drive. If it does not, hold BOOTSEL and plug it in again.
3. Drag **`TADEU_PICO2W_2.0.uf2`**.

| File | What it is for |
|---|---|
| `TADEU_PICO2W_2.0.uf2` | The firmware. It is also the update file. |
| `TADEU_PICO2W_2.0_STEP1_TABLE_AB.uf2` | Optional. Prepares the two slots (A/B), before the firmware. |
| `TADEU_PICO2W_2.0_UNDO_TABLE_AB.uf2` | Undoes the two slots and returns the Pico to the regular layout. |

### 📁 Files and folders

- **File commands for the menu**: move, delete, create a folder, query and append to the end of a file. This is what makes the `.3do` folder, the automatic migration of the old drive and the downloaded game entering the list without reading the USB again possible.
- **`.3do` folder**: the firmware reads the options and the controllers from `.3do/config` when the folder exists.
- **Format of the drive** (FAT32 or exFAT) reported to the menu.
- **Turn on the drive**: the radio, the page and the downloads only touch the drive when the reading of the game or of the list is not using it. One does not run over the other.

### 🐞 Fixes (the same as 1.0.9, plus these)

- **Corrupted covers caused by a race between the two cores** of the RP2350, in the copy of the USB data.
- **Reply to the console lost** in some commands, when the reply routine ran from flash: it moved to RAM.
- ***Only new* did not find the new game**: the drive list came back empty when the menu asked for the root twice in a row.
- **Deleting a game inside a folder from the page** answered "not found".
- **Unplugging the wired controller** with Bluetooth connected did not give the player 1 place back.
- **Freeze on "Saved list"** when coming back from a game: the USB core stays off the drive while the other one lists the folders.
- **Wired controller counted even with a fixed `wired_bytes`** in `3docontroller.ode` (before, it came as 0 and the icon disappeared). Leave it on `auto`, the default; with a fixed value that does not match the port, the debug log warns.

### 🔧 Checkup and clock

- **Pin checkup**: the firmware tests the clock wires, the controller board and the eject button, and tells the function of each pin. The menu shows it all drawn in *Options → ODE Device → Diagnostics → Pico checkup*.
- **Controller board indicator (BSS138)** in *Features*.
- **Clock searched with more patience**: ~200 ms at power on and again every 10 s during the first minute. Catches the module without battery that is slow to wake up, without restarting the console.
- **Unknown commands answered**: a newer menu never freezes asking for something this firmware does not have.

### 🧾 Diagnostics

- **`TADEU_DEBUG.TXT`**: a single log on the USB drive, turned on from the menu when support asks for it. It records the start-up, the drive, the menu commands, Wi-Fi, the downloads, the updates, the EJECT button, the disc changes and the console resets. Right at the start come the **pin checkup** and the **controller settings** (`wired_bytes` auto or fixed, and what the port measured).

---

## 1.0.9 — 🟣 what changed from 1.0.8 to 1.0.9

> 🛠️ **A stability version for the regular Pico.** Nothing changes on screen: 1.0.9 fixes what was found while 2.0 was being developed. Several of these defects came from the original firmware and existed in every earlier version. **If your USB drive or HDD was sometimes not read, this is the version.**

### 💾 USB reading

| What used to happen | The cause | What 1.0.9 does |
|---|---|---|
| **Black screen after the logo, in a loop** (black, logo, black...), with a USB drive or HDD that used to work. It got worse after replacing `boot.iso` a few times; formatting "fixed" it for a while. People turned the console off and on several times until it worked. | When the drive was mounted, the two cores of the Pico tried to load the menu at the same time. Sometimes one erased the other's request, and the firmware ended up "ready" without having loaded anything. | Checks that the menu was really loaded and, if it was not, asks again (up to 3 times). |
| **After several games in a row without powering off**, the next game or the menu would not open. | The file of the previous game was never closed. The file library has a limit of open files, and it overflowed. | Closes the previous file and folder before opening the next ones. Two small memory leaks at every return to the menu are gone too. |
| **Menu stuck at "Saved list..."** after leaving a game with reset. | When launching the game, the firmware forgot to reset how far into the folder the listing was; on the way back it carried on from a place that no longer existed. | The listing position is reset when the game is launched and when the menu is loaded, and reading a folder no longer gets stuck when the drive disappears. |
| **Large reads and writes** could come out wrong. | The number of sectors per request was kept in a number that was too small (up to 255). | Requests are split into 32 KB pieces. |
| **Garbage at the end of a file** read by the menu. | When the file ended before the 2 KB block, the rest came with leftovers of the previous read. | The rest of the block comes zeroed. |

### 📚 New file library: FatFs R0.16

- The library that reads FAT32 and exFAT went from **R0.13a** to **R0.16**, with the security fixes published in 2026.
- It goes in **with no changes at all**. What belongs to the ODE (USB access, searching files by name, the date and time from the clock) lives in a separate layer, and changing version in the future becomes swapping a folder.
- The use of the library was reviewed point by point: every folder and every file opened is closed, and only one core of the Pico touches the drive at a time.

### 🔌 Talking to the console

- **Direction switch of the data pins** in the reply to the console: the order of the switch was wrong and could cause read failures. Fixed.
- **The board's EJECT button in the middle of a game**: it did not return to the menu, because the notice to the console was too short to be seen during the game. Now it returns; in multi-disc games it moves to the next disc.
- **Asking for the root while in the root** reopens the folder: the menu can recover without reading everything again.
- **Limits checked** in the menu's file read and write commands: a request larger than the block does not write outside the area.

### 🔄 Update and backup

- **The console restarts by itself** after updating the firmware from the menu. No more turning it off and on.
- **Firmware backup** only up to the end of the firmware: before, leftovers of old versions in memory went along, making the file large and the copy slow.

### 🧾 Diagnostics

- **`TADEU_DEBUG.TXT`**, the same log as the Pico 2 W, saved in `.3do/logs`, turned on from the menu (in *Test the ODE and the USB*, holding L + R for 10 seconds) when support asks for it. It records the start-up, the drive, the listings, the EJECT button, the disc changes and the resets. At the start come the **pin checkup** and whether the clock was found.

### 🔧 Checkup, clock and board information

- **Pin checkup**, the same as the Pico 2 W: the menu shows the Pico drawn in *Options → ODE Device → Diagnostics → Pico checkup*.
- **Board information** (chip, revision and memory) like the Pico 2 W.
- **Clock searched again during the first minute** after power on.
- **Unknown commands answered**: a newer menu never freezes asking for something this firmware does not have.
- **Features reported to the menu** in a byte of their own: the menu knows what each version has without depending on the number.

### What does not change

- **One file for every board with the regular Pico (RP2040, no Wi-Fi)**, as in 1.0.8: the firmware finds out the board by itself, and the setting it learned stays valid after updating.
- **Updates from the menu**, from any TADEU.
- The DS3231 clock, Optimize USB, direct read and the cover packs stay the same.

---

## 1.0.8 — ⭐ one firmware for every board with the regular Pico

> 🏆 **No other 3DO ODE firmware does this.** No more wondering "is my board DIR-HIGH or DIR-LOW?", and no more flashing the wrong file and ending on a black screen. **One file only: the firmware finds out the board by itself.**

- 🧠 **It learns the board by itself.** ODE boards use one of two data-direction chips, which work with the signal inverted from each other. There used to be one file for each (DIR high and DIR low). Now, at the first power on, the firmware tests, finds out which board you have and keeps the setting inside the Pico. It happens only once.
- 📦 **One file for everything: `TADEU_1.0.8_HIBRIDA.uf2`.** It works on FZ-1, FZ-10, GoldStar and Sanyo; on ODE-only boards and on ODE + CD-ROM boards with a physical switch; on a 2 MB or a 4 MB Pico.
- 🔁 **GoldStar / Sanyo: no more looping logo.** With the USB drive already plugged in at power on, the logo kept repeating. The USB now starts 1 second after the ODE (it was 0.5 s).
- 🕐 **Boards with three 74LVC4245 (dual)**: the clock only starts after the ODE and the USB, and the startup matches the original firmware.
- 💾 **The setting is not lost.** Updating the firmware later, from the menu or through BOOTSEL, keeps what it learned. On another board of a different kind, the Pico learns again.

> ⚠️ **Black screen the first time? It is normal!**
> 1. **Do not turn off yet.**
> 2. Wait for the **Pico LED to blink fast** (10 to 30 seconds).
> 3. Turn the console off, wait 5 seconds and turn it on again.
> 4. The menu opens. The setting is saved and **this does not happen again**.
>
> LED blinking **slowly** = it could not save. Turn off, turn on and repeat.

**How to install**
- **You already have TADEU**: write the card with the web page (or the generator) and use *Options → ODE Device → Update firmware* in the menu.
- **You do not have TADEU**: back up the original firmware first; then hold BOOTSEL, plug the Pico into the PC and drag `TADEU_1.0.8_HIBRIDA.uf2`.

No firmware command changed: menus 1.6 and 1.7 work with 1.0.8 as they are.

## 1.0.7
- ⚠️ **Before installing TADEU for the first time, back up the original firmware** with `picotool` (step by step in the README). TADEU has not been tested yet on the FZ-10 dual boards, nor on GoldStar and Sanyo.
- ⚡ **Optimize USB: the media folders go to the start.**
  - **The problem.** A card keeps the file names in a list, in the order they were written. To open a cover, the ODE reads that list from the start until it finds the `covers` folder. When you copy the games first and the media later, the folder ends up at the end, after hundreds of games, and every cover costs that whole read. On a hard disk with 650 items that was close to 0.2 second per cover just to find the folder.
  - **Why the computer cannot fix it.** In the exFAT format, Windows always writes what is new at the end of the list. Renaming, moving or copying again on the PC does not change the position.
  - **What the firmware does.** The ODE itself reorganizes the list: it takes the `covers`, `screenshots`, `videos` and `.config` folders out of where they are and puts them back in the first positions. It takes about 20 rename operations. **No game and no cover is copied or deleted.**
  - **The result.** In tests, with 650 games in the root, finding the covers folder dropped from about 290 card reads to 3, on exFAT and on FAT32.
  - **How long it takes.** Checking whether the card needs it takes an instant and is done every time the console is turned on. Optimizing takes 10 to 30 seconds and only needs to be done **once per card** (again only if you format it or recreate the folders).
  - **If power is lost halfway**, next time the firmware notices what was left unfinished and completes the job.
  - Needs menu **1.6** or newer, which is what asks and sends the command.
- 🎯 **Direct reading inside a file (*seek*).** The firmware now jumps to any point of an open file instead of reading everything from the start. With it the menu fetches a game's description by going straight to its text, and the way is open to keep all the covers in a single file.
- 📦 **Files: `TADEU_1.0.7_DIR-HIGH` and `TADEU_1.0.7_DIR-LOW`**, one for each kind of board (see the explanation under 1.0.6).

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

## 1.0.6
- 🕒 **The clock protects itself.** At power-on the firmware looks for the clock chip (DS3231). If the board does not have it, the two clock pins are released and the date and time functions stay off, instead of disturbing everything else.
- 📦 **Two files, one for each kind of board: `TADEU_1.0.6_DIR-HIGH` and `TADEU_1.0.6_DIR-LOW`.**

**Which file: DIR-HIGH or DIR-LOW?**

The ODE boards have a chip that controls the direction of the data between the ODE and the console. There are two models of that chip, and they work with the direction signal inverted relative to each other. The firmware must match your board.

- **`TADEU_1.0.6_DIR-LOW`**: original Waveshare board (74HC245 chip).
- **`TADEU_1.0.6_DIR-HIGH`**: clone boards such as tzmwx and TaiHu (74LVC4245 chip).

**If you write the wrong one:** the console shows the 3DO logo and then a black screen. Nothing is damaged: put the Pico in BOOTSEL mode (hold the button while plugging it into the computer) and write the other file.

## 1.0.5
- **Real-time clock (DS3231)**: date, time, temperature and battery state.
- **Files written with the right date and time**.
- Setting the clock from the console.

## 1.0.4
- **USB space**: total size and free space reported to the menu.

## 1.0.3
- **A single code base for both boards** (the original and the clone with a regular Pico), chosen at build time.

## 1.0.2
- **Version marker** inside the firmware, which the menu reads and shows.

## 1.0 and 1.0.1
- **Fast list by extension**: games are recognized by `.cue` and `.iso` without opening each file. Launching a game at the end of the USB dropped from about 30 s to 2 to 4 s.
- **Incremental paging** of the list.
- **Folder creation** from the console.
- **Firmware backup** from the console, verified byte by byte.
- **Update from the menu**, with a staging area, CRC check and verification of every block written. The firmware in use is never overwritten before the check.
- **Fail-safe update at power-on**: checks before and after copying; if anything fails, it enters recovery mode instead of starting broken.
- **Chip serial number.**
- File opening fixed: reading a file that does not exist no longer creates an empty file.
- Flash memory map adjusted for 2 MB chips.
- Recovery always possible through BOOTSEL.

---
