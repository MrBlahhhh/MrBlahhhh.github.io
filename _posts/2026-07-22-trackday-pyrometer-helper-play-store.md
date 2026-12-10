---
title: "Trackday Pyrometer Helper Is Live: the Hardware Behind It"
date: 2026-07-22 00:00:00 -0400
last_modified_at: 2026-12-10 06:30:00 -0500
categories: car tech
tags: [android, app, play-store, pyrometer, tpms, esp32, stl, 3d-print, 125khz, ble, track-day, hardware, corner-balance]
cover: /assets/images/trackday-pyrometer-helper/pyro-cad.png
lightbox: true
excerpt: "Trackday Pyrometer Helper is on the Play Store. This post is about the hardware: an open-source BLE pyrometer with printable STLs, a 125 kHz TPMS wake coil, and wireless corner scales."
article_header:
  type: overlay
  theme: dark
  background_color: "#1f1f1f"
  background_image:
    gradient: "linear-gradient(rgba(0, 0, 0, .45), rgba(0, 0, 0, .65))"
    src: /assets/images/trackday-pyrometer-helper/pyro-cad.png
---

<!--more-->

**Trackday Pyrometer Helper** is live on Google Play. This post is mostly about the **hardware** that makes it useful: a handheld BLE pyrometer you can print and build, a 125 kHz wake coil for TPMS sensors, and wireless corner scales.

## Get the app

> ### ▶ [Get it on Google Play](https://play.google.com/store/apps/details?id=com.trackdaypyrometerhelper)

1. Open the link on your Android phone, or search **Trackday Pyrometer Helper** in the Play Store.
2. Tap **Install**. Any Android 8.0+ phone with Bluetooth LE works.
3. On first launch, allow **Nearby devices**. That's what lets it find the pyrometer, TPMS sensors and scale pads. Location is optional.
4. The [user manual](/car/tech/2026/07/12/trackday-pyrometer-helper-manual.html) goes through setup screen by screen.

It's free, and there's no account or sign-in. Everything stays on the phone.

## PyroTC: print, solder, probe

My old Longacre pyrometer died mid-session. Replacing it with another $200 gun felt wrong when I already had an ESP32, a MAX6675 breakout and a 3D printer on the bench.

**PyroTC** is the result: a handheld K-type thermocouple reader built around a **Waveshare ESP32-S3 1.28" round touch LCD**, powered by a single **18650** in the grip. The firmware is open source, one `main.cpp` built with PlatformIO, NimBLE-Arduino 2.x and a MAX6675 on software SPI.

![PyroTC enclosure CAD exploded view](/assets/images/trackday-pyrometer-helper/pyro-cad.png){:.img-lg}
*Head, handle, faceplate and screw-on battery cap, designed around the round display and an 18650 in the grip.*

### Download and print

All three STLs are free:

| Part | File |
|------|------|
| Main body (head + grip) | [`tiretester.stl`](/cad/pyrotc/tiretester.stl) |
| Faceplate | [`cover.stl`](/cad/pyrotc/cover.stl) |
| 18650 battery cap | [`cap.stl`](/cad/pyrotc/cap.stl) |

