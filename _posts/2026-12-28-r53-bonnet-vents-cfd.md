---
title: "Bonnet vents on my R53: 11% more air through the intercooler at 70 mph"
date: 2026-12-28 16:20:00 -0500
last_modified_at: 2026-12-28 16:50:00 -0500
categories: car tech
tags: [mini, r53, cooper-s, bonnet-vents, intercooler, cooling, aero, cfd, openfoam]
cover: /assets/images/r53-bonnet-vents/vents.jpg
lightbox: true
excerpt: "I simulated my R53 with and without a pair of louvered bonnet vents. At 70 mph they let about 11% more air through the intercooler and 3% more through the radiator, with no clear change in drag or downforce."
---

<!--more-->

I simulated my R53 at 70 mph with and without a pair of louvered vents beside the bonnet scoop. **They let about 11% more air through the intercooler and 3% more through the radiator.** Drag and downforce didn't clearly change. [Turn the car round in 3D](#vents-3d) to see where the air goes.

[![The two louvered vents beside the R53 bonnet scoop, and one of them from behind](/assets/images/r53-bonnet-vents/vents.jpg)](/assets/images/r53-bonnet-vents/vents.jpg)

*The vents are red. Each panel is 180 x 130 mm, with four slots that face the windscreen.*

| At 70 mph | No vents | With vents | Change |
|:--|--:|--:|--:|
| Air through the intercooler (g/s) | 197 | 219 | **+11%** |
| Air through the radiator (g/s) | 982 | 1,009 | **+3%** |
| Pressure below the intercooler (Pa) | 142 | 108 | **−34** |
| Pressure behind the radiator (Pa) | 157 | 142 | **−15** |
| Drag (lb) | 112.6 ± 1.2 | 111.7 ± 0.6 | −0.9 ± 1.4 |
| Front downforce (lb) | 24.9 ± 1.6 | 27.6 ± 1.4 | +2.7 ± 2.2 |
| Rear downforce (lb) | −34.2 ± 1.5 | −35.9 ± 1.2 | −1.6 ± 1.9 |

*Negative downforce is lift. The ± is how uncertain each average is, because the air never fully settles. The drag and downforce changes are too small to count.*

## See it in 3D
{: #vents-3d }

<div style="position:relative;height:min(90svh,860px);min-height:680px;margin:1rem 0;border-radius:12px;overflow:hidden;background:#06090d"><iframe src="/r53-vents-3d/?v=1" title="Airflow through the R53 bonnet vents, intercooler and radiator in 3D" loading="lazy" allowfullscreen style="position:absolute;inset:0;width:100%;height:100%;border:0"></iframe></div>

*Switch between **No vents** and **With vents**, then try **Engine bay** to see through the bonnet. The light blue lines are the air that leaves through the vents. [Open it full screen](/r53-vents-3d/)*

## Why they help the intercooler

The R53's intercooler sits on top of the engine. Air comes in through the bonnet scoop, goes down through the core and ends up in the engine bay. The radiator empties into the same space, so pressure builds up under the intercooler and pushes back.

The bonnet beside the scoop is a good place to let that air out. Air speeds up as it goes over the curve there, so the pressure on top is lower than in the bay.

[![Air speed through the bonnet and engine bay without and with the vents](/assets/images/r53-bonnet-vents/vent-flow.jpg)](/assets/images/r53-bonnet-vents/vent-flow.jpg)

*A slice 15 in from the middle of the car, with the front of the car on the left. Without vents, the air under the bonnet goes around in circles. With them, it leaves through all four slots.*

About 121 g/s comes out of the two vents together. All four rows blow outward, and each one carries about the same amount. **About 85% of that air has just been through the intercooler.** Around half of the intercooler's air now leaves through the bonnet instead of going down and out under the car.

## What about the engine's intake?

The cowl at the base of the windscreen feeds my [airbox]({% post_url 2026-07-11-r53-track-airbox %}), so I didn't want bay air going straight back in. I followed 475 paths from the slots, and none went into the cowl. They went over the windscreen or around the sides. The pressure at the engine side of the airbox didn't clearly change either.

That's for driving straight ahead with no wind. It doesn't rule out some warm air getting in when the car is stopped or in a side wind.

## How much to trust this

- **This is airflow, not temperature.** I didn't simulate heat, so I can't say how much cooler the intake air gets or what it's worth in power.
- **Trust the percentages more than the g/s.** I couldn't find figures for how much the R53's intercooler and radiator hold air back, so I used published ones for a truck's.
- **The engine bay is partly estimated.** It comes from a 3D scan of an R53, with a stock-size intercooler. The scan can't see everything under the bonnet.
- **It's one speed and one vent design.** I haven't tried other sizes or positions.
- **The ride height isn't matched yet.** My car is lowered, and I haven't checked the model against it.
- **I haven't fitted these to a car.** The bracing under the bonnet, clearance and rain all need checking before anyone cuts a hole.

## How the simulation is set up

Both cars are the same apart from the vents. They have the front splitter and the GP1 wing with its gurney from [my splitter and wing tests]({% post_url 2026-12-26-r53-splitter-cfd %}#gp1-wing). This model has more of the engine bay in it, so compare these two columns with each other and not with the tables there.

| Setting | What I used |
|---|---|
| Software | OpenFOAM, steady flow |
| Turbulence model | k-omega SST |
| Car | Left half, mirrored down the middle |
| Speed | 70 mph, air density 1.20 kg/m³ |
| Road and wheels | The road moves at 70 mph and the wheels turn |
| Bonnet scoop | Open |
| Engine airflow | 269 g/s |
| Mesh | 4.6 million cells without the vents, 4.8 million with them |
| Length of each run | 4,000 iterations, averaged over the last 2,000 |
