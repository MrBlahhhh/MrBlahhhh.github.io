# Track intercom post: running order

Post: `_posts/2026-12-15-track-intercom.md`. Page: `_includes/track-intercom-feature.html`. Images: `assets/images/track-intercom/`. Checks: `tools/test_intercom.py`.

## Standing rules

- The page shows the current design only, the Rev B class-D box with the 2.0-inch screen and the magnetic breakaway. No earlier output stage, OLED, five-pin socket, earlier film or earlier board.
- First person, Matt as the right-seat instructor. He's hearing impaired and both seats use open helmet speakers, never sealed earpieces.
- Nothing has been built or bench-tested. The headset meter readings of December 16 are the only measurements. Every modelled figure says modelled.
- No prices. No names of tools, scripts or private repos, here or on the page.
- Published research the page leans on goes in the Sources list at the end.
- Screen mockups and app screenshots carry a caption saying the values are made up or demo data until there's a real unit.

## Sections

1. Hero: live screen mockup, why, status line, stats, jump links.
2. `#box` Two seats, one box. Tiles, the wireless helmet option, routing diagram.
3. `#flow` No buttons to forget. Power-on, silence and pairing rules, flow diagram.
4. `#screen` The 2.0-inch screen. Panel facts, moving live screen, pairing and fault screens, zone diagram, backlight table.
5. `#audio` Class-D audio. Signal path diagram, codec and DSP, why the MAX98306, the maximum trimmer, the output filter, driven earpiece wires, mic input, output table.
6. `#chips` The chips table.
6a. `#schematics` Drawn sheets in the house style: a clickable block overview, then one sheet per function with real references, values and pin numbers, every connection checked against the board netlist. The instructor's mic input is listed as identical to the driver's. Redraw them whenever the schematic changes.
6b. `#board` The board. Red renders of both faces (the lid side is drawn looking through the board), layout separations from the board's own checks, and the RF model's one miss on the driver's positive output.
7. `#power` Power and runtime. Power tree diagram, cell-fed boost, supervisor, standby, runtime table.
7a. `#case` The case. Front three-quarter render, lid face, left wall with both IMSA jacks and magnetic ports, screen section, port section with a plug attached, exploded view. All renders of the model; the screen in them shows the live page with made-up levels.
8. `#headsets` The helmets I measured. Measurement table, open speakers.
9. `#breakaway` IMSA plus a magnetic breakaway. Why, the bought round four-contact connector, port and plug renders, port and plug sections, adapter leads and the IMSA converter, pin-map diagram of both faces, where the shield goes, IMSA converter table. Renders and sections are drawn from the design, nothing printed.
10. `#setup` Setting it up.
11. `#app` The Android app. Four demo screenshots.
12. `#status` What's modelled and what's measured, bench checks.
13. `#sources` Sources.

## Second pass, once the hardware is drawn

Add these when the Rev B files land, in this order, and drop the status line's "go up here once they're drawn" sentence when the last one is in:

- In `#case`: rerender once the trimmers move, and a hatch view showing D MAX and I MAX.
- In `#breakaway`: the IMSA converter housing render, and the confirmed five-pin adapter map.
- After `#setup`: the assembly film, its video hosted off the repo.
- `#screen` and `#app`: swap the mockups for firmware screen renders and the app shots for the updated app.

## How each image was made

| File | How |
| --- | --- |
| `cover.jpg` | The live screen mockup scaled 1.2 times with nearest-neighbour onto a graphite background, 1800 × 1012, JPEG quality 90 |
| `screen-live.png`, `screen-pairing.png`, `screen-fault.png` | Screen mockups drawn at the panel's real 320 × 240 and scaled three times with nearest-neighbour. Every value on them is illustrative |
| `screen-live-levels.gif` | The live mockup with the level bars animated at 20 Hz, scaled twice. Illustrative levels |
| `app-connect.jpg`, `app-pairing.jpg`, `app-seats.jpg`, `app-settings.jpg` | Android emulator, the app's demo mode, portrait, DEMO banner visible. Resized to 720 wide, JPEG quality 84 |
| Diagrams (routing, flow, screen zones, signal path, power tree, pin map) | Inline SVG in the page, drawn from the Rev B design figures. The wide ones have a stacked phone version that swaps in below 600 px |
