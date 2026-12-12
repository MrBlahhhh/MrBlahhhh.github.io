---
title: "A push-pull shift paddle for my F56 MINI"
date: 2026-11-11 00:00:00 -0500
categories: car tech
tags: [mini, f56, paddle-shifter, solidcraft, 3d-printing, paht-cf]
cover: /assets/images/f56-push-pull-paddle/hero.jpg
lightbox: true
excerpt: "Four magnets, two switches and one blade. Watch the CAD assembly move both ways and see what still needs a bench test."
article_header:
  type: overlay
  theme: dark
  background_color: "#101820"
  background_image:
    gradient: "linear-gradient(rgba(0, 0, 0, .45), rgba(0, 0, 0, .75))"
    src: /assets/images/f56-push-pull-paddle/hero.jpg
---

The stock paddle on my F56 only pulls. I wanted to shift both ways with the same hand, with a click in each direction and a positive return to center.

<!--more-->

## One paddle, both shifts

I scanned the paddle and the area around the wheel, then used those shapes to build a SolidCraft prototype.

The blade pivots over a fixed box that holds two switches, four small magnets and the resistors. I’ll mirror the printed parts for the other side.

In the November 11 revision I traded the centering springs for magnets and switched to the less expensive pin-terminal version of the Omron switch.

## What changed

| | First version | Now |
|---|---|---|
| Centering | Two opposed springs | Two pairs of magnets, each holding a steel nut |
| Feel | No resistance at neutral, rising to about 1.5 N at the stop | About 3.4 N to break away, falling to about 0.9 N at the stop |
| Neutral | Wherever the springs balance | A hard seat, set with two screws from the blade face |
| Switches | Omron D2HW-C201M, prewired, about $6.40 each | Omron D2HW-A201D, same sealed switch with pins, about $2.35 each |
| Switch mounting | M3 screw, nut and washer through a tab | Drop-in cradle and one small hold-down screw |
| Blade face | One opening, for the wheel screw | Three: the wheel screw and two adjusters |

**CAD prototype.** All force figures are calculations. I haven’t printed the assembly yet.

![First version, with springs: transparent CAD view with the pull switch highlighted](/assets/images/f56-push-pull-paddle/p02-pull-click.jpg){:.img-lg}
*Before: two coil springs, one beside each switch, push the blade back to center.*

![Current version, with magnets: one steel nut lifted off its magnets while the opposite switch closes](/assets/images/f56-push-pull-paddle/pull-click.jpg){:.img-lg}
*Now: the springs are gone. A steel nut on each side sits on a pair of magnets. Pulling the blade lifts one nut (orange) while the switch on the other side closes.*

## Watch it assemble and click

The animation follows the assembly order. The switches, resistors and magnets go into the box. The bearings, shims and two adjustment screws go into the blade. The pivot screws join them. Watch the shells turn transparent to see one magnet pair release as the opposite switch closes.

{% include f56-paddle-video.html %}

*The assembly paths are an exploded-view illustration. The click sounds are synthesized cues, not recordings of a finished paddle. The mechanism moves through its nominal CAD travel; this is not a physical test.*

## Small RC parts make a useful pivot

Two miniature **MR84ZZ bearings** form the pivot. Each measures 4 mm inside, 8 mm outside and 3 mm across. I used **XRAY 372297** RC shims on both sides to set the spacing.

![The blade lifted above its housing, with bearings, pivot screws and the two detent screws separated](/assets/images/f56-push-pull-paddle/exploded.jpg){:.img-lg}
*The bearings sit in the blade. Two short shoulder screws support the pivot from opposite sides of the fixed box. The two taller screws carry the steel nuts for the magnets.*

I split the pivot into two short screws so a T25 driver can reach the original wheel fastener through the blade. I still need to measure the BMW screw’s shank, head and under-head length before I finalize the mounting bore and thread engagement.

## Magnets instead of springs

With opposed springs the blade was easiest to move at neutral and hardest to move near the stop. I wanted the resistance up front, followed by a clean release.

A magnet pulls hardest when the steel nut is closest to it. As the gap opens, the force drops and the blade moves on to the switch.

![Force at the finger through one stroke: springs rise from 0 to 1.5 N, magnets start at 3.4 N and fall to 0.9 N](/assets/images/f56-push-pull-paddle/force-comparison.png){:.img-lg}
*Calculated at a 30 mm lever arm. Expect the real magnets to give somewhat less than the model.*

Each side of the box has two **8 × 3 mm disc magnets** stacked in a chamber, closed on top by a 0.6 mm printed skin. In the blade, an **M4 screw** hangs through a hole with a **steel M4 locknut** on its end. The nut sits on the skin, held down by the magnets.

![Section through both magnet stations: screw heads in the blade, steel nuts on a thin skin, two magnets and a plug below each](/assets/images/f56-push-pull-paddle/detent-section-cad.png){:.img-lg}
*Section through both magnet stations. The pull-off load bears on the printed skin, not on glue, and the magnets never take an impact.*

