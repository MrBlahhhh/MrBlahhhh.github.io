---
title: "What a 10 Hz Haltech logger can tell me about my engine"
date: 2026-07-30 00:00:00 -0400
categories: car tech
tags: [haltech, rebel-ls, android, datalogger, telemetry, predictive-maintenance, ls, v8]
cover: /assets/images/haltech-rebel-logger/graphs-live.jpg
lightbox: true
excerpt: "I built an Android logger for my Rebel LS and a Python tool to separate sudden cylinder problems from slow changes in oil pressure."
article_header:
  type: overlay
  theme: dark
  background_color: "#1f1f1f"
  background_image:
    gradient: "linear-gradient(rgba(0, 0, 0, .45), rgba(0, 0, 0, .65))"
    src: /assets/images/haltech-rebel-logger/graphs-live.jpg
---

A twenty-minute track session leaves me with **35–60 MB of Haltech data**. I want to know if a cylinder behaved differently on one lap, or if oil pressure has been slipping for weeks. I built two tools to answer those questions.

<!--more-->

## Why I built this

My supercharged LS V8 runs a Haltech Rebel LS. Its Wi-Fi access point gives my phone access to more than 1,000 channels, including injector current, coil voltage, knock, lambda, fuel pressure, coolant temperature, manifold pressure and RPM.

The limit is **sample rate**. Some injector studies use **100 kS/s** to see changes in coil charging time as small as 0.2 ms. My phone polls at roughly **10 Hz**, with about 100 ms between samples. I can’t reconstruct injector waveforms or measure crank acceleration during a single combustion event from those logs.

I record the ECU’s calculated values, including `Injector N Current`, `Injection Stage 1 Dead Time`, `Flow Rate`, misfire counters and knock levels. Each session stores its actual sample rate. The analysis skips any test that needs faster data.

![Live Graphs — oil temperature, oil pressure, ignition angles](/assets/images/haltech-rebel-logger/graphs-live.jpg){:.img-md}
*Live Graphs screen. Named channels in engineering units (°F, psi, degrees), each with a rolling 60-second strip chart, min/max, and the ECU window/slot identity underneath.*

## Two kinds of failures

I use these examples to distinguish an abrupt change within a session from a gradual change across sessions.

| Failure mode | Timescale | Example | What it looks like |
|---|---|---|---|
| **Sudden** | Seconds to minutes within one session | An injector starts clogging mid-session, a coil breaks down | One cylinder's injector current drops 8% below the other seven |
| **Slow drift** | Weeks to months across many sessions | Rod bearing clearance grows, fuel pump wears | Oil pressure at 4,000 RPM is 5% lower than it was 10 sessions ago |

I analyze each timescale separately and store the results in different formats.

## How it works

**Phone → Binary files → Python analysis → One-page summary**

### The app

My Android app joins the ECU’s Wi-Fi network and polls it over UDP. Each binary log (`.hrlg`) includes its channel map, so I can still decode old sessions after an app update.

On the car, the app handles the following jobs.

- **Dual-window poll** at ~10 Hz for the electrical / spark / knock window and ~5 Hz (held between refreshes) for the sensor / fuel / oil window — neither window is a superset of the other.
- **Graphs** in engineering units (°F, psi, λ, %). Manifold pressure is shown as gauge pressure (baro-corrected) so idle vacuum reads negative instead of looking like several psi of boost on a naturally aspirated engine.
- **Session recording** with on-device summarization, Room history, zip export, and **playback** of any saved session through the same graph UI (play/pause, scrub, 0.5–4×).
- **DTC freeze-frame capture** when a trouble code sets, with a timestamp.

The format makes three deliberate design decisions:

- **Append-only:** Frames are written as they arrive. A crash or dead battery loses only the tail, not the whole file.
- **Channel identity, not slot index:** Each entry stores the stable channel ID from the Haltech channel CSV, never the slot number. The slot layout can shift with ECU firmware or configuration changes — the channel ID cannot.
- **Mapped channels only in frames:** `.hrlg` v2 stores the mapped slot set (~410 channels), not every raw ECU word — roughly 1.6 KB/frame, ~12 MB for a 25-minute session at 10 Hz.

![Session playback — fuel pressure, oil temp, oil pressure](/assets/images/haltech-rebel-logger/graphs-playback.jpg){:.img-md}
*Playback of a recorded session. Same strip charts as live; scrub the timeline and the trailing 60-second window rebuilds around that point.*

![Landscape Graphs — throttle, coolant, fuel pressure overlaid](/assets/images/haltech-rebel-logger/graphs-landscape.jpg){:.img-lg}
*Landscape mode overlays every selected channel on one chart. Units can't share a single axis (RPM vs psi vs %), so each series is normalized to its own min/max for the plot; the legend carries the real values.*

