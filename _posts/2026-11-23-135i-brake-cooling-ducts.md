---
title: "Cooling the front and rear brakes on my E82 135i"
date: 2026-11-23 00:00:00 -0500
last_modified_at: 2026-12-30 08:10:00 -0500
categories: car tech
tags: [3d-printing, bmw, 135i, e82, e88, e90, brake-cooling, brake-ducts, track, cults3d, cfd]
cover: /assets/images/135i-brake-ducts/front-duct-installed.jpg
lightbox: true
license: true
redirect_from:
  - /car/tech/2026/07/14/135i-brake-cooling-ducts.html
excerpt: "After the ceramic piston tips failed, I designed ducts around scans of my suspension. Explore the airflow in 3D and see how the parts fit."
article_header:
  type: overlay
  theme: dark
  background_color: "#1f1f1f"
  background_image:
    gradient: "linear-gradient(rgba(0, 0, 0, .45), rgba(0, 0, 0, .65))"
    src: /assets/images/135i-brake-ducts/front-duct-installed.jpg
---

<style>
.bd-viewer { position: relative; width: 100%; height: min(78vh, 720px); min-height: 460px; border-radius: 10px; overflow: hidden; background: #06090d; margin: 0 0 .6rem; }
.bd-viewer iframe { position: absolute; inset: 0; width: 100%; height: 100%; border: 0; }
.bd-cta { display: flex; flex-wrap: wrap; gap: .6rem; margin: 1rem 0 1.6rem; }
.bd-cta a { display: inline-block; padding: .55rem 1rem; border-radius: 6px; background: #1f6feb; color: #fff !important; font-weight: 600; text-decoration: none; }
.bd-cta a.alt { background: transparent; color: inherit !important; border: 1px solid currentColor; }
.bd-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 1rem; margin: 1rem 0 1.6rem; }
.bd-card { border: 1px solid rgba(127,127,127,.35); border-radius: 8px; padding: .9rem 1rem; }
.bd-card h3 { margin: 0 0 .3rem; font-size: 1.05rem; }
.bd-card .big { font-size: 1.6rem; font-weight: 700; line-height: 1.2; }
.bd-card p { margin: .3rem 0 0; font-size: .92rem; }
</style>

<div class="bd-viewer"><iframe src="/135i-brake-ducts-3d/" title="135i brake ducts in 3D" loading="eager" allowfullscreen></iframe></div>
*Drag to orbit and pinch or scroll to zoom. Switch between the front corner, rear corner and front arm duct to follow the air. [Open the full-screen viewer](/135i-brake-ducts-3d/).*

<!--more-->

I scanned my 135i, printed a duct for each axle and modeled the airflow. You can [order a finished set](#get-a-set) or print your own from the STL files.

<div class="bd-cta">
  <a href="#get-a-set">Get a set</a>
  <a class="alt" href="https://cults3d.com/en/3d-model/various/e82-bmw-front-control-arm-brake-cooling-duct">Front duct STL</a>
  <a class="alt" href="https://cults3d.com/en/3d-model/various/e82-rear-brake-ducts">Rear duct STL</a>
</div>

<div class="bd-cards">
  <div class="bd-card"><h3>Front control-arm duct</h3><div class="big">209 CFM</div><p>through the duct at 100 mph in clean air. Rides on the arm, so the outlet stays on the caliper through travel.</p></div>
  <div class="bd-card"><h3>Rear duct</h3><div class="big">225 CFM</div><p>through the duct at 100 mph in clean air. The rear gets no factory cooling at all, and this is the brake I used to cook.</p></div>
  <div class="bd-card"><h3>Front air shields</h3><div class="big">Aluminum</div><p>flat blanks you bend yourself; they keep the ducted air on the rotor instead of washing into the wheel well.</p></div>
</div>

## Why I built them

I never felt the brakes fade. The first real warning was hardware damage. After repeated overheating, the **ceramic piston tips broke up in both the front and rear calipers**.

The factory front bumper passages let air into the wheel wells without aiming it at the calipers. The rears have no dedicated cooling. I put one duct on the front control arm and one on the rear subframe so each outlet points toward the brake.

## Designed from a 3D scan

The tan mesh below comes from my **3D scan of the hub, arms and floor**. I used it to check clearances through the suspension travel.

![Front duct modeled against the 3D-scanned suspension](/assets/images/135i-brake-ducts/cad-scan-front.jpg){:.img-lg}
*The front duct (gray) drawn in place against the scan (tan), clearing the real arm and upright.*

![Rear duct modeled against the 3D-scanned rear end](/assets/images/135i-brake-ducts/cad-scan-rear.jpg){:.img-lg}
*The rear duct routed through the scanned subframe and floor. Every bend was checked against the real geometry before anything was printed.*

## The front duct

The front duct clamps to the lower control arm and puts a scoop out in the air ahead of the wheel. The body necks down and the outlet dumps straight onto the caliper.

Because it's on the arm, not the strut or the backing plate, it **moves with the suspension**, so the outlet stays on the caliper through the whole range of travel. A strap and the modeled-in saddle hold it on: no drilling into anything structural.

![Front duct mounted to the control arm, scoop facing forward](/assets/images/135i-brake-ducts/front-duct-scoop.jpg){:.img-md}
*Clamped to the control arm, mouth out in clean air ahead of the wheel.*

![Front duct outlet at the caliper, wheel installed](/assets/images/135i-brake-ducts/front-duct-caliper.jpg){:.img-md}
*The outlet tucked in behind the wheel, aimed at the caliper.*

![Front duct viewed from under the car](/assets/images/135i-brake-ducts/front-duct-installed.jpg){:.img-md}
*From underneath: the neck-down from mouth to outlet speeds the air up onto the caliper.*

## The rear duct

The rear duct takes air through a wide finned mouth under the floor and sweeps it round toward the brake, tucked in among the rear links. In the simulation [most of that air misses the caliper](#rear-aim). The mouth is a nod to the **Ford Mustang GTD**, which feeds its rear brakes the same way, scaled and reshaped to fit under the 135i.

![Rear duct finned inlet mouth under the floor](/assets/images/135i-brake-ducts/rear-duct-mouth.jpg){:.img-md}
*The finned mouth sits below the floor, ahead of the rear tire.*

![Rear duct mounted at the subframe, side profile](/assets/images/135i-brake-ducts/rear-duct-mounted.jpg){:.img-md}
*It picks up on the subframe hardware: no brackets to make.*

![Rear duct outlet beside the rear brake](/assets/images/135i-brake-ducts/rear-duct-outlet.jpg){:.img-md}
*The outlet nozzle at the rear brake.*

## Front air shields

A duct only helps if its air stays on the rotor. The **air shields** are aluminum plates that mount at the hub and keep the ducted air across the rotor face instead of letting it spill into the wheel well. They come as flat laser-cut blanks (I use [Send-Cut-Send](https://sendcutsend.com/)) that you bend to shape. I printed one first as a fit check and a bending former.

![Bent aluminum brake air shield](/assets/images/135i-brake-ducts/deflector-raw.jpg){:.img-md}
*The flat aluminum blank, bent by hand. The big radius clears the hub and the tab forms the air dam.*

![Air shield modeled at the hub against the 3D scan](/assets/images/135i-brake-ducts/cad-deflector-hub.jpg){:.img-lg}
*Drawn over the hub against the scan, boxed round the back of the rotor with the caliper cleared.*

More on them in the [air shields post](/car/tech/2026/07/26/135i-front-brake-air-shields.html).

## What the CFD shows

I simulated both ducts in clean air at **100 mph** with the suspension at ride height. In the [3D viewer](/135i-brake-ducts-3d/), choose a duct and tick “Only air through the duct” to isolate its flow.

| Duct | Air through it at 100 mph |
|------|---------------------------|
| **Front control-arm duct** | 209 CFM |
| **Rear duct** | 225 CFM |

The calculated flow at different sections inside each duct agrees within 1%. The full front corner view shows a separate **125 mph** run with the bumper duct, splitter, end plates, ramps, fender flares, arm duct, shield and brake in place.

### A new bumper duct aimed at the air shield
{: #bumper-duct }

My original bumper duct blew past the brake. I turned the outlet up and out so its air lands on the [air shield](/car/tech/2026/07/26/135i-front-brake-air-shields.html), which feeds the inside face of the rotor. I ran both on the car at **165 mph**.

| Average air speed next to the part | Original bumper duct | New bumper duct |
|------|--:|--:|
| **Air shield** | 23 mph | 89 mph |
| **Rotor** | 13 mph | 30 mph |
| **Caliper** | 13 mph | 17 mph |

[![Air speed on the front brake with the original and new bumper ducts](/assets/images/135i-brake-ducts/bumper-duct-v4.jpg)](/assets/images/135i-brake-ducts/bumper-duct-v4.jpg)

*Original on the left, new on the right. Yellow is fast air. The bumper duct is tan.*

The new duct carries about 710 CFM. **It helps the rotor a lot and the caliper only a little.** The control-arm duct behind it gets about 182 CFM at 165 mph. That's less than its clean-air figure at 100 mph, because the splitter and bumper are in front of it.

The original-duct run also had a canard on the bumper, and the new one didn't. That can shift the air a little, but not by this much. The rotor in the model is a solid disc that doesn't spin. This bumper duct isn't part of the sets below.

### Where the rear duct's air goes
{: #rear-aim }

I also ran the rear duct with the whole rear corner around it at 100 mph, then tried a new outlet aimed higher. I followed the air to the first part it came close to.

| At 100 mph | Current rear duct | Re-aimed outlet |
|------|--:|--:|
| Air through the duct | 204 CFM | 225 CFM |
| Reaches the **caliper** first | 5 CFM (2%) | 4 CFM (2%) |
| Reaches the **wheel** first | 90 CFM (44%) | 107 CFM (47%) |
| Reaches the **hub carrier or links** first | 94 CFM (46%) | 93 CFM (41%) |

**The new outlet flows 10% more air, but it doesn't put more on the caliper.** The aim still needs work.

This only shows where the air goes first, not how much heat it takes away. Parts of the rear suspension in the model are estimated, and so is how far the wheel moves up from where I scanned it.

## Fitment

- The front duct fits the **E82 / E88 135i** front lower control arm, which much of the E9X family shares.
- The rear duct fits the **E82** rear subframe.
- Both mount with straps and modeled-in saddles. **No drilling into anything structural.**
- Clears **17×10** and **18×10** wheels.
- Takes standard **3 in brake hose** if you want to feed the front mouth from a bumper inlet, or run it as a scoop.

## How they've worked out

On my car the pads and rotors have lasted longer, and the piston tips have held up since I fitted the ducts.

With this much air on them, the brakes can squeak on tracks without heavy braking zones, where the pads never get up to temperature. On a track with real braking zones that goes away.

![The 135i track car, #78, at a wet track weekend](/assets/images/135i-brake-ducts/track-78.jpg){:.img-lg}
*#78 out at a wet weekend.*

<div>{%- include extensions/youtube.html id='Nnp8NiAkXNw' -%}</div>
*#78 on track.*

## Get a set

### Printed and shipped

Printed to order on a **Bambu Lab H2S** and shipped to you, priced per pair (both sides of the axle):

| Set | ASA | PAHT-CF |
|-----|-----|---------|
| **Front pair** | **$100** | **$120** |
| **Rear pair** | **$150** | **$175** |
| **Full car** (front + rear) | **$250** | **$295** |

**ASA** is the standard UV-stable choice. **PAHT-CF** is the black, maximum heat resistance option. Shipping is billed at cost. Email [**ryan3ddesigns@gmail.com**](mailto:ryan3ddesigns@gmail.com?subject=135i%20brake%20ducts%20order) with the sets and material you want and your zip code, and you'll get a quote back.

### Print your own

| Part | Files |
|------|-------|
| **Front control-arm brake cooling duct** | [Cults3D](https://cults3d.com/en/3d-model/various/e82-bmw-front-control-arm-brake-cooling-duct) |
| **Rear brake ducts** | [Cults3D](https://cults3d.com/en/3d-model/various/e82-rear-brake-ducts) |
| **Front brake air shields** (flat aluminum blanks) | [Cults3D](https://cults3d.com/en/3d-model/tool/e82-135i-front-brake-air-shields) |

They live under the car in road grime, rotor heat and sun, so print them in a heat- and UV-tolerant material like ASA or PAHT-CF, not PLA. Dark colors hide brake dust.

![Both ducts fresh off the printer](/assets/images/135i-brake-ducts/printed-parts.jpg){:.img-lg}
*Off the plate: a finished front duct, and a rear duct with its supports still on.*

## The fine print

- **Track use only.**
- **No warranty.** It's a printed part under a moving car next to hot brakes. Check it and its straps at every event, like any other duct or heat shield.
