---
title: "Ten years of airbox revisions on my R53 MINIs"
date: 2026-07-11 00:00:00 -0400
last_modified_at: 2026-12-30 08:00:00 -0500
categories: car tech
tags: [3d-printing, fusion-360, mini, r53, r52, airbox, intake, cowl, cfd, cults3d]
cover: /assets/images/r53-airbox/installed-engine-bay.jpg
lightbox: true
excerpt: "The fourth version clips to the stock lower box, clears both master-cylinder layouts and feeds a dry cone through a larger snorkel."
article_header:
  type: overlay
  theme: dark
  background_color: "#1f1f1f"
  background_image:
    gradient: "linear-gradient(rgba(0, 0, 0, .45), rgba(0, 0, 0, .65))"
    src: /assets/images/r53-airbox/installed-engine-bay.jpg
---

Both of my R53 track cars had broken snorkel mounts. Ten years and several printed airboxes later, I have an intake that stays attached and lets me hear the supercharger.

<!--more-->

[Skip to the print settings](#how-to-print-it), see [the cowl scoops](#cowl-scoop) or [order finished parts](/car/tech/2026/07/12/r53-airbox-printed-parts-for-sale.html).

My airbox takes a JCW-style dry cone with a **3.5″ inlet**. I left out the JCW rear noise port and the factory paper element.

I posted the early logs and tune changes on NAM when I moved to a 64 mm throttle body and enabled the factory overboost code.

I also [compared the printed intake with the factory one]({% post_url 2026-11-15-r53-intake-factory-vs-printed-cfd %}) to see where each one loses pressure.

## The factory snorkel problem

The original tabs popped loose at the radiator shroud, even on young cars. The replacement needed a better anchor.

I also wanted to remove the factory resonator. It narrows the air path to quiet the intake, and I like hearing the blower on track.

I enlarged the tube and made the front section snap into the core support. With the original clip tabs out of the way, there’s room to open up the inlet further.

## Early black prototype

I printed the black prototype in **ASA**, fitted a blue dry cone and glued the rear port on separately. The box worked, but connecting the snorkel was still a fight.

![Early black airbox — held over the engine bay](/assets/images/r53-airbox/early-black-held.jpg){:.img-md}
*First-generation black ASA box with a JCW-style cone filter — MINI rocker cover visible behind.*

![Early black airbox — filter side](/assets/images/r53-airbox/early-black-filter.jpg){:.img-md}
*Same era — circular outlet port and a side mounting tab. Lots of room left on the table.*

![Early black airbox installed with red intake tube](/assets/images/r53-airbox/early-black-installed.jpg){:.img-md}
*Installed in the bay with an early red intake tube routed to the airbox.*

## Current airbox — v4

The current design is **`jcw_airbox_v4`** in Fusion 360, printed in **red ASA-CF**. It takes a **3.5" ID cone filter** — I run an [Injen X-1021-BB](https://injen.com/i-30497685-injen-technology-supernano-web-dry-air-filter) (3.50" flange, 6" base, ~6.875" media height). Any filter with a 3.5" ID flange, ~5" base, and ~4" top works.

![Fusion 360 — jcw_airbox_v4](/assets/images/r53-airbox/airbox-cad-v4.png){:.img-lg}
*v4 in CAD — open rear, snap tabs on the lower factory airbox section, no rear noise port.*

![Red airbox shell](/assets/images/r53-airbox/airbox-shell-red.jpg){:.img-md}
*Printed shell — outlet tube and mounting tabs modeled in.*

![Red airbox with JCW-style filter installed](/assets/images/r53-airbox/airbox-with-filter.jpg){:.img-md}
*Filter clamped in — same JCW-style dry cone the box was designed around.*

![Airbox interior — filter flange and mounting tabs](/assets/images/r53-airbox/airbox-interior.jpg){:.img-md}
*Interior bowl and filter flange — no factory silencing baffles.*

![Filter diameter check — 3.5 inch ID](/assets/images/r53-airbox/filter-diameter.jpg){:.img-md}
*3.5" ID flange opening — tape measure sanity check before committing filament.*

v3 tapered the rear to clear cars with the plastic partition around the master cylinder and added rear tabs that hook the lower factory airbox section. **v4** opens the rear completely and keeps those snap tabs — fits both partitioned and non-partitioned cars.

## Cold-air snorkel

I printed the snorkel in red ASA-CF as three tube sections and a shroud cap. The front snaps into the core support. The back uses the factory rubber accordion boot at the airbox.

![Fusion 360 — r53-grill-air-snout](/assets/images/r53-airbox/snorkel-cad.png){:.img-lg}
*Snorkel shroud in CAD — wide mouth, no factory NVH box.*

![Fusion 360 — cold air intake tube sections](/assets/images/r53-airbox/intake-tube-cad.png){:.img-lg}
*Tube split into printable sections — airbox side, middle, and shroud-side joints.*

