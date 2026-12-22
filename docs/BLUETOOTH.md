# 🎮 Bluetooth controllers on the 3DO — installing the level-shifter board

[← Back to start](../README.md) · **English** · [Português](BLUETOOTH.pt.md) · [Español](BLUETOOTH.es.md)

With a **Raspberry Pi Pico 2 W** on the ODE, the **TADEU 2.0** firmware and a cheap **level-shifter board**, your 3DO accepts **Bluetooth controllers**: DualSense, DualShock 4, Xbox, Switch Pro, 8BitDo and others. Up to **4 at the same time**, together with the wired controllers.

There are **7 wires**: 5 from the board to the Pico and 2 to the controller port. If you installed the DS3231 clock, you can do this.

---

## What you gain

- Wireless controllers in **every game**: the Pico goes into the console's controller port, just like a wired controller.
- Wired and Bluetooth controllers **together**: the wired one is player 1 and the Bluetooth ones come after. With no wired controller, Bluetooth is player 1.
- Button mapping, turbo, and the 3DO mouse and flightstick.
- Back to the menu from the controller, without getting up.
- The battery of each controller on the main screen, with a low battery warning.

## Automatic detection

You do not configure anything. When the first controller is paired, the Pico listens to the controller port and finds out by itself whether a wired controller is plugged in.

- **Without the board**: the menu, Wi-Fi, Homebrew and the downloads work normally. Only the Bluetooth controllers do not reach the console.
- **With no Bluetooth controller connected**: the Pico does not touch the port. The wired controller works as always.

## What you need

| Item | Note |
|---|---|
| **Raspberry Pi Pico 2 W** with the **TADEU 2.0** firmware | Already fitted in place of the Pico on the ODE board. The regular Pico and the Pico 2 without the "W" have no radio. |
| **4-channel level-shifter board, with BSS138** | The common blue "bidirectional" module, with the pins **LV, HV, GND, LV1 to LV4 and HV1 to HV4**. The Pico works at 3.3 V and the controller port at 5 V: the board bridges them. |
| 7 thin wires | Preferably in different colours. |
| Soldering iron and solder | Fine tip. |

---

## The wiring

<p align="center"><img src="../github/bt-plaquinha-pinos.en.png" width="760" alt="Wiring of the Pico 2 W, the level-shifter board and the controller port"></p>

| Pico 2 W pin | Name | Board | Goes to |
|:---:|---|:---:|---|
| **22** | GP17 | **LV1 — HV1** | **Pin 7** of the controller port (clock) |
| **25** | GP19 | **LV2 — HV2** | **Pin 9** of the controller port (data) |
| **36** | 3V3 (OUT) | **LV** | — |
| **39** | VSYS (5 V) | **HV** | — |
| **23** | GND | **GND** | — |

Channels 3 and 4 of the board are left unconnected. **The board is powered entirely from the Pico** (3.3 V, 5 V and GND): on the console you solder only the two signal wires.

**How to find the Pico pins:** look at the Pico from above, with the USB connector at the top. On the right side, from top to bottom, the pins are 40, **39**, 38, 37, **36**... down to 21 at the bottom. **39** is the second one and **36** the fifth. **22** is the second to last, **23** is right above it and **25**, two above that.

**The controller port** is wired **inside the console**, at the solder joints of the controller 1 connector: **pin 7** is the clock and **pin 9** is the data.

> ⚠️ **Do not swap LV and HV.** **LV** goes to **3V3 (pin 36)** and **HV** goes to **5 V (pin 39)**. With 5 V on the LV side, the board sends 5 V to the Pico pins and can damage it.

> ⚠️ **Do not connect the Pico straight to the controller port**, not even with resistors only. The port works at 5 V.

> ℹ️ **No series resistor.** The firmware has a noise filter and needs no resistor on the clock and data wires. With a resistor, the wired controller and Bluetooth do not work together.

---

## Step by step

