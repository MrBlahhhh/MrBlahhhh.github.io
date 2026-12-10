---
title: "Trackday Pyrometer Helper User Manual"
date: 2026-07-12 00:00:00 -0400
last_modified_at: 2026-12-10 07:30:00 -0500
categories: car tech
tags: [android, pyrometer, tpms, ble, track-day, manual, corner-balance]
cover: /assets/images/pyrometer-helper-manual/hero.png
lightbox: true
excerpt: "The setup-and-use guide for my track-day app: getting it from Google Play, Bluetooth, the PyroTC gun, TPMS colors, tire inventory, temp sessions, the background monitor, corner balance and packing lists."
article_header:
  type: overlay
  theme: dark
  background_color: "#1f1f1f"
  background_image:
    gradient: "linear-gradient(rgba(0, 0, 0, .45), rgba(0, 0, 0, .65))"
    src: /assets/images/pyrometer-helper-manual/hero.png
---

<!--more-->

## What this app does

**Trackday Pyrometer Helper** is my one-screen-per-job track app. It logs tire temps from my [PyroTC BLE pyrometer](/car/tech/2026/06/18/trackday-pyrometer-helper.html), hot and cold pressures from cheap BLE TPMS sensors (Zeepin, DJTPMS and Tesla-style), an all-day pressure monitor, heat cycles per tire, corner balance with ProForm wireless scales, string alignment sheets and packing checklists. Everything stays on the phone. No accounts, no cloud.

The manual runs in the order you'd set the app up.

## Get the app

It's free on Google Play.

> ### ▶ [Trackday Pyrometer Helper on Google Play](https://play.google.com/store/apps/details?id=com.trackdaypyrometerhelper)

1. Open the link on your Android phone, or search **Trackday Pyrometer Helper** in the Play Store.
2. Tap **Install**. It needs Android 8.0 or newer and Bluetooth LE.
3. Open it and grant **Nearby devices** when Android asks (more on permissions below).
4. Updates come through Play like any other app. The version is at the bottom of **⚙ Settings** if you're reporting a bug.

There's no iPhone version.

## What you need

Only the phone is required. Everything else is optional.

