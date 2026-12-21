---
layout: article
published: false
title: TrackEncoder for Android
permalink: /trackencoder/
key: trackencoder-download
cover: /assets/images/trackencoder-metrics/hud-nccar.jpg
excerpt: "Record track video with live telemetry drawn on it. Free, for Android."
---

TrackEncoder records your track session with the telemetry already drawn on the video: speed, inputs, lap time, grip, and where you're gaining or losing time.

![The TrackEncoder overlay on a lap at NCCAR](/assets/images/trackencoder-metrics/hud-nccar.jpg)

<a class="button button--primary button--rounded" href="/assets/apk/trackencoder.apk?v={{ site.data.trackencoder.versionName }}">Download TrackEncoder {{ site.data.trackencoder.versionName }}</a>

Free. Android 9 or later, {{ site.data.trackencoder.sizeMb }} MB.

<img src="/assets/images/trackencoder-metrics/download-qr.png" alt="QR code for this page" width="170" height="170">

*On a computer? Scan this with the phone to open this page there.*

## What you need

- **A camera.** A USB webcam, a supported action camera, or the phone's own.
- **A data logger.** RaceCapture, RaceBox, or [one you build](/car/tech/2026/11/30/trackencoder-logger-boards.html). It supplies the speed, position and g-forces; the app doesn't use the phone's own GPS.
- **Somewhere to record.** An SD card or USB drive. A phone with neither can record to its own storage: keep at least 4 GB free.

## Tracks

Lap times, the track map and corner coaching work at over 240 US road-course layouts (eight built by hand, plus layouts imported from [yourdatadriven.com](https://www.yourdatadriven.com/)). Satellite photos for the eight hand-built tracks are bundled; nearby tracks download theirs automatically over unmetered Wi-Fi when the phone is on external power and not recording. Turn the aerial card on under **MENU → Coaching → Satellite ghost card**.

Anywhere else you still get video, speed, inputs and g-forces, without laps. Want your track added? [Email me](mailto:matt@geekopolis.com?subject=TrackEncoder%20track).

## Install it

1. Tap **Download** on the phone, then open the file.
2. The first time, Android asks whether to allow installs from your browser. Allow it, then go back and tap **Install**. Android may also offer to scan the app.
3. Open TrackEncoder and allow the camera, microphone and nearby devices. Android 11 and older ask for location instead of nearby devices, because Bluetooth needs it there.
4. Tap **MENU** and set your car, your logger and your camera.
5. Make a short recording and play it back before you count on it at a track.

[Setting it up, step by step](/car/tech/2026/08/21/trackencoder-metrics-explained.html#setting-it-up-step-by-step) covers the car, the logger and the CAN bus. To use the web page it mentions, first turn on **MENU → Remote & AI → Control page**. It has no password, so only do that on Wi-Fi you trust.

## Updates

The app checks this page's version once a day and tells you in **MENU** when there's a newer one. It never downloads or installs anything by itself. Install the new version over the old one and your settings stay. Uninstalling erases them, along with any recordings kept in the app's own storage, so copy those off first.

You can turn the check off under **MENU → Advanced**.

## What's new in 0.1.50

- Redesigned **MENU** screen with grouped cards, section icons, and clearer pickers.
- All 242 US road-course layouts and bundled satellite photos for the eight hand-built tracks are included, with nearby track photos fetched automatically over Wi-Fi on external power.
- Smaller download thanks to release shrinking and cleanup.
- The local web control page now starts off until you turn it on under **MENU → Remote & AI**.
- Daily update checks with a link back here when a newer version is posted.
- Phones without an SD card can record to their own storage.

## Good to know

- It's a hobby project and still changing. Keep a second camera running for anything you can't re-record.
- Set it up while parked. Don't touch the phone on track.
- There's no account and no advertising. The [privacy policy](/trackencoder/privacy/) says what leaves the phone and when.

Questions or a bug: [matt@geekopolis.com](mailto:matt@geekopolis.com).

*APK SHA-256: `{{ site.data.trackencoder.sha256 }}`*
