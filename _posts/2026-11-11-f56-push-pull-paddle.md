---
title: "F56 push/pull paddle: one blade, two clicks"
date: 2026-11-11 00:00:00 -0500
last_modified_at: 2026-12-25 16:26:00 -0500
categories: car tech
tags: [mini, f56, paddle-shifter, claude, solidcraft, 3d-printing, paht-cf, asa]
cover: /assets/images/f56-push-pull-paddle/hero.jpg
lightbox: true
excerpt: "A printed two-way F56 paddle with a much stronger click: one loose steel bar, three magnets, and nothing to adjust. Watch the new design go together, then pull and push."
article_header:
  type: overlay
  theme: dark
  background_color: "#101820"
  background_image:
    gradient: "linear-gradient(rgba(0, 0, 0, .45), rgba(0, 0, 0, .75))"
    src: /assets/images/f56-push-pull-paddle/hero.jpg
---

<!--more-->

## One paddle, both shifts

The original paddle on my F56 only pulls. I want the same blade to work in both directions: pull for one shift, push for the other, with a clear click each way and a clean return to the middle.

**Updated 25 December 2026.** This is a new design from the ground up. The click now comes from a loose steel bar caught between magnets, the way race car paddles use a magnet to hold until you mean it and then let go all at once. The video, pictures and parts list below all show the new version.

![The blade and hinge beside the box, with the switches, magnets, steel bar and screws spread out](/assets/images/f56-push-pull-paddle/exploded.jpg){:.img-lg}
*Three printed pieces: the box, the blade (face down here) and the hinge. The red discs are magnets and the grey block is the steel bar.*

## Watch it assemble and click

The animation uses the real CAD shapes. It builds the paddle in the order I would build it on the bench, then turns the shells transparent and shows a pull and a push in slow motion before running them at full speed.

{% include f56-paddle-video.html %}

*The assembly paths are an illustration, and the click sounds are synthesized, not recorded from a finished paddle.*

## One steel bar does both clicks

A steel bar, 35 mm long, lies loose across two magnets in the box. A third magnet sits right under it, in a tongue on the hinge that moves with the blade. At rest the bar is held from both sides, so the paddle sits still in the middle.

![Cut view at rest, on a pull and on a push: the tongue drops away from the bar on a pull and lifts it on a push](/assets/images/f56-push-pull-paddle/click-states.jpg){:.img-lg}
*The same cut through the middle, three times. Red is the magnet in the tongue, light grey is the steel bar.*

- **Pull:** the tongue tears away from the bar. The bar stays on the box.
- **Push:** the tongue takes the bar with it and lifts it off the box.

Every shift has to break exactly one magnetic grip. Steel sitting on a magnet is held hardest at the very start and the hold drops off quickly with distance, so the paddle resists, lets go and snaps through to the switch. Letting go pulls everything back together, and that is the middle position. There are no springs, and there is nothing to adjust.

![Pull with the shells transparent: the bar stays on the box magnets while the tongue drops away](/assets/images/f56-push-pull-paddle/pull-click.jpg){:.img-lg}
*Pull: the bar stays put on its two magnets and the pull switch closes.*

![Push with the shells transparent: the bar is lifted clear of the box magnets](/assets/images/f56-push-pull-paddle/push-click.jpg){:.img-lg}
*Push: the bar comes up with the tongue and the push switch closes.*

## A much stronger click

My first version was centered by springs, which start at nothing and get heavier the further you go. The second used small magnets under steel nuts. The bar gives the magnets far more steel to hold on to, and on paper that makes the click about four times stronger.

![Force at the finger through one pull: the steel bar starts at 17 N and falls to 3.7 N, the first magnets start at 4.2 N, springs rise from 0 to 1.8 N](/assets/images/f56-push-pull-paddle/force-comparison.png){:.img-lg}
*Calculated, not measured, and with ideal magnets. I expect about 13 to 16 N from real ones.*

The feel can still be tuned. By the same calculation, each 0.1 mm layer of tape on a magnet takes off about 1.5 N.

