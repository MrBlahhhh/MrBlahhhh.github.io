---
title: "Inside my R53 K-line and CAN bridge"
date: 2026-08-27 08:00:00 -0400
last_modified_at: 2026-12-12 10:40:00 -0500
categories: car tech
tags: [mini, r53, esp32, esp32-s3, xiao, can-bus, k-line, obd2, l9637d, sn65hvd230, ems2000, datalogger, shift-light, wiring, pcb, kicad, jlcpcb]
cover: /assets/images/r53-kline-bridge/board-pictorial.png
lightbox: true
excerpt: "One board streams ECU and CAN data to my phone and runs the shift light on its own. Here’s the wiring, the PCB and what I tested on the car."
article_header:
  type: overlay
  theme: dark
  background_color: "#1f1f1f"
  background_image:
    gradient: "linear-gradient(rgba(0, 0, 0, .45), rgba(0, 0, 0, .65))"
    src: /assets/images/r53-kline-bridge/board-pictorial.png
---

<!--more-->

<style>
  .article__header--overlay .hero__content > .main{display:block;padding-block:20px}
  .article__header--overlay .hero__content > .main::after,.article__header--overlay .hero .overlay__excerpt{display:none}
  .article__header--overlay .hero .article__header{margin-top:10px}
  .revf-sheet{background:#fff;padding:8px;border-radius:8px;display:block;width:100%;height:auto}
  .revf-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(260px,100%),1fr));gap:14px;margin:14px 0 20px}
  .revf-grid figure{margin:0}
  .revf-grid figcaption{font-size:.88rem;opacity:.85;margin-top:6px}
</style>

{% include board-film.html id="rev-f"
   src="/assets/images/r53-kline-bridge/r53-kline-can-bridge-rev-f-1080p.mp4"
   poster="/assets/images/r53-kline-bridge/r53-kline-can-bridge-rev-f-poster.jpg"
   label="R53 K-line and CAN bridge Rev F layer and assembly animation"
   caption="Rev F has four layers and 74 parts. On the back, follow CAN H and L in cyan and the K-line in orange." %}

My [R53 shift light](/car/tech/2026/07/11/r53-esp32-shift-light.html) started as eight LEDs and an RPM reading. The board in the footwell now collects engine, chassis and wideband data and sends it to my phone over one Bluetooth link.