1. **Unplug the console from the wall** and open it until you reach the ODE board and the solder side of the controller connector.
2. **Check the firmware**: *Options → ODE Device → ODE information* must show **TADEU 2.0** and, on the *Radio* line, **Bluetooth + Wi-Fi**.
3. **Solder the wires to the board**: LV, HV, GND, LV1, LV2, HV1 and HV2.
4. **Solder to the Pico**: LV1 to pin 22, LV2 to pin 25, LV to pin 36, HV to pin 39 and GND to pin 23.
5. **Solder to the console**: HV1 to pin 7 of the controller port and HV2 to pin 9.
6. **Check with a multimeter**, with the console on at the menu and no wired controller: the wire on **pin 9** must read close to **5 V**. If it reads zero, the 5 V on the HV pin is missing (check the wire from pin 39).
7. **Insulate the board** with tape and fix it where it does not touch any metal.
8. **Close the console and turn it on.**

## Pairing the first controller

1. Open *Options → ODE Device → Bluetooth controllers → Pair a new controller*.
2. Put the controller in pairing mode:

| Controller | How |
|---|---|
| **DualSense / DualShock 4** | Hold **Share (Create) + PS** until the light blinks fast. |
| **Xbox** | Hold the pairing button, on top of the controller. |
| **Switch Pro** | Hold the **sync** button, on top of the controller. |
| **8BitDo** | See the controller's manual (use the mode that imitates one of the above). |

3. The screen shows **"Controller connected!"**. The pairing is remembered: next time just turn the controller on.
4. Open *Button test* and press everything: each button lights up on the line of your controller.

The connection order is the player order. With a wired controller in the port, it is player 1.

## Settings

They are all in *Options → ODE Device*, in the **CONTROLLERS** group:

| Item | What it does |
|---|---|
| **Map buttons** | For all controllers or for a single one: choose the line (A, B, C, L, R, P, X) and press the button on your controller. |
| **Turbo** | Normal or Turbo for each button, the speed (presses per second) and a controller button to turn it on and off. |
| **Mode and mouse** | Controller, Mouse or Flightstick, per controller, and the mouse speed. It applies to games that accept the mouse and the flightstick. |
| **Back to menu from controller** | The button combination (the default is A + B + C + P + X) and how many seconds to hold it. |
| **Low battery warning** | Off, 10%, 20% or 30%. The warning appears on the main screen and repeats at half that level. |

The settings are kept in the `3docontroller.ode` file, on the USB drive.

---

## If something does not work

| What happens | What to look at |
|---|---|
| The controller pairs, the blue icon appears, but **nothing responds** | The clock wire (pin 7 → HV1 → LV1 → pin 22). Without it, the console does not see the Bluetooth controllers. |
| **Buttons swapped or pressing by themselves** | HV1 and HV2 swapped, or a series resistor on the wires. |
| You are not sure the board is connected | *Options → ODE Device → Features*: **Controller (BSS138)** says Yes or No. The *Pico checkup* (in *Diagnostics*) shows pins 22 and 25. |
| Wired and Bluetooth together get in each other's way (B only works when pressed on both) | Leave `wired_bytes=auto` in `3docontroller.ode`. A wrong fixed value puts the Bluetooth on top of the wired controller. |
| It only works **with a wired controller plugged in** | The 5 V on the board's HV pin is missing (wire from pin 39 of the Pico). Measure pin 9: it must read close to 5 V. |
| The **wired controller stopped working** after the installation | A short between pins 7 and 9, or the board wired backwards (LV and HV swapped). |
| The console **restarts by itself** and you have a controller-reset mod (IGR) | Update the firmware: current versions live alongside the IGR. |
| The controller **does not show up** for pairing | Check that it really is in pairing mode and that it is not already paired with another device nearby. |

<p align="center"><img src="../github/56-recursos-bss138.png" width="380" alt="Features: Controller (BSS138) Yes"> <img src="../github/54-checkup-pico2w.png" width="380" alt="Pico 2 W checkup: the clock with a loose wire"></p>

To remove everything: *Bluetooth controllers → Forget all controllers* erases the pairings. With no Bluetooth controller connected, the Pico does not touch the controller port.
