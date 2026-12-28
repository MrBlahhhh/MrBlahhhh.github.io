---
title: "What a front splitter and a GP1 wing do for my R53 at 70 mph"
date: 2026-12-26 15:50:00 -0500
last_modified_at: 2026-12-28 18:30:00 -0500
categories: car tech
tags: [mini, r53, cooper-s, aero, splitter, wing, gp1, downforce, cfd, openfoam]
cover: /assets/images/r53-splitter/splitter.jpg
lightbox: true
excerpt: "I simulated my R53 with and without a plywood splitter. It added 63 lb of front downforce at 70 mph for no extra drag, and took 23 lb off the rear. A GP1 wing with a gurney gets about 22 lb of rear load back, for about 13 lb of drag."
---

<!--more-->

> **These simulations are being redone.** I found a mistake in how I modeled the R53's engine bay, so I'm fixing it and running the car again. The splitter and wing numbers below may change.

I simulated my R53 at 70 mph with and without a plywood splitter. **It adds about 63 lb of downforce at the front for no extra drag.** The rear gets about 23 lb lighter, so the whole car gains about 40 lb. Then I tried [a GP1 wing](#gp1-wing) to get some of the rear back.

[![The R53 model without and with the splitter](/assets/images/r53-splitter/splitter.jpg)](/assets/images/r53-splitter/splitter.jpg)

*The splitter sticks out 5 in ahead of the bumper and runs back under the car to the front axle. The gap between it and the bumper is closed off.*

| At 70 mph | No splitter | With splitter | Change |
|:--|--:|--:|--:|
| Front downforce (lb) | 14.5 ± 1.7 | 77.4 ± 0.9 | **+62.9** |
| Rear downforce (lb) | −39.1 ± 2.1 | −62.4 ± 3.5 | **−23.3** |
| Whole car (lb) | −24.6 ± 2.7 | 15.1 ± 3.8 | **+39.7** |
| Drag (lb) | 95.7 ± 0.9 | 95.7 ± 1.7 | **0.0** |

*Negative downforce is lift. The ± is how much the average moved around during the second half of each run.*

## Where the downforce comes from

[![Pressure under the car without and with the splitter](/assets/images/r53-splitter/underside.jpg)](/assets/images/r53-splitter/underside.jpg)

*Dark blue is the strongest suction. Red is air pushing on the front of the tires and the bumper.*

Air speeds up as it goes under the front edge of the splitter, and the pressure there drops. The splitter carries 92 lb of downforce by itself. About 46 lb of that replaces suction the bare bumper already had, so the front axle doesn't get all of it.

The splitter also hangs out ahead of the front wheels. Pushing down there levers some weight off the back of the car. **A splitter like this needs something at the rear to match it.** The model already lifts at the back with the stock roof spoiler, and this makes it worse. The [GP1 wing](#gp1-wing) below is my first try.

## Adding a GP1 wing
{: #gp1-wing }

I took the factory roof spoiler off and put a GP1-style wing on the hatch, first by itself and then with a 3/4 in gurney along its back edge. **With the gurney, the wing takes about 22 lb of lift off the rear for about 13 lb more drag.** The splitter is on the car in all three runs.

[![The GP1-style wing with its gurney on the R53 hatch, from the rear corner and from behind](/assets/images/r53-splitter/wing.jpg)](/assets/images/r53-splitter/wing.jpg)

*The wing is red and the gurney is yellow.*

| At 70 mph, splitter fitted | Factory spoiler | GP1 wing | GP1 wing + gurney |
|:--|--:|--:|--:|
| Rear downforce (lb) | −57.1 ± 0.8 | −48.8 ± 1.1 | **−34.7 ± 1.1** |
| Front downforce (lb) | 30.8 ± 1.5 | 23.4 ± 1.7 | 25.0 ± 1.6 |
| Whole car (lb) | −26.3 | −25.4 | **−9.7** |
| Drag (lb) | 101.6 ± 0.3 | 110.6 ± 1.0 | 114.2 ± 1.4 |

**The gurney does most of the work.** The wing by itself takes 8 lb of lift off the rear for 9 lb of drag. The gurney takes off another 14 lb for about 4 lb more drag. The rear still lifts a little under 35 lb, so this doesn't fully balance the splitter.

[![Air speed behind the R53 with the factory spoiler and with the GP1 wing and gurney](/assets/images/r53-splitter/wing-wake.jpg)](/assets/images/r53-splitter/wing-wake.jpg)

*A slice 12 in from the middle of the car. With the wing on, fast air goes under the blade and down the back glass. Blue is slow air dragging along behind the car.*

**Don't compare this table with the splitter table above.** These three runs use a newer R53 model with a real underside and an engine bay, so the starting numbers are different. Compare the three columns with each other.

- **The wing's size is an estimate.** I sized it from photos at about 40.6 in across. I still need to measure mine.
- **The front change is less certain.** The front lost about 6 lb with the wing and gurney. The front number can move by more than that when only the mesh changes.
- **The ride height isn't matched yet.** My car is lowered, and I haven't checked the model against it.

## How much to trust the splitter numbers

Compare the two columns with each other. The exact numbers will move.

- **The underside is too smooth.** The body model has a nearly flat floor with no real exhaust tunnel or rear suspension. That probably makes the splitter look better than it is.
- **The body is simplified.** The wing runs already use a more detailed R53 model with a proper underside. I still need to rerun the splitter comparison on it.
- **The splitter is partly a guess.** The 5 in is real. The 3 in ground clearance, the width and the half-inch thickness still need measuring on the car.
- **The mesh is fairly coarse.** I haven't checked the splitter's gain on a finer one yet.

## How the simulation is set up

This is the setup for the two splitter runs. The three wing runs use the newer model with 4.5 to 4.9 million cells, at the same speed and for the same number of iterations.

| Setting | What I used |
|---|---|
| Software | OpenFOAM v2412 solver on a GTX 1070, steady flow |
| Turbulence model | k-omega SST |
| Car | Left half, mirrored down the middle, with the stock roof spoiler |
| Speed | 70 mph, air density 1.20 kg/m³ |
| Road and wheels | The road moves at 70 mph and the wheels turn. The wheels are plain discs |
| Cooling | Open grilles, 0.45 m³/s through each half of the radiator |
| Bonnet scoop | Open, with 0.12 m³/s through each half of the intercooler |
| Mesh | 2.1 million cells without the splitter, 2.5 million with it |
| Length of each run | 4,000 iterations, averaged over the last 2,000 |

*Car body: [Mini Cooper S MK1 2001-2008](https://sketchfab.com/3d-models/mini-cooper-s-mk1-2001-2008-63ca99a0ca064af0a5d2298997875f1d) by szymonpasterczyk, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), simplified for the simulation.*