![Wideband and fuel trim live graphs](/assets/images/haltech-rebel-logger/graphs-live-o2.jpg){:.img-md}
*Bank 2 wideband and fuel trims during a live poll — the same lanes the sudden-failure detectors will read from session exports.*

At the end of a session, the app computes per-channel statistics: min, max, mean, p05, p50, p95, standard deviation, and sample count. That's ~300 channels × 12 numbers = a few kilobytes per session. **This is the only data that ever gets queried across sessions.** The raw session file stays on-device (and can be exported as a zip).

### Sudden-failure detection

The core technique is beautifully simple: **compare each cylinder against the other seven.**

If cylinder 3's injector current is 8% below the average of cylinders 1, 2, 4, 5, 6, 7, and 8, that's a signal — regardless of how hard you're driving or what the fuel temperature is. No history needed, no calibration, no absolute thresholds.

This is the same principle as **bilateral asymmetry monitoring** used in aero-engine diagnostics — comparing symmetric halves of a jet engine to each other — applied at the cylinder level.

The math uses a **MAD z-score** (median absolute deviation), which is deliberately chosen over the standard z-score (mean and standard deviation). The reason: one failing injector pulls the mean toward it, hiding the failure. The median and MAD are resistant to a single outlier skewing the reference. A cylinder is only flagged if it stays anomalous for several consecutive samples — not just a single noise spike.

Dual-element sensors (throttle pedal A/B, throttle position A/B) get their own cross-check: the two channels should track each other linearly. A drop in correlation means the sensor is failing right now, before any DTC sets.

The system also monitors at the bank level: if the two wideband O2 sensor readings diverge but the fuel trims do not follow, the *sensor* is suspect — not the mixture. This is a cross-check no single channel can provide.

### Slow-drift detection

Raw session averages are a trap. A session with more idling reads lower oil pressure; a session with more high-RPM pulls reads higher. Comparing averages across sessions measures *driving style*, not *wear*.

The fix is **operating-point binning**: every sample gets classified into a cell by (RPM range × engine load × temperature), and statistics are computed within each cell. Then the same cell is compared across sessions:

> "Oil pressure p50 in the cell 4,000-4,500 RPM × 70-80% load was 52 psi for sessions 1-8, 50 psi for sessions 9-14, and 47 psi for sessions 15-20."

That series is comparable. A raw session-mean would hide it entirely.

**Data quality first.** Before computing bin statistics, each bin's samples are filtered for plausibility. A single torn read can poison a bin's mean. The filter uses IQR (interquartile range) trimming: values outside Q1 - 1.5×IQR or Q3 + 1.5×IQR are excluded. Heavy trimming in a bin is itself a signal worth surfacing — it tells you the sensor is noisy.

**Trend fitting.** For each (channel × operating-point cell) with data across multiple sessions, a linear trend is fitted. A slope is flagged when two conditions hold: the fitted drift over the observed span exceeds the channel's own natural variance, and the projection crosses a defined limit within a foreseeable number of sessions. Output is phrased as a finding with confidence bounds:

> "Oil pressure p50 in the 4,000 RPM / 75% load cell declined 6% over 11 sessions; at this rate, it crosses the 40 psi advisory limit at session 24."

A **change-point detector** looks for when a trend began. If pressure fell around session 14, I can check what changed that weekend. I log oil grade, replacement parts, compression results and oil analysis references with every session so a parts swap doesn’t look like wear.

I also record a **hot-idle baseline** after every session. Once the engine is warm and the idle settles, I save oil pressure, manifold vacuum, fuel trims and background knock. That gives me a repeatable condition to compare month by month, especially when I’m watching for a change in bearing clearance.

### The LLM summary

Python handles extraction, z-scores, operating bins, regressions and event detection. The language model gets a compact report. Each value has units and a sample count, such as `Injector 3 current p50 = 0.71 A (n=3100)`. The raw samples stay out of the prompt.

The model looks for related findings across systems. Low injector current on cylinder 3, positive fuel trim on bank 1 and knock retard on that cylinder together give me a reason to inspect it. The report ranks the checks and cites the sessions and channels behind each one. I still have to diagnose the cause.

## The hardest part: the channel map

The Haltech sends its data in fixed slots. A firmware change can move a channel between slots. I matched the raw bytes to CSV exports from Haltech’s NSP software while changing known inputs. I needed a running engine to distinguish RPM, MAP, oil, fuel pressure and knock readings.

I label each mapping by the evidence behind it.

| Confidence | What it means | What we do with it |
|---|---|---|
| **CONFIRMED / high** | Verified against NSP CSV or known state change | Include in detectors |
| **TENTATIVE / medium** | Plausible but not yet verified | Include but flag it |
| **PENDING / not identified** | In the CSV but not yet located in the window | **Exclude entirely** — never guess |
| **COLLISION** | Two channels map to the same slot | **Exclude** — ambiguous |

