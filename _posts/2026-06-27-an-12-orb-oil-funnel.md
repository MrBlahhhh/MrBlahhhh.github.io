---
title: "A swivel oil funnel for the AN-12 ORB fill port"
date: 2026-06-27 00:00:00 -0400
categories: car tech
tags: [135i, 3d-printing, fusion-360, an-12, orb, ls3, oil-change, cults3d]
cover: /assets/images/an-12-orb-oil-funnel/installed.jpg
lightbox: true
excerpt: "I printed a threaded base that spins independently, so the funnel stays level on my angled BTR valve cover."
article_header:
  type: overlay
  theme: dark
  background_color: "#1f1f1f"
  background_image:
    gradient: "linear-gradient(rgba(0, 0, 0, .45), rgba(0, 0, 0, .65))"
    src: /assets/images/an-12-orb-oil-funnel/installed.jpg
---

The AN-12 ORB oil port on my [135i’s BTR valve cover](/car/2025/10/15/135i-l92-track-build.html) sits at an angle. The bay is too crowded to spin a whole funnel into place, so I designed one in Fusion 360 that lets me turn just the base.

<!--more-->

## Two parts, one swivel joint

I hold the offset basin level and turn the base into the port. A shallow lip keeps the two printed parts together.

![Fusion 360 — AN-12 ORB oil funnel CAD](/assets/images/an-12-orb-oil-funnel/funnel-cad.png){:.img-md}
*Wide basin, offset neck, and a separate AN-12 ORB base — modeled around the LS BTR valve cover fill location.*

## Snap-fit joint

Chamfers guide the lip into its groove as the parts snap together. A little clearance lets the base rotate while the groove keeps it captive.

![Cross-section — swivel joint between funnel and base](/assets/images/an-12-orb-oil-funnel/joint-section.png){:.img-md}
*Section view of the interference lip — captive joint with enough clearance for independent rotation.*

## In the engine bay

I printed both pieces in black ASA. The offset neck puts the opening above the red valve cover and leaves room to pour.

![AN-12 ORB oil funnel installed on the LS BTR valve cover](/assets/images/an-12-orb-oil-funnel/installed.jpg){:.img-md}
*Two-piece funnel on the fill port — basin stays put while the base threads in.*

## Download the STLs

| Part | File | Approx. size |
|------|------|--------------|
| **Funnel basin** | `oilfillfunnel.stl` | 109 × 141 × 105 mm |
| **AN-12 ORB base** | `oilfillbase.stl` | 40 × 42 × 40 mm |

[Download both STLs from Cults3D](https://cults3d.com/en/3d-model/tool/an-12-orb-oil-funnel) for free or pay what you want.

### Print settings

- **ASA** recommended — holds up to under-hood heat better than PLA or PETG
- Two separate prints, then snap the base into the funnel neck
- No supports needed on either part if you orient the base threads down and the funnel basin opening up

Designed for the **LS BTR valve cover** AN-12 ORB fill. If your port location or angle differs, measure before you commit filament.
