---
title: "Bonnet vents on my R53: about 5% more air through the radiator at 70 mph"
date: 2026-12-28 16:20:00 -0500
last_modified_at: 2026-12-29 21:38:00 -0500
categories: car tech
tags: [mini, r53, cooper-s, bonnet-vents, radiator, intercooler, cooling, aero, cfd, openfoam]
cover: /assets/images/r53-bonnet-vents/vents.jpg
lightbox: true
excerpt: "I simulated my R53 with and without a pair of louvered bonnet vents. At 70 mph about 120 g/s of air leaves through them, and the radiator gets about 5% more air. These are first results from a coarse grid."
---

<!--more-->

> **I took an earlier version of this post down.** It said the vents gave the intercooler 11% more air. The engine bay in that model was wrong: it was filled in above the radiator, so the radiator's air couldn't get to the vents. I've rebuilt the bay from a 3D scan and simulated the full width of the car again. These numbers replace the old ones.

I simulated my R53 at 70 mph with and without a pair of louvered vents beside the bonnet scoop. **They let about 5% more air through the radiator and 3% more through the intercooler.** [Turn the car round in 3D](#vents-3d) to see where the air goes.

These are first results from a coarse grid. I plan to run the final parts again in finer detail.

[![The two louvered vents beside the R53 bonnet scoop, and one of them from behind](/assets/images/r53-bonnet-vents/vents.jpg)](/assets/images/r53-bonnet-vents/vents.jpg)

*The vents are red. Each panel is 180 x 130 mm, with four slots that face the windscreen.*

| At 70 mph | No vents | With vents | Change |
|:--|--:|--:|--:|
| Air through the radiator (g/s) | 691 | 723 | **+5%** |
| Air through the intercooler (g/s) | 246 | 253 | **+3%** |
| Air out through the vents (g/s) | none | about 120 | |
| Airbox air from the cowl (g/s) | 198 | 197 | about the same |
| Airbox air from the snorkel (g/s) | 68 | 67 | about the same |

I'm not giving drag or downforce numbers yet. The differences were too small for this grid to settle.

## See it in 3D
{: #vents-3d }

<div style="position:relative;height:min(90svh,860px);min-height:680px;margin:1rem 0;border-radius:12px;overflow:hidden;background:#06090d"><iframe src="/r53-vents-3d/?v=3" title="Airflow through the R53 bonnet vents, intercooler and radiator in 3D" loading="lazy" allowfullscreen style="position:absolute;inset:0;width:100%;height:100%;border:0"></iframe></div>

*Switch between **No vents** and **With vents**, then try **Engine bay** to see through the bonnet. The light blue lines are the air that leaves through the vents. [Open it full screen](/r53-vents-3d/)*

## Where the vent air comes from

**About 60% of the air leaving the vents has been through the radiator, and about 40% through the intercooler.** The radiator blows into the front of the engine bay. Some of that air rises, and the vents sit right above it.

The bonnet beside the scoop is a good place to let it out. Air speeds up as it goes over the curve there, so the pressure on top is lower than in the bay.

[![Air speed through the bonnet and engine bay on both sides of the car, without and with the vents](/assets/images/r53-bonnet-vents/vent-flow.jpg)](/assets/images/r53-bonnet-vents/vent-flow.jpg)

*Slices 15 in from the middle of the car, with the front of the car on the left. The driver's side has my airbox under the vent. The tube of fast air there is inside the intake.*

The two sides carry about the same: 63 g/s on the driver's side and 57 on the passenger side. All eight slots blow outward overall, though a little air dips back in at the edges, more on the passenger side.

**Most of the air still goes out under the car.** The vents carry about a tenth of the radiator's air and a fifth of the intercooler's.

## What about the engine's intake?

The cowl at the base of the windscreen feeds my [airbox]({% post_url 2026-07-11-r53-track-airbox %}), so I didn't want bay air going straight back in. I followed 950 paths from the slots, and practically none went into the cowl. They went over the windscreen or around the sides. The airbox gets the same air as before.

That's for driving straight ahead with no wind. It doesn't rule out some warm air getting in when the car is stopped or in a side wind.

## How much to trust this

- **This is airflow, not temperature.** I didn't simulate heat, so I can't say how much cooler the engine runs or what it's worth in power.
- **The grid is coarse.** It's good enough to show where the air goes. A finer run could move these percentages.
- **The split between radiator and intercooler air is approximate.** I worked it out from one moment at the end of the run.
- **The cores are estimates.** I couldn't find figures for how much the R53's radiator and intercooler hold air back, so I used published ones for a truck's.
- **The engine bay is partly estimated.** It comes from a 3D scan of an R53, with a stock-size intercooler. The scan can't see everything under the bonnet.
- **It's one speed and one vent design.** I haven't tried other sizes or positions.
- **The ride height isn't matched yet.** My car is lowered, and I haven't checked the model against it.
- **I haven't fitted these to a car.** The bracing under the bonnet, clearance and rain all need checking before anyone cuts a hole.

## How the simulation is set up

Both cars are the same apart from the vents. They have a front plate, a front splitter, my airbox and snorkel, and the GP1 wing with its gurney. Don't compare these numbers with my older R53 posts, which used a different model.

| Setting | What I used |
|---|---|
| Software | OpenFOAM, steady flow |
| Turbulence model | k-omega SST |
| Car | Full width |
| Speed | 70 mph, air density 1.20 kg/m³ |
| Road and wheels | The road moves at 70 mph and the wheels turn |
| Bonnet scoop | Open |
| Engine airflow | 269 g/s |
| Mesh | 5.3 million cells without the vents, 5.7 million with them |
| Length of each run | 4,000 iterations, averaged over the last 2,000 |
