---
title: "A Pip-Boy display for Haltech warnings in my 135i"
date: 2026-06-19 00:00:00 -0400
categories: car tech
tags: [esp32, can-bus, haltech, bmw, 135i, e82, pip-boy, telemetry]
cover: /assets/images/pipboy-check-engine-display/pipboy-installed.jpg
lightbox: true
excerpt: "The stock cluster misses Haltech oil alerts. An ESP32 sends them over Wi-Fi to a 2.41-inch AMOLED in the driver’s vent."
article_header:
  type: overlay
  theme: dark
  background_color: "#1f1f1f"
  background_image:
    gradient: "linear-gradient(rgba(0, 0, 0, .45), rgba(0, 0, 0, .65))"
    src: /assets/images/pipboy-check-engine-display/pipboy-installed.jpg
---

I kept the factory cluster in my [V8-swapped 135i](/car/2025/10/15/135i-l92-track-build.html). It still shows speed and temperature, but it can’t display the Haltech Rebel LS oil warnings. I gave those alerts their own screen in the driver’s vent.

<!--more-->

## How it works

A **RaceCapture ESP32-CAN-X2** reads oil pressure, oil temperature and fault flags from the Haltech CAN bus. It sends those readings over Wi-Fi to a **Waveshare ESP32-S3** display running my Pip-Boy interface.

When a reading crosses a limit, the warning flashes in my line of sight.

<div>{%- include extensions/youtube.html id='4_iXQk7Ijtc' -%}</div>

*Boot sequence and normal operation with live Haltech data.*

## Display hardware

![Pip-Boy display mounted in the driver-side vent](/assets/images/pipboy-check-engine-display/pipboy-installed.jpg){:.img-md}
*Waveshare 2.41″ AMOLED in the vent gauge pod — USB power routed through the mount.*

The dev board is a [Waveshare ESP32-S3-Touch-AMOLED-2.41](https://www.waveshare.com/esp32-s3-touch-amoled-2.41.htm): RM690B0 AMOLED over QSPI, FT6336 capacitive touch on I2C, QMI8658 IMU and RTC on board. USB-C for power and programming.

## Dash mount

![Fusion 360 — vent gauge pod bracket](/assets/images/pipboy-check-engine-display/pipboy-cad.png){:.img-md}
*Bracket modeled around the 2.41″ AMOLED module — replaces the vent louver section and keeps airflow slots.*

![Gauge pod bracket — printed part](/assets/images/pipboy-check-engine-display/gauge-pod-bracket.jpg){:.img-md}
*Square gauge pod bracket — snap-fit geometry for the E82 driver-side vent.*

![RAM mount adapter for the vent opening](/assets/images/pipboy-check-engine-display/ram-mount-adapter.jpg){:.img-md}
*Separate RAM-ball adapter if you want an adjustable arm instead of the fixed pod.*

![Vent mount with gauge pod and RAM base installed](/assets/images/pipboy-check-engine-display/vent-gauge-installed.jpg){:.img-md}
*Both designs fit the driver’s upper vent on the E82 128i and 135i.*

I use PETG or ASA for these in-car parts. The fixed bracket accepts the Waveshare screen directly. The RAM insert takes an adjustable arm for a phone or a second gauge.

| Part | Link | Price |
|------|------|-------|
| **E82 vent gauge square gauge pod bracket** (screen mount) | [Cults3D — free STL](https://cults3d.com/en/3d-model/tool/e82-vent-gauge-square-gauge-pod-bracket) | Free |
| **E82 driver left-side vent RAM mount** | [Cults3D — RAM ball adapter](https://cults3d.com/en/3d-model/various/e82-drivers-left-side-vent-ram-mount) | Paid |

## Parts list

| Item | Notes |
|------|-------|
| [Waveshare ESP32-S3-Touch-AMOLED-2.41](https://www.waveshare.com/esp32-s3-touch-amoled-2.41.htm) | 2.41″ AMOLED 600×450, touch, ESP32-S3 |
| **RaceCapture ESP32-CAN-X2** | [Autosport Labs ESP32-CAN-X2](https://wiki.autosportlabs.com/ESP32-CAN-X2) — dual CAN, automotive power, WiFi/BLE |
| **Haltech Rebel LS** | Already in the 135i — CAN source for oil pressure, oil temp, fault flags |
| **RAM arm + phone holder** (optional) | Standard 1″ RAM components for the adjustable mount |
