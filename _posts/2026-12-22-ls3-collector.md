---
title: "The ledge inside my 135i’s LS3 intake"
date: 2026-12-22 20:55:00 -0500
last_modified_at: 2026-12-30 08:10:00 -0500
categories: car tech
tags: [bmw, e82, 135i, ls3, intake, cfd, openfoam, 3d-printing]
cover: /assets/images/ls3-collector/flow.png
lightbox: true
excerpt: "The passenger-side collector bolted up flush, but the air had to turn past a sharp ledge. Reshaping the bend reduced simulated pressure loss by 14–15% on two meshes."
---

<!--more-->

The bolt holes lined up and the printed collector sat flush. Inside, just behind the outboard screw, the wall stepped almost 15 mm into the path of the air. The passenger-side pickup had to feed the airbox around that corner.

I wanted to know what that one bend was costing me. I kept the boot, housing, filter and intake tube the same and reshaped the collector, part 03. **At 330 g/s, the smoother turn reduced total pressure loss by 14–15%** in two matched pairs of simulations.

[![Section through the printed Rev S collector showing the ledge behind the screw](/assets/images/ls3-collector/printed-s.png)](/assets/images/ls3-collector/printed-s.png)

*Looking down through Rev S. Air enters from the bottom and turns left toward the boot. The orange line traces the inside wall.*

## What the air did at the bend

On the finer grid, flow-weighted speed at the tight section fell from 80.1 to 65.4 m/s at the same total mass flow. Farther downstream, 90% of the flow used about 69% of the boot opening, up from about 63%. More of the passage was doing useful work.

[![Mean speed maps for S and T with section views and a stacked pressure loss chart](/assets/images/ls3-collector/flow.png)](/assets/images/ls3-collector/flow.png)

*Rev S above, reshaped Rev T below. The two bars at right split the finer-grid loss by section. Open the image for the full-size plots.*

| Total pressure loss | Rev S | Rev T | Reduction |
|:--|--:|--:|--:|
| Normal mesh | 6.11 kPa | 5.25 kPa | 0.86 kPa |
| Finer mesh | 6.35 kPa | 5.42 kPa | 0.93 kPa |

I expected most of the gain right at the corner. On the finer mesh, the end of the collector and the boot saved 0.30 kPa. The next section, from the boot toward the filter, saved another 0.38 kPa. The filter media itself changed by only 0.04 kPa. **The turn into the filter is still the largest single loss**, at 1.77 kPa on T.

## Why I'm comparing pairs

I used OpenFOAM's steady compressible solver with the same total pressure at both pickups and drew 0.330 kg/s at the outlet. The normal grid had about 276,000 cells and ran for 2,400 iterations. The finer grid had about 443,000 cells and ran for 2,000. I averaged saved fields every 100 iterations starting at 600. T had lower loss in every matched sample.

An earlier S setup gave 5.03 kPa. The inlet geometry and setup differed, so comparing that number directly with T's 5.42 kPa would reverse the conclusion. The pressure also wandered, and the finer S model included a slit repair that the normal grid couldn't resolve. The real improvement could be smaller. I haven't measured it on a flow bench or converted it into a horsepower claim.

## The versions before this one
{: #earlier-versions }

Before the collector I changed the front pickups, then the housing around the filter. I ran these three at the same 330 g/s.

| Version | What changed | Total pressure loss |
|:--|:--|--:|
| Rev P | Pickups face forward | 5.74 kPa |
| Rev Q | Pickups turn down over the lower openings | 6.35 kPa |
| Rev R | Q's pickups, with more room around the filter | 6.10 kPa |

**Turning the pickups down cost about 0.6 kPa.** I still went that way, because P's pickups don't reach the lower openings in the car. P also had an easier test, since its mouths drew from open air.

[![Air speed through the forward-facing Rev P pickups and the downward Rev Q pickups](/assets/images/ls3-collector/pickups-p-q.png)](/assets/images/ls3-collector/pickups-p-q.png)

*P on the left, Q on the right. Air speeds up around the inside of Q's turn.*

**Opening up the housing got back about 0.25 kPa.** R has 54% more space on the dirty side of the filter, but the fast stream coming out of the boot barely changed.

[![Air speed around the filter in the Rev Q and Rev R housings](/assets/images/ls3-collector/filter-q-r.png)](/assets/images/ls3-collector/filter-q-r.png)

*Q above, R below. The filter is the pale circle in the two slices on the right.*

Treat these as rough. None of the three settled as steadily as I wanted, and I only ran one mesh. Q lost more than P in all 19 saved samples, so I trust that direction. R beat Q in 15 of 19, so that gain is less certain. These runs share a setup with the 5.03 kPa S run above, so don't compare them with the S and T table.

## What I'm fitting next

[![Section of Rev U with a diagonal wall leading toward the boot](/assets/images/ls3-collector/section-u.png)](/assets/images/ls3-collector/section-u.png)

*Rev U, the next fit check. The pressure results above belong to T.*

T left a smaller step and a depression in the floor. U opens that area farther while keeping the existing pickups and Rev S boot, lid and tray. I'll check the screw and wrench clearance on the car and run the same comparison on U before committing to it.
