---
title: "Trackday Pyrometer Helper setup guide"
date: 2026-06-18 00:00:00 -0400
last_modified_at: 2026-12-10 06:30:00 -0500
categories: car tech
redirect_from:
  - /car/tech/2026/07/12/trackday-pyrometer-helper-july-update.html
  - /car/tech/2026/07/12/trackday-pyrometer-helper-manual.html
  - /car/tech/2026/07/22/trackday-pyrometer-helper-play-store.html
tags: [135i, android, esp32, pyrometer, proform, tpms, ble, track-day, corner-balance, manual, stl, 3d-print, hardware, 125khz, play-store]
cover: /assets/images/trackday-pyrometer-helper/tiretemp-home.jpg
lightbox: true
excerpt: "How I built a Bluetooth tire pyrometer and an Android app to track pressures, heat cycles and corner weights. Includes setup, firmware and printable parts."
article_header:
  type: overlay
  theme: dark
  background_color: "#1f1f1f"
  background_image:
    gradient: "linear-gradient(rgba(0, 0, 0, .45), rgba(0, 0, 0, .65))"
    src: /assets/images/trackday-pyrometer-helper/tiretemp-home.jpg
---

<!--more-->

My Longacre pyrometer died mid-session. I had an ESP32, a thermocouple board and a 3D printer on the bench, so I built a replacement. Then I wrote my first Android app to solve the part I hated most, copying twelve temperatures into a notebook while the tires cooled.

**Trackday Pyrometer Helper** now keeps the temperatures, pressures, heat cycles and corner weights for my 135i in one place. I can move wheels between sessions and still know which tire ran where.

