---
title: "Ten years of airbox revisions on my R53 MINIs"
date: 2026-07-11 00:00:00 -0400
last_modified_at: 2026-12-28 18:30:00 -0500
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

[Skip to the print settings](#how-to-print-it), see [the new cowl scoop in 3D](#cowl-scoop) or [order finished parts](/car/tech/2026/07/12/r53-airbox-printed-parts-for-sale.html).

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

> **These simulations are being redone.** I found a mistake in how I modeled the R53's engine bay, so I'm fixing it and running them again. Don't rely on the airflow and pressure numbers in this section until then.

The open rear on v4 can pull air from the cowl, through the vent at the base of the windscreen. I designed a printed scoop to replace the factory grille there, in two versions, and simulated the whole intake at 70 mph with enough airflow for 240 whp: front grilles, radiator, my snorkel, the airbox and the cone filter.

**The scoops and the factory grille flow about the same. Opening the back of the airbox to the cowl is what matters.** Close the rear port and the pressure lost on the way to the engine goes from about 1.5 kPa to 8.27 ± 0.23 kPa.

**The simulation covers all the air hitting the car:** over it, under it, round the sides and through the grilles. The 3D view opens with all of it showing, coloured by where it ends up. Untick a colour to hide it, or pick **Only air into the ports** to follow just the air that reaches the airbox. Hidden air is still in the simulation.

<div class="cowl-view" style="position:relative;height:min(85svh,850px);min-height:720px;margin:1rem 0;border-radius:12px;overflow:hidden;background:#06090d"><iframe src="/r53-cowl-3d/?v=flow33-r53-2" title="Airflow around the R53 and into the intake in 3D" loading="lazy" allowfullscreen style="position:absolute;inset:0;width:100%;height:100%;border:0"></iframe></div>

My airbox and snorkel are on the driver’s side. The passenger cowl is sealed off from the engine bay. I solved the driver’s half with a symmetry boundary down the middle. Whole car reflects the paths over the roof, around the sides and under the car so you can see the exterior flow on both sides. Those copies don’t add to the airflow figures. The intake paths, pressure and reverse flow stay on the driver’s side.

*I drag to orbit and pinch or scroll to zoom. **Reverse flow** shows air moving toward the nose. I use **Pressure & intake** for a cutaway and the pressure map. I assume 269 g/s at the engine and 954 CFM through the radiator. I use the flow readings below to compare the openings because some paths end early. [Open the viewer full screen](/r53-cowl-3d/)*

| In the cowl | Pressure lost by the engine side of the airbox | Air through the cowl | Air through the snorkel |
|---|---:|---:|---:|
| **Scoop facing the bonnet** | **1.36 ± 0.11 kPa** | 188 g/s | 82 g/s |
| **Scoop facing the windscreen** | **1.44 ± 0.05 kPa** | 181 g/s | 88 g/s |
| Factory grille | 1.46 ± 0.06 kPa | 178 g/s | 91 g/s |
| Flush cover with one rounded slot | 1.47 ± 0.06 kPa | 178 g/s | 90 g/s |
| Factory grille, 3 in round rear port | 2.26 ± 0.06 kPa | 148 g/s | 120 g/s |
| Factory grille, rear port closed | 8.27 ± 0.23 kPa | none | 269 g/s |

**The size of the rear port matters more than the cover.** A 3 in round port costs about 0.8 kPa against my 152 x 106 mm one, because the air has to squeeze through at about 27 m/s instead of 9. It's still 6 kPa better than a closed box. The flush cover has one 36 x 200 mm slot with its edge rolled down like a velocity stack. It ties the factory grille with nothing sticking up. These two runs aren't in the 3D view.

With the rear port open, about two thirds of the air comes through the cowl and a third through the snorkel. The snorkel sits right behind the grille, where 70 mph of air pushes into it. When one way in flows a bit less, the other makes up for it, so changing the cover barely moves the total.

**Want to compare two intakes on your R53?** [R53 Logger Flasher]({% post_url 2026-08-18-r53-logger-august-update %}#log-it) records intake temperature, air mass and boost together. Compare runs at the same RPM and load. [Check your cable]({% post_url 2026-08-18-r53-logger-august-update %}#hardware) or [see both R53 Android apps and prices](#more-r53).

An earlier version of this section said the scoops were worth 0.3 to 0.5 hp. That test pulled all the air through the cowl and left the snorkel out. With the snorkel in, the difference between the scoops and the grille is about as big as the wobble in the simulation.

Direction is a tie as well. Most of the air clears the bonnet and goes up the windscreen. The layer closest to the car rolls back when it reaches the glass and circles over the vent, so there isn't much for a forward-facing mouth to ram. Pick by looks. The windscreen-facing one doesn't take rain and bugs head on.

![The whole intake with the car cut away](/assets/images/r53-cowl-scoop/whole-intake.jpg){:.img-lg}
*This picture shows only the air that ends up in the airbox. The rest of the air around the car is in the simulation too, just hidden here. The car is cut away, with the windscreen-facing scoop fitted. Yellow air comes in through the cowl, orange through the snorkel, and they meet in the airbox.*

![Air over the bonnet, the windscreen and the roof, cut in line with the vent](/assets/images/r53-cowl-scoop/nose-to-roof.jpg){:.img-lg}
*A slice through the air in line with the vent, with the full-length scoop facing the windscreen. The lines start on an even grid ahead of the car. Only the yellow ones go into the airbox through the cowl. Blue goes over the roof.*

![Full-length scoop facing the windscreen](/assets/images/r53-cowl-scoop/scoop-windscreen.jpg){:.img-md}
*Facing the windscreen. The parked wiper arm clears it by 10 mm in the model.*

![Full-length scoop facing the bonnet](/assets/images/r53-cowl-scoop/scoop-bonnet.jpg){:.img-md}
*Facing the bonnet, with six struts holding the front edge.*

Each scoop prints in one piece on an H2S: about 11 hours and 245 g of ASA for the windscreen one, 12.5 hours and 270 g for the bonnet one. Hooks hold one edge and four screw clamps hold the other.

**[Get both R53 cowl scoops on Cults3D](https://cults3d.com/en/3d-model/tool/r53-mini-cooper-s-cowl-scoop-both-versions-forward-and-rear-facing) for $25 total.** The download includes the bonnet-facing and windscreen-facing designs, the clamps and the fitting notes.

I haven’t fitted either scoop to the car yet. I still need to check the clamp grip, the full wiper sweep and the clearance when I open the bonnet.

The space under the vent, the filter's resistance and the airflow through the radiator are my estimates. They're the same in all six runs, so the comparison holds up better than the exact numbers.

### How the simulation is set up

All six runs use the same setup. Only the part in the cowl or the rear port changes.

| Setting | What I used |
|---|---|
| Software | OpenFOAM v2412, steady flow |
| Turbulence model | k-omega SST with wall functions |
| Car | Driver’s half with centerline symmetry |
| Speed | 70 mph (31.3 m/s), air density 1.20 kg/m³ |
| Road and wheels | The road moves at 70 mph and the wheels turn at road speed |
| Tunnel | 23.7 m long, 6.4 m tall and 6.4 m from the middle of the car to the side wall, with 7.5 m of it ahead of the nose |
| Incoming air | 0.5% turbulence |
| Engine airflow | 269 g/s, enough for 240 whp |
| Radiator | 0.45 m³/s through the modeled half |
| Filter | 500 Pa across the cone at that airflow |
| Mesh | 3.1 to 3.5 million cells per run |
| Cell size | 10 to 20 mm on the body, 5 mm on the cowl, 2.5 mm in the airbox, the snorkel and around the scoop, 1.25 mm on the scoop |
| Layers of thin cells on the surface | 3 on the body, 4 on the cowl |
| Accuracy | Second order for air speed, first order for turbulence |
| Length of each run | 6,000 iterations |
| Numbers in the table above | Average of iterations 1,000 to 6,000. The ± is the spread over those iterations |

*Car body in the 3D view: [Mini Cooper S MK1 2001-2008](https://sketchfab.com/3d-models/mini-cooper-s-mk1-2001-2008-63ca99a0ca064af0a5d2298997875f1d) by szymonpasterczyk, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), simplified for the simulation.*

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