- **An Android phone with Bluetooth LE.** That's the whole app.
- **A PyroTC handheld pyrometer** *(optional)*: my [3D-printed K-type gun](/car/tech/2026/06/18/trackday-pyrometer-helper.html). Skip it and you only lose pyrometer sessions. Pressures, the monitor, corner balance and checklists all still work.
- **BLE TPMS sensors, one per corner**: **Zeepin / TPMSII**, **DJTPMS** or **Tesla-style** BLE sensors. You can mix brands. These give hot and cold pressures and feed the background monitor.
- **Posca PC-3M paint markers**: the color system that ties sensors to corners is built around a 14-marker kit. Optional, but it's what keeps rotations painless.
- **ProForm wireless corner weight scales (67644, pads read VS800W17)**: only for live corner balancing. Weights from any other scale can be typed in. See [Which scales work](#which-scales-work).

## Before anything: Bluetooth and permissions

Every device the app talks to (the PyroTC gun, the TPMS sensors and the ProForm pads) is **Bluetooth Low Energy**. Nothing gets paired in Android's Bluetooth settings. The app finds each device itself. Turn Bluetooth on and grant what Android asks for on first launch:

- **Nearby devices** (Android 12+). This is the one that matters: it covers scanning and connecting to every BLE device. The scan is declared *never for location*, so the app doesn't use your location to find sensors. Android 11 and older have no "Nearby devices" and need **Location** on for BLE scanning instead.
- **Location** (optional). Used only for the **AMBIENT** weather lookup and the **⌖ NEAREST** track fill. It reads your last-known location, never live GPS. Deny it and you type the ambient temp and track name yourself.
- **Notifications** (Android 13+). The background monitor runs as a foreground service with a status-bar notification. Deny this and MON can't post it.
- **Battery optimization**: set the app to **Unrestricted** (Settings → Apps → Trackday Pyrometer Helper → Battery) so Android doesn't kill the monitor halfway through a paddock day.

Once a permission is permanently denied, Android won't let the app ask again. The "permission denied" messages link straight to the app's system settings page so you can flip it back. If a device won't show up later, check here before blaming the hardware (see [Troubleshooting](#troubleshooting)).

## Car profiles

Everything is scoped to a car. The **CAR** dropdown at the top switches profiles, and each keeps its **own** corner weights, turn calibration, static camber, tire targets, alignment sheets and tire-temp sessions.

- **New car** adds a profile (it starts as "Car N"; rename it).
- **Rename** and **Delete** are in the same dropdown. **Reset** wipes one car's data and keeps the profile.

Set your car up once and you can forget the dropdown, unless you run more than one car. Then switching is one tap and nothing bleeds between them.

## The main screen

![Tires tab home](/assets/images/pyrometer-helper-manual/tires-home.png){:.img-md}
*The TIRES tab: session log grouped by track and day, static camber at the bottom.*

The header has four buttons: **TPMS** (sensor setup), **MON** (background monitor), **⇣** (CSV export of everything) and **⚙** (settings). **TIRES** and **BALANCE** switch between pyrometer work and corner weighting. A small **● MON** lights while the monitor is running.

## The PyroTC handheld

![Tire temp entry with pyrometer sync](/assets/images/trackday-pyrometer-helper/tiretemp-reading.jpg){:.img-md}
*The gun holds all twelve readings and streams them to the app over BLE.*

The pyrometer only drives tire-temp sessions. The rest of the app runs without it.

The [PyroTC gun](/car/tech/2026/06/18/trackday-pyrometer-helper.html) works on its own. It holds all twelve readings (four corners × OUT / MID / IN) and hands them to the phone when you sync. It reads in **°F**, and the battery glyph turns green with a bolt while charging.

- **SELECT screen**: four corner tiles (LF / RF / LR / RR), each showing how many of its three readings are filled (`0/3` to `3/3`, amber while partial, green when full). Tap a corner to open it.
- **RECORD screen**: the live probe temperature big in the middle, the three **O / M / I** slots above, and a ring of buttons:
  - **RECORD** puts the live temp in the next empty slot (O → M → I) with one short beep. **Two quick beeps** mean no valid reading (probe fault) or the tire's already full.
  - **Tap a filled slot** to clear that one reading. **CLEAR** wipes all three for the tire.
  - **BACK** returns to SELECT.
  - **WAKE** *(optional)* fires a 10-second 125 kHz burst. Hold the gun's coil at the valve stem to wake a Tesla-style sensor. Zeepin and DJTPMS sensors wake by rolling the car, so most people never touch it.

Take temps the second the car comes in. They fade fast. Record OUT → MID → IN on each corner, then hit **SYNC FROM PYROMETER** in the app and all twelve cells fill.

## First-time setup: TPMS colors

Everything pressure-related hangs off one idea: **paint each valve stem a color** (the app's 14 colors match the Posca PC-3M kit: red, orange, yellow, lime, green, teal, blue, purple, orchid, pink, white, black, brown, gray) and teach the app two things:

1. **SENSORS**: which color is which sensor. Tap **⇣ SCAN**, roll the car a few feet so the sensors wake, then tap a color chip and its sensor in the **DISCOVERED** list. Once per sensor, ever. The brand is detected when you bind.
2. **WHEELS**: which color is on each corner right now. Tap a corner, pick a color. You can also tap a sensor row and choose its corner.

![TPMS setup screen](/assets/images/pyrometer-helper-manual/tpms-setup.png){:.img-md}
*Wheel map on top, tagged sensor library below. Brands can be mixed.*

Two-tone stems (my spare is half red, half white) use **SPLIT**: pick two colors and the app builds a "Red/White" label with a split swatch.

**These sensors only broadcast while the wheels are rolling or just stopped.** If SCAN finds nothing, roll the car a few feet and scan again.

**When you rotate tires, WHEELS is the only screen you touch.** Re-point the colors to their new corners, or save layouts as named **SETS** and load one with a tap. Settings also has a guided **Rotate tire set**. Every other feature looks up corner → color → sensor when it needs it, so a rotation carries through everywhere.

## Tire inventory and heat cycles

Settings → **Tire inventory** (with an **ADD ON TPMS ›** shortcut to the sensor screen). Each physical tire is its own record with a heat-cycle count and corner history.

![Tire inventory](/assets/images/pyrometer-helper-manual/tire-inventory.png){:.img-md}
*ADD SET creates a numbered set in one tap and binds your current corner sensors to it.*

- **ADD SET**: type a base name, pick a compound and count, and "sm7.5 #1…#4" are created, each bound to the sensor on its corner, so cycles count straight away. **ADD** makes a single tire. **EDIT** changes a tire's name or compound.
- **Heat cycles log themselves** after a session: **SYNC HOT** counts one, and the background monitor can detect them too (switch that on in Settings). Both automatic paths count at most one cycle per 10 minutes. **+CYCLE** is never limited, so tap it N times to back-fill N known cycles.
- The corner is recorded with every cycle, so a tire's history reads like `LF×4 RF×2`.
- **RETIRE** keeps the history and frees the sensor. **UNRETIRE** brings a tire back (give it a sensor again). **DELETE** removes it. Everything destructive asks first.

An amber **"no sensor"** warning means the automatic paths can't reach that tire. Only **+CYCLE** logs to it until you give it a sensor.

## Recording a tire-temp session

Tap **＋ NEW** on the TIRES tab. The new session copies the last one (tire, unit, location, toggles), numbers itself within the day and, if your inventory tires are bound to sensors, names the tire set.

![Expanded session card](/assets/images/pyrometer-helper-manual/session-card.png){:.img-md}
*Each corner block shows which physical tire is on it (sm7.5 #1, #2…), looked up live through the sensor.*

**DATA TO LOG** picks which columns a session keeps (TEMPS, COLD psi, HOT psi, BLEED), so a quick temps-only session doesn't nag for pressures. My usual flow:

1. **AMBIENT ⇣ GET** pulls the local temperature (Open-Meteo) so the app can check the tires are really cold.
2. **⌖ NEAREST** fills the track from a built-in list of about 1,900 circuits. It works with no signal, which matters in most paddocks, and falls back to OpenStreetMap when you're online.
3. **SYNC COLD PSI** grabs every corner's TPMS reading.
4. Run the session.
5. **SYNC FROM PYROMETER**: record OUT/MID/IN on the gun, hit sync, all twelve cells fill.
6. **SYNC HOT PSI**: hot pressures land per corner, and a heat cycle is logged on each tire that reported.

The tire selector near the bottom of the card picks the **set**, not a corner: one name ("sm7.5") for the session. ＋NEW fills it from whatever set is mounted.

Set a **HOT TARGET** for that set once and the app works out the rest: the bleed ("bleed 1.5 → 32 psi") and a predicted **COLD START** pressure from your own logged cold-to-hot rise. It's ambient-aware, so a cold morning's +6 psi doesn't skew a hot afternoon's prediction. Until there's history it assumes about 3 psi and refines as you log.

The **RECOMMENDATIONS** section reads the temp spread per tire. Inside vs outside (the camber gradient) drives camber advice, center vs edges drives pressure advice. **STATIC CAMBER** per corner sits at the bottom of the card. Flag a corner **MAXED** when you're out of adjustment and the advice stops asking for more.

## Background pressure monitor (MON)

![TPMS monitor](/assets/images/pyrometer-helper-manual/mon-live.png){:.img-md}
*Live corner cards with the wheel-map color tags; logged runs below.*

**⤓ START BACKGROUND MONITOR** runs a foreground service that logs every corner's pressure and temperature all day, even with the app closed. It samples about every 15 seconds, sooner on a real pressure change. I start it in the paddock while the tires are cold and stop it (**● MONITORING, TAP TO STOP**, or Stop in the notification) at the end of the day.

- Tap a **live wheel** → **CHART ›** for that corner's pressure and temperature chart. Tap a **logged run** for all four corners. Charts have a real elapsed-time axis with min and max marked.
- Each run exports to **CSV** from the LOGGED RUNS list.
- With heat-cycle detection on, a corner that climbs past its baseline and falls back off its peak counts one cycle on the tire there.

The notification shows psi/°F per corner and how long ago each was heard. It's a logger, with no alarms. It's off by default because it costs battery.

## Corner balance

The **BALANCE** tab is for setting cross weight on coilovers. You give it four corner weights, typed in or streamed from ProForm pads, and it tells you which perches to turn and by how much.

### Reading the screen

![Balance tab, manual entry](/assets/images/pyrometer-helper-manual/balance-manual.jpg){:.img-md}
*MANUAL entry. The amber dots and dashed line mark the RF+LR diagonal. Each corner shows its share of the total.*

- **SCALES ›** opens pad setup (below). The **lb / kg** switch converts the numbers already entered; it doesn't just relabel them.
- **MANUAL / LIVE SCALES** picks where the weights come from.
- The **car pad** is laid out like the car seen from above, front at the top. Type a weight into each corner. The two corners with amber dots, **right front** and **left rear**, are the cross-weight diagonal.
- Leave a corner blank and the app won't guess. It waits for all four before it shows a number.

### How the numbers work

![Cross weight, splits and recommendation](/assets/images/pyrometer-helper-manual/balance-recommend.jpg){:.img-md}
*The same car scrolled down: 44.83% cross on 2,904 lb, and what to do about it.*

- **CROSS WEIGHT** is (RF + LR) ÷ total. The target is **50.00%**. Under it the readout turns blue, over it turns amber, and the line below shows how far off you are.
- **FRONT / REAR** and **LEFT / RIGHT** are the static splits. Perches barely move these (ballast and the car's layout set them), so they're for reference.
- **RF+LR** and **LF+RR** are the two diagonal totals. When they match, cross is 50%.
- **RECOMMENDATION** turns the error into a job. With RF+LR at 1,302 lb on a 2,904 lb car, half the car is 1,452 lb, so it says **move 150 lb onto the RF+LR diagonal**. Raising one perch loads that corner and its diagonal partner and unloads the other two, so you can either **RAISE RF or LR** (preferred, it keeps thread engaged) or **LOWER LF or RR**. Both have the same effect on cross. The per-corner figure (75 lb here) is the 150 split across the diagonal's two corners.

### Turning pounds into perch turns

![Turn estimate](/assets/images/pyrometer-helper-manual/balance-turns.jpg){:.img-md}
*With 36 lb per turn entered, 150 lb becomes about 4.2 turns on one perch.*

Every car moves a different amount per turn, so the app has to learn yours once:

1. Open **TURN ESTIMATE**.
2. Turn one perch exactly one full turn, re-weigh, and see how much **RF+LR** changed.
3. Enter that number (lb or kg of cross per turn).

From then on the recommendation shows **turns on one perch**, and half that if you split the change (raise one corner, lower its diagonal partner). Each car keeps its own calibration. **RESET** clears the four weights and the calibration for that car, after asking.

### Dialed in

![Dialed in](/assets/images/pyrometer-helper-manual/balance-dialed.jpg){:.img-md}
*Within a quarter percent of 50 the card goes green and says no perch change is needed.*

Within **±0.25%** of 50 the readout goes green, the card reads **● DIALED IN**, and it reminds you to check ride heights, since chasing cross can move them.

Weigh in race trim: driver (or ballast) in the seat, fuel set, hot pressures, ride heights where you want them, and the car rolled and settled. Re-weigh after every perch change. It takes a few rounds.

### Which scales work

Live weights work with one scale: the **ProForm wireless corner weight scale set, part 67644**. The pads report as model **VS800W17**. It's four separate pads with no cables between them and no control box the app needs; the phone talks to each pad on its own.

Any other scale (Longacre, Intercomp, a borrowed set at the shop) works through **MANUAL**: read the four numbers off its display and type them in. All the math, the recommendation and the turn estimate are the same either way. Only the live streaming and CAPTURE are ProForm-only.

### How the pads talk to the phone

The ProForm pads don't hold a Bluetooth connection open. They **broadcast**: each pad keeps putting its raw load-cell reading into its Bluetooth advertisement, and any phone in range can listen. The app never pairs with them and four pads don't fight over one connection.

They don't broadcast until they're woken, though. Out of the box a pad sits asleep and only announces its name. To wake it the app connects for a moment, sends a short wake command, and disconnects. From then on the pad streams its reading. The app wakes every mapped pad about 3 seconds after you open the scales, and **⚡ WAKE** does it again whenever one drops off.

What the app does with the broadcasts:

1. **Raw counts, not pounds.** Each pad sends a raw count from its load cell. The app turns that into weight with `(count − zero) ÷ counts per lb`, so each pad needs a calibration (counts per lb) and a zero.
2. **Calibration belongs to the pad.** It's stored against the pad's own Bluetooth address, not the corner, so you can move pads between corners and they keep their calibration.
3. **Zero is per session.** The app doesn't trust yesterday's zero. Tap **◉ ZERO ALL** with the car off the pads each time you weigh; until a pad is zeroed its corner stays blank.
4. **Smoothing.** It keeps the last 15 readings from each pad, throws out the high and low ones and averages the middle five, so the numbers sit still instead of flickering.
5. **Stale pads go blank.** If a pad hasn't been heard for 6 seconds its corner clears instead of showing an old number, and the **n/4 live** counter drops. CAPTURE stays disabled until all four are live, so you can't save three fresh corners and one stale one.

For anyone writing their own client, here's the layout the app uses:

| Item | Value |
|------|-------|
| Service (wake) | `0xFFF0` |
| Wake command | write `4F 4E 4E 43 00 54 6E` to the writable characteristic under `0xFFF0`, then disconnect |
| Live weight | manufacturer data, company ID `0x3231`, bytes 5–7: signed 24-bit little-endian raw count |
| Typical scale | about 1,030–1,100 counts per lb (my four pads: 1039 to 1096) |

### Scale pads over Bluetooth

**SCALES ›** opens pad setup. The pads sleep to save battery, so they show **asleep** until woken. The **LOG** at the bottom shows the wake handshake and each pad's address, so you can see what's connecting and what isn't.

![Scales setup screen](/assets/images/pyrometer-helper-manual/scales-setup.png){:.img-md}
*Four pad cells, ◉ ZERO ALL / ⚡ WAKE, and the live Bluetooth log. "asleep" means a pad is heard but not woken yet.*

**MAP PADS**: **▶ AUTO-STEP** walks you FL → FR → RR → RL and binds whichever pad's reading jumps when you stand on it. Or tap a corner on a pad to assign it by hand. The map stays until you change it.

![Map pads](/assets/images/pyrometer-helper-manual/scales-map.png){:.img-md}
*Each corner bound to a pad. AUTO-STEP does it by having you stand on one pad at a time.*

**CALIBRATE** each pad once against a known weight: **TARE** it empty, put the weight on, type the pounds, **SET**. Each pad stores its own slope (they differ), and **RESET ALL CALS** starts over.

![Calibrate pads](/assets/images/pyrometer-helper-manual/scales-cal.png){:.img-md}
*One point per pad sets the slope. My four pads read 1039 to 1096 counts per lb.*

**◉ ZERO ALL** with the car off the pads, then roll it on. Back on BALANCE, **LIVE SCALES** streams all four with an **n/4 live** counter. **⇣ CAPTURE** (enabled once all four are reading) saves the weights into the car and drops back to MANUAL, so the numbers hold while you turn perches.

![Live scales](/assets/images/pyrometer-helper-manual/live-scales.png){:.img-md}
*LIVE SCALES with ◉ ZERO, ⇣ CAPTURE, ⚡ WAKE and the live count. Blank corners need map, calibrate and zero first.*

My loop: zero, roll on, LIVE SCALES, CAPTURE, turn the perch the card asks for, roll off and back on, repeat until it's green.

## Wheel alignment

Settings → **Wheel alignment** keeps dated string-alignment sheets per car. Enter the string measurements at each wheel plus wheelbase and wheel diameters, and it gives toe per wheel (degrees and inches), total front and rear toe, thrust angle and centerline. Camber syncs with the TIRES tab.

## Packing checklists

Settings → **Packing checklists**. A checklist is a **reusable template**, not a to-do you burn once. Build one, or start from a preset (**Day Drive**, **Tow**, **Camp**), and check items off as you load up.

![Packing checklist](/assets/images/pyrometer-helper-manual/checklist.png){:.img-md}
*Tabs switch lists; tap a row to check it, ✕ to remove it.*

- **↺ UNCHECK ALL** clears every checkmark so the same list is ready for the next event.
- Add, rename (✎) or remove items and whole lists. Deleting a list asks first.
- **↗ SHARE** sends the list as plain text to Keep or any notes app. That's one-way; checking happens in the app.
- Lists ride along in the JSON backup.

## Settings and backup

![Settings](/assets/images/pyrometer-helper-manual/settings.png){:.img-md}
*App-wide items on top; per-car tire targets below.*

- **Theme**: Daylight (default, made for direct sun), Dark, or follow the system.
- **Tire inventory**, **Wheel alignment**, **Rotate tire set** and **Packing checklists** open from here.
- **Exports**: **⇣** in the header writes everything to CSV (one row per tire per session, every car: pressures, bleed, temps, ambient, camber, notes). Monitor runs export separately. Both go out through the share sheet to email, Drive or Sheets.
- **Backup**: one JSON file with every car, scale calibration, TPMS set, tire and checklist. Export before a phone swap; restore replaces everything. Monitor logs aren't included, so export those runs to CSV if you want them.
- **Tire targets**: per-car thresholds for the recommendations, **CAMBER TARGET LOW / HIGH** (the inside-hot gradient band in °F) and the **PRESSURE BAND (±)**. Defaults are a 10–22°F gradient and a ±8°F center band. **RESET TO DEFAULTS** puts them back.

## Troubleshooting

- **SCAN finds nothing.** Is Bluetooth on? Is **Nearby devices** granted (Android 12+), or **Location** on for Android 11 and older? TPMS sensors sleep: roll the car a few feet and scan again. For the gun, make sure it's on and close.
- **"PyroTC not found."** The gun powers off between sessions. Switch it on, wait for its screen, then sync.
- **"Characteristic not found, update firmware?"** The app expects newer PyroTC firmware than what's on the gun. Reflash it ([firmware here](https://github.com/MrBlahhhh/PyroTC)).
- **A permission is stuck off.** After "don't ask again" the app can't re-prompt. The denial message links to its settings page; flip it there.
- **The monitor dies mid-day.** Set the app **Unrestricted** in Android's battery settings.
- **AMBIENT or NEAREST says "no location fix."** Both need Location and a recent fix. Open Maps once, or type the ambient temp and track yourself.
- **The pads stay asleep.** Tap **⚡ WAKE** and watch the LOG. A pad that never shows up needs fresh batteries or to be closer to the phone.

Questions or bugs: DM [@mattryan6729](https://www.instagram.com/mattryan6729/) on Instagram, and include the version from the bottom of ⚙ Settings.