As the blade rocks, the rising side catches its screw head and lifts the nut. The other side slides down its own screw. When I let go, the lifted nut lands back on the printed skin and centers the blade.

I can take up neutral play with a hex key through the blade face. The model predicts about **2.1 N** to break away with one magnet per side, or **4.3 N** with two stronger N52 magnets.

I specified zinc-plated steel locknuts because the magnets need to attract them reliably.

## What happens during a click

Pulling the blade releases the nut on one side and presses the opposite switch. Pushing reverses the action. The printed stops limit travel to about **6.5° each way** and should take the load before a switch bottoms out.

Each direction has its own **6.5 kΩ path to ground**. Both should be open at neutral. I still need to verify the pinout, signal current and shift direction on the car.

## The same switch for a third of the price

The Omron **D2HW-C201M** comes with wires and a mounting tab for about $6.40. The **D2HW-A201D** keeps the same click heights and stroke, with pins and no tab, for about $2.35. Across four switches that brings the cost down from about $26 to $9.

![Section through both switches: each sits in a cradle under the rocker, with its pins in a well in the floor](/assets/images/f56-push-pull-paddle/switch-section-cad.png){:.img-lg}
*Each switch drops into a cradle and its pins hang into a well in the floor, where the wires are soldered on. One small screw holds it down.*

I also tried a mouse switch. It had just 0.25 mm of travel after the click, so each switch needed an adjustment screw. The longer Omron stroke let me leave those out.

## Parts for one paddle

| Part | Quantity | Starting specification | Since the first version |
|---|---:|---|---|
| Printed housing and blade | 1 each | PAHT-CF; mirror for the other side | Changed |
| Printed magnet plugs | 2 | PAHT-CF | New |
| [Avid **MR84ZZ** bearings](https://www.avidrc.com/product/p/15/4x8x3-Metal) | 2 | 4 × 8 × 3 mm, non-flanged; also sold on [Amazon in packs of 10](https://us.amazon.com/Double-Shielded-Ball-Bearing/dp/B091MYK22R) | Same |
| [XRAY **372297** shims](https://monacorc.com/en/3029-372297-xray-alu-shim-4x6x10mm-10.html) | 4 | 4 × 6 × 1 mm; ten per pack | Same |
| **AMPG STR601M4X8** shoulder screws | 2 | 4 mm shoulder × 8 mm long, M3 thread; a similar screw is on [Amazon in packs of 5](https://www.amazon.com/Shoulder-Screw-M3x0-50x8mm-L-Pk5/dp/B01LY79TC9) | Same |
| M3 pivot locknuts | 2 | Check pocket fit and thread engagement | Same |
| **D2HW-A201D** microswitches | 2 | Sealed SPDT pin-plunger type with pins; from [electronics distributors](https://www.findchips.com/detail/d2hw-a201d/OMRON-Electronic-Components-LLC) | Changed |
| M2 × 8 pan head screws | 2 | One holds each switch down | New |
| 8 × 3 mm neodymium disc magnets | 4 | N42 or stronger; [K&J D52](https://www.kjmagnetics.com/d52-neodymium-disc-magnet) or [Amazon packs](https://www.amazon.com/8x3mm-n52-magnets/s?k=8x3mm+n52+magnets) | New |
| M4 × 10 socket head screws | 2 | Alloy steel; [Amazon](https://www.amazon.com/clp/B015A351WS) | New |
| M4 nylon-insert locknuts | 2 | Zinc-plated steel, not stainless; [Amazon](https://www.amazon.com/Carbon-Plated-Threads-Self-Locking-M4-0-70/dp/B000NBKLKA) | New |
| 6.5 kΩ resistors | 2 | One per channel; verify package and power rating | Same |
| Original BMW mounting screw | 1 reused | T25 drive; dimensions to confirm | Same |

No longer needed: the two **LC 018B 05 M** springs, and the M3 × 16 screws, washers and plain nuts that held the first switches.

The pair needs twice these quantities; one ten-pack of the XRAY shims covers both paddles. Heat-shrink, strain relief and the correct wiring terminals complete the electrical assembly. The shoulder screws are not ordinary M3 × 8 screws—the smooth bearing surface is **4 mm** in diameter. I found the Amazon listings by search and have not ordered from them.

## Printing and the next fit check

I plan to print the box, blade and two plugs separately in PAHT-CF with ASA supports on my X2D. The housing measures **38 × 52 × 23 mm** and the blade spans about **116 × 61 mm**.

The three printable meshes are watertight. In CAD an **8 mm driver** reaches the center screw and the blade reaches both stops without hitting the magnet hardware.

First I’ll print the magnet chambers. The thickness of the skin over each magnet sets the click force. Then I’ll check the bearing seats and retaining lips, measure breakaway force, set neutral and verify that both switches release. The mounting face and anti-rotation features still need a fit check before I test the assembly and wiring in the car.
