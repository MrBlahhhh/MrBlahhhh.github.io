---
title: "Waking Tesla TPMS sensors with my PyroTC pyrometer"
date: 2026-07-08 00:00:00 -0400
categories: car tech
tags: [tpms, esp32, pyrotc, tesla, continental, "125khz", ble, reverse-engineering]
cover: /assets/images/tpms-lf-wake-protocol/scope-125khz-burst.jpg
lightbox: true
excerpt: "A Continental signal from a 2008 BMW woke the sensors on my 135i. I captured it, measured the timing and built a 125 kHz coil driver."
article_header:
  type: overlay
  theme: dark
  background_color: "#1f1f1f"
  background_image:
    gradient: "linear-gradient(rgba(0, 0, 0, .45), rgba(0, 0, 0, .65))"
    src: /assets/images/tpms-lf-wake-protocol/scope-125khz-burst.jpg
---

I want tire pressures while the tread is still hot. By the time I’m in the paddock, the Bluetooth sensors on my 135i can be asleep. A signal I captured from an Autel tool set to a **2008 BMW with Continental sensors** also woke my Tesla-style sensors.

<!--more-->

## Why bother with 125 kHz?

Once awake, the sensors broadcast pressure, temperature and battery data over Bluetooth Low Energy. I read those values in [TrackDay Pyrometer Helper](/car/tech/2026/06/18/trackday-pyrometer-helper.html) and [TPMS Monitor](/car/tech/2026/06/21/tpms-monitor-app.html).

Motion or a pressure change can wake a sensor. A service tool like the **ATEQ VT30** can do it on demand with a **125 kHz burst** near the valve stem.

I wanted one button on my handheld **PyroTC** to do that job. The phone could then pick up the broadcast and save the pressure alongside the tire temperatures.

## Capturing the wake telegram

I captured the Autel signal on the scope and ran the trace through `decode_scope_to_replay.py` to extract the timings.

The **on-off keying (OOK)** table has **184 slots of 128 µs**. That’s about **23.6 ms per message**. Each slot switches the carrier on or off. If the capture changes, regenerate `cont_wake_data.h` and copy it with `lf_wake.h` and `lf_wake.cpp`. The data header is generated.

## What 125 kHz looks like on the bench

On a **Hantek DSO2C10** at 20 µs/div and 500 mV/div, the carrier is a clean **125 kHz** sine burst — about 2.5 cycles per division. Amplitude peaks around **2 Vpp** at the coil, gated on and off by the OOK envelope.

![Hantek scope — 125 kHz TPMS LF wake burst](/assets/images/tpms-lf-wake-protocol/scope-125khz-burst.jpg){:.img-md}
*~160 µs burst envelope on a 125 kHz carrier — this is what the replay table modulates.*

## LF coil driver hardware

The ESP32 cannot drive a 125 kHz tank coil directly, so the driver is a separate **9 V domain** (only GND shared with the MCU):

| Part | Role |
|------|------|
| **EL-50448** coil (or equivalent 125 kHz antenna) | Magnetic coupling to the valve-stem sensor |
| **10 nF** tank capacitor | Parallel resonance with the coil |
| **IRLZ44N** logic-level MOSFET | Low-side switch — GPIO → 100 Ω → gate |
| **9 V** supply | Enough headroom for the burst; isolated from the 3.3 V ESP32 rail |

![Hardware mockup — ESP32-S3 breadboard LF coil driver](/assets/images/tpms-lf-wake-protocol/426148cc-7d4b-4cd4-bfab-56883f680a6c.jpg){:.img-md}
*Breadboard bring-up — ESP32-S3 dev board, EL-50448 coil, tank cap and MOSFET driver; pyrometer enclosure shell on the left for fit check.*

GPIO4 (`LF_COIL_PIN`, set in `platformio.ini` build flags) drives the MOSFET through **LEDC PWM** at the bit-slot rate. The buzzer stays on plain `digitalWrite` — no pin clash.

## Firmware on PyroTC

In [PyroTC](https://github.com/MrBlahhhh/PyroTC), the cyan **WAKE** button sits between **CLEAR** and **BACK** on the **RECORD** screen. A tap starts a ten-second burst. Five seconds worked for most sensors, but a few took longer.

Timing is **exclusive**: while `wakeActive`, `loop()` runs only `serviceLfWake()` and returns early. No MAX6675 read, no LCD repaint, no BLE — a thermocouple conversion takes ~220 ms and would jitter the 128 µs bit grid. The gap loop calls `delay(1)` to keep the task watchdog fed. The burst auto-ends after 10 s; there is no mid-burst cancel.

The wake path is **one-way** — no new BLE characteristics. The existing PRESS/SENS/MAP slots (`…0004` / `…0005` / `…0006`) stay free. Pressure still comes back through the phone app scanning BLE after the sensor wakes.

{% highlight cpp %}
// LF_COIL_PIN = 4  (platformio.ini build_flags)
// 184 × 128 µs OOK slots from cont_wake_data.h
// WAKE button → startWakeBurst() → 10 s exclusive serviceLfWake()
{% endhighlight %}

Full build and flash on your machine:

{% highlight bash %}
pio run -t upload
pio device monitor -b 115200
{% endhighlight %}

## Fitting it all in the housing

The Waveshare display, 18650 grip, MAX6675 breakout and rocker switch already filled the case. I stretched the Fusion 360 model to make room for the coil, XL6009E1 boost board and MOSFET. One day I’ll remember to put the fillets last. Changing that first sketch broke a lot of them.

![Fusion 360 — handheld tire tester with LF coil and 9 V boost](/assets/images/tpms-lf-wake-protocol/housing-cad-fusion.png){:.img-lg}
*`handheld-tire-tester-125khz` — ESP32-S3 round LCD up top, coil and DC-DC in the head, battery shields on the right, USB-C extension on the side.*

The coil sits forward in the head so you can hold the gun near the valve stem like a factory relearn tool. The XL6009E1 boost board feeds the 9 V tank; the ESP32 and MAX6675 stay on the existing Li-ion rail. Everything still has to clear the round faceplate cutout and the screw-on battery cap at the bottom of the grip.

Original STLs for the pre-LF enclosure are in [`/cad/pyrotc/`](/cad/pyrotc/) (`tiretester.stl`, `cover.stl`, `cap.stl`). The 125 kHz revision is still in CAD — print-test-fit cycle next.

## What is next

- Print the revised head and confirm coil placement wakes a sleeping Continental sensor on the first tap.
- Decide whether the 10 s burst duration is right for paddock use or if a shorter pulse train is enough.
- If TPMS **data** ever flows back through PyroTC over BLE, that needs new GATT characteristics coordinated with `PyroSync.kt` in the Android app — same rule as the temperature contract.
