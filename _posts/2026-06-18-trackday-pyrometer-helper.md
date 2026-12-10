---
title: "My First Android App, TrackDayPyrometerHelper"
date: 2026-06-18 00:00:00 -0400
last_modified_at: 2026-12-10 06:30:00 -0500
categories: car tech
tags: [android, esp32, pyrometer, proform, tpms, ble, track-day, corner-balance]
cover: /assets/images/trackday-pyrometer-helper/tiretemp-home.jpg
lightbox: true
excerpt: "Track-day app with pyrometer, TPMS and corner scales"
article_header:
  type: overlay
  theme: dark
  background_color: "#1f1f1f"
  background_image:
    gradient: "linear-gradient(rgba(0, 0, 0, .45), rgba(0, 0, 0, .65))"
    src: /assets/images/trackday-pyrometer-helper/tiretemp-home.jpg
---

<!--more-->

**TrackDayPyrometerHelper** is my first Android app. Tire temps are the main job: a custom BLE pyrometer to replace my broken gun, synced into the app as OUT/MID/IN on all four corners. It grew into TPMS for hot and cold pressures and ProForm corner scales over Bluetooth. Everything for the LS3 135i in one place.

> **It's on Google Play now:** [Trackday Pyrometer Helper](https://play.google.com/store/apps/details?id=com.trackdaypyrometerhelper). Install it on any Android 8.0+ phone with Bluetooth LE. The [user manual](/car/tech/2026/07/12/trackday-pyrometer-helper-manual.html) covers setup screen by screen.

