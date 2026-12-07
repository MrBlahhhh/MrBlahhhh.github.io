# 135i air/oil separator post: running order

Not a post. The running order for `2026-11-29-135i-air-oil-separator-cfd.md`, whose page is
`_includes/135i-aos-feature.html`. Add to this structure instead of appending to the end.

1. **Hero**: what it is and that it isn't printed. Stats: 200 of 250 L/min up the old can's drain, 2.4 kPa across the
   new can (13.3 for the version before), 15 m/s through the gate's gap at part throttle (about 4 with no gate).
2. **The 3D viewer**: the new can at full throttle with oil flight paths, embedded from
   `https://logs.geekopolis.com/blog/135i-aos-v32-3d/v33-oil-streamlines.html`. The caption says how to turn the oil paths on and links the
   full-screen view, the part throttle view (`v33-closed-streamlines.html`) and the film (`v33-oil-streamlines.mp4`).
3. **Why the old one passed oil** (`#old`): tight inlet, open drain, the gas takes the drain. Links the old can's
   viewer, `https://logs.geekopolis.com/blog/135i-aos-v32-3d/original-cap-streamlines.html`.
4. **What's different in the new one** (`#new`): the cutaway, then the flap, the jet and pad, the gate, the filter
   and vanes, the bigger clean side. Then the gate and pad close-up and the lid-off view.
5. **What the runs show** (`#results`), in this order:
   - Pressure: the two-row table against the version before, where the pressure goes, the finer mesh check.
   - The jet and the pad: speed at the pad face, how much of the flow goes through the pad, the part throttle jet.
   - Oil mist: the still of one-micron drops, the table of drops that got out, what it says.
   - The gate: shut at part throttle, not settled at full throttle.
   - The drains: gas down the drain under the pad, the loop through the sump.
6. **What they don't show** (`#limits`).
7. **Sources** (`#sources`): the published work the pad and the gate come from, each with what it supports.

## Standing rules

- The car is the red LS-swapped 135i. The page says "LS-swapped", as the intake post does.
- Nothing of the new can is printed or tested. Say so wherever a number could read as a result on the car.
- Keep simulated and hand-calculated numbers apart. Simulated: the pressures, the speed at the pad face, the flow
  through the pad and the drains, the drop counts, the force on the gate. Arithmetic (flow divided by area): the 15 and
  4 m/s jet speeds. By hand: the gate lifting at 155 Pa, which the simulation says is too low.
- Two cases only: 250 L/min with the gate held fully open, 40 L/min with it shut. Nothing in between is simulated, and
  there's no part throttle run without a gate, so the page doesn't claim what the gate is worth.
- Drop counts are out of 48 per size, with every wall sticky and the filter catching nothing. They're counts, not an
  efficiency: no percentages for the can as a whole. The figure in bold counts the pad's catch from a fibre model; the
  figure in brackets is with the pad catching nothing.
- On the finest mist the new can and the version before are a tie. Don't write it up as a win.
- The 2.4 kPa is with the gate fully open. Say so, because the gate may float part shut.
- "The version before" is the same layout without the pad, the gate or the bigger clean side. The page doesn't use
  version numbers; the viewer's own heading does.
- The half quart in 20 minutes is Matt's own figure for the old can.
- The 3D viewers and the film in `https://logs.geekopolis.com/blog/135i-aos-v32-3d/` are published separately and are not edited here. Link the
  viewers, not their results pages. They moved off the site on 2026-12-06 (GitHub Pages' 1 GB limit): new builds go
  to `/var/www/blog/135i-aos-v32-3d/` on the VPS, and `/135i-aos-v32-3d/` on the blog keeps only redirect pages.
- Published research gets linked in Sources with what it supports.

## Images

All in `assets/images/135i-aos/`.

- `airflow-v33.jpg`: the viewer's 3D canvas, cropped from a 1400 x 1000 headless Chrome capture of
  `https://logs.geekopolis.com/blog/135i-aos-v32-3d/v33-first-streamlines.html` on its "Whole separator" tab. The post's cover and header background.
- `oil-mist-1um.jpg`: the canvas of `https://logs.geekopolis.com/blog/135i-aos-v32-3d/v33-oil-streamlines.html`, same capture size, with Oil release
  set to Front inlet, Drop diameter 1 µm and Play oil flight paths ticked.
- `cutaway.jpg`: Fusion 360 capture of the new can cut through its middle along the clean-side port. Body grey,
  insert red, lid green, retainer blue. The light grey ring is a stand-in for the filter, drawn for the picture.
- `gate-and-pad.jpg`: Fusion 360 capture looking down at the jet with the lid hidden. Gate purple, pad yellow. The pad
  is a stand-in block the size of its pocket.
- `lid-off.jpg`: the same view of the whole can, cropped square.
