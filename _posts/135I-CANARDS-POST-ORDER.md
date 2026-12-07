# 135i front canards post: running order

Not a post. The running order for `2026-11-30-135i-front-canards-cfd.md`, whose page is
`_includes/135i-canards-feature.html`. Add to this structure instead of appending to the end.

1. **Hero**: two canards compared in CFD, neither printed. Stats: 17.2 and 12.9 lb of downforce per side, 9.1 and
   5.7 lb of drag, nothing printed.
2. **The airflow, side by side** (`#videos`): `canards-side-by-side.mp4`.
3. **Why the first try didn't work** (`#why`): the stacked cups, 2.7 lb per side at 125 mph, the air at the corner
   (83% of road speed, 33 degrees out, 15 up), the two rules (flares, end plates).
4. **The high-downforce canard** (`#v2`): shape, video, loads.
5. **The low-drag canard** (`#v3`): shape, video, loads.
6. **The numbers** (`#numbers`): the per-side table, the pair totals, the note that the drag is the canard's own.
7. **Mounting** (`#mounting`): tape, rivets on the high-downforce one, not drawn yet.
8. **What these runs don't show** (`#limits`).
9. **What's next** (`#next`).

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
- The 3D viewers live off the site, at `https://logs.geekopolis.com/blog/135i-canards/` (since 2026-12-06, to keep the
  site under GitHub Pages' 1 GB limit): the 100 mph viewer in `track100/`, the splitter viewer in `splitter/`, their
  `whole-flow/` data, the older `whole-flow/`, `dense-flow/` and `blade-flow/` data and the three canard videos.
  Link and embed them by that address. Their old addresses on the blog are redirect pages. New viewer builds go to
  `/var/www/blog/135i-canards/` on the VPS, not into this repo; the post's own pictures stay here.

## How the pictures were made

- Videos: streamlines traced through the saved fields of the two 165 mph runs, one orbit per shape. Re-encoded to
  1280x720 (side by side 1920x540, first 10 s only: its second half is the surface-pressure pass, left out because
  the cut body surfaces look rough).
- Posters: frames at 3 s (5 s for the side by side). `hero.jpg` is the high-downforce poster.
