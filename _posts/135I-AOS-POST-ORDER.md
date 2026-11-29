# 135i air/oil separator post: running order

Not a post. The running order for `2026-11-29-135i-air-oil-separator-cfd.md`, whose page is
`_includes/135i-aos-feature.html`. Add to this structure instead of appending to the end.

1. **Hero**: what it is and that it isn't printed. Stats: 200 of 250 L/min up the old can's drain, 2.4 kPa across the
   new can (13.3 for the version before), 16 m/s jet at part throttle by hand (about 5 without the gate).
2. **The 3D viewer**: the new can's first airflow run, embedded from `/135i-aos-v32-3d/v33-first-streamlines.html`,
   with a full-screen link.
3. **Why the old one passed oil** (`#old`): tight inlet, open drain, the gas takes the drain. Links the old can's
   viewer, `/135i-aos-v32-3d/original-cap-streamlines.html`.
4. **What's different in the new one** (`#new`): the cutaway, then the flap, the jet and pad, the gate, the filter
   and vanes, the bigger clean side. Then the gate and pad close-up and the lid-off view.
5. **What the first run shows** (`#results`): the two-row table against the version before, then the note that the
   jet speeds are hand calculations.
6. **What it doesn't show yet** (`#limits`).
7. **Sources** (`#sources`): the published work the pad and the gate come from, each with what it supports.

## Standing rules

- The car is the red LS-swapped 135i. The page says "LS-swapped", as the intake post does.
- Nothing of the new can is printed or tested. Say so wherever a number could read as a result on the car.
- Keep simulated and hand-calculated numbers apart. Simulated: the pressure across the can, the pressure across the
  filter drain seal, the old can's 200 of 250 L/min. By hand: the gate's 155 Pa and every jet speed.
- The run is air only, on a coarse mesh, with the gate fixed open at 250 L/min. No capture or efficiency figure for
  the pad or the filter goes on the page until oil has been simulated or measured.
- "The version before" is the same layout without the pad, the gate or the bigger clean side. The page doesn't use
  version numbers; the viewer's own heading does.
- The half quart in 20 minutes is Matt's own figure for the old can.
- The 3D viewers in `/135i-aos-v32-3d/` are published separately and are not edited here. Link the viewers, not their
  results pages.
- Published research gets linked in Sources with what it supports.

## Images

All in `assets/images/135i-aos/`.

- `airflow-v33.jpg`: the viewer's 3D canvas, cropped from a 1400 x 1000 headless Chrome capture of
  `/135i-aos-v32-3d/v33-first-streamlines.html` on its "Whole separator" tab. The post's cover and header background.
- `cutaway.jpg`: Fusion 360 capture of the new can cut through its middle along the clean-side port. Body grey,
  insert red, lid green, retainer blue. The light grey ring is a stand-in for the filter, drawn for the picture.
- `gate-and-pad.jpg`: Fusion 360 capture looking down at the jet with the lid hidden. Gate purple, pad yellow. The pad
  is a stand-in block the size of its pocket.
- `lid-off.jpg`: the same view of the whole can, cropped square.