The ESP32 pyrometer firmware is public: [MrBlahhhh/PyroTC](https://github.com/MrBlahhhh/PyroTC).

## Tire temps

A pressure gauge tells you how much air is in the tire. A pyrometer tells you how hard the tire is working. Probe three points across the tread (inside edge, middle, outside edge) and you can see how the car is putting weight on the pavement. The spread shows camber and pressure problems a driver often can't feel from the seat.

![Tire temp sessions list](/assets/images/trackday-pyrometer-helper/tiretemp-home.jpg){:.img-md}
*Sessions are timestamped and tagged by compound: slick, R-comp, RE-71RS and so on.*

![Tire temp entry with pyrometer and PSI sync](/assets/images/trackday-pyrometer-helper/tiretemp-reading.jpg){:.img-md}
*OUT / MID / IN per corner, plus sync from the pyrometer and from TPMS for cold and hot PSI.*

The **TIRES** tab records **OUT**, **MID** and **IN** for all four corners. Static camber per corner feeds the setup notes. Aim for the lowest hot pressure that doesn't roll the outer shoulder; heat or graining on the outer edge is the rollover sign. Take temps right after coming in. They fade fast.

**SYNC FROM PYROMETER** pulls the readings from PyroTC over BLE. Tap record on the gun, hit sync in the app, and the cells fill.

## PyroTC: a custom BLE pyrometer

My old tire pyrometer died. Instead of buying another standalone gun I built **PyroTC**, a handheld K-type reader on the Waveshare round ESP32-S3 touch LCD, in a 3D-printed housing.

![PyroTC enclosure CAD exploded view](/assets/images/trackday-pyrometer-helper/pyro-cad.png){:.img-md}
*Head, handle, faceplate and screw-on battery cap, designed around the round display and an 18650 in the grip.*

The gun holds all twelve readings (four corners × OUT/MID/IN). On **SELECT** you pick LF/RF/LR/RR. On **RECORD** you see the live probe temp, the three slots, and big **RECORD**, **CLEAR** and **BACK** buttons. A short beep confirms each capture, so there's no trigger to wire.

<div>{%- include extensions/youtube.html id='VCvQOdNqaJc' -%}</div>

Tap a corner, record OUT → MID → IN, hit **SYNC FROM PYROMETER** in the app, and the cells fill over BLE.

The firmware is one `main.cpp`, built with PlatformIO, **NimBLE-Arduino 2.x** and a **MAX6675** on software SPI. Full source: [github.com/MrBlahhhh/PyroTC](https://github.com/MrBlahhhh/PyroTC).

> **Download the enclosure:** [`tiretester.stl`](/cad/pyrotc/tiretester.stl) (body), [`cover.stl`](/cad/pyrotc/cover.stl) (faceplate), [`cap.stl`](/cad/pyrotc/cap.stl) (battery cap), all in [`/cad/pyrotc/`](/cad/pyrotc/).

### BLE layout

The app and the firmware share a fixed GATT layout. Change one side without the other and the link breaks without an error.

| Item | Value |
|------|-------|
| Device name | `PyroTC` |
| Service | `a1b20001-7a9c-4b1e-9d3a-2f6c8e5d4c30` |
| **TEMP** `…0002` | READ + NOTIFY about 4 Hz: `float32` LE °C + `uint8` fault (live probe) |
| **STATE** `…0003` | READ + NOTIFY on change: 24 bytes, 12 × `int16` LE deci-°C in order LF[O,M,I], RF[O,M,I], LR[O,M,I], RR[O,M,I]; `-32768` = empty |

{% highlight bash %}
pio run -t upload
pio device monitor -b 115200
{% endhighlight %}

## TPMS sensors

![TPMS sensor mapping by color tag](/assets/images/trackday-pyrometer-helper/tpms-sensors.jpg){:.img-md}
*Tag each sensor by valve-stem color, then map colors to corners. When you rotate tires you re-point colors, not sensor addresses.*

TPMS decoding lives in the app, not the pyrometer. It reads Zeepin / TPMSII, DJTPMS and Tesla-style BLE valve-stem sensors. Scan finds the sensors nearby (they only broadcast while rolling or just stopped), you tag each with the color on its valve stem, then assign colors to LF/RF/LR/RR. Saved **sets** cover different wheel and tire combos.

**SYNC COLD PSI** and **SYNC HOT PSI** on the tire temp screen fill pressures from the mapped sensors. Ambient temperature comes from a one-shot Open-Meteo lookup so the app can flag tires that aren't cold.

## ProForm corner scales

This started as a side project. I wanted live weights from my **ProForm wireless corner weight scales** (part 67644; the pads report as VS800W17) on my phone instead of juggling the factory display. That's the one scale the app streams from. Weights from any other scale can be typed in on the BALANCE tab.

The pads don't hold a Bluetooth connection. Once woken, each one broadcasts its raw load-cell count, and the app listens to all four at once. Waking takes a quick connect and a short command per pad, which the app does by itself when you open the scales. It converts each pad's count to pounds with that pad's own calibration and a fresh zero, and smooths out the flicker. The [manual](/car/tech/2026/07/12/trackday-pyrometer-helper-manual.html#which-scales-work) has the full detail, including the broadcast layout.

![ProForm scales wake and map screen](/assets/images/trackday-pyrometer-helper/livescales-setup.jpg){:.img-md}
*Wake each pad over BLE, map it to a corner, calibrate, then zero with the car off the pads.*

![Live corner weights from four scale pads](/assets/images/trackday-pyrometer-helper/livescales.jpg){:.img-md}
*Live mode streams all four corners. Manual entry works when your corner numbers come from somewhere else.*

The scales screen handles the fiddly parts: waking sleepy pads, per-pad calibration, and **ZERO ALL** with the car off the pads.

### Corner balance

![Balance tab with four corner weights](/assets/images/pyrometer-helper-manual/balance-manual.jpg){:.img-md}
*The BALANCE tab. Right front and left rear (amber dots) are the cross-weight diagonal.*

The **BALANCE** tab takes four corner weights, typed in or from the pads, and works out:

- **Cross weight**: (RF + LR) ÷ total, against a **50.00%** target.
- **Front/rear** and **left/right** splits, and both diagonal totals.
- **What to turn**: how many pounds to move onto or off the RF+LR diagonal, and whether to raise RF or LR or lower LF or RR. Raising a perch loads that corner and its diagonal partner, so either option fixes cross.

![Recommendation for 44.83% cross](/assets/images/pyrometer-helper-manual/balance-recommend.jpg){:.img-md}
*44.83% cross on 2,904 lb: half the car is 1,452 lb and RF+LR has 1,302, so move 150 lb onto that diagonal.*

Measure how much cross one full perch turn moves on your car, enter it once under **TURN ESTIMATE**, and the card converts pounds into turns. Within a quarter percent of 50 it goes green and reads **DIALED IN**. The [manual's corner balance section](/car/tech/2026/07/12/trackday-pyrometer-helper-manual.html#corner-balance) walks through every step.

## Parts list

### PyroTC pyrometer

| Part | Notes |
|------|-------|
| Waveshare **ESP32-S3-Touch-LCD-1.28** | GC9A01 round LCD + CST816S touch; display, touch, IMU and battery ADC are on the board |
| **MAX6675** breakout | K-type, software SPI: SCK GPIO15, SDO GPIO17, CS GPIO18 |
| K-type **tire pyrometer probe** | Yellow +, red − on the terminal block |
| **Active buzzer** | GPIO33 → (+), (−) → GND (`BUZZER_ACTIVE 1` in firmware) |
| **18650** Li-ion cell | Fits the printed handle; screw-on cap with a contact spring at the base |
| **Rocker power switch** | Panel mount in the head: [Amazon B07S2QJKTX](https://www.amazon.com/dp/B07S2QJKTX) |
| **USB** charge/data port | CH343P USB-UART on the Waveshare board |
| **3D-printed enclosure** | [`tiretester.stl`](/cad/pyrotc/tiretester.stl) (body), [`cover.stl`](/cad/pyrotc/cover.stl) (faceplate), [`cap.stl`](/cad/pyrotc/cap.stl) (battery cap) |

Optional: a 3.7 V LiPo on the board's MX1.25 connector instead of the 18650 grip pack.

### TPMS

- **BLE TPMS sensors** (Zeepin / TPMSII, DJTPMS or Tesla-style valve-stem units), one per corner, color-tagged on the stem

### Corner scales

- **ProForm wireless corner weight scales**, part 67644 (four VS800W17 pads), for live weights. Any other scale works by typing the numbers in.

### Phone

- Android 8.0 or newer with Bluetooth LE, and [the app from Google Play](https://play.google.com/store/apps/details?id=com.trackdaypyrometerhelper)

## Building your own PyroTC

Start with [nRF Connect](https://play.google.com/store/apps/details?id=no.nordicsemi.android.mcp): check that **TEMP** follows the probe and **STATE** updates when you tap RECORD. Flip `TOUCH_FLIP_X` / `TOUCH_FLIP_Y` in the firmware if the corner buttons land in the wrong place on your panel.
