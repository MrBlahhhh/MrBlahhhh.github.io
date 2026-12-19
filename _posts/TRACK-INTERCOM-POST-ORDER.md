# Track intercom post: running order

Post: `_posts/2026-12-15-track-intercom.md`. Page: `_includes/track-intercom-feature.html`. Images: `assets/images/track-intercom/`. Checks: `tools/test_intercom.py`.

## Standing rules

- The page shows the current design only: the Rev C board, a class-D box with the 2.0-inch screen, the magnetic breakaway, and the cell holder, cell protector and fuel gauge on the board. The page calls it Rev C. No earlier output stage, OLED, five-pin socket, earlier film, earlier board, earlier case or earlier phone-band figures, and no "Rev B" anywhere.
- First person, Matt as the right-seat instructor. He's hearing impaired and both seats use open helmet speakers, never sealed earpieces.
- Nothing has been built or bench-tested. The headset meter readings of December 16 are the only measurements. Every modelled figure says modelled.
- Phone hum on his existing intercoms comes from the phone near the box itself, not the cords. Don't say or imply the cords are the way in. The board's RF parts are described as design, not as proof of immunity, and the phone-band model is "being rerun on this board" with no method and no figures until it's done.
- No prices. No names of tools, scripts or private repos, here or on the page.
- Published research the page leans on goes in the Sources list at the end.
- Screen mockups and app screenshots carry a caption saying the values are made up or demo data until there's a real unit. Don't mock up charge and draw current until the firmware reads the gauge.
- Never publish a half-built section. A section that isn't ready for this board stays out of the page and waits at its hook.

## Sections

1. Hero: live screen mockup, why, status line, stats, jump links.
2. `#box` Two seats, one box. Tiles, the wireless helmet option, routing diagram.
3. `#flow` No buttons to forget. Power-on, silence and pairing rules, flow diagram.
4. `#screen` The 2.0-inch screen. Panel facts, moving live screen, pairing and fault screens, zone diagram, backlight table.
5. `#audio` Class-D audio. Signal path diagram, codec and DSP, why the MAX98306, the maximum trimmer, the output filter and the unfitted Zobel, driven earpiece wires, mic input, output table.
6. `#chips` The chips table.
6a. `#schematics` Drawn sheets in the house style: a clickable block overview, then one sheet per function with real references, values and pin numbers. Every connection and every pin is checked against the board netlist, and every off-sheet tag against the sheet it names. The instructor's mic input is listed as identical to the driver's. Redraw them whenever the schematic changes.
6b. `#board` The board. Three renders (battery side from the head corner, battery side and lid side head up, both true views of their faces), the layout's own numbers for the class-D stage, the quiet side, the cell and charge copper and the USB pair, then phone RF: the hum is a phone near the box, the model is being rerun on this board, and the design measures are listed as design.
7. `#power` Power and runtime. Power tree diagram, holder and protector, cell-fed boost, the fuel gauge, low cell and off, runtime table.
7a. `#case` Held back. The case is being redrawn around the Rev C board. It goes back in at its hook between `#power` and `#headsets`, with its jump link, when the new renders exist.
8. `#headsets` The helmets I measured. Measurement table, open speakers.
9. `#breakaway` IMSA plus a magnetic breakaway. Why, the bought round four-contact connector, plug render and section, the converters and the IMSA converter section, pin-map diagram of both faces, where the shield goes, IMSA converter table. Box-side port renders come back with the new case.
10. `#setup` Setting it up.
10a. `#film` Held back. The assembly film goes after `#setup`, its video hosted off the repo, when it's remade for the Rev C board and case.
11. `#app` The Android app. Four demo screenshots.
12. `#status` What's modelled and what's measured, bench checks.
13. `#sources` Sources.

## Putting a held-back section in

The page sources have a hook for each held-back section and its jump link. Switch it on in the page build and in `tools/test_intercom.py` (`CASE`, `FILM`) together, add its images to the test's image and link counts, then rebuild and run the test.

## Second pass, once the hardware is drawn

Add these in this order, and drop the status line's "being redrawn" and "being rerun" wording as each lands:

- `#case`: the Rev C case renders and text.
- In `#breakaway`: the box port render and port section on the new case, the IMSA converter housing render, and the confirmed five-pin adapter map.
- In `#board` and `#status`: the phone-band results for this board once the rerun is done.
- In `#power`: the runtime table rerun with the fuel gauge, the cell protector and the brighter LIVE light.
- After `#setup`: the assembly film.
- `#screen` and `#app`: swap the mockups for firmware screen renders and the app shots for the updated app, with charge and draw current once the firmware reads the gauge.

## How each image was made

| File | How |
| --- | --- |
| `cover.jpg` | The live screen mockup scaled 1.2 times with nearest-neighbour onto a graphite background, 1800 × 1012, JPEG quality 90 |
| `screen-live.png`, `screen-pairing.png`, `screen-fault.png` | Screen mockups drawn at the panel's real 320 × 240 and scaled three times with nearest-neighbour. Every value on them is illustrative |
| `screen-live-levels.gif` | The live mockup with the level bars animated at 20 Hz, scaled twice. Illustrative levels |
| `app-connect.jpg`, `app-pairing.jpg`, `app-seats.jpg`, `app-settings.jpg` | Android emulator, the app's demo mode, portrait, DEMO banner visible. Resized to 720 wide, JPEG quality 84 |
| `board-top.jpg`, `board-bottom.jpg`, `board-angle.jpg` | Red renders of the routed Rev C board, head up for the two flat views, each a true view of its face. The holder, the ESP32 module, the dials, the slide switch and a few small parts are stand-in bodies drawn to their data-sheet sizes. Resized to 1000 wide, JPEG quality 84 |
| `breakaway-plug.jpg`, `breakaway-plug-section.jpg`, `converter-imsa.jpg`, `converter-trac-com.jpg`, `converter-imsa-section.jpg` | Renders and sections of the plug and converters, drawn from the design. Nothing printed |
| Diagrams (routing, flow, screen zones, signal path, power tree, pin map) | Inline SVG in the page, drawn from the Rev C design figures. The wide ones have a stacked phone version that swaps in below 600 px |