Full source, BOM and build notes: [**github.com/MrBlahhhh/PyroTC**](https://github.com/MrBlahhhh/PyroTC). The housing fits the MAX6675 breakout, a rocker switch and an 18650 in the grip. If you can solder a breakout board and crimp a JST connector, you can build one.

### Watch it work

The gun holds all twelve readings (four corners × OUT/MID/IN). Pick a corner on the SELECT screen, probe the tire, hit RECORD, and a short beep confirms it. When you're done, the app pulls every reading over BLE in one sync. No typing, no paper.

{% include extensions/youtube.html id='VCvQOdNqaJc' %}

### BLE layout

The app and firmware share a fixed GATT layout. If you change either side, keep them matched or the link breaks without an error:

| Item | Value |
|------|-------|
| Device name | `PyroTC` |
| Service | `a1b20001-7a9c-4b1e-9d3a-2f6c8e5d4c30` |
| **TEMP** `…0002` | READ + NOTIFY about 4 Hz: `float32` LE °C + `uint8` fault (live probe) |
| **STATE** `…0003` | READ + NOTIFY on change: 24 bytes, 12 × `int16` LE deci-°C |

{% highlight bash %}
pio run -t upload
pio device monitor -b 115200
{% endhighlight %}

## Tesla-style TPMS wake: a 125 kHz coil driver

Tesla-style BLE TPMS sensors report pressure, temperature and battery once they're awake. The problem is **waking them on demand** in the paddock. Motion and pressure changes wake a sleeping sensor eventually, but that's slow when you want a reading between sessions.

Shop TPMS tools fire a **125 kHz low-frequency burst** at the valve stem. The sensor hears it, wakes and starts broadcasting. I built the same trick into PyroTC: tap a button, wake the nearest sensor, read the pressure on the phone.

### The wake signal

The wake telegram is **184 uniform on-off slots of 128 µs each** (about 23.6 ms). Plain on-off keying on a 125 kHz carrier, stored as a fixed table in `cont_wake_data.h` in the PyroTC repo.

![Scope trace of the 125 kHz TPMS wake burst](/assets/images/tpms-lf-wake-protocol/scope-125khz-burst.jpg){:.img-md}
*About a 160 µs burst envelope on a 125 kHz carrier. The scope confirms the carrier before you point it at a tire.*

### The coil driver

The ESP32 can't drive a 125 kHz tank coil directly, so the driver has its own **9 V supply** (ground shared with the MCU):

| Part | Role |
|------|------|
| **EL-50448** coil (or any 125 kHz antenna) | Couples to the valve-stem sensor |
| **10 nF** tank capacitor | Parallel resonance with the coil |
| **IRLZ44N** logic-level MOSFET | Low-side switch, GPIO → 100 Ω → gate |
| **9 V** supply (XL6009E1 step-up) | Kept off the 3.3 V ESP32 rail |

![ESP32-S3 breadboard LF coil driver](/assets/images/tpms-lf-wake-protocol/426148cc-7d4b-4cd4-bfab-56883f680a6c.jpg){:.img-md}
*Breadboard bring-up: ESP32-S3 dev board, EL-50448 coil, tank cap and MOSFET driver, with the pyrometer shell on the left for a fit check.*

GPIO4 (`LF_COIL_PIN`) drives the MOSFET through LEDC PWM at the slot rate. The firmware fires a **10-second burst** (`startWakeBurst`). Most sensors wake in 5, some take longer. During the burst nothing else runs: no MAX6675 reads, no screen redraw, no BLE. A thermocouple conversion takes about 220 ms and would throw off the 128 µs timing.

{% highlight cpp %}
// LF_COIL_PIN = 4  (platformio.ini build_flags)
// 184 × 128 µs on-off slots from cont_wake_data.h
// WAKE button → startWakeBurst() → 10 s exclusive serviceLfWake()
{% endhighlight %}

### Fitting it in the housing

The housing was already tight: round display head, 18650 grip, MAX6675 breakout, rocker switch. Adding a **125 kHz coil**, a **9 V boost board** (XL6009E1) and the MOSFET meant reworking the Fusion 360 assembly.

![Handheld tire tester with LF coil and 9 V boost in Fusion 360](/assets/images/tpms-lf-wake-protocol/housing-cad-fusion.png){:.img-lg}
*Revised assembly with the coil and boost board in the head, battery shields on the right, USB-C extension on the side.*

The coil sits forward in the head so you hold the gun at the valve stem like a shop relearn tool. The boost board feeds the 9 V tank; the ESP32 and MAX6675 stay on the Li-ion rail. The revised STLs are still being test-fitted. Watch the [PyroTC repo](https://github.com/MrBlahhhh/PyroTC) for them.

More on the wake signal: [**Tesla / Continental TPMS 125 kHz wake-up**](/car/tech/2026/07/08/tesla-tpms-125khz-wake-protocol.html).

## TPMS: cheap sensors, color-coded

![TPMS sensor mapping by color tag](/assets/images/trackday-pyrometer-helper/tpms-sensors.jpg){:.img-md}
*Tag each sensor by valve-stem color and map colors to corners. When you rotate tires you re-point colors, not sensor addresses.*

The app reads **Zeepin / TPMSII**, **DJTPMS** and **Tesla-style** BLE sensors directly (pressure, temperature and battery), with the brand detected per sensor. Tag each one by valve-stem color, assign colors to corners, and saved **sets** cover different wheel and tire combos. With the coil in PyroTC, Tesla-style sensors wake on demand.

An **all-day background monitor** logs pressure and temperature and can count heat cycles. Leave the phone in the car and it keeps the record.

## Corner balance

![Corner balance with recommendation](/assets/images/pyrometer-helper-manual/balance-recommend.jpg){:.img-md}
*44.83% cross on 2,904 lb. The card says move 150 lb onto the RF+LR diagonal: raise RF or LR, or lower LF or RR.*

The **BALANCE** tab takes four corner weights, typed in or streamed live from **ProForm wireless scale pads**, and shows cross weight ((RF + LR) ÷ total, target 50%), the front/rear and left/right splits, and how much to move onto or off the RF+LR diagonal. Tell it how much one perch turn moves cross on your car and it gives the answer in turns. Within a quarter percent of 50 it goes green.

![Dialed in](/assets/images/pyrometer-helper-manual/balance-dialed.jpg){:.img-md}
*49.93%: dialed in, no perch change needed.*

Live weights come from the **ProForm 67644** set (pads report as VS800W17). The pads broadcast their load-cell counts once woken, so the phone listens to all four without pairing; the app wakes them, converts each pad's count with its own calibration, and smooths the readings. Any other scale works by typing the four weights in. The pads need waking, mapping to corners and a one-time calibration; **CAPTURE** freezes a live reading so it holds while you turn perches. Every step is in the [manual's corner balance section](/car/tech/2026/07/12/trackday-pyrometer-helper-manual.html#corner-balance).

## Everything else

Tire inventory with heat-cycle tracking, string alignment sheets, reusable packing checklists, CSV export and full JSON backup. **Everything is on the phone. No accounts, no cloud.**

## Feedback

If you run track days on Android, try it and tell me what's confusing, what breaks or what's missing. Bug reports and "this workflow is dumb" notes are what I'm after. The app got good by being used and complained about.

DM [**@mattryan6729**](https://www.instagram.com/mattryan6729/) on Instagram, and include the version from the bottom of ⚙ Settings.
