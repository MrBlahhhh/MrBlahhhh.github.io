---
title: "Making aluminum brake air shields for the E82 and E88 135i"
date: 2026-07-26 00:00:00 -0400
categories: car tech
tags: [bmw, 135i, e82, e88, brake-cooling, air-shields, deflectors, aluminum, sendcutsend, cults3d, track]
cover: /assets/images/135i-front-brake-air-shields/deflector-raw.jpg
lightbox: true
excerpt: "I used a printed mockup to bend flat 5052 aluminum around the front hub. Here’s what needed trimming under 17-inch wheels."
article_header:
  type: overlay
  theme: dark
  background_color: "#1f1f1f"
  background_image:
    gradient: "linear-gradient(rgba(0, 0, 0, .45), rgba(0, 0, 0, .65))"
    src: /assets/images/135i-front-brake-air-shields/deflector-raw.jpg
---

A duct can get air to the hub and still let it escape into the wheel. I replaced the factory front dust shields on my 135i with aluminum deflectors that wrap around the inboard face of the rotor.
{: #what-they-are}

<!--more-->

These are the sheet metal parts from my [front and rear brake cooling project](/car/tech/2026/11/23/135i-brake-cooling-ducts.html). I offer the [shield CAD files separately](#where-to-buy).

![Bent aluminum brake air deflector](/assets/images/135i-front-brake-air-shields/deflector-raw.jpg){:.img-md}
*Finished aluminum shield — flat blank from SendCutSend, bent by hand.*

## Design

I modeled the shield over a **3D scan of the hub and upright**, leaving room for the caliper and suspension travel.

![Deflector modeled at the hub against the 3D scan](/assets/images/135i-front-brake-air-shields/cad-deflector-hub.jpg){:.img-lg}
*Shield (gray) over the scanned hub (tan) — boxed around the back of the rotor with the caliper cleared to the side.*

![Deflector positioned inside the wheel](/assets/images/135i-front-brake-air-shields/cad-deflector-inwheel.jpg){:.img-lg}
*From inside the wheel — shrouds the inboard face so air stays on the rotor.*

## Material and fab

I used **0.080″ 5052 H32 aluminum** and made the shields in three steps.

1. Cut **flat** at [SendCutSend](https://sendcutsend.com/)
2. **Bend by hand** to the finished shape
3. Trim as needed for your wheel package

At this thickness the metal holds its shape next to the rotor but still has some give at full lock.

The red print did two jobs. I checked the fit on the car first, then bent the aluminum around the mockup.

![3D-printed red deflector used for fitment and as a bend helper](/assets/images/135i-front-brake-air-shields/deflector-red.jpg){:.img-md}
*Printed red part — mockup and bend helper, not the final car part.*

## Fitment notes

- Replaces the **factory front dust shields** on the E82 / E88 135i hub
- Some trimming is expected — these are fab parts, not bolt-on stamped OEM
- **Wheel clearance:** tight under **17×10**; better under **18×10**. On the 17s I ended up removing the **top and bottom front edge flaps**

## What's in the download

The download contains two STEP files and three STL files.

| File | Use |
|------|-----|
| `pass-brake-shield.step` / `brake-backing-sheild.step` | Driver / passenger STEP for laser / waterjet |
| `passdeflector.stl` / `driverdeflector.stl` | Printed mockups (~147 × 325 × 342 mm) |
| `unbent-sheild.stl` | Flat blank reference (~2 × 325 × 374 mm) |

## Where to buy

**[e82 135i front brake air shields on Cults3D — $25](https://cults3d.com/en/3d-model/tool/e82-135i-front-brake-air-shields)**

Related printed ducts (same cooling system):

| Part | Cults3D |
|------|---------|
| Front control-arm duct | [View](https://cults3d.com/en/3d-model/various/e82-bmw-front-control-arm-brake-cooling-duct) |
| Rear brake ducts | [View](https://cults3d.com/en/3d-model/various/e82-rear-brake-ducts) |

## Fine print

- **Track use only**
- **No warranty** — sheet metal next to hot brakes; inspect after every event
