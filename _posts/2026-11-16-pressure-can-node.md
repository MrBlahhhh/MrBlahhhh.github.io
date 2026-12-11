---
title: "Pressure CAN node: six pressure sensors and eight inputs on the CAN bus"
date: 2026-11-16 00:00:00 -0500
last_modified_at: 2026-12-10 19:30:00 -0500
categories: car tech
tags: [pcb, can-bus, esp32, esp32-s3, pressure, barometer, aero, airbox, data-logging, kicad, sensors, bluetooth, android, pwm]
cover: /assets/images/pressure-node/cover.jpg
lightbox: true
excerpt: "A board that reads six pressure sensors (four 10 kPa, two 40 kPa, above and below zero), a barometer and eight 0–5 V inputs and puts them on the car's CAN bus at 100 Hz, in a frame layout you set from your phone. For aero, airbox, turbo-inlet and radiator pressures, with four 12 V PWM controls for separately powered devices and four 12 V relay-coil outputs. Capabilities, photos of the first boards, a bench test of every output and input, how to plumb it into a car, the full schematic, and the open-source firmware and case files."
article_header:
  type: overlay
  theme: dark
  background_color: "#0f1416"
  background_image:
    gradient: "linear-gradient(rgba(0, 0, 0, .35), rgba(0, 0, 0, .8))"
    src: /assets/images/pressure-node/cover.jpg
---

<!--more-->

{% include pressure-node-feature.html %}