## A pivot from RC car parts

The blade turns on two **4 mm shoulder screws**, one from each side, running in **MR84ZZ** bearings. These are ordinary RC car bearings: 4 mm inside, 8 mm outside, 3 mm wide. There are two on each side, with thin shims so nothing rubs.

![The shoulder screws, bearings and shims lined up on both sides of the box](/assets/images/f56-push-pull-paddle/pivot-screws.jpg){:.img-lg}
*One shoulder screw, two bearings and two shims per side.*

The paddle swings about **6.5 degrees each way**. Each switch closes at about 4.4 degrees, and small rubber rings soften the end of the travel.

## A clean blade face

The original T25 screw goes in from the front of the wheel and threads into the box, so the blade needs no access hole. All you see on the face is three countersunk screws, which hold the blade to the hinge. A different blade shape only means reprinting the blade.

The switches are two **Omron D2HW-A201D**, sealed and with a long stroke, one for each direction. They sit in pockets in the box and their wires leave through a tunnel in the floor.

## Parts for one paddle

| Part | Qty | Notes |
|---|---:|---|
| Printed box, blade and hinge | 1 each | Mirror all three for the other side |
| Steel flat bar, ½ × ¼ in | 35 mm | Plain steel, not stainless: [OnlineMetals](https://www.onlinemetals.com/en/buy/carbon-steel/0-25-x-0-5-carbon-steel-rectangle-bar-1018-cold-finish/pid/7462) or [Amazon](https://www.amazon.com/dp/B01MYGARZ8) |
| 10 × 3 mm N52 disc magnet | 1 | In the tongue: [Amazon](https://www.amazon.com/dp/B0H6J971B7) or [AliExpress](https://www.aliexpress.us/item/3256813535467575.html) |
| 5/16 × 1/8 in N52 disc magnets | 2 | In the box |
| Shoulder screws, 4 mm × 12 mm, M3 thread | 2 | [Amazon](https://www.amazon.com/dp/B0FDQB7CX1) or [AliExpress](https://www.aliexpress.us/item/3256806235064092.html) |
| MR84ZZ bearings, 4 × 8 × 3 mm | 4 | [Amazon, packs of 10](https://us.amazon.com/Double-Shielded-Ball-Bearing/dp/B091MYK22R) |
| Shims, 4 × 6 mm, 1 mm per position | 4 | Two 0.5 mm shims together also work |
| M4 × 20 countersunk screws | 3 | [Amazon](https://www.amazon.com/dp/B0GV3Z5THV) or [AliExpress](https://www.aliexpress.us/item/3256808642166413.html) |
| Omron D2HW-A201D switches | 2 | From [electronics distributors](https://www.findchips.com/detail/d2hw-a201d/OMRON-Electronic-Components-LLC) |
| M2 × 8 pan head screws | 2 | One holds each switch |
| O-rings, 4 × 1.5 mm | 4 | Soft stops: [Amazon](https://www.amazon.com/dp/B0C3MDBBRM) |
| Original T25 wheel screw | 1 | Reused |

You also need M3 and M4 taps for the hinge, epoxy for the magnets and a flexible glue for the screw threads. The magnet in the tongue has to face the **opposite way** from the two in the box: stack all three, dot the top faces, and fit the big one with its dot pointing the other way.

## Printing and what comes next

I print on a Bambu Lab X2D. The first set is in black **ASA**, solid with six walls and 0.12 mm layers, about 61 g and eight and a half hours for all three parts. It is there to check the fit and feel the click on the bench. The version for the car will be **PAHT-CF** with ASA supports, and I want more strength in the hinge and the box before it goes on the wheel.

The box is about **42 × 53 × 28 mm** and the blade about **116 × 62 mm**.

On the bench I will check that the bearings slide in, the bar lands flat, each switch clicks and releases cleanly, and how hard the click really is. The size of the wheel screw, the connector pins and the resistor values still have to be confirmed on the car.
