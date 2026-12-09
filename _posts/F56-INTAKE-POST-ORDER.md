# F56 intake CFD post: running order

Not a post. The running order for `2026-11-10-f56-cold-air-intake-cfd.md`, whose
page is `_includes/f56-intake-feature.html`. Add to this structure instead of
appending to the end.

1. **Hero**: what it is (printed snorkel and airbox, modelled port to coupler
   before printing), stats (355 CFM logged peak, coupler vacuum, loss change
   against the first design, cells per run), then the buy box (`#buy`, added
   2026-12-06): files on Cults3D for $50
   (cults3d.com/en/3d-model/tool/f56-mini-cold-air-intake-cone-filter-housing),
   printed to order through ryan3ddesigns@gmail.com (Matt's wife prints them; no
   printed price given, so the page asks for a quote).
2. **All six runs in 3D** (`#viewer`): the 3D flow viewer, iframe of `/f56-intake-3d/`, opens on the wider spout
   at 355 CFM. Moved up from The flow to straight under the hero on 2026-12-06 (Matt: "move the CFD tool up to the
   top").
3. **What it is** (`#parts`): the printed parts (snorkel in two pieces that bolt together across the arm;
   airbox as drum, cap and MAF neck on the H2S; the 256 mm bed set's extra splits, linked to `#small-printer`) and
   the mounts, two CAD renders
   side by side, then the top view, the wider housing and its inlet cutaway, then **The filter** (`#filter`): spec table
   for the KYOSTAR KD2045 the housing is sized to, linked to the Amazon listing
   Matt ordered (plain /dp/ address, no share tags). KD2045RD is the red one.
4. **How it was modelled** (`#model`): one model, real flows, mesh and solver,
   the filter assumption.
5. **The flow** (`#flow`): top and side videos of the wider spout at 355 and 563 CFM, then the older runs in a
   disclosure.
6. **What the wider spout changed** (`#results`): three-design totals, reverse-flow maps, loss by stretch,
   the housing section, the two housing slices, the snorkel slice and the MAF
   plane.
7. **Mounting it** (`#mounts`): front stud bosses only. No rear bracket and no TPU sleeves (Matt, 2026-12-08:
   "I'm not printing any brackets or anything. It's fine without them."): the drum hangs off its snorkel joint and
   the factory coupler on the MAF neck. Don't list a printed bracket or rear mount as part of the kit.
8. **What to print it in** (`#materials`, added 2026-12-07, Matt's request): a no-PLA warning box, then why the
   airbox is split into separate prints. The MAF neck is the only printed part after the filter, so it gets PPA-CF
   or a high-temperature nylon CF; the snorkel, drum and cap sit ahead of the filter and aren't
   mission critical, so ABS or ASA. The buy box's Cults3D card links here. Then **How hot each material can get**
   (`#material-temps`, 2026-12-07, Matt's request): softening (HDT, ISO 75 at 0.45 MPa) and melting temperature
   for PLA, ABS, ASA, PAHT-CF and PPA-CF (TPU dropped 2026-12-08 with the rear mounts), °F with °C, all from Bambu's own data sheets (linked PDFs under
   the table) so every material went through the same tests. The factory plastic around the intake is ABS (Matt's
   statement). Under the table: the engine and transmission computers sit right by the intake and protect
   themselves from heat, so the car shuts down long before the MAF neck materials soften (Matt, 2026-12-07). Kept
   to the neck materials: engine-bay computers are commonly rated to run above ABS's 189 °F softening point. Then
   **How the housing prints**
   (`#print-orientation`): drum, MAF neck and cap, each in the bed orientation its H2S file is saved in. Replaced
   2026-12-06: the old picture showed the earlier one-piece housing tipped 45°, which is not how it prints. The
   snorkel pieces' orientation isn't shown (no recorded orientation for the passenger piece). One line points
   256 mm bed printers to `#small-printer`.
   Then **Printing on a 256 mm bed** (`#small-printer`, added 2026-12-08, Matt's request): the second version for
   256 × 256 mm beds (X1C, P1S, X2D). Drum split into canister + spout, the snorkel's big piece into trunk + arm,
   each with a bolted M4 joint; every other part is the same file as the H2S set. Says it's not printed or fitted
   yet. Set picture, a print table, the four new pieces on 256 mm plates, both joints pulled apart, extra hardware.
   The buy box's Cults3D card has one line pointing here.
9. **Next** (`#next`), ending with a link to the pressure CAN node post as the board for measuring
   coupler and filter vacuum (added 2026-11-17, Matt's request). Say it isn't built; no sales wording.
10. **More F56 projects** (`#more-f56`, added 2026-12-08, Matt's request): three link cards to the brake duct cap,
   F5X Code and the shift light's F56 section (`#the-f56`). The same block is on each of those pages, linking to
   the other three; keep the four in step when one changes.

## Standing rules

- The filter's resistance is assumed (no published rating). Say so wherever a
  filter number appears.
- Flows: 355 CFM is the logged peak from my own car; 563 CFM is the 350 whp
  estimate. Don't present 563 as measured.
- "Coupler vacuum" includes the factory neck's velocity head, which the stock
  box pays too.

## How the pictures were made

- `cad-*.jpg`: Fusion 360 viewport captures of the final parts, scans hidden.
- `housing-section.jpg`: section through the drum axis of the exported first
  and final housings, filter outlines drawn from its catalogue sizes.
- `*-slice.jpg`, `final-maf-plane.jpg`: velocity on cutting planes from the CFD
  runs at 355 CFM (first design and final).
- `flow-*.mp4` and their posters: arrows traced through the solved velocity
  field from both ports, every arrow moving at the local air speed (slowed
  down), parts drawn see-through. Poster = a frame from each video.
- `/f56-intake-3d/` (3D flow viewer, 2026-12-06): built output, copied in from the intake project; don't edit it
  here. Six runs: first design, earlier spout and wider spout, each at 355 and 563 CFM. Arrows are traced through
  each run's solved velocity field from both ports, seeded in proportion to the inflow so the count per port follows
  the solved split. The panel numbers are the same totals as the results table. Parts are the CFD walls split at the
  flange joint, plus the filter's porous zone.
- `stud-bosses.jpg`: section through each front boss over the snorkel-off bay
  scan of the studs and support.
- `print-h2s-*.jpg`: renders of the current drum, neck and cap print files exactly as saved for the H2S, on a
  340 × 320 mm plate with a 20 mm grid, same camera for all three so the sizes compare.
- `bed256-{canister,spout,trunk,arm}.jpg`: renders of the four new 256 mm bed print files exactly as saved, on a
  256 × 256 mm plate with a 20 mm grid, same camera for all four.
- `bed256-set.jpg`: render of the 256 mm set in its car position, one colour per print.
- `bed256-drum-joint.jpg`, `bed256-arm-joint.jpg`: renders of each new joint with the two pieces pulled apart
  along the joint.