![Snorkel front — snapped into core support](/assets/images/r53-airbox/snorkel-core-support.jpg){:.img-md}
*Front shroud seated in the radiator core-support cutout — no more popped clips.*

![Snorkel front mount — top view](/assets/images/r53-airbox/snorkel-front-mount.jpg){:.img-md}
*Wide oval inlet behind the shroud gasket — room to open the hole further.*

![Snorkel snap-on at airbox](/assets/images/r53-airbox/snorkel-airbox-snap.jpg){:.img-md}
*Front shroud flange at the airbox mouth — positive retention instead of hoping the OEM tabs hold.*

![Snorkel tube connected to rubber boot](/assets/images/r53-airbox/snorkel-tube-connected.jpg){:.img-md}
*Red tube mated to the factory rubber accordion boot at the airbox.*

Can be run with the **OEM shroud cap** if you want to keep the factory look at the grille opening.

## Installed

Both cars now run the red v4 box and matching snorkel. The new intake path is larger and straighter, and I can hear the difference from the driver’s seat.

![Installed — full engine bay overview](/assets/images/r53-airbox/installed-engine-bay.jpg){:.img-lg}
*Red airbox, red snorkel, JCW intercooler cover — the whole intake path in one shot.*

![Snorkel routing through the engine bay](/assets/images/r53-airbox/snorkel-installed-routing.jpg){:.img-md}
*Tube routed from the core support back to the airbox — no resonator box in the way.*

Listen through the helmet mic on this lap at **VIR North**.

<div>{%- include extensions/youtube.html id='XqJysvKZr80' -%}</div>

## Cowl scoop

The open rear on v4 can pull air from the cowl, through the vent at the base of the windscreen. I designed a printed scoop to replace the factory grille there, in two versions.

**On my car as it is now, most of the airbox's air comes in that way.** With the factory grille on and the back of the airbox open, the simulation gives about 198 g/s through the cowl and 68 g/s through the snorkel at 70 mph. [See it in 3D on my R53 aero page]({% post_url 2026-12-26-r53-aero %}#in-3d).

> **I took the scoop comparison down.** Those runs used a model with the wrong engine bay. I haven't rerun the scoops, so I can't tell you yet whether either one flows more than the factory grille.

![Full-length scoop facing the windscreen](/assets/images/r53-cowl-scoop/scoop-windscreen-part.jpg){:.img-md}
*Facing the windscreen, so rain and bugs don't hit it head on. The parked wiper arm clears it by 10 mm in the model.*

![Full-length scoop facing the bonnet](/assets/images/r53-cowl-scoop/scoop-bonnet-part.jpg){:.img-md}
*Facing the bonnet, with six struts holding the front edge.*

Each scoop prints in one piece on an H2S: about 11 hours and 245 g of ASA for the windscreen one, 12.5 hours and 270 g for the bonnet one. Hooks hold one edge and four screw clamps hold the other.

**[Get both R53 cowl scoops on Cults3D](https://cults3d.com/en/3d-model/tool/r53-mini-cooper-s-cowl-scoop-both-versions-forward-and-rear-facing) for $25 total.** The download includes the bonnet-facing and windscreen-facing designs, the clamps and the fitting notes.

I haven’t fitted either scoop to the car yet. I still need to check the clamp grip, the full wiper sweep and the clearance when I open the bonnet.

**Want to compare two intakes on your R53?** [R53 Logger Flasher]({% post_url 2026-08-18-r53-logger-august-update %}#log-it) records intake temperature, air mass and boost together. Compare runs at the same RPM and load. [Check your cable]({% post_url 2026-08-18-r53-logger-august-update %}#hardware) or [see both R53 Android apps and prices](#more-r53).

## How to print it

| Setting | Notes |
|---------|-------|
| **Material** | I used **ASA** for the black prototype and **ASA-CF** for the red parts. I reserve PETG for the cooler snorkel. |
| **Airbox** | Add manual supports around the filter lip on v3/v4 |
| **Snorkel** | Print with supports — four STLs (shroud, cold-air side, airbox side, cap) |
| **Filter** | 3.5" ID dry cone — Injen X-1021-BB or equivalent |

## Download the STLs

| Part | Cults3D | Price |
|------|---------|-------|
| **R53 airbox** (v3 + v4 + early prototype) | [R53 airbox](https://cults3d.com/en/3d-model/various/r53-airbox) | **$50** |
| **Cold-air intake tube / snorkel** | [R53 cold air intake tube](https://cults3d.com/en/3d-model/various/r53-cold-air-intake-tube) | **$40** |
| **Cowl scoops** (both directions, left-hand-drive R53) | [R53 cowl scoop set](https://cults3d.com/en/3d-model/tool/r53-mini-cooper-s-cowl-scoop-both-versions-forward-and-rear-facing) | **$25** |

The airbox and snorkel fit **R53 Mini** and **R52 Cooper S**. The airbox download includes the original rear-port prototype (`jcw_airbox_v1old`), v3, v4, rear port, and battery support bracket STLs.
