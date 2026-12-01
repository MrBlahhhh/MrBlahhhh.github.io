# TrackEncoder logger boards post: running order

Not a post. The running order for `2026-11-30-trackencoder-logger-boards.md`, whose page is
`_includes/trackencoder-boards-feature.html`. Its format follows the pressure CAN node post
(`PRESSURE-NODE-POST-ORDER.md`): same CSS (scoped `.teb` instead of `.pcn`), same tour and
schematic-sheet conventions.

The include is generated, schematics included, by the builder on hermes
(`~/work/trackencoder-boards-post/build.py`, sheets in `sheets.py`). Change the builder and rerun it
rather than editing the include by hand; the builder checks every drawn pin against each board's
KiCad netlist and refuses to write the page if one is wrong.

1. **Hero**: what the logger does (25 Hz GPS, 400 Hz gyro and accelerometer, listen-only CAN, BLE
   to the app, USB-C hub power) and the three boards in one line each; five stats; the three
   angled renders side by side (hero.jpg).
2. **Capabilities** (`#capabilities`): what all three share: GPS, motion, CAN, phone link, power,
   screen, processor, probe pads.
3. **Side by side** (`#compare`): one table, a column per board.
4. **What each costs in parts** (`#price`): single-unit parts prices per board, extended-part line
   counts, and the note on what is left out.
5. **The three boards** (`#boards`): for each of `#modules`, `#m9n`, `#smt`: a paragraph, the
   labelled top view (leader lines from part centres; label order chosen so no leaders cross and
   none passes over another dot), the angled render, four tiles.
6. **Choosing** (`#choose`): one tile per board.
7. **Schematics** (`#schematic`): legend, then per board an overview (blocks link to sheets), the
   sheet links and the sheets. Board 1: A1 Atom and GPS socket, A2 CAN. Board 2: B1 Atom and probe
   pads, B2 receiver supply and backup cell, B3 NEO-M9N, B4 antenna feed, B5 CAN. Board 3: C1 USB-C,
   fuse and 3.3 V, C2 ESP32-S3, C3 motion sensor, C4 GPS and antenna, C5 CAN and spare terminal, C6
   screen and status LED, C7 pin map and probe pads.
8. **Last line**: renders and drawings only; none has been made or powered.

## Standing rules

- As of 2026-11-30: board 1 is the plug-in module carrier rev B (39.0 × 31.7 mm), board 2 the
  AtomS3R carrier with a NEO-M9N, rev A (52.6 × 34.5 mm), board 3 the all-surface-mount board,
  rev A (59 × 50 mm). All routed and exported, none ordered.
- Describe the current designs only. No revision history or reasons for changes.
- Nothing has been built. Don't claim measured range, accuracy, current or fix times. Data-sheet
  figures are fine as data-sheet figures (NEO-M9N 25 Hz on four constellations; M10 25 Hz on one
  after its one-time high-clock setting, 18 Hz without; backup about five days at 45 µA).
- The boards' repository and the app's are private. Don't link them or name their scripts.
- Prices are one day's (2026-11-30): board-house parts from JLCPCB/LCSC public listings, the AtomS3R
  from DigiKey US ($17.50), the GPS breakout approximate (about $18). Update the date when they
  change.
- Schematic sheets: red rails, green signals, a dot on every junction, a hop where wires cross, tags
  for nets that leave the sheet, every part with its reference and value, every IC pin with its
  number, open pins marked with a cross. Check against the netlists whenever a board changes.

## Images

`assets/images/trackencoder-boards/`, rendered with kicad-cli from the board files, flattened onto
the page colour #0f1416:

- `hero.jpg` (1568 × 520) and `cover.jpg` (1568 × 882): the three angled renders at one scale.
- `mod-top.jpg`, `m9n-top.jpg`, `smt-top.jpg`: straight down, orthographic; the tours map board mm
  to pixels from the plain board's outline in the same render.
- `mod-iso.jpg`, `m9n-iso.jpg`, `smt-iso.jpg`: angled. Boards 1 and 2 carry stand-in box models for
  the Atom, the breakout, the receiver and the connectors; board 3 is bare (no part models).

Replace the renders with photos when a board is built.