[Get the free Android app](https://play.google.com/store/apps/details?id=com.trackdaypyrometerhelper) · [Run a session](#recording-a-tire-temp-session) · [Set up TPMS](#first-time-setup-tpms-colors) · [Balance the car](#corner-balance) · [Build PyroTC](#building-your-own-pyrotc)

## At the track
{: #recording-a-tire-temp-session }

I do the slow work in the paddock before going out. Once I come in, the clock is running on the tread temperatures.

1. **Before the first run**, select the car in **CAR**. In **TIRES**, tap **＋ NEW** and choose what to record under **DATA TO LOG**. You can keep just temperatures, or add cold pressure, hot pressure and bleed.
2. **While the tires are cold**, tap **AMBIENT → GET**, **NEAREST** for the track, then **SYNC COLD PSI**. The app uses the ambient reading to flag a warm tire.
3. **Back in the paddock**, pick a corner on PyroTC and probe **outside → middle → inside**. Tap **RECORD** for each reading. Repeat for all four corners, then **SYNC FROM PYROMETER** on the phone. All twelve temperatures come across in one shot.
4. Tap **SYNC HOT PSI**. Each tire that reports a pressure gets a heat cycle. Check the bleed amount against the **HOT TARGET** you set for that tire model.

![Trackday Pyrometer Helper 4.94 Tires tab showing Session 2 at Carolina Motorsports Park with twelve tread temperatures and PyroTC import](/assets/images/pyrometer-helper-manual/session-card.png){:.img-md}

The log groups runs by track and day. A new session copies the last setup and numbers itself. The tire selector names the whole set. The corner cards show individual tires, even if they changed places between runs.

### Reading the spread
{: #tire-temps }

The heatmap gives me two comparisons. **Inside vs. outside** feeds the camber suggestion. **Middle vs. the edges** feeds the pressure suggestion. Enter **STATIC CAMBER** at each corner. Mark a corner **MAXED** if there's no adjustment left.

Under **Settings → Tire targets**, the default inside-hot range is 10–22°F, with a ±8°F center band. Those are adjustable per car. **COLD START** estimates a starting pressure from your hot target, ambient temperature and the rises in your own log. It assumes about a 3 psi rise until you have some history.

## Set up the app
{: #get-the-app }

Install [Trackday Pyrometer Helper](https://play.google.com/store/apps/details?id=com.trackdaypyrometerhelper) on an Android 8.0 or newer phone with Bluetooth LE. The car records stay on the phone. There's no account.

### What you need

| To record | Equipment |
|---|---|
| Tread temperatures | [PyroTC handheld](#building-your-own-pyrotc) |
| Pressures and automatic heat cycles | One BLE tire pressure sensor per corner. Zeepin / TPMSII, DJTPMS and Tesla-style sensors can share a car. |
| Corner weights | Any scales for manual entry, or ProForm 67644 pads for live readings |
| Alignment, packing lists and manual tire history | Just the phone |

### Bluetooth and permissions
{: #before-anything-bluetooth-and-permissions }

Let the app find the devices. Skip pairing in Android settings.

- **Android 12 and newer** needs **Nearby devices**. On Android 11 or older, enable **Location** for Bluetooth scans.
- **AMBIENT** uses Open-Meteo. **NEAREST** checks a built-in list of about 1,900 tracks offline, with OpenStreetMap as an online fallback. Both use the last known location. You can type both values manually.
- For all-day logging, allow **Notifications** on Android 13 and newer. Set **Settings → Apps → Trackday Pyrometer Helper → Battery → Unrestricted** if Android keeps stopping the monitor.

### Car profiles

The **CAR** menu creates, renames and switches profiles. Each car keeps its own weights, perch calibration, static camber, tire targets, alignment and sessions. **Reset** clears the selected car's data and keeps the profile. **Delete** removes it.

### The main screen

![Tires tab in Dark mode showing the four-tab bar for Tires, Balance, TPMS and Monitor](/assets/images/pyrometer-helper-manual/tires-home.png){:.img-md}

Use the four tabs across the top for **Tires**, **Balance**, **TPMS** and **Monitor**, with CSV export and **Settings** in the upper right. The app supports both **Daylight** and **Dark** themes.

## Match the sensors to the wheels
{: #first-time-setup-tpms-colors }

I paint each valve stem a different color with a Posca PC-3M. My spare is half red and half white. **SPLIT** gives it a matching two-tone label alongside the 14 standard colors.

1. In **TPMS → SENSORS**, tap **SCAN**. If the sensors are asleep, roll the car a few feet. Tap a color and its sensor under **DISCOVERED**. The app recognizes the brand when you bind it.
2. In **WHEELS**, tap each corner and pick the color that's there. You can also assign a corner from the sensor row.
3. Save the layout under **SETS**. After a rotation, move the colors in **WHEELS** or use **Settings → Rotate tire set**. If a screw-on sensor moves to another tire, change its tire assignment too.

![Wheel map above the color-tagged TPMS sensor list](/assets/images/pyrometer-helper-manual/tpms-setup.png){:.img-md}

![Rotate tire set screen mapping each painted valve-stem sensor to LF, RF, LR and RR](/assets/images/pyrometer-helper-manual/rotate-tire-set.png){:.img-md}

### Tire inventory and heat cycles

Open **Settings → Tire inventory → ADD SET**. Enter the name, compound and count. The app numbers each tire and binds it to the sensor currently on its corner. **ADD** makes a single tire. Use **EDIT** to change its name or compound.

![Numbered tires with their sensors, compounds and heat-cycle history](/assets/images/pyrometer-helper-manual/tire-inventory.png){:.img-md}

**SYNC HOT** and the optional background detection count at most one cycle per tire every ten minutes. **+CYCLE** has no limit, so I use it to enter the history on a set I've already run. A tire marked **no sensor** counts only manual cycles. A history like `LF×4 RF×2` means four cycles at left front and two at right front.

**RETIRE** frees the sensor and keeps the history. **UNRETIRE** brings the tire back for reassignment. **DELETE** removes it.

### Background pressure monitor (MON)

![Live pressure and temperature by corner with saved monitor runs below](/assets/images/pyrometer-helper-manual/mon-live.png){:.img-md}

I start **MON → START BACKGROUND MONITOR** while the tires are cold and leave the phone in the car. It logs about every 15 seconds, sooner if pressure changes. The notification shows the last reading and how old it is. This is a logger with no alarms.

- Tap a wheel and **CHART** for its highs and lows. Tap a saved run for all four corners over elapsed time.
- Enable heat-cycle detection in Settings to count a cycle as a tire heats up from baseline and drops back from its peak.
- Stop from the notification or tap **MONITORING, TAP TO STOP**. Export each run from **LOGGED RUNS** as CSV.

I carried this into the app from my [standalone TPMS monitor](/car/tech/2026/06/21/tpms-monitor-app.html).

## Corner balance

### Which scales work

I use **ProForm 67644** scales. The four pads identify themselves as **VS800W17** and stream directly to the phone. With any other set, tap **BALANCE → MANUAL** and type in all four weights. Either way, I weigh the car in race trim, with the driver or ballast in place, fuel and pressures set, and the suspension settled.

### Reading the screen

![Refreshed 4.94 Corner balance screen showing four corner weights and 50.02% cross weight on target](/assets/images/pyrometer-helper-manual/balance-494.png){:.img-md}

![Manual weight entry with the right-front and left-rear corners marked in amber](/assets/images/pyrometer-helper-manual/balance-manual.jpg){:.img-md}

The top of the diagram is the front of the car. Amber marks right front and left rear. The lb/kg switch converts existing readings. Until all four corners have a reading, the app leaves the result blank.

### How the numbers work

**Cross weight = (RF + LR) ÷ total × 100.** On my 2,904 lb example, RF + LR weigh 1,302 lb. That's **44.83%**. Half of 2,904 is 1,452, so the recommendation is to move **150 lb onto the RF + LR diagonal**, about 75 lb per corner.

![The app calculates a 150 lb shortfall on the RF and LR diagonal](/assets/images/pyrometer-helper-manual/balance-recommend.jpg){:.img-md}

The app suggests raising RF or LR, or lowering LF or RR, for this example. Cross reads blue below the target and amber above it. The other diagonal and the front/rear and left/right splits are there for comparison.

### Turning pounds into perch turns

Under **TURN ESTIMATE**, enter the change in **RF + LR** you measure after one full perch turn. Use the change in the diagonal total, even if you measured it by moving one corner. Each car keeps its own calibration. At 36 lb per turn, a 150 lb difference works out to about 4.2 turns on one perch.

![Turn estimate using a measured 36 pounds per turn](/assets/images/pyrometer-helper-manual/balance-turns.jpg){:.img-md}

### Dialed in

Roll and settle the car, then reweigh after each adjustment. Within a quarter of a percentage point of 50%, the card turns green. I still check ride heights. They can change while you're chasing cross weight.

![The green dialed-in card at 49.93 percent cross](/assets/images/pyrometer-helper-manual/balance-dialed.jpg){:.img-md}

### Scale pads over Bluetooth

1. **Wake.** Open **BALANCE → SCALES**. Mapped pads wake automatically after about three seconds. Tap **WAKE** to retry and check the **LOG**.
2. **Map.** Choose **MAP PADS → AUTO-STEP**, then stand on one pad at a time as prompted, FL → FR → RR → RL. Or assign each corner by hand.
3. **Calibrate each pad once.** Tap **TARE** with the pad empty. Put a known weight on it, type the pounds and tap **SET**. Calibration follows the pad's Bluetooth address when you move it. **RESET ALL CALS** clears every pad.
4. **Zero every session.** Tap **ZERO ALL** with the car off the pads, then roll it on. In **LIVE SCALES**, wait for **4/4 live**. **CAPTURE** saves the readings and returns to manual mode so the numbers hold.

<details markdown="1">
<summary>See the four scale setup screens</summary>

![Pad status, wake controls and Bluetooth log](/assets/images/pyrometer-helper-manual/scales-setup.png){:.img-md}
![Assignment of each ProForm pad to its corner](/assets/images/pyrometer-helper-manual/scales-map.png){:.img-md}
![One-point calibration for each of the four pads](/assets/images/pyrometer-helper-manual/scales-cal.png){:.img-md}
![Four live readings and the capture button](/assets/images/pyrometer-helper-manual/live-scales.png){:.img-md}

</details>

### How the pads talk to the phone

The app briefly connects to wake each pad, then listens to all four broadcasts. It converts raw counts with `(count − zero) ÷ counts per lb` and averages the middle five of the last 15 readings. After six seconds of silence, the corner goes blank and **CAPTURE** is disabled.

<details markdown="1">
<summary>ProForm broadcast format for other clients</summary>

| Field | Value |
|---|---|
| Wake | Write `4F 4E 4E 43 00 54 6E` to the writable characteristic under service `0xFFF0`, then disconnect |
| Load | Manufacturer data `0x3231`, bytes 5–7, signed 24-bit little-endian count |
| My pads | 1,039–1,096 counts per pound |

</details>

## Wheel alignment

**Settings → Wheel alignment** keeps dated string-alignment sheets for each car. Enter wheelbase, wheel diameters and string measurements to get individual toe in degrees and inches, total toe front and rear, thrust angle and centerline. Camber carries over to **TIRES**.

## Packing checklists

Start with **Day Drive**, **Tow** or **Camp** under **Settings → Packing checklists**, or build a list from scratch. Tap items as you load up, edit names with the pencil and use **UNCHECK ALL** before the next event. **SHARE** sends a plain-text copy to a notes app.

![Reusable packing checklist with separate tabs for each trip](/assets/images/pyrometer-helper-manual/checklist.png){:.img-md}

## Settings and backup

I leave the theme on **Daylight** for the paddock. **Dark** and **Follow system** are available too.

![Theme, backup and per-car tire targets in Settings](/assets/images/pyrometer-helper-manual/settings.png){:.img-md}

- **CSV** in the header exports one row per tire per session across all cars, including pressure, bleed, temperatures, ambient, camber and notes.
- **JSON backup** keeps car profiles, sessions, tire and sensor records, scale calibration and checklists. **Restoring replaces existing data.** Before changing phones, also export any monitor runs you want to keep. Those are separate CSVs.

## Building your own PyroTC

My handheld uses a K-type tire probe, a round Waveshare touchscreen and an 18650 in the grip. It saves a full session without the phone nearby. [PyroTC on GitHub](https://github.com/MrBlahhhh/PyroTC) has the firmware and build notes.

![Exploded view of the PyroTC head, handle, faceplate and battery cap](/assets/images/trackday-pyrometer-helper/pyro-cad.png){:.img-lg}

### Download and print

[Body and grip STL](/cad/pyrotc/tiretester.stl) · [Faceplate STL](/cad/pyrotc/cover.stl) · [Battery cap STL](/cad/pyrotc/cap.stl)

These files are for the original housing. The optional wake coil and boost board need extra room in the head.

### Parts list

| Part | My build |
|---|---|
| Waveshare ESP32-S3-Touch-LCD-1.28 | GC9A01 display, CST816S touch, CH343P USB serial |
| MAX6675 breakout | Software SPI with SCK on GPIO15, SDO on GPIO17, CS on GPIO18 |
| K-type tire probe | Yellow positive, red negative on mine |
| Active buzzer | GPIO33 and ground, `BUZZER_ACTIVE 1` |
| Power | 18650, contact spring in the cap and a [rocker switch](https://www.amazon.com/dp/B07S2QJKTX) in the head |

### The PyroTC handheld

{% include extensions/youtube.html id='VCvQOdNqaJc' %}

On **SELECT**, each tile shows how many of its three slots are full. Amber means partial and green means complete. Choose a corner to see the live probe in °F and the **O / M / I** slots. One beep confirms a reading. Two quick beeps mean the probe reading is invalid or that corner is full.

Tap a filled slot to clear it, **CLEAR** to redo the whole corner or **BACK** to pick another tire. Once all four are green, sync on the phone.

![Temperatures from the handheld alongside cold and hot pressure readings](/assets/images/trackday-pyrometer-helper/tiretemp-reading.jpg){:.img-md}

### BLE layout

The firmware uses PlatformIO and NimBLE-Arduino 2.x. I use [nRF Connect](https://play.google.com/store/apps/details?id=no.nordicsemi.android.mcp) to check that **TEMP** follows the probe and **STATE** changes on **RECORD**.

{% highlight bash %}
pio run -t upload
pio device monitor -b 115200
{% endhighlight %}

| Field | Format |
|---|---|
| Name | `PyroTC` |
| Service | `a1b20001-7a9c-4b1e-9d3a-2f6c8e5d4c30` |
| TEMP (`a1b20002…`) | Read and notify at about 4 Hz, little-endian float32 °C followed by a uint8 fault flag |
| STATE (`a1b20003…`) | Read and notify on change, 12 little-endian int16 readings in tenths of a °C, LF → RF → LR → RR, each O/M/I. Empty slots use `-32768`. |

If taps land on the wrong side of the panel, check `TOUCH_FLIP_X` and `TOUCH_FLIP_Y` in the firmware.

### Optional 125 kHz TPMS wake coil

I wanted a pressure reading between runs without rolling the car. With the coil fitted, I hold the nose at the valve stem and tap **WAKE**. PyroTC sends a ten-second burst for Tesla-style sensors. Readings, Bluetooth updates and screen refresh pause while it runs. For Zeepin or DJTPMS, roll the car to wake them.

![ESP32 and coil driver on the bench beside the PyroTC shell](/assets/images/tpms-lf-wake-protocol/426148cc-7d4b-4cd4-bfab-56883f680a6c.jpg){:.img-md}

<details markdown="1">
<summary>Coil driver, scope trace and revised housing</summary>

The driver uses an EL-50448 coil with a 10 nF parallel capacitor and an IRLZ44N low-side switch. GPIO4 drives the gate through 100 Ω. An XL6009E1 supplies 9 V to the coil circuit, with a common ground to the ESP32. The pattern in `cont_wake_data.h` has 184 slots at 128 µs each.

![Scope trace of the 125 kHz carrier](/assets/images/tpms-lf-wake-protocol/scope-125khz-burst.jpg){:.img-md}
![Coil and boost board in the revised handheld enclosure](/assets/images/tpms-lf-wake-protocol/housing-cad-fusion.png){:.img-lg}

I wrote up the [Tesla / Continental wake signal and bench tests](/car/tech/2026/07/08/tesla-tpms-125khz-wake-protocol.html) separately.

</details>

## Troubleshooting

- **No sensors in SCAN?** Check Bluetooth and [permissions](#before-anything-bluetooth-and-permissions). If Android stops asking after a denial, use the app's link to system settings. Roll the wheels to wake sleeping sensors.
- **PyroTC not found?** Wake the handheld and wait for its screen. A missing characteristic usually means the [firmware](https://github.com/MrBlahhhh/PyroTC) needs updating.
- **MON stopped logging?** Check the app's battery setting. **AMBIENT** or **NEAREST** missing a fix? Open Maps once or type the values yourself.
- **A pad stays asleep?** Tap **WAKE** and watch **LOG**. Check its batteries and bring the phone closer. A blank corner also needs a map, calibration and fresh zero.

If something still gets in your way, [send me a note on Instagram](https://www.instagram.com/mattryan6729/) with the version at the bottom of **Settings**. Tell me which screen you were on and what you expected to happen.
