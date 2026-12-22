# Third-party components

The [3DO ODE license](LICENSE.md) covers only what Rodrigo Tadeu "CyberRep" wrote. The parts below were made by other people and keep their own terms.

## TADEU firmware — based on SataTo3DO

The TADEU firmware is a modified version of **SataTo3DO**, by Francois Caron (FCare): https://github.com/FCare/SataTo3DO

The original SataTo3DO code is under the MIT License, reproduced here as that license requires:

```
MIT License

Copyright (c) 2025 Francois Caron

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

The firmware also contains:

- **TinyUSB** — MIT License — https://github.com/hathach/tinyusb
- **Raspberry Pi Pico SDK** — BSD 3-Clause License — https://github.com/raspberrypi/pico-sdk
- **Bluepad32** (TADEU 2.0, Bluetooth controllers), by Ricardo Quesada — Apache License 2.0 — https://github.com/ricardoquesada/bluepad32
- **FatFs** R0.16, by ChaN — FatFs license (BSD-style) — http://elm-chan.org/fsw/ff/
- **lwIP** (TADEU 2.0, Wi-Fi) — BSD 3-Clause License — https://savannah.nongnu.org/projects/lwip/
- **Mbed TLS** (TADEU 2.0, https downloads) — Apache License 2.0 — https://github.com/Mbed-TLS/mbedtls
- **cyw43-driver** (TADEU 2.0, Wi-Fi/Bluetooth chip), by Raspberry Pi — its own license, for use with RP2 microcontrollers — https://github.com/georgerobotics/cyw43-driver
- **BTstack** (TADEU 2.0, Bluetooth), by BlueKitchen — free for personal and non-commercial use; commercial use on RP2 follows the Raspberry Pi / BlueKitchen agreement — https://github.com/bluekitchen/btstack

> ⚠️ **Selling boards with the Pico 2 W firmware depends on the BTstack license.** Check it before selling.

## Menu (`boot.iso`)

- **ODE driver and ODE board** — by Fixel — https://github.com/fixelsan/3do-ode-firmware
- **3DO system files** on the disc (the operating system the console needs to start a disc) — property of their owner.
- Built with **3do-devkit**, by trapexit — https://github.com/trapexit/3do-devkit

## Generator and tools

They use, without including them: **Python**, **FFmpeg**, **Pillow**, **NumPy** and **chdman** (MAME), each under its own license.

## Media and game data

- Part of the covers and screenshots comes from **libretro-thumbnails** — https://github.com/libretro-thumbnails/The_3DO_Company_-_3DO
- Publisher names come from **Wikipedia** (CC BY-SA).
- Covers, screenshots, videos and game names belong to their respective owners.
