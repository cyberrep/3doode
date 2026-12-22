# 📝 Version history

[← Back to start](README.md) · **English** · [Português](CHANGELOG.pt.md) · [Español](CHANGELOG.es.md)

Everything that changed in the **menu** (`boot.iso`), the **TADEU firmware** and the **PC tools**, from the newest version to the oldest.

- [Menu — 2.0](#menu--20)
- [Menu — 1.7](#menu--17)
- [Menu — 1.6](#menu--16)
- [Menu — 1.5](#menu--15)
- [Menu — 1.4](#menu--14)
- [Menu — 1.3](#menu--13)
- [Menu — 1.2](#menu--12)
- [Menu — 1.1](#menu--11)
- [Menu — 1.0](#menu--10)
- [Menu — before 1.0 (0.x versions)](#menu--before-10-0x-versions)
- [TADEU firmware](#tadeu-firmware)
- [Generator and PC tools](#generator-and-pc-tools)

---

## Menu — 2.0

> 🚀 **The biggest 3DO ODE update so far: the 3DO gets Wi-Fi and Bluetooth inside the ODE itself.**
> Swap the board's Pico for a **Raspberry Pi Pico 2 W** and the same ODE that runs your games from the USB stick gets a **radio**: no extra box, no adapter on the controller port, no extra cable out of the console. With it the 3DO gets **Bluetooth controllers** (up to 4, together with wired ones), **Wi-Fi**, **Homebrew downloaded and played right on the console**, **a setup page on your phone**, **covers, screenshots and videos from the internet**, **time from the internet** and **menu and firmware updates without removing the USB stick**.
>
> 🧩 **One `boot.iso` for both Picos:** menu 2.0 runs on the **regular Pico (RP2040)** and on the **Pico 2 W (RP2350)**, finds out which one it is and shows only what the board has. Only the firmware differs: **TADEU 1.0.9** on the regular Pico, **TADEU 2.0** on the Pico 2 W. The USB setup page asks which Pico you have before writing the firmware.
>
> Staying on the regular Pico still brings a lot: **6 languages**, **setup wizard**, **new diagnostics**, the **Pico checkup**, **wired controller count**, **restart by itself after updating**, a lighter menu and many fixes.

> 🔵 **PICO 2 W** — this badge marks what needs the Pico 2 W with the **TADEU 2.0** firmware. What has no badge applies to any board. The menu finds out the board by itself and **only shows what it does**.

<table>
<tr>
<td align="center"><b>Main screen with Homebrew, Wi-Fi and controllers</b><br><img src="github/30-home-2.0.png" width="380"></td>
<td align="center"><b>Homebrew: download and play</b><br><img src="github/31-homebrew-lista.png" width="380"></td>
</tr>
</table>

### 📡 What the Pico 2 W adds to the menu

With the **TADEU 2.0** firmware on the Pico 2 W, these extra options and screens appear (on other boards they stay hidden):

| Where | What appears |
|---|---|
| Main screen | **Homebrew** tile, **Wi-Fi** icon with the signal, **Bluetooth controller** icons with the battery |
| Options → ODE Device → **CONTROLLERS** | Bluetooth controllers (pairing, list, button test), Low battery warning, Map buttons, Turbo, Mode and mouse, Back to the menu from the controller |
| Options → ODE Device → **WI-FI** | Wi-Fi (scan, connect, details and tests), Connect at power on, Generate access password, Allow writing from the page |
| Options → ODE Device → **DOWNLOAD** | Updates (menu and firmware), Check when connecting, Covers, Screenshots, Videos, Join into the .pak, Download media now, Join into the pack now |
| Options → ODE Device → **CLOCK** | Time zone and Automatic sync (time from the internet, with the DS3231 clock) |
| Options → ODE Device → **INFORMATION** | Features: Bluetooth, Wi-Fi, A/B slots and the controller board (BSS138) |
| Browser (phone or PC) | **ODE page**: every option, preview of the main screen, upload of covers and screenshots, delete games |
| Setup wizard | Wi-Fi, time zone and Bluetooth controller steps |

**🎮 Bluetooth controllers** 🔵 **PICO 2 W**
- **Play wirelessly on the 3DO.** Up to **4 Bluetooth controllers** at the same time: DualSense and DualShock 4, Xbox, Switch Pro, 8BitDo and others. Pairing is done from the menu and is remembered: next time just turn the controller on.
- **Wired and Bluetooth together.** With a wired controller in the port, it is player 1 and the Bluetooth ones come after it, by themselves. With no wired controller, Bluetooth is player 1.
- **Map buttons**: choose which button of your controller does each 3DO button. The screen shows the names of **your** controller (Cross, Circle, A, B...).
- **Turbo**: per button, with the speed you choose, and a controller button to turn it on and off.
- **Mouse and flightstick**: each controller can play as a regular controller, the 3DO **mouse** or the **flightstick**, with an adjustable mouse speed.
- **Back to the menu from the controller**: hold the button combination you choose and the game returns to the menu, without getting up from the couch.
- **Button test** for the Bluetooth controllers and a list of the connected ones, with the name of each.
- **Battery on the main screen**: one icon per controller, with the charge. **Low battery warning** at 10%, 20% or 30% (or off), repeated at half that level.
- Installation needs a cheap level-shifter board and 7 wires (5 to the Pico and 2 to the controller port): [step-by-step manual](docs/BLUETOOTH.md).
- **ODE information → Features** says whether the controller board is connected: *Controller (BSS138): Yes / No*.

**📶 Wi-Fi** 🔵 **PICO 2 W**
- **Scan networks, on-screen keyboard and connect**, all from the controller. The network is saved and the console **connects by itself at power on** (it can be turned off).
- **Connection details**: signal, channel, IP, mask, gateway, DNS and MAC. Ping, name (DNS) and time **tests**.
- **Signal on the main screen**: the Wi-Fi icon shows the signal strength.
- **Time from the internet**: with the DS3231 clock installed, the console sets the time by itself when it connects. You only choose the **time zone**.

**🕹️ Homebrew: download and play** 🔵 **PICO 2 W**
- **A new tile on the main screen: Homebrew.** It opens the list of games made by the community for the 3DO, kept on the project's GitHub. Anyone can send their game to the list.
- **Details of each game**: cover, publisher, genre, year, category, **size** and the description in the menu language. ◄ ► goes from one game to the next, as in the description of your games.
- **A downloads the game straight to the USB**, into the `homebrew/` folder. The menu first checks that it fits on the drive and shows the percentage and the speed.
- **A dropped download resumes from where it stopped**: the menu asks *Continue*, *Cancel* or *Restart*.
- **The game enters the list right away**, with cover and description, without reading the USB again.
- **LINK**: shows a **QR code** with the page of the game's project. Point your phone camera at it.
- The Homebrew tile can be hidden in *Options → Appearance → Main menu*.

**⬇️ Updates and media over the internet** 🔵 **PICO 2 W**
- **Update the menu and the firmware from the console itself.** In *Options → ODE Device → Updates* the menu looks for the new version, downloads it, checks it and installs it. With *Check on connect*, it tells you by itself when a version comes out.
- **Download the covers, screenshots and videos of your games**: the menu looks at the games on your USB and downloads only what belongs to them. For each kind you choose *Missing*, *Update*, *All* or *No*.
- **Pack**: after downloading, the covers and screenshots can be packed into the `.pak`, which opens faster. *Automatic* follows what your USB already uses.
- Downloaded covers appear right away, without restarting.

**🌐 The ODE page in the browser** 🔵 **PICO 2 W**
- **Set up the 3DO from your phone or computer.** With Wi-Fi connected, open in the browser the IP address the menu shows.
- **All the menu options**, in the 6 languages, with a **preview of the main screen** that changes as you tweak them.
- **Send covers and screenshots** for your games, see the one already on the drive and **delete games**.
- **Security**: *Generate access code* shows a 4-digit code **on the TV**, and the page only opens for whoever is in front of the console. *Allow writing from the web page* turns sending and deleting files on and off.

**🔄 A safer firmware update**
- **The console restarts by itself** at the end of the update. No more turning it off and on.
- 🔵 **PICO 2 W** — **Two firmware slots (A/B), optional.** The new firmware is written to a separate slot and the one in use is never touched. If power fails halfway, or if the new firmware does not work, **the ODE goes back by itself to the previous one**.
- 🔵 **PICO 2 W** — **The menu tells you why** it refused a file: wrong size, incomplete file, CRC, firmware for another board, old firmware or write error.
- **Board protection**: the menu checks that the file is for your Pico before writing it. Firmware for the regular Pico does not go into the Pico 2 W, and vice versa.
- **Writing retries by itself** the block that failed, instead of stopping with an error.
- **Faster firmware backup**: the menu stops reading when the firmware ends.

**🌍 6 languages**
- **Français, Italiano and Deutsch** join Português, Español and English. Switching is still instant.

**🧭 Setup wizard**
- The first time menu 2.0 powers on, a wizard asks the essentials in one minute: language, how to view the games, list or folders, start screen, music, sound effects and background.
- 🔵 **PICO 2 W** — then come the **Wi-Fi**, the time zone (with the clock) and, last, the **Bluetooth controller**.
- **B** skips. It can be opened again in *Options → General → Setup wizard*.

**🔧 Pico checkup** (new)
- **Options → ODE Device → DIAGNOSTICS → Pico checkup.** The Pico is drawn on screen, seen from above, with **each pin in a color**: green ok, blue in use (the menu is running through it), red problem, gray GND, power or unused.
- The D-pad picks the pin; below it shows the **pin, GPIO, function and result** (e.g. *Pin 2 - GP1 - SCL clock: loose*), and the **list of problems**.
- Finds **loose wires and cold solder joints** on the clock, the controller board and the eject button, without a multimeter.
- The drawing shows the right model: **Pico 2 W (RP2350)** or **Pico (RP2040)**.
- Each test is saved to **`checkup.txt`**, in the configuration folder, to send to whoever is helping.
- **A** tests again, **B** goes back. Needs the TADEU **2.0** (Pico 2 W) or **1.0.9** (regular Pico) firmware of this release.

<p align="center"><img src="github/54-checkup-pico2w.png" width="380" alt="Pico 2 W checkup: the clock with a loose wire"> <img src="github/56-recursos-bss138.png" width="380" alt="Features: Controller (BSS138) Yes"></p>

**🎮 Wired controllers on any board**
- **The wired controller icon follows what is plugged in**: plug a controller, it appears; plug the second, it becomes 2; unplug, it goes down. Works **on any ODE**, even without the controller board, because the menu asks the 3DO's own system.
- **Console information** shows **Controllers connected** with the real number.

**🕐 Clock**
- **A clock without battery** no longer disappears: the menu warns that the time is wrong and goes straight to *Date and time*.
- With this release's firmware, **a clock that is slow to wake up** (module without battery) is found by itself in the first minute, without restarting the console.

**🩺 Test the ODE and the USB**
- **New, simple screen**: one line for each item (firmware, games, speed, format, space, covers, NVRAM, Wi-Fi), in green, yellow or red, and below it **what to do** when something is not right. **C** opens the technical details from before.
- **USB information** shows the format of the drive (FAT32 or exFAT).

**🖥️ Main screen**
- **Controller icons** on the bottom bar: black for a wired controller (on **any board**), blue for Bluetooth with the battery. The *Controllers: Show / Hide* option exists on every board.
- 🔵 **PICO 2 W** — the Wi-Fi icon with the signal, and the **Homebrew** tile.

**📋 Game list**
- **Up to 800 games** on the same USB.
- **Games with up to 6 discs** show one icon per disc; discs marked by letter (Disc A, Disc B...) are grouped too.
- **In Folders mode**, the folders stay together at the start and, in the List, take the colour of the folder icon.
- ***Read at power on: Only new*** finds the new game and also the **renamed** game.
- **Last game inside a folder**: **A** on the last game panel opens the description even when the game is in a folder.
- **USB with no games**: a warning, and the menu keeps working.

**🪟 Windows**
- **One design for every window** of the menu, the tools and Wi-Fi.
- **Texts wrap at words**, never cut in the middle.

**⚡ A lighter menu**
- The Options, the tools, the Wi-Fi and Bluetooth screens and "Play the CD" became **modules**, loaded only when you open them. More memory is left for covers.
- The memory of the game list is now **the size of your USB**, no longer a fixed size.

**📁 One folder for the menu: `.3do`** 🔵 **PICO 2 W**
- Everything that belongs to the menu (options, covers, screenshots, videos, saves, ROMs and firmware) lives inside **`.3do/`**, and the root of the drive is left with only `boot.iso` and your games. **The change is automatic** at the first power on, without losing anything.

**🐞 Fixes**
- **Settings written safely**: if writing fails halfway, the old file stays valid.
- **Extracting the ROMs and the RAM**: the copy stopped halfway on some drives. Now the block that failed is written again.
- **Clock showing without the DS3231 module**: the heading and the *Date and time* option are gone for whoever does not have the clock.
- **Empty groups in Options**: a group with no line for your board no longer appears.
- **Button test of the Bluetooth controllers**: holding **B** leaves the screen, also from the Bluetooth controller itself.
- **Downloaded or replaced covers** appear without restarting the console.
- **Regular Pico with the `.3do` folder**: packed covers and screenshots (`.pak`) did not appear.
- **Regular Pico: "Game data" froze** reading forever on some USB sticks.
- **Regular Pico: the console restarts by itself** after updating the firmware from the menu (before, you had to power off and on).
- **Wizard without radio**: the Wi-Fi line no longer appears on boards without Wi-Fi.
- **Optimize USB** only appears where it has an effect.

---

## Menu — 1.7

> ⭐ **Together with this version: TADEU firmware 1.0.8, one file for every board.** The firmware finds out the board by itself; no more choosing DIR-HIGH or DIR-LOW. Details in the *TADEU firmware* section, further down.

**Home screen**
- 💿 **New CD on the "Play CD" tile** (Xport): a disc with a rainbow reflection that spins when the tile is selected. The same disc shows up large on the "Play the CD" screen while the CD loads.
- 🧹 **Cleaner "Games" tile**: it shows only the number of games, without repeating the word; the controller and the CD no longer touch the line at the top of the tile.

**Screensaver**
- 🌙 **The screen darkens little by little** before the screensaver starts. Any button cancels it.

**Fixes**
- 📋 **Game list read again every time the console was turned on**: when the saved list file was left incomplete on the card, the menu always read every game again. Now it notices and rewrites the file.
- 🕐 **Clock showing without the RTC module**: on boards without the clock, the menu showed the time and the clock option. Now it detects the stopped clock and hides both.

**Web page**
- ✅ **One firmware**: the page no longer asks "DIR-HIGH or DIR-LOW" and always writes **TADEU 1.0.8**, with the first-time black screen warning next to it.
- 🖼️ **Covers and screenshots from libretro** as an extra source in *Find the game*. The search sits at the top and shows what comes from our library and what comes from libretro.
- ✏️ **Your own texts**: year, genre, developer, publisher and description of each game.
- 📤 **Send to the library**: gathers the media you added and opens the request on GitHub.
- 🗂️ **Media in groups**: *Your media*, *Media* and *ODE* (Menu and Firmware), with the buttons in the new style.
- A game with both `.cue` and `.iso` no longer shows up twice.
- Texts borrowed from another region when yours has no description.
- Rename respects the disc number and accepts the game you linked by hand.
- The rename `.bat` no longer creates loose files in the root of the card.

---

## Menu — 1.6

**Optimize USB** (with the TADEU 1.0.7 firmware)
- ⚡ **Covers open much faster on full cards.** On a card with hundreds of games, the cover, screenshot and video folders usually end up stored after all the games, and the ODE has to go past every one of them each time it opens a cover. The menu now asks the ODE to put those folders at the start of the card. No game is copied or deleted: only the order of the folders changes.
- **At power on, the menu checks by itself** (it is instant). If the card needs it, it asks: *"Media at the USB's end: optimize for faster loads. Up to 30 s, only once."* With a yes, it optimizes and reads the game list again.
- **Options → ODE Device → Optimize USB**: *Check at power on* (default) or *Off*. With a microSD the menu shows "Optimize SD". And **Optimize now**, to do it right away.
- Only shows up with the **TADEU 1.0.7 firmware or newer**. With other firmwares nothing changes.

**Covers and screenshots in a pack** (with the TADEU 1.0.7 firmware)
- 📦 **Covers and screenshots can go in a single file per folder**: `covers/small.pak`, `covers/large.pak` and `screenshots/medium.pak`. The menu opens the pack and goes straight to the image instead of looking for each file in a folder with hundreds of them.
- The **web page** builds it: under *Media*, **Format of covers and screenshots: PAK or Individual**. With PAK the images go straight into the pack, written in one go; with Individual, one file per image, as always. When you change the format the page converts what is already on the card. Image outside the pack, card without a pack or an older firmware: the menu uses the loose files.
- Under *Media* you tick **what goes into the pack** — small covers, large covers, screenshots and full screen, in any combination — to control the size.
- *ODE information* shows **Covers in a pack** and **Screens in a pack**: Yes or No.
- Memory: 8 bytes per image in each pack (about 7 KB for 293 games across the three).

**Console information**
- 🔎 **"Chips" group**: the full **MADAM** and **CLIO** registers and your console's **video encoder** — *Brooktree (BT9101)* on NTSC, *Brooktree (BT9103)* on PAL, *ANVIL* or *VP536 or ANVIL*. Useful for anyone thinking about an RGB or 240p mod.
- The screen is leaner: the system version and the music state are gone (they stay in the diagnostic report), and "Covers in memory" moved to *ODE information*.

**Web page**
- **Rename: when the browser does not allow a direct rename**, the page asks for permission again and, if that still fails, asks whether it may do it by copying the file under the new name and deleting the old one.
- **Rename: "already exists" warning** when the card already has a file with the new name (the same game twice). That file is left as it is.
- 🔍 **Find the game** (on the Games screen): for a game left without cover, screenshot or texts, pick the right game in the library and its media is used for your file, without renaming anything. Or use your own image: paste it (Ctrl+V), drag it or choose a file, and it shows up right there.
- 📦 **Download my images (.zip)**: gathers the covers and screenshots you chose by hand, named after the game, to send to the library.
- **Optimize USB** option in *Options → ODE Device*.
- When writing the firmware to the card, the page picks the **newest** one for your board by itself and tells the menu its version.
- **Header with the current version**: BOOT and FIRMWARE.
- **The page knows what is on the card**: the menu stores its own version (`menu_ver`) and the firmware version; the page stores the board (`ode_dir`, DIR-HIGH or DIR-LOW). If the card is already on the current version, *Menu* and *Firmware* start as **No**; if the firmware is older, the file for your board is already selected.
- **Optimize USB / SD** only shows with TADEU 1.0.7 or newer.

**Update firmware**
- The confirmation shows the ODE's **current version** and the **new version** about to be written.
- When writing ends, the screen asks you to **turn the console off and on**, blinking yellow and red.

**ODE information**
- New **USB** (or **SD**) line: *Folders optimized* or *Not optimized*.
- The menu stores the firmware version in the card's options file (`ode_ver`), so the web page knows what your ODE has.

**List**
- **List with Screenshot or Video:** a thin line (1 pixel) separates the image from the top and bottom bars.
- With covers and screenshots in a pack, videos stay as separate files and play normally.

---

## Menu — 1.5

**Fixes**
- **The controller no longer freezes while covers load.** Each cover is now read in short steps, and the controller keeps responding during loading, in every view. A quick tap on a direction is no longer lost.
- **Strip view: the country was cut off**, showing only its first letter. Year and country now sit on a translucent band along the bottom of the game screenshot (year on the left, country on the right); the genre stays in the text.
- **Strip view: a game name that does not fit on screen now scrolls**, as in the List.
- **Message windows and Tools:** the button band went past the rounded border of the window.
- **Showcase:** the CD jewel case cover sat lower than the long box; both now start at the same height.

**Speed**
- ⚡ **Covers load before you reach them:** the current page and the next one, in the Covers view.
- **Game screenshots ready as you browse** (Strip, and List with screenshot): the menu keeps 5 screenshots and reads the neighbours of the selected game ahead of time.
- **Faster description in Showcase and Strip.** On an ODE that can seek inside a file, the menu jumps straight to the game's text instead of reading the description file from the start.
- **Lighter drawing** in the Covers view while covers arrive.

**Memory**
- 🧠 **More covers in memory at once.** Tools and the save catalogue only take memory while open, the folder area only exists in Folders mode, and free video memory now holds covers.
- The cover space is rebuilt on every view change, sized for what the view needs.

**Web page and manuals**
- 🧭 **Step by step on the page**: a box in the middle of the first screen takes you through the five stages (Card, Names, Media, Options, Write), with Back and Next.
- **Rename shows "from → to"** with what changes in each name highlighted in colour.
- 📖 **"How to use" button on the page**: the five steps to prepare the card, in 3 languages.
- **Page manual** ([docs/SITE.md](docs/SITE.md)), step by step and with pictures. The README now points to the page first; the generator became the advanced route.

**Options and texts**
- 🎚️ **New option Options → Appearance → Media → Strip transparency** (0%, 25%, 50%, 75%, 100%): how much of the cover shows behind the year/country and discs/favourite strips. Default 75%.
- **List with Screenshot or Video:** the dividing lines between the image and the top and bottom bars are gone.
- **Lighter Ambilight format:** building the glow is faster and runs in a step separate from reading, so it does not hold the controller.
- **Options → ODE Device** opens as an accordion, like Appearance (every submenu that does not fit on screen works this way).
- First start text: **"SAVING THE GAME LIST — The next startup will be faster"**.

---

## Menu — 1.4

**Game list**
- **The first game on the card no longer goes missing on the Xport with FAT32.** On cards with one folder per letter, the game in the first folder (e.g. `#/3D Pinball…`) was left out of the list.
- **A game with no description uses the one from the same game of another region.** "Battle Blues (Korea)" shows the developer, genre, year and description of "Battle Blues (USA)" when only one of them has text.
- The **COULD NOT START** notice shows the whole error code (it used to show only the last digit).

**Covers**
- 🖼️ **New option Options → Appearance → Cover format.** Long boxes and CD jewel cases are no longer stretched:
  - **Original** (default): the cover is shown in its own proportion, with the frame around it.
  - **Ambilight**: the cover in the middle, with a glow in the cover's own colors filling the rest.
  - **Black background**: the cover in the middle, the rest black.
  - **Stretched**: as it was before.
- It applies to every screen: List, Covers, Carousel, Carousel FX, Showcase, Strip, Description and the small cover on the home screen.
- In the **List**, the cover always starts at the height of the first game row, and the gold line and the play count sit right under it.
- Covers need to be **written again** (the web page does it by itself); old ones keep working, stretched as before.

**Options and Tools**
- The **Test the ODE and the USB** report (`3dodiag.txt`) now also carries the USB read log: a single file to send when something goes wrong.
- Five texts that showed up in Portuguese in Spanish and English are now translated (Read the USB again, save backup and the missing-tool notice).

**Web page**
- ✨ **Sharper, cleaner images.** Covers and screenshots are now shrunk by averaging the whole area of the original image, with light sharpening and no dithering: the jagged edges, the grain and the white outline around letters and characters are gone.
- **Covers in their real proportion** (long box and CD jewel case), ready for the Cover format option.
- **Old covers and screenshots on the card are replaced by the new ones** on the first write, even with "Keep" selected. Only the ones with no source to rebuild from stay.
- **Summary before writing**: the Write to the card screen shows what will be written, what is already on the card and the total number of files.
- **The right region's cover** for your own images: "Cannon Fodder (USA)" no longer takes the "(Europe)" cover. With no cover for the region, the order is USA, Europe, Japan.
- Images in subfolders with unknown names (such as `cover3d`) no longer count as covers.
- One button at a time while writing: Start when idle, Stop while writing.

---

## Menu — 1.3

**Game list**
- 🏷️ **New option Options → Games → Game names: Title or File.** With **File** the list shows the file name without the extension (e.g. `Doom (USA)`); with **Title**, the usual clean name (`Doom`).
- **A game stored as `.cue` + `.iso` with the same name shows up only once** (it used to show twice). If you use the saved list, run **Read the USB again** once.
- **Empty Favorites and Recents**: new messages and the window closes on the first button press.

**Notice and confirmation windows (standard pop-up)**
- 🪟 **Every confirmation and notice now uses the same window**, in the menu and in the Tools: yellow title, golden line, text and a band at the bottom with the buttons (Ⓐ YES / Ⓑ NO, Ⓑ BACK, Ⓑ CANCEL). Several of them used to open full screen.
- **One window from start to finish.** For backup, restore, extraction and firmware writing, the same window shows the question, the progress and the result.
- **SUMMARY inside the window** at the end: "Saved successfully", size and time; in the save manager, the count of copied, identical and failed items.
- Clear recents and clear statistics ask in the window, describing what will be erased.

**Write progress**
- 📊 **New "SAVING" progress**: shows what is being written (system ROM, firmware, NVRAM…), the **file name**, the bar with the percentage and the **speed in KB/s**.
- **Ⓑ cancels the firmware backup and the firmware write.** When writing, the cancel happens before applying: the current firmware stays.
- Writing the firmware asks for **a single confirmation** (it was two).
- After writing the firmware: "The ODE is restarting the 3DO. If it doesn't return, power off and on."

**Options and Tools**
- **Read the USB again happens inside the window**, with the game count and the bar, without switching to the start screen.
- Real scroll arrows on the information screens (they were the letters `^` and `v`).
- Restore the options backup: clearer text ("All items will be restored from USB.").
- The **STARTING THE GAME** window got the yellow title, like the others.

**Web page**
- New options **Show games (List / Folders)** and **Game names (Title / File)**.
- When preparing the card, it **creates the `.config`, `saves`, `firmware` and `roms` folders**, so the menu finds everything in place.
- The firmware choice is now **DIR-HIGH** or **DIR-LOW**, with an explanation of which one fits each board.

---

## Menu — 1.2

**Folder navigation**
- 📁 **New option Options → Appearance → Show games: List or Folders.** In **Folders** mode, the card's folders become items you **enter** (A) and **go back** from (B). A folder with 2 games or more becomes a folder; **a folder with a single game becomes that game**. System folders (covers, videos, saves, roms…) stay ignored.
- 🎨 **Folders match the menu's look**: a yellow folder icon with a **big letter in the middle**, cover-shaped in the large modes (Covers, Carousel, Showcase, Strip). The folder is **transparent**, with no frame — only the selected one is highlighted.
- Clearer **"no games found"** message (in all 3 languages), warning about reserved folder names.

**Save manager**
- 🌎 **Fully translated** (Spanish and English): a few screens were still Portuguese-only.

**Fixes**
- The folder list shows up **right away**, without re-reading the USB.
- Fixed a cover-border color swap (red where it should be blue) in some modes.

---

## Menu — 1.1

**Save manager**
- 🎮 **Shows which game each save belongs to.** A bar under the list gives the game name of the selected save (e.g. `alone1.save` → Alone in the Dark). The table has 240 names, ignores upper/lower case and recognises numbered saves (`TE_Devils_1`, `EA_RR3`...). A save that is not in the table is shown by its file name.
- **Copy with the game name or the original name**: the menu asks when copying to USB. With the game name the file becomes `Game (save name).sav`. **Back on the console the save always gets its original name**, which is what the game looks for.
- **Name table can be updated without replacing the menu**: the web page writes the table to `.config/3dogamessaves.ode`. Without that file the menu uses its built-in table. You can also create the file by hand with corrections only (`=name<TAB>game` or `*prefix<TAB>game`).
- **Much faster to navigate**: the screen background is no longer redrawn on every move.
- **Consistent screens**: title, gold bar and text. The copy/restore **SUMMARY** shows one count per line, in colour (green copied/restored, yellow identical, red errors), and gives the reason for the last error.
- **USB list in alphabetical order.**
- **Saves copied into the `saves/` folder from a computer** now show up and restore after the card is prepared on the web page (it records each file in the `saves/3dosaves.ode` catalogue). A catalogue line without a CRC restores unchecked; with a CRC, a changed file is still refused.
- Backups made with 1.0 still restore.

**Showcase and Strip**
- ⚡ **Showcase and Strip are much faster to navigate.** In 1.0, on every game change the menu waited and read the text file again, even for a game it had just shown; on large lists the description took close to 1 second.
- **Instant description when going back or forward**: the last 8 descriptions stay in memory, so moving back and forth between neighbouring games no longer reads the card.
- **Read-ahead of neighbours**: with the controller idle and the covers already on screen, the menu reads the descriptions of the 2 games on each side and of the letter-jump targets (previous and next). Reading stops as soon as the controller moves, so it delays neither the covers nor navigation.

**Options**
- The menu stores **which ODE it detected** (firmware, type and whether there is a clock). The web page reads this and pre-selects the right choices.

**Web page**
- **Selects the ODE, the TADEU firmware and the clock by itself** from what the menu detected.
- **Writes the save-name table** to the card.
- **Records the saves in the `saves/` folder** in the catalogue and fixes size and CRC of old lines.
- Fix: with **Keep** selected, your own covers, screenshots and videos already on the card are no longer copied again.

---

## Menu — 1.0

First public version. It gathers everything done in the development versions (0.x), described below, and adds:

- 💿🔥 **REAL CDs ON THE XPORT, WITHOUT REMOVING THE BOARD (exclusive).** With the expansion board plugged in, the main screen gains the **CD** tile (dark gray with no disc, light blue with a disc). **A** takes the Xport off the port, asks you to open and close the lid (FZ-10) or opens and closes the tray (other models), and the console restarts by itself into the disc. **B** cancels. The Xport factory menu has no such function. Confirmed on real hardware on the FZ-10; automatic tray on the other models is being tested. The routine lives in a separate file on the disc (`XportCD`), loaded only at that moment.
- **New description screen**: the game name moved to the top bar and the sheet was organised ("Played: 2x - Last date", **developer**, **publisher**, genre, year, country, discs with icons). With one image, the sheet sits beside it; with two, the images go to the left and the sheet and text to the right; with three, the images stay on top. Long names, developers and publishers scroll slowly; scrolling the text no longer stops the video; the favorite effect shows over the cover.
- **You choose what the sheet shows**: *Options > Appearance > Description* shows or hides each item.
- **Publisher of each game**, shown in Showcase and Strip (the game texts gained the `Publisher` field).
- **Videos of 20 seconds at 15 frames per second** as the default.

What 1.0 has, in short: 6 view modes, video preview, favorites, recent games and statistics, filter and sorting, multi-disc, save manager, console tools, 3 languages, real-time clock, console detection and support for both firmwares.

---

## Menu — before 1.0 (0.x versions)

The development versions, from the newest to the oldest.

### 0.9 — Showcase, Strip, backgrounds and new options

**New Showcase and Strip modes**
- **Two new view modes**: **Showcase** (a large cover with developer, genre, year, country and the whole description) and **Strip** (the game screenshot and the description on top, a sliding row of covers below).
- In both, ◄ ► changes game and ▲ ▼ scrolls the description.
- The screenshot and the description of the game are read **before** the neighbouring covers, so they appear right away.
- On the last game panel of the main menu, **A opens the description** and P plays right away.
- **Translations outside the program**: Spanish and English became files on the menu disc, read only when used. The program got smaller and memory was freed.
- **Faster options**: moving between items and changing values no longer redraws the whole screen.
- **Percentage inside every progress bar.**
- When a write finishes, the screen shows the **size and time** ("6 minutes and 11 seconds").
- Controller test: the exit bar takes the colour of the controller holding the buttons.
- The settings backup lists what will be saved: settings, recent games, favorites and statistics.
- The screen saver no longer starts right after a long operation.
- The last game cover no longer disappears when changing the view.

**Backgrounds, separate tools and memory**
- **9 backgrounds** (Default, Carbon fibre, Brushed steel, Honeycomb, Stripes, Grid, Plate, Vignette, Dots).
- **Tools in a separate module**, loaded only when one of them opens: the menu got lighter.
- **Cover memory per view**: the Covers grid keeps many small covers; the other views, large covers.
- **Screen saver** with the 3DO logo and the consoles drifting across the screen.
- Music playing again on consoles with little free memory.
- Firmware update success screen with the console picture and the reminder to power off and on.
- *About* shows the ODE firmware and version; *Console information* shows the music and the covers in memory.
- The Appearance accordion always opens closed.
- The clock is polled every 5 seconds, making the menu more responsive.

**New options and sound**
- **Appearance as an accordion**: Main menu, Games, Media and Screen, one group open at a time, animated.
- **Sort by** name, year, genre, developer or most played.
- **Remember the position**, **Article in front**, **Start screen** and **Screen saver**.
- **Backup and restore of the settings**, favorites, recent games and statistics, and **Restore the defaults**.
- **Own music player**, with a **volume bar** that changes on the spot, and the **Random** option.

### 0.8 — Game card, factory firmware, clock and media

**Game card and adjustments**
- **Game card at start**: cover, name in yellow, genre, year and country in blue, "played N times" and "N discs added to the queue".
- **Name speed** in 5 levels.
- Last game cover fixed in the Covers grid; adjustments to the list lines.
- Games opening again on the factory firmware after browsing folders.

**Factory firmware and clock**
- **Full compatibility with the factory firmware**: the menu no longer uses commands it does not have, and writing to the USB gained retries.
- **Features per firmware version**: each option only appears if the installed firmware has it.
- **Warning for a clock without a valid time** (low battery), without freezing the menu, with a shortcut to set it.
- When setting the clock, the year already starts at the current year.
- Entering and leaving the last game panel became instant.
- On the expansion-port ODE, the texts say **SD** when the media is a microSD card.
- Measurement of start-up times.

**List, statistics and sounds**
- **Video in the list**: the preview plays in the box next to the list.
- **Star effect** when adding and removing a favorite, with its own sound.
- **Statistics as a ranking**, with the number of plays of each game.
- Sounds kept on the menu disc.
- **Read the USB again** live, and options saved on the spot.
- **Acknowledgements** page with scrolling.
- "Last" entry at the top of the game list.
- The list is read only once, and full diagnostics.
- List fixed on the expansion-port ODE.

**Media in two sizes**
- **Covers and screenshots in two sizes**: small for the grids, large for the highlight and full screen.
- Covers read with fewer commands; Covers grid with 3 pages in memory.
- Video in several sizes, with a still image when the video is heavy.
- **Formats per language** (date, time, temperature, numbers).
- **Storage manager** and **Date and time** screen.

### 0.7 — Video and sound
- **Cinepak video** with its own decoder: in the description, full screen (X) and later in the list.
- **Sound effects and background music**, with 10 tracks.
- Final buttons of the description screen.

### 0.6 — New look and tools
- **New look**: thin bands on every screen, a shine passing over the selected tile of the main menu.
- **Controller test** with the picture of the controller, for up to 8 controllers.
- **Picture adjustment**.
- **Saved list** (*Read at power-on*) to start faster.
- **Language switched on the spot** (Português, Español, English).
- Menu images outside the program, on the disc.
- **ODE and USB test**.
- Separate information pages: console, ODE and USB.
- "Game starting" window.

### 0.5 — Playing on any firmware
- Game launching fixed on both firmwares and both boards.
- **Multi-disc**: all discs are queued when you play.
- Less memory used; no list failures on large collections.

### 0.4 — Options, description and saves
- **Options saved to the USB** (`.config/3doconfig.ode`).
- **Game description screen**: cover, screenshot, data and the scrolling text.
- **Favorites, Recent and Statistics**, with date and time.
- **Filter** by genre and country.
- **Storage**: save manager, backup, restore and diagnostics of the NVRAM.
- **Extraction of the console's ROMs and RAM**.
- **Firmware backup and update** from the menu.
- Letters in uppercase, lowercase or capitalized.

### 0.3 — Main screen and identity
- **Main menu** with the Favorites, Games, Statistics, Recent and Options tiles.
- **Last game panel.**
- **Console detection through the BIOS**, with the picture of the machine at the top.
- **Clock, date and temperature** on screen.
- **One cover per game**, and the texts of all games in a single file, read once.
- Disc count, region taken from the file name, translucent strip with the discs on the cover.
- CD icon in place of a missing cover.

### 0.2 — Rewritten from scratch

On November 10, 2026 the menu was **rewritten from scratch**, with new code, faster and simpler to maintain.
- **Alphabetical list** with the cover next to it, cover memory and read-ahead.
- **Four views**: List, Covers, Carousel and Carousel FX (in perspective, with a reflection).
- Automatic **NTSC and PAL**.
- **A single `boot.iso`** for the internal ODE and the expansion-port one.
- Games in subfolders (up to 3 levels) in a single list.
- Jump by letter, scrolling of long names, acceleration when holding the D-pad.

### 0.1 — First generation

From October 10 to November 9, 2026.

- **Last stage** — tabs switched with L / R; 4 view modes; details screen redesigned; Tools and Options reorganized; **firmware backup** from the console; extractions in the `roms/` folder and the NVRAM in `saves/`; screen saver with the 3DO logo and consoles; 10 music tracks.
- Reading by path, guaranteed alphabetical order, instant description, smoother small preview, "Clear" in Recent.
- Folders by letter merged into a single list; stable base.
- Real-time firmware detection, Covers grid drawn by the console's graphics engine, faster genre switching, video preview, firmware update.
- Base menu: alphabetical list, favorites and recent games, filter by genre, cover memory, multi-disc, full-screen screenshots, settings saved to the USB.

---

## TADEU firmware

The firmware has a page of its own, with everything explained: **[TADEU firmware history](docs/FIRMWARE.md)**.

- 🔵 **2.0 — for every board with the Pico 2 W (Wi-Fi and Bluetooth built in)**, file `TADEU_PICO2W_2.0.uf2`: Bluetooth controllers together with wired ones, Wi-Fi, http and https downloads, ODE page, time from the internet, firmware in two slots (A/B, optional) with automatic fallback and the file commands that allow the `.3do` folder. Also:
  - **ejecting during a game goes back to the menu**, and swaps discs in multi-disc games;
  - wired and Bluetooth together: **Bluetooth takes player 1** when the wired one is unplugged;
  - resume a dropped download and know the game size before downloading;
  - fix for the freeze on "Saved list" when coming back from a game;
  - controller board indicator (BSS138);
  - **Pin checkup** (the test the menu shows in Pico checkup);
  - clock searched with more patience at power on and again during the first minute;
  - unknown commands answered (the menu never freezes again asking for something the firmware does not have);
  - wired controller counted even with a fixed `wired_bytes`, and a warning in the debug log when the fixed value does not match the port;
  - debug log with the checkup and the controller settings.
- 🟣 **1.0.9 — for every board with the regular Pico (RP2040, no Wi-Fi)**: new file library (FatFs R0.16), end of the black screen loop with USB sticks or HDDs, many games in a row without powering off, menu stuck on "Saved list...", EJECT button in the middle of a game, **restart by itself after updating**, smaller firmware backup. Also:
  - debug log in the `.3do/logs` folder;
  - **Pin checkup**;
  - board information (chip) like the Pico 2 W;
  - unknown commands answered;
  - clock searched again during the first minute.
- **1.0.8 and earlier**: single firmware for every board with the regular Pico, Optimize USB, direct read, cover packs, DS3231 clock, USB space, backup and update from the menu.

## Generator and PC tools

### December 2026 (menu 2.0)
- **`.3do` folder**: on the Pico 2 W, the generator and the page write everything inside `.3do/`. On the other boards they keep the usual layout.
- **Homebrew covers** (`converter_tudo.py`): the images in `covers/homebrew/` become the covers of the Homebrew list, together in a single file (`homebrew.pak`).
- **Homebrew list editor** (new, a page that opens in the browser): edits the games, the descriptions in Portuguese and English and the size, and exports the list.

### December 2026 (menu 1.7)
- **One firmware**: the generator no longer asks which board you have. It downloads **TADEU 1.0.8** (`TADEU_1.0.8_HIBRIDA.uf2`), writes next to it the version the menu shows before updating, and warns about the black screen step at the first power on.

### November 2026 (menu 1.6)
- **`--pak` / `--sem-pak`**: builds (or deletes) the cover and screenshot packs that menu 1.6 reads with the TADEU 1.0.7 firmware.
- **Firmware**: downloads **TADEU 1.0.7** for your board (DIR-LOW or DIR-HIGH), writes next to it the version the menu shows before updating, and records the board in the options file.

### November 2026 (menu 1.4)
- ✨ **Sharper, cleaner images**: area-average shrinking, light sharpening and no dithering, the same as the web page. The old "preparations" (text, sharp, soft…) are gone.
- **Covers in their real proportion** (long box ≈ 76x140, CD jewel case ≈ 100x87), not stretched.
- **Old covers and screenshots are rebuilt by themselves** on the first run (`generate_usb.py` and `converter_tudo.py`).

### November 2026
- **Publisher** (`Publisher=`) in the game texts, in Portuguese, Spanish and English.
- Video defaults: 20 seconds, 15 frames per second.
- **Cinepak videos** (`.cvd`), in 5 sizes, with frames per second, length and quality of your choice.
- **Faster video conversion**, one video per PC core at the same time.
- **Covers and screenshots in two sizes** each.
- Separate questions for covers, screenshots and videos, each with "only the missing ones".
- Reuses a USB generated by old versions, without needing the original images.
- Creates the menu options file with just the language, if it does not exist yet.
- Old code removed: a single file is left, smaller and simpler.
- Wizard answers kept in `generate_usb.ini`.

### October 2026
- Step-by-step wizard in 3 languages.
- Download of the missing covers and screenshots.
- Game texts (year, genre, developer, description).
- Conversion of `.chd` and `.iso` to `.bin/.cue`.
- Renaming of discs with generic names and organization into folders.
- Copy of `boot.iso` and firmware preparation.