I’ve confirmed about **306 channels** across the two windows I poll. The Graphs picker offers only slots in those windows and labels unknown channels explicitly. A flat zero would look too much like a real measurement.

![Channel picker — confirmed vs not-yet-identified](/assets/images/haltech-rebel-logger/channel-picker.jpg){:.img-md}
*Channel picker. Confirmed injector channels carry a slot; ignition corrections that aren't mapped yet stay labelled "not identified yet" and never get treated as real data.*

## What I'd do differently

- **Capture what the phone sends.** I spent a week debugging a request my Python model got right and the app got wrong. The packet lengths differed. Later, a one-byte framing error caused a pause after a fixed number of transactions. Both looked like Wi-Fi trouble until I checked the UDP traffic.
- **Verify the map with the engine running.** My first RPM, MAP and TPS matches from an engine-off capture turned out to be analog inputs in millivolts.
- **Compare equivalent operating points.** Session averages mix idling, braking and full load.
- **Run the math before writing the summary.** I give the language model the calculated features.
- **Keep thresholds provisional.** I’ve tested them against synthetic data so far. Real failures still need to validate them.

## How to try the Android logger

I distribute R8-obfuscated **loaner builds** through [Firebase App Distribution](https://firebase.google.com/docs/app-distribution). Each APK expires **30 days after I compile it**. You’ll need a Google account to join the test group.

### Install

1. Get the current **invite link** from me (Firebase → App Distribution → Invite links → group **Open loaners**).
2. Open that link on an Android phone, sign in with Google, and accept the tester invite.
3. Open the App Distribution page for the release and tap **Download** / install.
4. If Android blocks the install, allow installs from the App Distribution / browser source it prompts for.

After install you should see package `com.geekopolis.haltechlogger` (version name ends in `-loaner`). When the build ages out, the app opens to an expired screen — ask me for a fresh compile.

### On the car

1. Power the ECU so the Rebel Wi-Fi AP is up.
2. On the phone, join that SoftAP (no internet on that network — that's expected).
3. Open the logger → **Connect**. The app must bind traffic to the ECU Wi-Fi; if polls fail, leave and rejoin the AP, then reconnect in-app.
4. **Graphs** — AFR / Spark presets, time-window buttons, scrub on the strip charts; rotate for the landscape overlay.
5. **Sessions** — start/stop a recording, play it back into Graphs, export one session or back up all of them (sessions live under app external storage and survive APK updates; full uninstall still wipes them unless you backed up).
6. **Settings** (gear) — theme, °F/°C, psi/kPa/bar, AFR vs λ.

If you only want to poke at UI without the car, install still works; live channels stay empty until you're on the ECU network.

Source and protocol notes stay on GitHub: [haltech-rebel-logger](https://github.com/MrBlahhhh/haltech-rebel-logger).

## What's next

The channel map and live logging path are on the car now — ~10 Hz sessions, Graphs, playback, DTCs, and loaner distribution via Firebase. Next is hardening the Wi-Fi reconnect path when the phone briefly loses the ECU network, collecting real track sessions, and tuning detector thresholds against flagged events instead of synthetic data.

Deliberately deferred: cloud sync, multi-vehicle support, live on-track alerting, Play Billing / paid unlock, and machine learning models. Each has to earn its place by proving the deterministic layer isn't enough.

The full project covers the Android app in Kotlin, Python analysis scripts, and the protocol documentation. If you're reverse-engineering an aftermarket ECU's telemetry, the protocol-analysis work covers the full approach.

---

## References

1. *Using the Injection System as a Sensor to Analyze the State of the Electronic Automotive System* (Sensors, 2026) — 100 kS/s injector diagnostics requirement
2. *A novel data-driven method for aero-engine performance degradation trend prediction under various operating conditions* (Mechanical Systems & Signal Processing, 2025) — operating-point normalisation
3. *Bilateral Engine Asymmetry Monitoring (BEAM)* — symmetric-half comparisons for diagnostics
4. *Avoiding the Pitfalls in Motorsports Data Acquisition* (SAE 2008-01-2987) — aliasing and sample-rate selection
5. *Large Language Models for Time Series: A Survey* (IJCAI 2024) — the five LLM-on-time-series patterns and tokenisation issues
6. *STREAM-VAE: Dual-Path Routing for Slow and Fast Dynamics in Vehicle Telemetry Anomaly Detection* (arXiv 2511.15339, 2025) — separation of drift/spike detectors
7. *The Development of Data Acquisition System of Formula SAE Race Car Based on CAN Bus* (Jilin University, 2021) — reliability-data template and checklist inspection
8. *A Change Point Detection Integrated Remaining Useful Life Estimation Model under Variable Operating Conditions* (arXiv 2401.04351) — change-point detection for degradation onset
