---
title: "An Android dashboard for my MXR4000GT4 generator"
date: 2026-08-01 00:00:00 -0400
categories: tech
tags: [android, app, generator, ble, mxr4000gt4, maxpeedingrods, garage]
cover: /assets/images/mxr4000gt4-generator-app/dashboard-power.jpg
lightbox: true
excerpt: "My Bluetooth app tracks peak watts and estimates fuel time from the load. It also puts START and ECO on the same screen."
article_header:
  type: overlay
  theme: dark
  background_color: "#1f1f1f"
  background_image:
    gradient: "linear-gradient(rgba(0, 0, 0, .45), rgba(0, 0, 0, .65))"
    src: /assets/images/mxr4000gt4-generator-app/dashboard-power.jpg
---

A fuel gauge reading of 15% doesn’t tell me whether I can finish a job. I built **MXR4000GT4 Control** for Android to estimate how much time I have left at the current load.
{: #why-i-built-it}

<!--more-->

The app connects directly to my MaXpeedingRods inverter generator over Bluetooth. I can check load and fuel without ads or a vendor account.

This is my own project. I’m unaffiliated with MaXpeedingRods and the source is private.

## Live dashboard

![Dashboard — watts dial, fuel ring, voltage and frequency](/assets/images/mxr4000gt4-generator-app/dashboard-power.jpg){:.img-md}
*~1.4 kW on the dial, peak marked on the rim. Fuel at 15% goes red so you don't miss it.*

The main dial shows **watts**. An arrow holds the peak reading after I shut off a tool. A long press clears it. The fuel gauge changes from green to yellow to red, with voltage and frequency alongside.

## Fuel estimate

![Fuel estimate and last-20-minute chart](/assets/images/mxr4000gt4-generator-app/fuel-estimate.jpg){:.img-md}
*Remaining time up top, fuel and time-left over the last 20 minutes below. Low-fuel warning when you're under 10%.*

I start with a baseline of about **three hours per tank at 1,800 W**. The phone learns the burn rate during a run and charts the last 20 minutes. I can export the usage log or leave the monitor running in the background for low-fuel alerts.

## Controls and themes

START and ECO are toggles on the same screen. Theme is System / Light / Dark — dark is what I leave it on in the garage.

![START/ECO toggles, theme chips, export and disconnect](/assets/images/mxr4000gt4-generator-app/controls-theme.jpg){:.img-md}
*Remote START and ECO, theme preference, log export, and disconnect — serial at the bottom for confirmation.*

## What's next

I’m checking the time estimate under different loads and refining the first connection and reconnect behavior. I plan to use closed Play testing when it’s ready.

For questions or an early install when testing opens, reach me here.

**→ [matt@geekopolis.com](mailto:matt@geekopolis.com)** or [**@mattryan6729**](https://www.instagram.com/mattryan6729/) on Instagram.
