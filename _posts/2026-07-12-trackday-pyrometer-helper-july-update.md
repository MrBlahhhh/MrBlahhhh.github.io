---
title: "Pyrometer Helper: Tire Inventory, Heat Cycles and a Month of Updates"
date: 2026-07-12 00:00:00 -0400
last_modified_at: 2026-12-10 06:30:00 -0500
categories: car tech
tags: [android, pyrometer, tpms, ble, track-day, changelog]
cover: /assets/images/pyrometer-helper-manual/session-card.png
lightbox: true
excerpt: "Thirty versions since the first post: tire inventory with heat cycles, mixed TPMS brands, a background pressure monitor with real charts, and a paint-marker color system."
article_header:
  type: overlay
  theme: dark
  background_color: "#1f1f1f"
  background_image:
    gradient: "linear-gradient(rgba(0, 0, 0, .45), rgba(0, 0, 0, .65))"
    src: /assets/images/pyrometer-helper-manual/session-card.png
---

<!--more-->

> **Get it:** the app is on Google Play as [Trackday Pyrometer Helper](https://play.google.com/store/apps/details?id=com.trackdaypyrometerhelper). The [user manual](/car/tech/2026/07/12/trackday-pyrometer-helper-manual.html) has the current screens, including corner balance.

## From 4.26 to 4.57 in a month

When I [first posted about the app](/car/tech/2026/06/18/trackday-pyrometer-helper.html) it did tire temps, pressures and corner weights. A month of track days later it has a tire inventory, heat-cycle tracking, an all-day pressure monitor, and a color system built around paint markers. There's a proper [user manual](/car/tech/2026/07/12/trackday-pyrometer-helper-manual.html) too. Here's what changed.

## Tire inventory and heat cycles

The big one. Each physical tire is now a record in the app: heat-cycle count, which corners it ran, compound, age.

![Tire inventory](/assets/images/pyrometer-helper-manual/tire-inventory.png){:.img-md}
*ADD SET builds "name #1…#4" in one tap and binds the sensors currently on your corners.*

Cycles log themselves: a hot pressure sync counts one, the background monitor can spot the on-track heat-up and cool-down, or you tap **+CYCLE** by hand (as many times as you need to back-fill a known history). The automatic paths count at most one per 10 minutes so a session never counts twice. The corner is recorded with every cycle, so after a weekend of rotations a tire's card reads `LF×2 RF×2` without you telling it anything.

What makes it work: a TPMS sensor is a *movable pointer* to a tire. Internal sensors stay with their tire forever; screw-on sensors get re-pointed when they move. The app looks up corner → valve-stem color → sensor → tire every time it needs one.

## The paint-marker color system

I color-code valve stems with Posca PC-3M markers, so the app's color list now *is* my marker kit: fourteen presets matched to the marker pigments (316 red, 311 blue, 308 purple, 324 black…), plus a **+ SPLIT** picker for two-tone stems like the Red/White spare.

![TPMS setup](/assets/images/pyrometer-helper-manual/tpms-setup.png){:.img-md}
*Tag a sensor once, map colors to corners. A rotation is just re-pointing the colors.*

This version swapped Tesla sensor support for **DJTPMS** alongside Zeepin, and the brand is now stored per sensor, so a car can mix brands corner to corner. The brand is detected when you bind. Tesla support came back in 4.65, so all three work today. The Tesla wake-up work has [its own post](/car/tech/2026/07/08/tesla-tpms-125khz-wake-protocol.html).

## Background monitor with real charts

![Monitor live grid](/assets/images/pyrometer-helper-manual/mon-live.png){:.img-md}
*Color-tagged live corners; tap any wheel or logged run for dual-axis charts.*

**MON** logs psi and °F all day from a foreground service, carried over from my [standalone monitor app](/car/tech/2026/06/21/tpms-monitor-app.html). New since then: tap-through charts (pressure and temperature, dual axis, min and max marked) on a real elapsed-time axis, CSV export per run, and heat-cycle detection.

## Sessions got smarter

![Session card](/assets/images/pyrometer-helper-manual/session-card.png){:.img-md}
*Each corner block shows which inventory tire is on it, looked up through the sensor.*

- The log is grouped **track → day → session** and collapses, because six readings a day made a flat list useless.
- New sessions copy the last session's setup, number themselves, and fill the tire set from what's mounted.
- The track name fills itself from a built-in offline list of about 1,900 circuits, with an OpenStreetMap fallback when there's signal.
- Set one **hot target** per tire model and the app works out bleed amounts and a predicted **cold start** pressure from your own logged cold-to-hot rise. It's ambient-aware, so morning and afternoon predictions don't skew each other.
- A tread heatmap on every card makes camber and pressure lopsidedness obvious at a glance.

## Small stuff

A pile of fixes from using it at NCCAR. Every destructive action (sessions, runs, tires, calibrations, checklists, car reset) asks first. Blank corners show a dash instead of a fake 0.0%. The settings menu splits app-wide items from per-car targets. The theme can follow the system, and the Daylight palette stays the default because pit lanes are bright.

Full setup and workflow are in the [user manual](/car/tech/2026/07/12/trackday-pyrometer-helper-manual.html).
