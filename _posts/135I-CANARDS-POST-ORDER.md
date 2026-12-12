# 135i front canards post: running order

Not a post. The running order for `2026-11-30-135i-front-canards-cfd.md`, whose page is
`_includes/135i-canards-feature.html`. Add to this structure instead of appending to the end.

The page as of 2026-12-11 (the 165 mph two-canard sections that used to be here are gone):

1. **Hero**: the 100 mph whole car. Stats: 131 lb baseline downforce and 128 lb drag on the modeled half, 74% on
   the front axle.
2. **Explore the airflow in 3D** (`#viewer`): the embedded 100 mph viewer and its quick links.
3. **Every run at a glance** (`#every-run`): one row per run, or per set of runs that tested one idea. Change in
   front axle, rear axle and drag, in lb per side at 100 mph, against the setup named in the row, plus a verdict and a
   link to the section with the detail. Grouped: rear wing and roof; hood and engine bay; splitter and front corner
   (whole car); front corner only. Under it: the hood runs can't separate 300 from 375 mm (cut position comes down
   to fit), the lip run's rear-axle drop is the run's slow swing, and how the front corner rows are figured. The
   forward roof fin and vane rows (12-08) have one summary paragraph at the end of `#roof-fins`, no table. The square
   end plates row links to `#square-plates`, a short subsection at the end of `#gurney`; that pair ran on two
   computers, and the page says so. The engine bay row "with its real exits" replaced the cancelled same-computer
   repeat of the open-bay run; it ran on the same computer as its floor-in control and is the car as it is, so the
   open-bay row now reads "Replaced by the run below". The vortex generator row links to `#wing-vg`, a subsection
   after `#square-plates` with its own table; that pair ran on one computer, both with the finer wing mesh and the
   wing 2 deg steeper than installed, and the page says so. Its figure `wing-vg-stall-all.jpg` (since 12-11; `wing-vg-stall.jpg` was the two-run version) is the underside stall map in the wing's real outline (`--plan`, Matt 12-09: "leave it curved"),
   no vanes, 48 tall, 24 tall and 78 small vanes top to bottom, drawn by car-aero `rear-aero/stall_compare.py` from `wing_stall.py` at iteration 800.
4. **What's on the car and what I'm keeping** (`#on-the-car`): on the car, keeping, planned, tested and not worth it,
   still running, not decided. Then three notes: the repeat-run spread (including the no-fin car about 6 lb apart on
   two computers), the floor under the bay that every run but the open-bay one had, and the December 11 rocker measurements. The car was measured
   with the Gurney off. Distinguish simulated configurations from fitted hardware.
5. **Where the hood sees low pressure** (`#hood-pressure`), with **How much downforce can I keep without cutting
   the hood?** (`#hood-comparison`): center vent against 300 and 375 mm side vents, whole-car figures, and the
   open-bay paragraph.
6. **Infinity Wing and 2° steeper rear wing** (`#infinity-wing`): whole-car figures, iterations 601 to 800.
7. **Splitter and underbody** (`#splitter-ride-height`). Keep `#splitter-backflow` and `#splitter-ramp` stable.
   The fixed distances, nearest-cell suction and ramp section use the original 100 mph installed baseline at
   iteration 800. Keep the fitted splitter figures in `assets/images/135i-canards/track100/splitter` on Pages.
   Identify measured-height data separately when available. The ramp opening and each brake duct are separate cuts.
8. **Installed baseline loads at 100 mph** (`#numbers`).
9. **Rear wing pitched flatter** (`#wing-angle`).
10. **Gurney on the rear wing** (`#gurney`), with `#square-plates` and `#wing-vg` (vortex generators under the wing).
11. **Roof fins ahead of the wing** (`#roof-fins`).
12. **Front corner changes that were tried** (`#front-corner`): `#cup-size`, `#spats`, `#second-canard`.
13. **Air through the brake ducts** (`#brake-flow`).

## Run table and on-the-car list

- They summarize the sections below them. When a section's numbers change, or a running case finishes, update its
  row and the list in the same commit so the page never disagrees with itself.
- Whole-car rows are per side (the modeled half). Rows for the hood and Infinity Wing sections, which quote whole-car
  figures, are half of those figures.
- Front corner rows model the front only: no rear axle; front = splitter board + bumper + the part; drag = the
  part's own, plus tire and flare only where they moved more than the repeat-run spread.
- Verdicts are Matt's: on the car, keeping, planned, not worth it, not decided, still running, queued.
- Name runs by what changed, never by an internal identifier, and say "computers", not which ones.

## Standing rules

- The car is the LS-swapped 135i track car. The page doesn't use version numbers: "the high-downforce canard" and
  "the low-drag canard". The run names burned into the videos (V2 C11, V3 C10) are explained in the first caption.
- Nothing is printed or tested. Say so wherever a number could read as a result on the car.
- All loads are per side at 165 mph, mean of iterations 240 to 300, from the comparison sheet kept with the runs. The 150 mph power is scaled from the 165 mph run, not simulated.
- No claims about the brake ducts or the whole car's drag until there is a matching no-canard run.
- The runs used a 170 mm splitter; the car's is 102 mm. When the rerun exists, replace the numbers and videos and
  drop that limit.
- Mounting margins are a hand estimate with an assumed tape strength. Don't quote the multiples.
- No sources named.
- The 100 mph viewer now ships as one HTML file at `/assets/images/135i-canards/track100/whole-car-airflow.html`.
  The simulation data still lives at `https://logs.geekopolis.com/blog/135i-canards/track100/whole-flow/`.
  Keep that directory off Pages. When publishing another simulation, update the generated HTML, bump the query
  version in the article, and verify that the live blog can load the data. The 165 mph splitter viewer and videos
  remain on the VPS. The original standalone VPS URL is a separate copy.
- The aero layout, assets/css/aero.css and assets/aero.js apply to this article. Keep section IDs stable so run
  links can open the detailed chapters. Check the opening chart against the wing-vg table whenever it changes.

## How the pictures were made

- Videos: streamlines traced through the saved fields of the two 165 mph runs, one orbit per shape. Re-encoded to
  1280x720 (side by side 1920x540, first 10 s only: its second half is the surface-pressure pass, left out because
  the cut body surfaces look rough).
- Posters: frames at 3 s (5 s for the side by side). `hero.jpg` is the high-downforce poster.
