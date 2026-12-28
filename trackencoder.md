---
layout: article
title: TrackEncoder for Android
permalink: /trackencoder/
key: trackencoder-download
cover: /assets/images/trackencoder-metrics/hud-nccar.jpg
excerpt: "Record track video with live telemetry drawn on it. Free, for Android."
---

TrackEncoder records your track session with the telemetry already drawn on the video: speed, inputs, lap time, grip, and where you're gaining or losing time.

![The TrackEncoder overlay on a lap at NCCAR](/assets/images/trackencoder-metrics/hud-nccar.jpg)

## Get it

TrackEncoder is in Google Play closed testing, so it won't show up in a Play search yet. Three steps, all with the Google account on your phone.

**1. Join the group** — open to anyone, no approval.

<a class="button button--primary button--rounded" href="https://groups.google.com/g/trackencoder" target="_blank" rel="noopener">Join group</a>

**2. Opt in on Play** — Google can take about ten minutes to let a new group member in.

<a class="button button--rounded" href="https://play.google.com/apps/testing/com.trackencoder" target="_blank" rel="noopener">Become a tester</a>

**3. Install** — install from Google Play.

<a class="button button--rounded" href="https://play.google.com/store/apps/details?id=com.trackencoder" target="_blank" rel="noopener">Open in Play</a>

**Current release: 0.1.52 (build 53).** Free. Android 9 or later, ~13 MB via Google Play.

<img src="/assets/images/trackencoder-metrics/download-qr.png" alt="QR code for this page" width="170" height="170">

*On a computer? Scan this with the phone to open this page there.*

## What you need

- **A camera.** A USB webcam, a supported action camera, or the phone's own.
- **A data logger.** RaceCapture, RaceBox, or [one you build](/car/tech/2026/11/30/trackencoder-logger-boards.html). It supplies the speed, position and g-forces; the app doesn't use the phone's own GPS.
- **Somewhere to record.** An SD card or USB drive. A phone with neither can record to its own storage: keep at least 4 GB free.

## Tracks

Lap times, the track map and corner coaching work at 242 US road-course layouts (eight built by hand, plus 234 imported from [yourdatadriven.com](https://www.yourdatadriven.com/), map data © OpenStreetMap contributors). Public-domain **USDA NAIP** aerial imagery is bundled for the eight hand-built tracks; nearby US tracks download theirs automatically over unmetered Wi-Fi when the phone is on external power and not recording. Turn the aerial card on under **MENU → Coaching → Satellite ghost card**.

Anywhere else you still get video, speed, inputs and g-forces, without laps. Want your track added? [Email me](mailto:matt@geekopolis.com?subject=TrackEncoder%20track).

## Install it

1. Install TrackEncoder from Google Play (once enrolled in testing, or when public rollout opens).
2. Open TrackEncoder and allow the camera, microphone and nearby devices. Android 11 and older ask for location instead of nearby devices, because Bluetooth needs it there.
3. Tap **MENU** and set your car, your logger and your camera.
4. Make a short recording and play it back before you count on it at a track.

[Setting it up, step by step](/car/tech/2026/08/21/trackencoder-metrics-explained.html#setting-it-up-step-by-step) covers the car, the logger and the CAN bus. To use the web page it mentions, first turn on **MENU → Remote & AI → Control page**. It has no password, so only do that on Wi-Fi you trust.

## Updates

TrackEncoder updates come through Google Play; the app does not run a separate in-app update check or download APKs on its own. Your settings stay intact across updates. Uninstalling erases them, along with any recordings kept in the app's own storage, so copy those off first.

## What's new in 0.1.51–0.1.52 (builds 52–53)

- **0.1.52 (build 53):** Meters brightness in camera auto mode on the `2bc5:0529` Redeagle webcam, and locks one-shot **BOX AE** faster without hunting by using the Redeagle's actual shutter steps.
- **0.1.51 (build 52):** Adds a draggable/resizable meter box (**Windshield** and **Roll bar** shapes) inside the **CAM** panel, preview-only highlight zebras (never written to the recording), one-shot **BOX AE** exposure lock, manual **Gamma** control, and named **Day / Overcast / Night / Any** camera presets with mismatch warnings.

## Earlier in 0.1.50 (build 51)

- Redesigned **MENU** screen with grouped cards, section icons, and clearer pickers.
- Includes all 242 US road-course layouts (8 hand-built + 234 imported from [yourdatadriven.com](https://www.yourdatadriven.com/), © OpenStreetMap contributors).
- Switched aerial imagery to public-domain **USDA NAIP** (bundled for the 8 hand-built tracks, with nearby US tracks fetched automatically over unmetered Wi-Fi on external power).
- Significantly smaller release (~12.9 MB Play bundle / ~14.4 MB APK) thanks to R8 shrinking and USDA NAIP WebP encoding.
- The local web control page now starts off until you turn it on under **MENU → Remote & AI**.
- Phones without an SD card can record to their own storage.
- Updates are delivered via Google Play (removed the separate blog update check).

## Good to know

- It's a hobby project and still changing. Keep a second camera running for anything you can't re-record.
- Set it up while parked. Don't touch the phone on track.
- There's no account and no advertising. The [privacy policy](/trackencoder/privacy/) says what leaves the phone and when.

Questions or a bug: [matt@geekopolis.com](mailto:matt@geekopolis.com).