> **Current hardware & firmware.** The animation and section below cover **Rev F** (onboard `ESP32-S3-WROOM-1U-N16R8`) and **Bridge 395**, flashed from the [R53 web flasher](https://mrblahhhh.github.io/flasher/#r53). The XIAO carrier diagrams further down stay as the original build log. For app pricing, supported ECUs and beta features, see the [R53 Logger – Flasher guide](/car/tech/2026/08/18/r53-logger-august-update.html).

Here’s what runs on the board.

- **Reads the ECU over K-line.** The R53's Siemens EMS2000 speaks DS2, and the board negotiates the fast 62500-baud session itself at key-on. It ships raw block payloads over BLE, so the phone does the decoding. Bridge **395** also supports releasing and resuming K-line on demand so an external diagnostic tool can use pin 7 while CAN stays active, plus an opt-in idle scanner.
- **Listens to the CAN bus.** RPM, throttle, coolant and road speed off the car's own bus, plus AEMnet lambda from the wideband gauge spliced onto the same pair.
- **Reads the chassis modules.** Instrument cluster and the other body modules, on the second K-line, at the 9600 they insist on.
- **Drives the shift light and dash screens.** Same eight WS2812Bs as before, plus wired USB-C and up to two Bluetooth [dash screens](/car/tech/2026/11/17/r53-bridge-dash-screen.html) alongside the phone connection.

The bridge timestamps the ECU blocks, CAN channels and lambda together so the phone can log a single row for each sample.

[R53 Logger – Flasher](/car/tech/2026/08/18/r53-logger-august-update.html) handles logging, analysis and flashing on the phone, and firmware updates live on the [R53 web flasher](https://mrblahhhh.github.io/flasher/#r53).

## Rev F: onboard ESP32-S3, layout and schematics

Rev C and D carried a plug-in XIAO, an MP1584 buck module and a microSD breakout soldered by hand. **Rev F** replaces those daughterboards with a single **64 × 60 mm, four-layer, 74-part board** with everything placed on top except the two screw terminals. USB-C, the shift-light header (`J2`) and the six-way car harness (`J1`) sit along one edge so the case only needs openings on one wall. Logs stream straight to the phone (no microSD on Rev F).

| Block | Parts | Notes |
|---|---|---|
| Input | `F1` 1 A fuse, `D2` `SMCJ33CA`, `D1` `SS210` | Load-dump clamp ahead of reverse-battery blocking |
| 5 V buck | `U1` `TPS54360`, `L1` 33 µH, `D9` `SS210` | 60 V / 3.5 A buck (500 kHz); feeds the board and USB-C screen power (`D3` `SS210`) |
| USB / car power OR | `U7`/`U8` `LM66100` | Ideal-diode OR: car buck has priority; USB powers the board on the bench |
| 3.3 V rail | `U2` `TLV75533` | 500 mA LDO for MCU and CAN |
| MCU | `U3` `ESP32-S3-WROOM-1U-N16R8` | 16 MB flash, 8 MB octal PSRAM, U.FL external antenna, `SW1` reset, `SW2` boot |
| CAN | `U5` `TCAN3414`, `D6` `PESD1CAN` | Listen-only on `J1` pins 5–6; open termination jumper `SJ1` |
| K-line | `Q1`–`Q3` (`2N7002`/`MMBT3904`), `U6` `LM393`, `D7`, `D8` `SMAJ33A` | Discrete 62,500-baud front end with ~20 mA sink limit and battery-tracking receive threshold |

<div class="revf-grid">
  <figure><a href="/assets/images/r53-kline-bridge/rev-f/assembly-front.png"><img class="revf-sheet" src="/assets/images/r53-kline-bridge/rev-f/assembly-front.png" alt="Rev F top assembly drawing showing ESP32-S3-WROOM-1U, TPS54360 buck, discrete K-line, TCAN3414 CAN and bottom-edge USB-C and screw terminals" loading="lazy"></a><figcaption>Rev F top assembly (64 × 60 mm, 74 parts).</figcaption></figure>
  <figure><a href="/assets/images/r53-kline-bridge/rev-f/copper-front.png"><img class="revf-sheet" src="/assets/images/r53-kline-bridge/rev-f/copper-front.png" alt="Rev F front copper routing" loading="lazy"></a><figcaption>Front copper.</figcaption></figure>
  <figure><a href="/assets/images/r53-kline-bridge/rev-f/copper-back.png"><img class="revf-sheet" src="/assets/images/r53-kline-bridge/rev-f/copper-back.png" alt="Rev F back copper routing" loading="lazy"></a><figcaption>Back copper.</figcaption></figure>
</div>

### Rev F schematics

Click any sheet to open the full vector SVG.

<div class="revf-grid">
  <figure><a href="/assets/images/r53-kline-bridge/rev-f/r53-kline-can-bridge.svg"><img class="revf-sheet" src="/assets/images/r53-kline-bridge/rev-f/r53-kline-can-bridge.svg" alt="Rev F top-level schematic sheet hierarchy" loading="lazy"></a><figcaption>Top-level sheet hierarchy</figcaption></figure>
  <figure><a href="/assets/images/r53-kline-bridge/rev-f/r53-kline-can-bridge-Power.svg"><img class="revf-sheet" src="/assets/images/r53-kline-bridge/rev-f/r53-kline-can-bridge-Power.svg" alt="Rev F power schematic: fuse, TVS, TPS54360 5V buck, LM66100 OR and TLV75533 3.3V LDO" loading="lazy"></a><figcaption>Power (input protection, TPS54360, LM66100 OR, 3.3 V)</figcaption></figure>
  <figure><a href="/assets/images/r53-kline-bridge/rev-f/r53-kline-can-bridge-MCU.svg"><img class="revf-sheet" src="/assets/images/r53-kline-bridge/rev-f/r53-kline-can-bridge-MCU.svg" alt="Rev F MCU schematic: ESP32-S3-WROOM-1U, reset, boot, battery sense and status LED" loading="lazy"></a><figcaption>MCU (ESP32-S3-WROOM-1U-N16R8)</figcaption></figure>
  <figure><a href="/assets/images/r53-kline-bridge/rev-f/r53-kline-can-bridge-USB.svg"><img class="revf-sheet" src="/assets/images/r53-kline-bridge/rev-f/r53-kline-can-bridge-USB.svg" alt="Rev F USB-C schematic with USBLC6 ESD protection and VBUS screen feed" loading="lazy"></a><figcaption>USB-C and ESD protection</figcaption></figure>
  <figure><a href="/assets/images/r53-kline-bridge/rev-f/r53-kline-can-bridge-CAN.svg"><img class="revf-sheet" src="/assets/images/r53-kline-bridge/rev-f/r53-kline-can-bridge-CAN.svg" alt="Rev F CAN schematic: TCAN3414 transceiver, PESD1CAN clamp and open termination jumper" loading="lazy"></a><figcaption>CAN (TCAN3414 + PESD1CAN)</figcaption></figure>
  <figure><a href="/assets/images/r53-kline-bridge/rev-f/r53-kline-can-bridge-K-line.svg"><img class="revf-sheet" src="/assets/images/r53-kline-bridge/rev-f/r53-kline-can-bridge-K-line.svg" alt="Rev F discrete K-line schematic: 2N7002 TX, MMBT3904 current limit, LM393 comparator and SMAJ33A clamp" loading="lazy"></a><figcaption>K-line (discrete 62.5 kbaud transceiver)</figcaption></figure>
  <figure><a href="/assets/images/r53-kline-bridge/rev-f/r53-kline-can-bridge-shift-light.svg"><img class="revf-sheet" src="/assets/images/r53-kline-bridge/rev-f/r53-kline-can-bridge-shift-light.svg" alt="Rev F shift light output header schematic" loading="lazy"></a><figcaption>Shift light output</figcaption></figure>
  <figure><a href="/assets/images/r53-kline-bridge/rev-f/r53-kline-can-bridge-test-points.svg"><img class="revf-sheet" src="/assets/images/r53-kline-bridge/rev-f/r53-kline-can-bridge-test-points.svg" alt="Rev F test points schematic" loading="lazy"></a><figcaption>Test points</figcaption></figure>
</div>

---

## Earlier build: the XIAO carrier (original wiring and Rev C notes)

![Pictorial wiring diagram: CAN transceiver, XIAO ESP32-S3, L9637D front end and the OBD2 plug, every wire in its own colour](/assets/images/r53-kline-bridge/board-pictorial.png){: loading="lazy" decoding="async" width="5352" height="2552" style="height:auto" }

Every net gets a colour of its own, and the six car-side wires carry the actual colours of the OBD2 pigtail. Where two wires cross, the one on top is drawn with a bridge — a bridge is never a join.

The car sits on the *right* on purpose. The L9637D's car-side pins (6 K, 7 VS) are on its right-hand side and its micro-side pins (1 RX, 3 VCC, 4 TX) on its left, so this is the only arrangement where no wire has to cross the chip.

## The board is a XIAO, not the Waveshare

I moved from the Waveshare ESP32-S3-Zero to the Seeed **XIAO ESP32-S3**. The pin labels and memory configuration changed.

On the S3-Zero the silkscreen number *is* the GPIO number. On the XIAO it is not: `D3` is GPIO4 and `D8` is GPIO7. Flash the old firmware to a XIAO unchanged and the WS2812B data line comes out on GPIO4 — which is `D3`, the pin this wiring gives to the CAN transceiver's `TXD`. The LED strip ends up driving the transceiver's input, and the symptom is a CAN bus that appears dead.

The build config changes too. The Waveshare part is an ESP32-S3FH4R2 with 4 MB flash and 2 MB *quad* PSRAM, which is why `platformio.ini` forced a generic DevKitC with `qio_qspi`. The XIAO is an ESP32-S3R8: 8 MB flash, 8 MB *octal* PSRAM. Those overrides are actively wrong for it — and there is a real board definition, `board = seeed_xiao_esp32s3`, so the whole override block gets deleted rather than re-tuned.

## CAN comes from OBD2 pins 6 and 14

This surprises people: the R53 does not carry the powertrain bus to the OBD2 socket from the factory. So this is not a tap. The pair is being *run* to the connector and landed on pin 6 (CAN H) and pin 14 (CAN L), which makes the socket the single service point for CAN, 12 V and ground.

![Board-level block diagram: the car, the L9637D front end, the SN65HVD230 module and the XIAO](/assets/images/r53-kline-bridge/board-block-diagram.png){: loading="lazy" decoding="async" width="3004" height="2002" style="height:auto" }

Transceiver is the usual blue-terminal **SN65HVD230** breakout off the XIAO's `3V3` pad. Two things about it:

- **Take its 120 Ω terminator off.** With the AEM gauge on the same pair the bus already has the car's two ends terminated. Key off, CANH–CANL should read about 60 Ω; 40 Ω means a third terminator is still in circuit.
- **`TXD` and `RXD` go straight across, not crossed.** On the module `TXD` is an input the micro drives and `RXD` is an output. Swapping them is the classic reason a freshly built CAN node hears nothing.

The ESP32 stays in `TWAI_MODE_LISTEN_ONLY`, so it never ACKs and cannot disturb the bus whatever else is going on.

## The K-line front end

![K-line schematic: OBD2 pin 16 through the TVS and 1 k pull-up to the K net, into L9637D pin 6, with the divider back to the XIAO](/assets/images/r53-kline-bridge/kline-schematic.png){: loading="lazy" decoding="async" width="3112" height="1904" style="height:auto" }

K-line is a single bidirectional wire idling at battery voltage, so it needs a real transceiver rather than a transistor and hope. This uses an ST **L9637D** on a PA0002 SOIC-8 → DIP-8 adapter, which is convenient because DIP pin N is SOIC pin N.

Around it:

- **1 kΩ 1 W** from the 12 V rail to the K net — the pull-up that idles the bus high. One watt, not a quarter; it sits across 12 V whenever the line is pulled low.
- **1.5KE27A TVS** from the 12 V rail to ground, clamping whatever the car throws at it.
- **4.7 kΩ** from 5 V to the L9637D's TX pin, which is open-drain.
- **10 k / 20 k divider** on the way back, because the L9637D's RX output swings to 5 V and the ESP32 wants 3.3 V.
- **100 nF** sat right at pin 3.

The one requirement that drove the transceiver choice: **62500 baud**. That is the programming-session rate, and a bridge that cannot hold it is not worth building — it would log fine and then be useless for anything else. It holds it on the car, with a single 1 kΩ pull-up, and that rate is what the whole logging and backup story below depends on.

## The OBD2 pigtail, and reading it properly

The harness is a J1962 male plug on a 16-way flying-lead pigtail. Six wires used, ten cut back.

![OBD2 connector face with all sixteen pins drawn in their wire colours](/assets/images/r53-kline-bridge/obd2-pin-colours.png){: loading="lazy" decoding="async" width="2734" height="1364" style="height:auto" }

| Pin | Colour | Signal |
|---:|---|---|
| 4 | Orange | chassis ground |
| 5 | Light blue | signal ground |
| 6 | Green | CAN H |
| 7 | Black | K-line |
| 14 | Green / White | CAN L |
| 16 | Red | +12 V permanent live |

Those are the colours on the card that came with this particular pigtail. **J1962 standardises the pin functions and never the wire colours**, so the card is the vendor's claim about their own product, and it cannot tell you whether *your* cable was actually assembled to it.

Two minutes with a meter is worth it on exactly two of them:

- **Pins 6 and 14.** Swapping CAN H and CAN L damages nothing, but it leaves the node deaf — which looks identical to a dead bus, so you would spend an hour debugging the wrong thing.
- **Pin 16.** For the opposite reason: it is permanent battery, not switched, and it is not fused.

Bond both grounds to the board. Pin 4 and pin 5 are joined in the car anyway, and it gives the 12 V side a lower-impedance return.

While you are at it: cut the ten unused leads back to *different* lengths and heat-shrink each individually. A bundle of bare ends all cut to the same length is a short waiting to find the chassis.

## Two orientations will destroy something

Everything else in the BOM fits either way round. These two do not.

**The 1.5KE27A is unidirectional.** Its silver band is the cathode, and that band goes to **+12 V**. Fitted the other way round it conducts on the first key-on and becomes a dead short across the battery. (The `CA` suffix is the bidirectional variant — this is not that part.)

**The L9637D has a pin 1.** It is marked by the dot in the corner of the package, with the notch at the same end. Get it backwards and 12 V lands on the wrong pins.

Resistors and the ceramic cap have no polarity at all, so those are free.

## Where it stands — it is on the car

I built and flashed the prototype and tested it in the footwell, with all four jobs running together.

### 8.5 Hz, and the phone is not in the loop

The phone went from **3.5 to 8.5 complete rows per second**. Two changes made the difference.

1. **I moved polling onto the board.** At key-on the bridge probes the ECU and negotiates a 62,500-baud session. The phone sends the block list once. Previously a phone round trip took 60 ms out of each 142 ms exchange.
2. **I shortened the loop delay from 20 ms to 1 ms.** Each subsystem already managed its own timing.

The bridge saves the block list in flash. After a power interruption it can negotiate a new session and resume polling on its own.

### One stream, not three

For fueling analysis I need lambda, load and RPM in the same row. The bridge combines the wideband reading, CAN channels and ECU blocks before sending them to the phone.

### It reads the whole ECU now

Two things that used to need the cable now work over Bluetooth:

- **Chassis number from the instrument cluster**, so the app knows which car it is plugged into and applies that car's wideband calibration, AFR targets and alarms without being told.
- **A full 512 KB ECU backup.** Around seven minutes over the air, and the image is byte-for-byte identical to one read over the cable — verified by reading the same ECU both ways and comparing.

On this build I could back up the calibration without bringing a laptop into the footwell. I kept ECU writes on the cable because a dropped connection during a flash is much harder to recover from than a gap in a log.

### Both K-lines

The R53 puts the ECU on one K-line and the body and chassis modules on a second. They come out of the OBD2 connector as two separate pins, 7 and 8, so a board landed on pin 7 talks to the engine and hears nothing else on the car.

Linking the two pins is the whole of it. That is what a K+DCAN cable does internally, and it is the reason one of those talks to every module rather than just the engine. The bridge has a single transceiver, so it gets the same link out at the input terminal: pin 7 and pin 8 twisted together and screwed into one position on the block. No firmware change, no second transceiver, nothing to fit.

It is deliberately not a jumper on the PCB. There it would cost a terminal position and a net, and it would have to be assembled right to work at all. At the screw clamp it is a screwdriver, and backing it off puts the two lines back to independent if I ever want that.

With the link in, the instrument cluster answers. That is where the chassis number comes from, and it is the prerequisite for coding modules over Bluetooth rather than over a cable.

### One porting note worth repeating

The optional ADS1115 sat on GPIO7 and GPIO8 — which on the XIAO become CAN RXD and the pins reserved for the K-line UART. The I²C bring-up is lazy, so nothing happens until the phone asks for ADS1115 mode; at that moment `Wire.begin(7, 8)` would seize the CAN receive line. Moving it to `D4`/`D5` costs nothing and removes a fault that would have been miserable to find.

## It is a real board now

I transferred the protoboard circuit to a **90 × 64 mm, four-layer PCB**.

![3D render of the carrier board](/assets/images/r53-kline-bridge/pcb-3d.png){: loading="lazy" decoding="async" width="1768" height="1768" style="height:auto" }

The XIAO drops into the two sockets in the middle. The car harness screws into the green block along the bottom, and the 5 V module stands in its own three-way socket top left.

Fifteen test points, all **plated through-holes**, differing only in size:

| | count | drill | nets |
|---|---:|---|---|
| **Signal** | 6 | 0.7 mm | `VBAT_F`, `K_LINE`, `KL_RX`, `CANH`, `CANL`, `LED_DOUT` |
| **Rail tap** | 9 | 1.0 mm | 2 × 3V3, 1 × EXT_3V3, 4 × ground, 2 × 5 V |

I originally used surface pads for signals and drilled points for the power rails. I switched to through-holes throughout so every point takes a probe hook or a soldered wire.

I also moved one of the three `+3V3` taps to `EXT_3V3`. The XIAO’s regulator supplies the first rail. The AMS1117 supplies the external rail for accessories.

![Top view, routed](/assets/images/r53-kline-bridge/pcb-top.png){: loading="lazy" decoding="async" width="1768" height="1768" style="height:auto" }

All surface-mount parts are on top. I chose SOIC-8, SOT-353, SOT-223, SOT-23, 0805, 1206, 1210, SMA and SMC packages so I could reflow the board on a hotplate.

I left the through-hole components off the assembly BOM. I hand-solder the two XIAO sockets, screw terminal, microSD socket, spare and shift-light headers, and the 5 V module socket.

### The schematic

Four sheets. The netlist is written in Python and the KiCad files are build outputs — `python gen/build_board.py` places, routes, stitches the planes and tidies the silkscreen from nothing.

![Harness and rails](/assets/images/r53-kline-bridge/sch-power.png){: loading="lazy" decoding="async" width="2620" height="1853" style="height:auto" }

Fuse, then clamp, then module, in that order. Pin 16 is permanent live and the car does not fuse it, so the polyfuse is there to stop the OBD2 wire becoming the fusible link no matter what the TVS decides to do.

![K-line front end](/assets/images/r53-kline-bridge/sch-kline.png){: loading="lazy" decoding="async" width="1853" height="1310" style="height:auto" }

Note the two 1 kΩ pull-up positions in parallel. The second is not fitted. If 62500 baud will not frame cleanly the fix is a stiffer pull-up, and 500 Ω should cost a soldering iron rather than a board respin.

![CAN](/assets/images/r53-kline-bridge/sch-can.png){: loading="lazy" decoding="async" width="1853" height="1310" style="height:auto" }

![XIAO sockets and shift light](/assets/images/r53-kline-bridge/sch-mcu.png){: loading="lazy" decoding="async" width="1853" height="1310" style="height:auto" }

### It is 12 V automotive, which is not the same as 12 V

Two things were missing and both are the kind that only bite once.

**Reverse polarity.** The harness lands on a screw terminal. Red and black are one slip apart, in a footwell, probably in the dark — and the only thing between that and the switching module was a polyfuse, which is a thermal device that takes *seconds*. There is now an SS34 Schottky between the fuse and the clamp, so reverse voltage never reaches the TVS and a backwards harness is simply an open circuit rather than a short. It costs 0.4 V against four volts of headroom.

**The CAN pair had no clamp at all.** CANH and CANL leave the box and run the length of the car. One PESD1CAN — two TVS sharing a middle ground pin — covers both lines in a single SOT-23.

One thing I have left as a known limitation rather than pretend away: the module needs 8 V in, and cranking pulls a tired battery below that. The board will reset on every start. Not damage, but you lose the log across exactly the moment you might want it, and fixing it properly means a buck-boost rather than a buck.

### Six spare pins did not fit three ideas, so one of them moved onto the board

The original plan was an expansion header carrying the six XIAO pins the board does not use, and three things to eventually hang off it. The arithmetic never worked:

| | bus | pins |
|---|---|---:|
| microSD | SPI | 4 |
| GPS | UART | 2 |
| 9-axis IMU | I²C | 2 |
| | **wanted** | **8** |
| | **available** | **6** |

An SD card and a UART GPS cannot coexist on six pins. Rather than leave that as a decision for later, **the microSD won and is now on the board** — a 1×6 socket that takes the standard Amazon breakout directly, in the pin order printed on the module: `3V3 / CS / MOSI / CLK / MISO / GND`. It takes the SPI bus, and what is left over is the I²C pair, on a smaller spare header.

So the header is now six ways of `5V / 3V3 / GND / GND / D4 / D5` — both rails and the I²C pair, which is an IMU, or an I²C GPS, or both sharing the bus.

The **AMS1117-3.3 is now fitted**, not a footprint. The XIAO's own regulator is already carrying the ESP32-S3 and the CAN transceiver, and a card mid-write on top of a WiFi burst is asking too much of it, so the card gets its own 3.3 V from the 5 V rail.

That regulator is the one part on this board whose heat is a decision rather than a rounding error. It is linear, dropping 1.7 V, so every milliamp the card draws becomes heat in a SOT-223:

| sustained | dissipated | rise |
|---|---|---|
| 100 mA | 0.17 W | ~23 °F |
| **200 mA** | **0.35 W** | **~47 °F** — a card in SPI mode |
| 500 mA | 0.85 W | ~117 °F — too hot in a car |

Roughly 300 mA of headroom, which is fine for a card and not fine for a card plus something hungry. Anything added later goes on its own regulator, or takes 5 V and makes its own.

### The socket footprint was guessed, then built backwards

J5 started as a stock `PinSocket_1x06` — which is exactly the mistake the 5 V module footprint made earlier in this project and was supposed to have taught me not to repeat. A stock socket footprint describes the socket. The thing that occupies the space is the module standing in it, and nothing checked whether that module actually fit.

I guessed 15 × 15 mm. A photo of the real part, ruler included, said otherwise:

![The microSD breakout, measured](/assets/images/r53-kline-bridge/pcb-sd-clearance.png){: loading="lazy" decoding="async" width="1800" height="1200" style="height:auto" }

18 × 18 mm PCB, 20 mm across including the folded-steel card-slot shell. Building the footprint against that number instead of the guess, I turned the module to face *inward*, over the board, reasoning that facing outward it would hang most of its length off the 10 mm of clear board past J5. Facing inward it collided with four other parts the moment the real size replaced the guess — but the collision was the second problem, not the first. The first is that a microSD slot facing into the board interior is not reachable. You cannot remove a card you cannot get a finger on.

The fix was to face it outward, the way J5 was placed to begin with, and let it overhang the board edge — on purpose. The enclosure gets a cutout above it, so the card comes out without opening the case:

![The module as placed, overhanging the edge on purpose](/assets/images/r53-kline-bridge/pcb-3d.png){: loading="lazy" decoding="async" width="1768" height="1768" style="height:auto" }

Ten millimetres of unsupported PCB, held only by the six-pin header. That reads as a defect in isolation and is a requirement in context — it is the reason J5 sits this close to the board edge at all. The lesson is not "measure the part," although that's true too. It's that a fix which makes the geometry work can still be backwards, if the reason the geometry was wrong in the first place was that something has to be reachable by a human hand.

### Two things the tooling caught that I would have missed

**The TVS is drawn as a Zener.** KiCad has no unidirectional-TVS symbol, and `Device:D_TVS` is the bidirectional one — which reads identically either way round. This part does not: reversed, it is a forward diode across the battery and it conducts on the first key-on. Drawing it with a cathode means the polarity audit can check it, and it does.

**The 5 V module's footprint was wrong by the size of the component.** U1 is a socket, and a stock `PinSocket_1x03` footprint describes the socket — 3.6 × 8.7 mm. The thing that actually occupies that space is the module standing on it, 11.5 × 7.6. So DRC was happy to let five parts sit *underneath the module*, and said nothing, because it is a 3D clearance against a part that is not on the board. The footprint now carries the module's body as its courtyard, which turns "remember this" into a check the board makes every time it is rebuilt.

### Where the XIAO's dimensions came from

The socket row spacing is not in any spec table Seeed publish. It came out of **their own KiCad PCB file** for the part, opened with `pcbnew` and asked for its through-hole pads:

```
column x =  1.260   7 pads, 2.54 mm pitch   (pins 1-7)
column x = 16.500   7 pads, 2.54 mm pitch   (pins 8-14)

ROW SPACING = 15.240 mm, exactly 0.600"
```

The two further columns in that file, at x = −0.010 and x = 17.770, are the castellated half-holes on the board edges. A footprint built from those would be 2.5 mm too wide, and would look perfectly reasonable right up until the module would not go in.

The same file answered the antenna question. `ANT1` on a XIAO is a **U.FL connector**, not a PCB antenna — so the module radiates from a pigtail, copper underneath detunes nothing, and the ground plane stays whole under the CAN pair, which is where it is actually wanted.

### The assembly BOM was wrong in both directions

This one is worth the warning. The fab files were generated by a script forked from an earlier board, and that script carried a hardcoded list of parts to leave off — `{"C3", "C6", "C7"}`. Those are *reference designators*. On the earlier board they were aluminium electrolytics the assembler could not source. On this board C3 is the 5 V module's output bulk and C6 is the CAN transceiver's bypass.

Carried over unread, it silently dropped two capacitors that must be fitted. The boards would have arrived built, looking entirely correct.

It was also including three parts the design says to leave *off*: a second 1 kΩ that would have made the K-line pull-up 500 Ω, and two 62 Ω that would have put ~124 Ω across a CAN bus the car already terminates at both ends. That board would have come back measuring 40 Ω where the documentation says expect 60, and nothing would have looked wrong.

Both directions are now driven off the netlist note rather than a designator list, so it cannot rot the same way. The lesson generalises: **a hardcoded list of reference designators is a landmine in any file you fork.**

### Five failures that printed reassuring output

I found five more problems in an evening of pre-order checks. Every tool had reported success.

**A comment made every power rail thin.** The note explaining why the Power netclass is 0.60 mm was written *inside* the JSON template that generates the KiCad project file. That made the file unparseable, so KiCad silently reset the net settings to a single default class and routed every rail at 0.25 mm. Nothing failed, because narrow track is legal track. The only symptom was an ampacity note in my own audit, which for a while I read as a routing problem.

**Two rails had no netclass at all.** `VBAT_FUSED` — the far side of the reverse-polarity diode, carrying identical current to `VBAT_F` — and the new LDO output. A rail that gets renamed halfway through a schematic needs a glob, not a second entry someone has to remember to add.

**Three audit tables described a different board.** They reported seven absent rails as plane-fed, checked dissipation on two missing parts and listed the microSD socket as a spare header. The actual spare header was missing from the order. I now check all three tables against the generated netlist.

**Mounting holes 0.5 mm out of square.** The right-hand pair sat closer to the edge than the left, left over from an earlier outline. No copper was at risk — but anyone drilling a bracket from the pattern would have found out the hard way.

**Five pins vanished from the schematic.** A part number went into the wrong positional argument in `(mpn, note, nc, lcsc)`. That put a sentence into the no-connect list. Python iterated through it one character at a time. Every digit from 2 to 6 marked a microSD pin as disconnected.

ERC accepted those flags. The board netlist used a different field, so the Gerbers were correct. I only caught the error when I rendered the schematic and looked at it.

Each of these checks once returned a reassuring result without actually testing the condition I cared about. Now I check what the test examined as well as whether it passed.

Board files aren't public yet.
