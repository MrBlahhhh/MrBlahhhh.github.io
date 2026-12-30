---
title: "Touge plans back-road drives and keeps the group in sight"
date: 2026-09-16 00:00:00 -0400
last_modified_at: 2026-12-30 16:05:00 -0500
categories: car tech
tags: [touge, android, tablet, recording, highlights, navigation, offline, maplibre, pmtiles, valhalla, meshtastic, lora, esp-now, heltec, tpms, radar, valentine-one, waze, android-auto, kotlin, compose, openstreetmap, motorcycle, bronco, back-roads]
cover: /assets/images/touge/anime-tablet/cover.webp
lightbox: true
excerpt: "Plan a back-road drive, keep the group in sight and record the best bends. I’ll show you how I make a one-minute highlights reel with my own car, titles and telemetry on an Android tablet."
article_header:
  type: overlay
  theme: dark
  background_color: "#0B0D10"
  background_image:
    gradient: "linear-gradient(rgba(0, 0, 0, .25), rgba(0, 0, 0, .75))"
    src: /assets/images/touge/anime-tablet/cover.webp
---

<style>
.tg{--ink:#f5f8ff;--mute:#b0bcd1;--acc:#ff5270;--acc2:#43d8f3;--bg:#090c16;--card:#11172a;--line:#2d384e}
.tg *{box-sizing:border-box}
.tg .hero{margin:0 0 22px;padding:4px 0 8px;border-bottom:1px solid var(--line)}
.tg .hero h1{font-size:clamp(34px,6vw,64px);line-height:1;margin:0 0 10px;letter-spacing:-.02em}
.tg .hero p{font-size:clamp(17px,2.2vw,21px);color:var(--mute);max-width:52ch;margin:0}
.tg .reel{margin:22px 0 0;background:#000;border:1px solid var(--line);border-radius:16px;overflow:hidden;box-shadow:0 12px 34px rgba(0,0,0,.4)}
.tg .reel video{display:block;width:100%;height:auto;aspect-ratio:16/10;object-fit:contain;background:#000}
.tg .reel figcaption{background:var(--card)}
.tg .reel.titles video{aspect-ratio:16/9}
.tg .jump{display:flex;align-items:center;flex-wrap:wrap;gap:8px;margin:4px 0 14px}
.tg .jump a{display:inline-flex;align-items:center;min-height:44px;border:1px solid var(--acc2);border-radius:6px;padding:7px 13px;background:var(--card);color:var(--acc2);font-weight:700;text-decoration:none}
.tg .jump a:hover,.tg .jump a:focus-visible{background:var(--acc2);color:var(--bg)}
.tg [id]{scroll-margin-top:5rem}
.tg .stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin:22px 0 0}
.tg .stat{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px 16px}
.tg .stat b{display:block;font-size:28px;line-height:1;font-variant-numeric:tabular-nums;color:var(--ink)}
.tg .stat span{color:var(--mute);font-size:13px;letter-spacing:.04em;text-transform:uppercase}
.tg .k{display:inline-block;font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--acc);margin:0 0 6px}
.tg h2{font-size:clamp(26px,3.6vw,40px);letter-spacing:-.01em;margin:44px 0 6px}
.tg .lead{font-size:18px;color:var(--mute);margin:0 0 18px;max-width:64ch}
.tg .row{display:grid;grid-template-columns:1.25fr 1fr;gap:22px;align-items:center;margin:18px 0 26px}
.tg .row.flip{grid-template-columns:1fr 1.25fr}
.tg .row.flip figure{order:2}
.tg .row > *{min-width:0}
.tg figure{margin:0;background:var(--card);border:1px solid var(--line);border-radius:16px;overflow:hidden}
.tg figure img{display:block;width:100%;height:auto;cursor:zoom-in}
.tg .row.wide{grid-template-columns:1fr;gap:14px}
.tg .row.wide figure{order:0}
.tg figcaption a{white-space:nowrap;color:var(--acc2)}
/* TeXt binds the gallery only after the last lazy image loads. Until then, the full-size link covers the screenshot. */
.tg figure{position:relative}
.tg figure>img:not(.popup-image)+figcaption a::after{content:"";position:absolute;top:0;left:0;width:100%;aspect-ratio:8/5;cursor:zoom-in}
.tg figcaption{padding:10px 14px;font-size:13px;color:var(--mute);border-top:1px solid var(--line)}
.tg ul.tight{margin:0;padding-left:18px}
.tg ul.tight li{margin:4px 0}
.tg code{word-break:break-word}
.tg .grid3{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:14px;margin:14px 0 22px}
.tg .grid3.four{grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr))}
.tg .tile{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px}
.tg .tile b{display:block;font-size:17px;margin-bottom:4px;color:var(--ink)}
.tg .tile p{margin:0;color:var(--mute);font-size:15px}
.tg .tile a{color:var(--acc2)}
.tg .quote{border-left:4px solid var(--acc);padding:6px 16px;margin:18px 0;font-size:19px}
.tg .wire{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px;margin:14px 0 22px}
.tg .wire svg{width:100%;height:auto;display:block}
.tg .appicon{display:flex;gap:20px;align-items:center;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:18px;margin:14px 0 22px}
.tg .appicon img{width:112px;height:112px;border-radius:26px;flex:none;box-shadow:0 6px 18px rgba(0,0,0,.45)}
.tg .appicon p{margin:0;color:var(--mute)}
.tg .appicon b{color:var(--ink)}
.tg .last{margin-top:56px;padding-top:24px;border-top:1px solid var(--line)}
.tg .get{margin:0 0 30px;padding:20px;background:var(--card);border:1px solid var(--line);border-radius:16px}
.tg .steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:14px;margin:6px 0 14px}
.tg .step{display:flex;flex-direction:column;gap:8px;padding:16px;border:1px solid var(--line);border-radius:14px;background:var(--bg)}
.tg .step b{font-size:18px;color:var(--ink)}
.tg .step p{margin:0;color:var(--mute)}
.tg .num{display:inline-flex;align-items:center;justify-content:center;width:28px;height:28px;border-radius:50%;background:#c62b4c;color:#fff;font-weight:700}
.tg .btn{display:inline-flex;align-items:center;justify-content:center;min-height:44px;margin-top:auto;padding:10px 18px;border-radius:12px;background:#c62b4c;color:#fff !important;font-weight:700;text-decoration:none}
.tg .btn:hover{background:#ac1f3d}
.tg .note{margin:0;font-size:15px;color:var(--mute)}
@media (max-width:820px){.tg .row,.tg .row.flip{grid-template-columns:1fr}.tg .row.flip figure{order:0}}
@media (max-width:480px){.tg .appicon{flex-direction:column;align-items:flex-start}}
</style>

<div class="tg" markdown="1">

<div class="hero">
<nav class="jump" aria-label="Explore Touge">
<a href="#recording">Record video</a>
<a href="#highlights">Make a highlights reel</a>
<a href="#reel-titles">Design your titles</a>
<a href="#ride-together">Ride together</a>
<a href="#get-it">Get Touge</a>
</nav>
<p>I built Touge for the back roads where the group spreads out and cell service disappears. I can plan the drive, see the other cars and record the best bends. Back home I can turn the footage into a one-minute reel with my own titles and a photo of my car.</p>
<figure class="reel titles">
<video controls playsinline preload="none" width="960" height="540" aria-label="Five Touge opening and closing title designs" poster="/assets/images/touge/anime-tablet/touge-highlight-poster.png">
<source src="/assets/images/touge/anime-tablet/touge-highlight-themes.mp4" type="video/mp4">
</video>
<figcaption>Watch five openings and finishes in 26 seconds. Anime, Formula and Rally Stage come first. Coast road and Downhill use my #78 BMW 135i. This silent preview shows new artwork from the development build, with sample times and section counts. The Play test build already includes recording and highlights. Its title artwork can differ from what you see here.</figcaption>
</figure>
</div>

<div class="get" id="get-it">
<span class="k">Get Touge</span>
<p class="lead">Touge is in Google Play testing. Use the same Google account on your phone or tablet for both steps.</p>
<div class="steps">
<div class="step">
<span class="num">1</span>
<b>Join the test group</b>
<p>The group is open to anyone.</p>
<a class="btn" href="https://groups.google.com/g/tougenav" target="_blank" rel="noopener">Join the group</a>
</div>
<div class="step">
<span class="num">2</span>
<b>Get the app</b>
<p>Wait about 10 minutes, choose Become a tester and install from Google Play.</p>
<a class="btn" href="https://play.google.com/apps/testing/com.geekopolis.touge" target="_blank" rel="noopener">Get the app</a>
</div>
</div>
<p class="note">If Play says Touge is unavailable, check that you’re using the account that joined the group. New members may need to wait a few more minutes.</p>
</div>

I took the screenshots in landscape on a 1920 × 1200 Android tablet emulator. To get the same look, pick **Setup → Display & layout → Theme → Anime**. I use the dark palette and a flat map. Tap a screenshot to see it full size.

<h2 id="recording">Record a drive with the gauges in the picture</h2>

<p class="lead">I can leave the camera running for a whole track session or let Touge pick out the winding roads. On the tablet, I can check the camera framing without leaving the map.</p>

<div class="row">
<figure><img src="/assets/images/touge/anime-tablet/recording-setup.webp" width="1920" height="1200" alt="Setup with Recording selected, Record the drive on, a Test recording button and Tablet camera preview enabled" loading="lazy" decoding="async"><figcaption>The ten-second test checks that the saved file plays. <a href="/assets/images/touge/anime-tablet/recording-setup.webp" aria-label="Full size — Setup with Recording selected, Record the drive on, a Test recording button and Tablet camera preview enabled">Full size</a></figcaption></figure>
<div>
<span class="k">Start in Setup → Recording</span>
<ul class="tight">
<li>Turn on <b>Record the drive</b>. Video is off by default. The GPX track is separate.</li>
<li>Tap <b>Test recording</b> before setting off. Leave the warning sound on for a lost camera, low storage or a recording failure.</li>
<li>With <b>Tablet camera preview</b> on, you can hide the small live view without stopping the recording.</li>
</ul>
</div>
</div>

<div class="row flip">
<figure><img src="/assets/images/touge/anime-tablet/camera-modes.webp" width="1920" height="1200" alt="Good roads selected alongside Never and Always, with built-in camera, 1080p and 30 fps selected" loading="lazy" decoding="async"><figcaption>I’m using the built-in camera at 1080p and 30 frames per second. <a href="/assets/images/touge/anime-tablet/camera-modes.webp" aria-label="Full size — Good roads selected alongside Never and Always, with built-in camera, 1080p and 30 fps selected">Full size</a></figcaption></figure>
<div>
<span class="k">Choose when to film</span>
<ul class="tight">
<li><b>Good roads</b> watches for promising roads while the map is open and following the car. Panning the map or switching off the screen pauses that search.</li>
<li><b>Always</b> works like a dashcam, even with the screen off. <b>Never</b> disables automatic recording.</li>
<li>Pick the built-in camera, a compatible USB camera or a GoPro. The camera panel also handles pairing a supported DJI. Available resolutions and frame rates depend on the camera.</li>
</ul>
</div>
</div>

<div class="row wide">
<figure><img src="/assets/images/touge/anime-tablet/anime-video-layout.webp" width="1920" height="1200" alt="Anime video layout editor with the road map selected at 115 percent and a dashed rectangle over the road" loading="lazy" decoding="async"><figcaption>I moved the map and enlarged it to 115%. The dashed rectangle keeps the middle of the road clear. <a href="/assets/images/touge/anime-tablet/anime-video-layout.webp" aria-label="Full size — Anime video layout editor with the road map selected at 115 percent and a dashed rectangle over the road">Full size</a></figcaption></figure>
<div>
<span class="k">Make the video your own</span>
<ul class="tight">
<li>Under <b>Overlay look</b>, choose <b>Match the app</b> or give the recording its own theme. Tap <b>Edit card layout</b> to move and resize the gauges, then <b>Save</b>.</li>
<li>The editor uses sample readings. The gauges in the recording depend on your sensors and connected car data. Choose whether to include speed, your logo and microphone audio.</li>
</ul>
</div>
</div>

<div class="row flip">
<figure><img src="/assets/images/touge/anime-tablet/track-preview.webp" width="1920" height="1200" alt="An in-car recording playing in Preview with a corner ahead, the track map, pedal traces and gauges" loading="lazy" decoding="async"><figcaption>Playing an earlier recording from NCCAR. The gauges were drawn into this footage when it was recorded. <a href="/assets/images/touge/anime-tablet/track-preview.webp" aria-label="Full size — An in-car recording playing in Preview with a corner ahead, the track map, pedal traces and gauges">Full size</a></figcaption></figure>
<div>
<span class="k">Check the picture and timing</span>
<ul class="tight">
<li>With a compatible USB webcam, use <b>Camera exposure</b> to meter the road through the windshield. The stripes that flag washed-out areas stay in the preview.</li>
<li>If the picture arrives behind the gauges, use <b>Camera delay</b> to measure the lag.</li>
<li>Open <b>More → Recordings</b> to watch a drive or choose a clip. The same screen includes <b>YouTube Live</b> setup.</li>
</ul>
</div>
</div>

<h2 id="highlights">Turn a drive into a one-minute highlights reel</h2>

<p class="lead">This demo takes 3 minutes 16 seconds of video down to one minute. I used earlier track footage and seven example highlight markers to show how changing a selection changes the cut.</p>

<div class="row wide">
<figure><img src="/assets/images/touge/anime-tablet/recordings.webp" width="1920" height="1200" alt="Recordings with Length and Edit titles at the top, then a three-minute-sixteen-second demo drive with seven highlights and a Generate highlights reel button" loading="lazy" decoding="async"><figcaption>Set Length and Edit titles at the top. Generate highlights reel belongs to the drive below. <a href="/assets/images/touge/anime-tablet/recordings.webp" aria-label="Full size — Recordings with Length and Edit titles at the top, then a three-minute-sixteen-second demo drive with seven highlights and a Generate highlights reel button">Full size</a></figcaption></figure>
<div>
<span class="k">Find the controls before you drive</span>
<ul class="tight">
<li>Open <b>More → Recordings</b>. The <b>Highlights reel</b> panel is there even if you haven’t recorded anything yet.</li>
<li>On a drive with highlights, tap <b>Generate highlights reel</b>. Touge identifies moments while recording, so older drives without highlights won’t have that button.</li>
</ul>
</div>
</div>

<div class="row flip">
<figure><img src="/assets/images/touge/anime-tablet/reel-length.webp" width="1920" height="1200" alt="Reel length dialog with the one-minute preset selected and separate minutes and seconds fields" loading="lazy" decoding="async"><figcaption>I tapped 1 min, then Apply. Touge remembers the limit for next time. <a href="/assets/images/touge/anime-tablet/reel-length.webp" aria-label="Full size — Reel length dialog with the one-minute preset selected and separate minutes and seconds fields">Full size</a></figcaption></figure>
<div>
<span class="k">Length includes both titles</span>
<ul class="tight">
<li>Choose a preset from 30 seconds to 15 minutes, or type your own minutes and seconds.</li>
<li>With a three-second intro and two-second outro, my one-minute limit leaves 55 seconds for driving. A reel can finish earlier if there’s less usable footage.</li>
</ul>
</div>
</div>

<div class="row">
<figure><img src="/assets/images/touge/anime-tablet/twistiest-highlights.webp" width="1920" height="1200" alt="Twistiest roads selects two sequences of turns in driving order, with the Anime intro and outro enabled" loading="lazy" decoding="async"><figcaption>Two stretches of linked turns fit the minute, including the titles. <a href="/assets/images/touge/anime-tablet/twistiest-highlights.webp" aria-label="Full size — Twistiest roads selects two sequences of turns in driving order, with the Anime intro and outro enabled">Full size</a></figcaption></figure>
<div>
<span class="k">Start with the bends</span>
<ul class="tight">
<li><b>Twistiest roads</b> looks for runs of linked turns across the drive. The white bars below the estimate show where those selections came from.</li>
<li>The clips play in driving order. Tap <b>Preview</b> to watch one before deciding whether to keep it.</li>
</ul>
</div>
</div>

<div class="row flip">
<figure><img src="/assets/images/touge/anime-tablet/mixed-highlights.webp" width="1920" height="1200" alt="Mixed highlights selected with a marked moment and a twisty road listed beside the one-minute estimate" loading="lazy" decoding="async"><figcaption>With Mixed highlights, the first selection changes to a marked moment at 00:21. <a href="/assets/images/touge/anime-tablet/mixed-highlights.webp" aria-label="Full size — Mixed highlights selected with a marked moment and a twisty road listed beside the one-minute estimate">Full size</a></figcaption></figure>
<div>
<span class="k">Try a different cut</span>
<ul class="tight">
<li><b>Mixed highlights</b> prioritizes flags and tire-pressure drops, then considers turns, braking and lateral acceleration.</li>
<li>The estimate updates when I change the mix, the time limit or the titles. I can switch the intro and outro off to leave more room for footage.</li>
</ul>
</div>
</div>

<div class="row wide">
<figure><img src="/assets/images/touge/anime-tablet/exclude-highlight.webp" width="1920" height="1200" alt="Reel after excluding a marked moment, with high lateral G, a twisty road, hard braking and Undo exclusion visible" loading="lazy" decoding="async"><figcaption>I excluded the marked moment. The new cut includes a corner, a twisty section and a braking event. <a href="/assets/images/touge/anime-tablet/exclude-highlight.webp" aria-label="Full size — Reel after excluding a marked moment, with high lateral G, a twisty road, hard braking and Undo exclusion visible">Full size</a></figcaption></figure>
<div>
<span class="k">Swap a section without trimming by hand</span>
<ul class="tight">
<li><b>Exclude</b> takes that section out of the reel. Touge fills the space with other highlights if it can. The original recording stays intact.</li>
<li>Tap <b>Undo exclusion</b> to put it back. When the selection looks right, check <b>Edit titles</b> and tap <b>Create reel</b>.</li>
</ul>
</div>
</div>

<h2 id="reel-titles">Put your own car on the opening and closing titles</h2>

<p class="lead">Go to <b>More → Recordings → Edit titles</b>. I used one side-on photo of my 135i and gave the opening and finish different words.</p>

<div class="row flip wide">
<figure><img src="/assets/images/touge/anime-tablet/reel-titles.webp" width="1920" height="1200" alt="Reel titles with the 135i Track Day opening beside samples including Night run, Coast road and Mountain pass" loading="lazy" decoding="async"><figcaption>The sample thumbnails use my photo, so I can see which look suits the car. <a href="/assets/images/touge/anime-tablet/reel-titles.webp" aria-label="Full size — Reel titles with the 135i Track Day opening beside samples including Night run, Coast road and Mountain pass">Full size</a></figcaption></figure>
<div>
<span class="k">Pick a starting point</span>
<ul class="tight">
<li>Choose from 30 starting points under <b>Samples</b>. A tap applies the theme, words and motion. Your chosen photo stays in place.</li>
<li>Use <b>Intro</b> and <b>Outro</b> to check both ends. Pause the preview to read the smaller type.</li>
</ul>
</div>
</div>

<div class="row">
<figure><img src="/assets/images/touge/anime-tablet/reel-themes.webp" width="1920" height="1200" alt="Theme panel showing the Anime finish and thumbnail versions in Midnight, Coast, Alpine, Desert, Blueprint and Tape" loading="lazy" decoding="async"><figcaption>The reel can follow the app or have its own look. <a href="/assets/images/touge/anime-tablet/reel-themes.webp" aria-label="Full size — Theme panel showing the Anime finish and thumbnail versions in Midnight, Coast, Alpine, Desert, Blueprint and Tape">Full size</a></figcaption></figure>
<div>
<span class="k">Choose the theme</span>
<ul class="tight">
<li>Keep <b>App theme</b> to follow the map, or choose a look made for reels. Pick day, night or the same setting as the app.</li>
<li>The finish preview uses the section count from the three-part cut above.</li>
</ul>
</div>
</div>

<div class="row flip">
<figure><img src="/assets/images/touge/anime-tablet/reel-words.webp" width="1920" height="1200" alt="Words tab with NCCAR, 135i and Track Day for the intro, and Laps Complete for the outro" loading="lazy" decoding="async"><figcaption>The intro reads “135i Track Day” and the finish reads “Laps Complete.” <a href="/assets/images/touge/anime-tablet/reel-words.webp" aria-label="Full size — Words tab with NCCAR, 135i and Track Day for the intro, and Laps Complete for the outro">Full size</a></figcaption></figure>
<div>
<span class="k">Write your own titles</span>
<ul class="tight">
<li>Use <b>Words</b> to set the small tag and both headline lines. I put the date on the opening and the section count on the finish.</li>
<li>Touge leaves place names and map positions out of the titles unless you type them.</li>
</ul>
</div>
</div>

<div class="row wide">
<figure><img src="/assets/images/touge/anime-tablet/reel-photo.webp" width="1920" height="1200" alt="The original red number 78 BMW above the photo treatments, with Poster and Framed card selected for both titles" loading="lazy" decoding="async"><figcaption>The original photo is above the treatment choices. Poster turns it into the red and black print on the left. <a href="/assets/images/touge/anime-tablet/reel-photo.webp" aria-label="Full size — The original red number 78 BMW above the photo treatments, with Poster and Framed card selected for both titles">Full size</a></figcaption></figure>
<div>
<span class="k">Add the car</span>
<ul class="tight">
<li>Open <b>Photo → Choose a photo</b>. Match the theme, keep the original or try treatments such as Poster, Ink and Halftone.</li>
<li>Use a framed card or fill the screen. Show the picture at the start, the finish or both. Touge keeps a copy on this device.</li>
</ul>
</div>
</div>

<div class="row flip">
<figure><img src="/assets/images/touge/anime-tablet/reel-style.webp" width="1920" height="1200" alt="Style panel with Side slate, Livery wipe, lettering, colour, three-second intro and two-second outro controls" loading="lazy" decoding="async"><figcaption>My closing card uses a livery wipe, with three seconds for the intro and two for the outro. <a href="/assets/images/touge/anime-tablet/reel-style.webp" aria-label="Full size — Style panel with Side slate, Livery wipe, lettering, colour, three-second intro and two-second outro controls">Full size</a></figcaption></figure>
<div>
<span class="k">Set the pace</span>
<ul class="tight">
<li><b>Style</b> controls layout, transitions, lettering, colour and the time each title stays up.</li>
<li>Use <b>Save this design</b> on the Samples tab to name a look you want to reuse. Tap <b>Done</b> to keep your changes.</li>
</ul>
</div>
</div>

<p class="lead"><a href="{% post_url 2026-12-30-touge-highlights-reel-titles %}">See nine more title pairs and follow my step-by-step reel walkthrough</a>.</p>

## Ride together

I planned two Virginia drives, one from Tazewell to Marion and a round trip from Floyd to Woolwine. The roads are real. Demo mode moves the cars, including three simulated companions. I didn’t connect a radio or tire sensors for these screenshots.

Map data © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a>.

<div class="stats">
<div class="stat"><b>1 s</b><span>2.4 GHz update target</span></div>
<div class="stat"><b>32</b><span>radio slots per ride</span></div>
<div class="stat"><b>Up to 8</b><span>routes per leg</span></div>
<div class="stat"><b>½ mi</b><span>police corridor</span></div>
<div class="stat"><b>5</b><span>guidance modes</span></div>
<div class="stat"><b>16</b><span>app themes</span></div>
<div class="stat"><b>50 mi</b><span>radar radius</span></div>
<div class="stat"><b>0</b><span>accounts</span></div>
</div>

<p class="lead">On the tablet, the group card sits right under the next turn. I can see who’s falling behind without leaving the map.</p>

<div class="row wide">
<figure><img src="/assets/images/touge/anime-tablet/group-card.webp" width="1920" height="1200" alt="Group card beside the next turn, with a red MINI and three cars on the route near Frog Level" loading="lazy" decoding="async"><figcaption>Dave is 440 feet back. Ana and Kev are farther down the road. <a href="/assets/images/touge/anime-tablet/group-card.webp" aria-label="Full size — Group card beside the next turn, with a red MINI and three cars on the route near Frog Level">Full size</a></figcaption></figure>
<div>
<span class="k">Group card</span>
<ul class="tight">
<li>See each car's distance along the route and how old its position is. Off-route cars use straight-line distance.</li>
<li>Cars move smoothly between updates, then stop and fade if updates stop. Voice alerts warn about large gaps and silent cars.</li>
<li>The phone and tablet have the same controls. Background sharing keeps your position updating while you use another app.</li>
</ul>
</div>
</div>

<div class="row flip">
<figure><img src="/assets/images/touge/anime-tablet/road-reports.webp" width="1920" height="1200" alt="Six report buttons open over the map in Tazewell, with Police, Hazard, Crash, Heavy traffic, Road closed and Animal" loading="lazy" decoding="async"><figcaption>Tap Report, then choose what you saw. The route stays on screen. <a href="/assets/images/touge/anime-tablet/road-reports.webp" aria-label="Full size — Six report buttons open over the map in Tazewell, with Police, Hazard, Crash, Heavy traffic, Road closed and Animal">Full size</a></figcaption></figure>
<div>
<span class="k">Tap to report</span>
<ul class="tight">
<li>Report police, hazards, crashes, traffic, closures or animals in two taps. Undo is available afterwards.</li>
<li>Reports go to your ride over radio or cell. With WzSabre installed, they also go to Waze.</li>
<li>Nearby duplicates merge into one pin. Reports expire by type and survive an app restart.</li>
</ul>
</div>
</div>

<figure class="reel">
<video controls playsinline preload="none" poster="/assets/images/touge/anime-tablet/video-poster.webp">
<source src="/assets/images/touge/v3/touge-intro.mp4" type="video/mp4">
</video>
<figcaption>My original 18-second introduction to Touge, with sound. It shows an earlier version of the app.</figcaption>
</figure>

<span class="k">How positions travel</span>
<div class="wire">
<svg viewBox="0 0 900 330" role="img" aria-label="Group positions travel phone to radio over Bluetooth, radio to radio over a 2.4 GHz lane about once a second per car and over LoRa every five seconds, with the server over cell as the fallback">
<defs>
<marker id="pg" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="12" markerHeight="12" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#2e9e4f"/></marker>
<marker id="pb" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="12" markerHeight="12" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1e88e5"/></marker>
<marker id="po" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="12" markerHeight="12" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#e08a1e"/></marker>
<marker id="pw" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="12" markerHeight="12" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#9aa3ad"/></marker>
</defs>
<rect x="0" y="0" width="900" height="330" fill="#14181e"/>
<g font-family="system-ui,Segoe UI,Roboto,sans-serif" font-size="14" fill="#e9edf2">
<rect x="15" y="40" width="150" height="70" rx="12" fill="#0b0d10" stroke="#232a33"/><text x="90" y="68" text-anchor="middle">Your phone</text><text x="90" y="90" text-anchor="middle" fill="#9aa3ad" font-size="12">each new GPS fix</text>
<rect x="215" y="40" width="150" height="70" rx="12" fill="#0b0d10" stroke="#232a33"/><text x="290" y="68" text-anchor="middle">Your radio</text><text x="290" y="90" text-anchor="middle" fill="#9aa3ad" font-size="12">ESP32-S3 + SX1262</text>
<rect x="535" y="40" width="150" height="70" rx="12" fill="#0b0d10" stroke="#232a33"/><text x="610" y="68" text-anchor="middle">Their radio</text><text x="610" y="90" text-anchor="middle" fill="#9aa3ad" font-size="12">relays 2 hops / 3 hops</text>
<rect x="735" y="40" width="150" height="70" rx="12" fill="#0b0d10" stroke="#232a33"/><text x="810" y="68" text-anchor="middle">Their phone</text><text x="810" y="90" text-anchor="middle" fill="#9aa3ad" font-size="12">map, card, chat</text>
<line x1="165" y1="75" x2="213" y2="75" stroke="#9aa3ad" stroke-width="3" marker-end="url(#pw)"/><text x="189" y="64" text-anchor="middle" fill="#9aa3ad" font-size="11">BLE</text>
<line x1="685" y1="75" x2="733" y2="75" stroke="#9aa3ad" stroke-width="3" marker-end="url(#pw)"/><text x="709" y="64" text-anchor="middle" fill="#9aa3ad" font-size="11">BLE</text><text x="709" y="96" text-anchor="middle" fill="#9aa3ad" font-size="10">batched</text>
<line x1="365" y1="58" x2="533" y2="58" stroke="#2e9e4f" stroke-width="4" marker-end="url(#pg)"/>
<text x="450" y="18" text-anchor="middle" fill="#2e9e4f" font-size="12">2.4 GHz · about 1 new fix/s per car</text>
<text x="450" y="34" text-anchor="middle" fill="#9aa3ad" font-size="11">ESP-NOW · 32 slots · line of sight</text>
<line x1="365" y1="92" x2="533" y2="92" stroke="#1e88e5" stroke-width="3" stroke-dasharray="8 6" marker-end="url(#pb)"/>
<text x="450" y="112" text-anchor="middle" fill="#1e88e5" font-size="12">LoRa · 5 s target</text>
<text x="450" y="127" text-anchor="middle" fill="#9aa3ad" font-size="11">915 MHz · longer range</text>
<rect x="360" y="205" width="180" height="62" rx="12" fill="#0b0d10" stroke="#232a33"/><text x="450" y="231" text-anchor="middle">Your server</text><text x="450" y="252" text-anchor="middle" fill="#9aa3ad" font-size="12">signed, no accounts</text>
<path d="M90,110 C90,236 220,236 358,236" fill="none" stroke="#e08a1e" stroke-width="3" marker-end="url(#po)"/>
<path d="M542,236 C690,236 810,236 810,112" fill="none" stroke="#e08a1e" stroke-width="3" marker-end="url(#po)"/>
<text x="450" y="178" text-anchor="middle" fill="#9aa3ad" font-size="12">fresh radio positions preferred, cell fills gaps</text>
<text x="120" y="292" fill="#e08a1e" font-size="12">cell every 5 s with no radio</text>
<text x="120" y="310" fill="#e08a1e" font-size="12">every 30 s with one, to find a lost car</text>
<text x="580" y="292" fill="#9aa3ad" font-size="12">colours match the icons on the group card</text>
<text x="580" y="310" font-size="12"><tspan fill="#2e9e4f">green 2.4 GHz</tspan><tspan fill="#9aa3ad"> · </tspan><tspan fill="#1e88e5">blue LoRa</tspan><tspan fill="#9aa3ad"> · </tspan><tspan fill="#e08a1e">amber server</tspan></text>
</g>
</svg>
</div>

<p class="lead">Bluetooth connects the phone to its radio. Between cars, Touge uses 2.4 GHz, LoRa and cell.</p>

<ul class="tight">
<li><b>Bluetooth</b> connects each phone to its radio. Touge batches incoming car positions to reduce reads.</li>
<li>Heltec V3 and V4 radios with Touge firmware share positions over <b>2.4 GHz</b> using ESP-NOW. They aim for one update per second per car and can relay through other cars.</li>
<li>The <b>32 radio slots</b> let cars take turns. Simulations cover 25 to 29 cars, including joins, reboots and groups merging. Small groups can send up to four times a second when fresh GPS fixes are available.</li>
<li><b>LoRa</b> provides more range and up to three relay hops. The default target is five seconds. Larger groups need longer intervals.</li>
<li>The <b>cellular connection</b> shares positions through the ride server when radios are unavailable. With radios connected, periodic server checks help find cars outside radio range.</li>
<li>Updates use the ride's key. The app prefers fresh radio positions and rejects older copies from other links.</li>
</ul>

<div class="row">
<figure><img src="/assets/images/touge/anime-tablet/radio-timing.webp" width="1920" height="1200" alt="Group and radio settings with the one-second radio target, LoRa relay switch and five-second server interval" loading="lazy" decoding="async"><figcaption>The radio sets its own timing. The highlighted five seconds applies to the server. <a href="/assets/images/touge/anime-tablet/radio-timing.webp" aria-label="Full size — Group and radio settings with the one-second radio target, LoRa relay switch and five-second server interval">Full size</a></figcaption></figure>
<div>
<span class="k">Radio and server timing</span>
<ul class="tight">
<li>Open <b>Setup → Group &amp; radio</b> to check the 2.4 GHz target and turn on LoRa relay if you have a paired radio.</li>
<li>Choose how often to send your position to the server. This setting leaves the radio timing alone.</li>
<li>Once connected, open <b>Group radio chat and SOS</b> to check signal strength and how often each car is reporting.</li>
<li>Messages show whether they arrived directly, through relays or through the server.</li>
</ul>
</div>
</div>

<div class="row flip">
<figure><img src="/assets/images/touge/anime-tablet/group-markers.webp" width="1920" height="1200" alt="Three blue antennas on the group card and three colour-coded car markers around a hairpin" loading="lazy" decoding="async"><figcaption>The blue antennas show the link. The markers show where Dave, Ana and Kev are on the bend. <a href="/assets/images/touge/anime-tablet/group-markers.webp" aria-label="Full size — Three blue antennas on the group card and three colour-coded car markers around a hairpin">Full size</a></figcaption></figure>
<div>
<span class="k">Colours on the map and the card</span>
<ul class="tight">
<li>Green antennas mean 2.4 GHz, blue antennas mean LoRa, and amber bars mean the server.</li>
<li>Each car uses its rider's chosen model and colour. Old positions fade and show their age.</li>
</ul>
</div>
</div>

<div class="row">
<figure><img src="/assets/images/touge/anime-tablet/sharing.webp" width="1920" height="1200" alt="Group and radio panel with separate controls for sharing my position and keeping the server updated in the background" loading="lazy" decoding="async"><figcaption>I can check whether I’m sharing before I join a ride. <a href="/assets/images/touge/anime-tablet/sharing.webp" aria-label="Full size — Group and radio panel with separate controls for sharing my position and keeping the server updated in the background">Full size</a></figcaption></figure>
<div>
<span class="k">Sharing your position</span>
<ul class="tight">
<li><b>Share my position with the group</b> controls whether other drivers receive my location.</li>
<li>With sharing on, I can keep the server updated in the background while I switch to another app.</li>
</ul>
</div>
</div>

<div class="row flip">
<figure><img src="/assets/images/touge/anime-tablet/ride.webp" width="1920" height="1200" alt="Ride screen with a name field, Start a ride, Scan a QR code and Join from link" loading="lazy" decoding="async"><figcaption>I can start a ride here or join one from the driver’s invite. <a href="/assets/images/touge/anime-tablet/ride.webp" aria-label="Full size — Ride screen with a name field, Start a ride, Scan a QR code and Join from link">Full size</a></figcaption></figure>
<div>
<span class="k">Start or join a ride</span>
<ul class="tight">
<li>Start a ride, then invite people by QR code, link or radio. Each ride has its own key.</li>
<li>A separate QR code configures stock Meshtastic radios for the ride's channel.</li>
<li><b>Lock everyone out</b> replaces the key and invalidates old invites.</li>
<li><b>Send to group</b> shares your stops and points along your chosen route so the group follows the same roads.</li>
</ul>
</div>
</div>

<div class="row">
<figure><img src="/assets/images/touge/anime-tablet/mini-profile.webp" width="1920" height="1200" alt="Map profile preview of a red Mini Cooper S R53 with white hood stripes above the body colour swatches" loading="lazy" decoding="async"><figcaption>I gave the R53 white stripes so I can pick it out on the map. <a href="/assets/images/touge/anime-tablet/mini-profile.webp" aria-label="Full size — Map profile preview of a red Mini Cooper S R53 with white hood stripes above the body colour swatches">Full size</a></figcaption></figure>
<div>
<span class="k">Your car</span>
<ul class="tight">
<li>Choose a car, bike or trike. For models like the MINI you can pick the generation too.</li>
<li>Pick a body colour and preview your marker. On a MINI you can set the hood stripes separately.</li>
<li>Use <b>Save setup</b> in My Garage to keep the marker, camera settings, gauges, theme and logo together for this vehicle.</li>
</ul>
</div>
</div>

### The radio

<div class="row flip">
<figure><img src="/assets/images/touge/anime-tablet/meshtastic.webp" width="1920" height="1200" alt="First of four Meshtastic setup steps, searching for nearby radios with an option to use cellular" loading="lazy" decoding="async"><figcaption>Power up one radio per car. Its name will appear here when Touge finds it. <a href="/assets/images/touge/anime-tablet/meshtastic.webp" aria-label="Full size — First of four Meshtastic setup steps, searching for nearby radios with an option to use cellular">Full size</a></figcaption></figure>
<div>
<span class="k">Standard Meshtastic on LoRa</span>
<ul class="tight">
<li>Select a radio and pair using the PIN on its screen.</li>
<li><b>Configure this radio for the ride</b> sets the region, speed, three-hop limit, owner name and encrypted ride channel.</li>
<li>Choose Turbo, Short, Medium or Long. Short is the default. Slower settings trade airtime for range. Larger groups and relays need more airtime.</li>
<li><b>Done with this radio</b> leaves the ride, restores the stock name and channel, and unpairs it.</li>
<li>Hold the radio's button for four seconds to shut it down.</li>
<li>Stock Meshtastic nodes on the same channel can exchange LoRa positions. Touge firmware adds the 2.4 GHz link.</li>
</ul>
</div>
</div>

<div class="grid3 four">
<div class="tile"><b>Radio hardware</b><p>Touge supports the Heltec V3, V4 and Meshnology N30. For a V4, check whether the listing is the 22 or 28 dBm version and which antenna connections it includes.</p></div>
<div class="tile"><b>Install the firmware</b><p>Use the <a href="https://mrblahhhh.github.io/Touge-mesh-firmware/">web flasher</a> in Chrome or Edge over USB. Update preserves settings. Fresh install clears them. The firmware source is on <a href="https://github.com/MrBlahhhh/Touge-mesh-firmware">GitHub</a>.</p></div>
<div class="tile"><b>Radio GPS</b><p>A V4 with the GNSS expansion module can supply location to a tablet without GPS. Touge uses it when the device has no good fix.</p></div>
<div class="tile"><b>Other radios</b><p>Other compatible Meshtastic radios, including the T1000-E, provide LoRa. The 2.4 GHz link requires a supported V3 or V4 running Touge firmware.</p></div>
</div>

### Getting everyone in

<p class="lead">First setup covers your profile, the ride and offline maps.</p>

<div class="row">
<figure><img src="/assets/images/touge/anime-tablet/first-run.webp" width="1920" height="1200" alt="Your map profile in the Anime setup wizard, showing an illustrated night drive and a row of MINI models" loading="lazy" decoding="async"><figcaption>The first screen lets everyone choose the car the rest of the group will see. <a href="/assets/images/touge/anime-tablet/first-run.webp" aria-label="Full size — Your map profile in the Anime setup wizard, showing an illustrated night drive and a row of MINI models">Full size</a></figcaption></figure>
<div>
<span class="k">First run</span>
<ul class="tight">
<li>Set your name, vehicle and colour, then follow the guided radio picker if you're using a Meshtastic node.</li>
<li>Start or join a ride by link, QR code or radio invite. <b>Advertise</b> sends invites every 45 seconds for up to 15 minutes. Anyone in radio range can join while it's running.</li>
<li>Download maps if you want them offline. You can skip any setup step.</li>
</ul>
</div>
</div>

## Choose a route

<p class="lead">Touge found five ways from Tazewell to Marion. The choice came down to whether I wanted to spend 12 extra minutes for two more points on the TWIST scale.</p>

<div class="row flip wide">
<figure><img src="/assets/images/touge/anime-tablet/tazewell-marion.webp" width="1920" height="1200" alt="Five colour-coded routes to Marion with the blue 42-minute route selected and a TWIST score of 48" loading="lazy" decoding="async"><figcaption>The blue route takes 42 minutes to cover 32 miles, with a TWIST score of 48. <a href="/assets/images/touge/anime-tablet/tazewell-marion.webp" aria-label="Full size — Five colour-coded routes to Marion with the blue 42-minute route selected and a TWIST score of 48">Full size</a></figcaption></figure>
<div>
<span class="k">Route choice</span>
<ul class="tight">
<li>Compare up to eight routes per leg. Each gets a number, color, travel time and TWIST score based on bends, curve radius and junctions.</li>
<li>In <b>Twistiest</b>, when the scores are within two points, the quicker route comes first. That puts the 42-minute drive down VA 16 at the top of my list.</li>
<li>Valhalla calculates the routes using your driving preferences. Tap a destination name to change it.</li>
</ul>
</div>
</div>

<div class="row">
<figure><img src="/assets/images/touge/anime-tablet/marion-alternate.webp" width="1920" height="1200" alt="The same map with the orange second route selected, showing 54 minutes, 41 miles and a TWIST score of 50" loading="lazy" decoding="async"><figcaption>Tap the orange 2 to see how much extra driving those two TWIST points buy. <a href="/assets/images/touge/anime-tablet/marion-alternate.webp" aria-label="Full size — The same map with the orange second route selected, showing 54 minutes, 41 miles and a TWIST score of 50">Full size</a></figcaption></figure>
<div>
<span class="k">Try another road</span>
<ul class="tight">
<li>Tap a numbered route to change the selection. The orange route scores 50 instead of 48. At 54 minutes and 41 miles, it adds 12 minutes to the trip.</li>
<li>Check the road surface before you start. Touge marks gravel in brown and warns about it in road-focused modes. Missing surface data shows up as unknown.</li>
<li>Live traffic adds another option. Touge marks known closures in red and ranks those routes last.</li>
</ul>
</div>
</div>

## A different style for each leg

<p class="lead">Use highways to get there, back roads for the ride and the quickest way home.</p>

<div class="row flip">
<figure><img src="/assets/images/touge/anime-tablet/floyd-woolwine.webp" width="1920" height="1200" alt="Edit route screen with Woolwine first, Floyd second, Twistiest on the way out and Fastest coming back" loading="lazy" decoding="async"><figcaption>I set the trip to Woolwine to Twistiest and the return leg to Fastest. <a href="/assets/images/touge/anime-tablet/floyd-woolwine.webp" aria-label="Full size — Edit route screen with Woolwine first, Floyd second, Twistiest on the way out and Fastest coming back">Full size</a></figcaption></figure>
<div>
<span class="k">Trips</span>
<ul class="tight">
<li>Choose Fastest, Mixed, Back roads or Twistiest for each leg.</li>
<li>Start from your current location, Home or any place you choose.</li>
<li>Saved Touge plans keep their stops and leg styles. Reopen one with <b>Route it</b>, pick a new start and plan it again.</li>
</ul>
</div>
</div>

<div class="row wide">
<figure><img src="/assets/images/touge/anime-tablet/trip-preview.webp" width="1920" height="1200" alt="Preview on Woolwine Highway with two leg tabs, a 13-minute outbound leg and a 27-minute trip total" loading="lazy" decoding="async"><figcaption>The tabs switch legs. The whole trip stays at the bottom, 25 miles in 27 minutes. <a href="/assets/images/touge/anime-tablet/trip-preview.webp" aria-label="Full size — Preview on Woolwine Highway with two leg tabs, a 13-minute outbound leg and a 27-minute trip total">Full size</a></figcaption></figure>
<div>
<span class="k">A trip you can keep</span>
<ul class="tight">
<li>Build the trip in the regular route screen and compare the ways there.</li>
<li>Select the roads you want, then tap <b>Save</b> to keep the plan as GPX.</li>
<li>Tap <b>1 Woolwine</b> or <b>2 Floyd</b> to check a leg without losing the trip total.</li>
</ul>
</div>
</div>

## Edit a route

<p class="lead">Pick the roads you want by adding points on the map.</p>

<div class="row flip wide">
<figure><img src="/assets/images/touge/anime-tablet/route-editor.webp" width="1920" height="1200" alt="Four numbered pins on connected blue roads with Snap to roads enabled, Reverse and Close loop below the map" loading="lazy" decoding="async"><figcaption>Drag a pin to try another road before saving the route. <a href="/assets/images/touge/anime-tablet/route-editor.webp" aria-label="Full size — Four numbered pins on connected blue roads with Snap to roads enabled, Reverse and Close loop below the map">Full size</a></figcaption></figure>
<div>
<span class="k">Route editor</span>
<ul class="tight">
<li>Tap to drop pins along the road with <b>Snap to roads</b> on, or drag any pin onto another road.</li>
<li>Reverse the route, undo a pin or close it into a loop.</li>
<li>Save it as GPX or start navigation.</li>
</ul>
</div>
</div>

## Save, share and import your routes

<p class="lead">Keep a route you planned, send its GPX file or bring it back into Touge.</p>

<div class="row">
<figure><img src="/assets/images/touge/anime-tablet/saved-routes.webp" width="1920" height="1200" alt="Saved Tazewell to Marion and Floyd to Woolwine routes above recorded drives, each with Follow, Route it and share controls" loading="lazy" decoding="async"><figcaption>Both Virginia plans are saved. I can ride the same line again or recalculate from a new start. <a href="/assets/images/touge/anime-tablet/saved-routes.webp" aria-label="Full size — Saved Tazewell to Marion and Floyd to Woolwine routes above recorded drives, each with Follow, Route it and share controls">Full size</a></figcaption></figure>
<div>
<span class="k">Rides and routes</span>
<ul class="tight">
<li><b>Save</b> in the route chooser adds your planned route to Rides and routes. The same library holds recorded rides and imported GPX files.</li>
<li>The share button exports the GPX through Android's share sheet. <b>Import</b> opens the file picker so you can bring it into Touge again.</li>
<li><b>Follow</b> follows the saved road line, including roads missing from the map.</li>
<li><b>Route it</b> reopens a Touge plan's editable stops and leg styles, then calculates a route from the start you choose. An ordinary recorded track can also be routed with road names, lane guidance and rerouting.</li>
<li>The app keeps the latest 30 recordings. Imported files stay until you delete them.</li>
</ul>
</div>
</div>

## Drive it

<div class="row flip wide">
<figure><img src="/assets/images/touge/anime-tablet/navigation.webp" width="1920" height="1200" alt="A slight left coming up on a winding purple route, with the group card, radar and arrival time all visible on the tablet" loading="lazy" decoding="async"><figcaption>The next turn is 700 feet away. The smaller arrow underneath tells me what comes after it. <a href="/assets/images/touge/anime-tablet/navigation.webp" aria-label="Full size — A slight left coming up on a winding purple route, with the group card, radar and arrival time all visible on the tablet">Full size</a></figcaption></figure>
<div>
<span class="k">Turn by turn</span>
<ul class="tight">
<li>Spoken directions briefly lower the music. Lane arrows appear where the map includes lane data.</li>
<li>Anime uses ink outlines, screentone and speed lines. There are 16 app themes in <b>Setup → Display &amp; layout</b>, with separate day and night controls.</li>
<li>The map follows your direction of travel and holds its heading when you stop.</li>
<li>Speed limits work offline on a planned route. Without a route, Touge needs the server to look them up.</li>
<li>The ETA, remaining distance and TWIST score update as you drive.</li>
</ul>
</div>
</div>

## Off the route

<p class="lead">Miss a turn and you can rejoin your planned route or choose a new one.</p>

The prompt appears when you are at least a quarter mile off route, travelling at 10 mph or more, with a destination ahead.

<div class="grid3">
<div class="tile"><b>Back to my route</b><p>After a 30-second countdown, Touge connects you to the route ahead and keeps your remaining stops.</p></div>
<div class="tile"><b>New route to Marion</b><p>Recalculate to the destination, keeping your preferences for each remaining leg.</p></div>
<div class="tile"><b>Keep going</b><p>Dismiss the prompt. It returns after ten seconds if you are still well off route.</p></div>
</div>

<ul class="tight">
<li>Rejoining keeps the remaining route and stops, checks known closures, and uses that leg's driving style.</li>
<li>If no open connection is available, Touge offers a new route.</li>
</ul>

## Stops

<p class="lead">A card appears two miles before a stop with three choices.</p>

<div class="row">
<figure><img src="/assets/images/touge/anime-tablet/woolwine-stop.webp" width="1920" height="1200" alt="Stop ahead card 1.5 miles before Woolwine with Skip, Later and Go on" loading="lazy" decoding="async"><figcaption>At 1.5 miles out I can still move Woolwine to the end of the trip. <a href="/assets/images/touge/anime-tablet/woolwine-stop.webp" aria-label="Full size — Stop ahead card 1.5 miles before Woolwine with Skip, Later and Go on">Full size</a></figcaption></figure>
<div>
<span class="k">Stop ahead</span>
<ul class="tight">
<li><b>Skip</b> removes the stop and continues to the next one.</li>
<li><b>Later</b> moves it to the end of the trip.</li>
<li><b>Go on</b> keeps it. Ignore the card to continue as planned.</li>
</ul>
</div>
</div>

<div class="grid3">
<div class="tile"><b>Silent</b><p>On-screen directions only.</p></div>
<div class="tile"><b>Calm</b><p>Standard spoken directions.</p></div>
<div class="tile"><b>Brief</b><p>Just the direction and road name.</p></div>
<div class="tile"><b>Touge</b><p>Short, shouted Japanese corner calls. Requires a Japanese voice installed.</p></div>
<div class="tile"><b>Rally</b><p>Pace notes graded 1–6 by corner radius, with hairpins, crests, dips and cautions timed before turn-in.</p></div>
</div>

## Weather and road reports

<p class="lead">Weather radar and reports of police and hazards ahead.</p>

<div class="row flip">
<figure><img src="/assets/images/touge/anime-tablet/weather.webp" width="1920" height="1200" alt="Map of Tazewell with the next left in 250 feet and a round weather radar in the upper right" loading="lazy" decoding="async"><figcaption>The radar shows 25- and 50-mile rings. Its age appears just below the circle. <a href="/assets/images/touge/anime-tablet/weather.webp" aria-label="Full size — Map of Tazewell with the next left in 250 feet and a round weather radar in the upper right">Full size</a></figcaption></figure>
<div>
<span class="k">The top corner</span>
<ul class="tight">
<li>The status chip shows the active radio link, time, signal and battery. <code>GPS: radio</code> means the radio is supplying your location.</li>
<li>The Waze chip shows the last update and report count. It changes colour when updates are late. Tap it to browse reports.</li>
<li>The weather radar shows NEXRAD within 50 miles, with distance rings. It refreshes every five minutes or five miles, and supports a custom tile feed.</li>
</ul>
</div>
</div>

<div class="grid3">
<div class="tile"><b>Police ahead</b><p>Police alerts are filtered to within half a mile of the route or road ahead.</p></div>
<div class="tile"><b>Alert banner</b><p>See the road, distance, estimated arrival time, report age and confirmations.</p></div>
<div class="tile"><b>Nearby reports</b><p>The three nearest relevant police reports appear below the weather radar.</p></div>
<div class="tile"><b>Hazard warnings</b><p>Spoken warnings are filtered to your road and, when a heading is supplied, your direction of travel.</p></div>
<div class="tile"><b>Report age</b><p>Pins show their type and age, fade over time and expire according to the report type.</p></div>
<div class="tile"><b>Report details</b><p>Tap a pin for distance, age and confirmations.</p></div>
</div>

## Alerts you control

<div class="row">
<figure><img src="/assets/images/touge/anime-tablet/alert-controls.webp" width="1920" height="1200" alt="Separate map and voice controls for six alert categories, with 1.5 miles selected as the warning distance" loading="lazy" decoding="async"><figcaption>Here I’ve left traffic and animal reports on the map and turned off their spoken alerts. <a href="/assets/images/touge/anime-tablet/alert-controls.webp" aria-label="Full size — Separate map and voice controls for six alert categories, with 1.5 miles selected as the warning distance">Full size</a></figcaption></figure>
<div>
<span class="k">Map and voice, separately</span>
<ul class="tight">
<li>Each report type has separate map and voice switches on one screen.</li>
<li>Choose a warning distance from half a mile to two miles, with at least 20 seconds of notice at speed.</li>
<li>An optional chime comes before speech. Alerts with Voice on still play when turn guidance is silent.</li>
</ul>
</div>
</div>

## Valentine One Gen 2

<p class="lead">Show detector alerts on the map and change its logic mode automatically.</p>

<div class="row flip">
<figure><img src="/assets/images/touge/anime-tablet/detector.webp" width="1920" height="1200" alt="Devices and sensors settings with the Valentine One Gen 2 switch and the option to mute X and K bands in town" loading="lazy" decoding="async"><figcaption>The detector controls sit between tire pressures and car data in Setup. <a href="/assets/images/touge/anime-tablet/detector.webp" aria-label="Full size — Devices and sensors settings with the Valentine One Gen 2 switch and the option to mute X and K bands in town">Full size</a></figcaption></figure>
<div>
<span class="k">Valentine One</span>
<ul class="tight">
<li>Connect a Valentine One Gen 2 over Bluetooth to show signal direction, band, frequency and strength on the map.</li>
<li>Touge selects Advanced Logic (<b>L</b>) in dense urban areas and Logic (<b>l</b>) elsewhere. A manual change on the detector lasts until Touge changes modes or reconnects.</li>
<li>Extra muting covers saved false alerts, weak signals and speeds less than 10 mph over a known limit. X/K muting in town is optional.</li>
<li>Close JBV1 first. The detector connects to one app at a time.</li>
</ul>
</div>
</div>

## Tire pressure

<p class="lead">Watch tire pressure and temperature, with alerts for leaks.</p>

<div class="row">
<figure><img src="/assets/images/touge/anime-tablet/tire-sensors.webp" width="1920" height="1200" alt="Tires screen with front and rear wheel positions all marked Not bound" loading="lazy" decoding="async"><figcaption>Tap a wheel, then choose its sensor. All four slots are empty on the emulator. <a href="/assets/images/touge/anime-tablet/tire-sensors.webp" aria-label="Full size — Tires screen with front and rear wheel positions all marked Not bound">Full size</a></figcaption></figure>
<div>
<span class="k">Tire pressure</span>
<ul class="tight">
<li>Assign a supported Bluetooth sensor to each wheel. Touge works with Zeepin/TPMSII, DJTPMS and Tesla sensors.</li>
<li>Alerts cover pressure below 20 psi, a 2 psi/minute leak, a 10 psi drop from peak pressure, or temperatures above 158°F.</li>
<li>A red warning strip and spoken alert identify the tire.</li>
</ul>
</div>
</div>

## Maps, search, and your own server

<div class="row flip">
<figure><img src="/assets/images/touge/anime-tablet/map-packs.webp" width="1920" height="1200" alt="Map packs showing estimated download sizes for four radii and an installed Blue Ridge pack" loading="lazy" decoding="async"><figcaption>For this location, 25 miles needs 26 MB. A 100-mile radius needs 397 MB. <a href="/assets/images/touge/anime-tablet/map-packs.webp" aria-label="Full size — Map packs showing estimated download sizes for four radii and an installed Blue Ridge pack">Full size</a></figcaption></figure>
<div>
<span class="k">Map packs</span>
<ul class="tight">
<li>Download a state, a region such as Blue Ridge, an area around you or a corridor along your trip.</li>
<li>The app calculates the download size first. Multiple packs display together and share an offline search index.</li>
<li>Downloaded maps don't expire.</li>
</ul>
</div>
</div>

<div class="grid3">
<div class="tile"><b>Offline routing</b><p>Enable on-device routing to calculate routes without signal. It needs extra storage, about 300 MB for North Carolina. Touge uses the server when available and labels the route source.</p></div>
<div class="tile"><b>Live traffic</b><p>TomTom supplies traffic colours and incidents, refreshed every two minutes. Add a TomTom API key in settings. Duplicate closures from TomTom and Waze merge.</p></div>
<div class="tile"><b>Off-road mode</b><p>Routes on forest roads and tracks, including offline. It records your trail and lets you leave the planned route without reroute prompts.</p></div>
</div>

<div class="row">
<figure><img src="/assets/images/touge/anime-tablet/food-search.webp" width="1920" height="1200" alt="Food search along the route with five restaurants and the extra distance each stop would add" loading="lazy" decoding="async"><figcaption>Pizza Perfect is 32 miles ahead. The detour adds 0.9 miles. <a href="/assets/images/touge/anime-tablet/food-search.webp" aria-label="Full size — Food search along the route with five restaurants and the extra distance each stop would add">Full size</a></figcaption></figure>
<div>
<span class="k">Search</span>
<ul class="tight">
<li>Search all downloaded packs, including places outside the current map view.</li>
<li>Tap <b>Fuel</b>, <b>Food</b>, <b>Coffee</b> or <b>Views</b> while following a route. Each result shows how far ahead it is and how many miles the detour adds.</li>
<li>Recent and starred places appear before you type. Turn on <b>Independents only</b> to hide restaurants tagged as chains.</li>
</ul>
</div>
</div>

<div class="grid3">
<div class="tile"><b>Ride recording</b><p>Touge keeps a GPX track automatically. <a href="#recording">Set up video</a> or <a href="#highlights">turn a drive into a reel</a>.</p></div>
<div class="tile"><b>Waze reports</b><p>Install the WzSabre proxy app for Waze reports through SABRE, the same connection used by JBV1.</p></div>
<div class="tile"><b>Routing server</b><p>My Valhalla server covers four states, with FOSSGIS as a fallback elsewhere. A subscription of about $3/month covers the server, or you can enter your own Valhalla URL.</p></div>
</div>

## The settings screen

<p class="lead">The tablet keeps the category list on the left while I change settings on the right. If I forget where something lives, I use the search box at the top.</p>

<div class="row flip wide">
<figure><img src="/assets/images/touge/anime-tablet/theme-picker.webp" width="1920" height="1200" alt="Two-pane tablet Setup with Display and layout open and Anime selected among the illustrated theme previews" loading="lazy" decoding="async"><figcaption>Choose Display &amp; layout, then tap Anime. The check mark shows the active theme. <a href="/assets/images/touge/anime-tablet/theme-picker.webp" aria-label="Full size — Two-pane tablet Setup with Display and layout open and Anime selected among the illustrated theme previews">Full size</a></figcaption></figure>
<div>
<span class="k">Categories</span>
<ul class="tight">
<li>Settings are grouped into navigation, group and radio, sound, display, devices, recording, and app data.</li>
<li>Each category shows its current setup and any missing configuration. Less-used controls sit under Advanced.</li>
<li>Server addresses and keys have Save and Cancel buttons. Backup and restore transfers settings, including the ride key, to another device.</li>
</ul>
</div>
</div>

<div class="row">
<figure><img src="/assets/images/touge/anime-tablet/settings-search.webp" width="1920" height="1200" alt="Search results for radio in Setup, showing the Bluetooth connection, server check-in interval and ride settings" loading="lazy" decoding="async"><figcaption>Searching for “radio” brings up the connection and the 30-second server check-in together. <a href="/assets/images/touge/anime-tablet/settings-search.webp" aria-label="Full size — Search results for radio in Setup, showing the Bluetooth connection, server check-in interval and ride settings">Full size</a></figcaption></figure>
<div>
<span class="k">Search</span>
<ul class="tight">
<li>Search by setting name, category or current value.</li>
<li>Results show where the setting lives and what it's set to.</li>
</ul>
</div>
</div>

<div class="grid3 four">
<div class="tile"><b>Map distance</b><p>Choose how much road is visible, from a quarter mile to 15 miles.</p></div>
<div class="tile"><b>3D tilt</b><p>Set the tilt from 30 to 60 degrees, or switch to a flat map.</p></div>
<div class="tile"><b>Zoom when slowing</b><p>Automatically zoom closer as you approach a junction or stop.</p></div>
<div class="tile"><b>Car position</b><p>Move your car on the screen to leave more room ahead or behind.</p></div>
</div>

<div class="appicon">
<img src="/assets/images/touge/v3/app-icon.png" alt="Touge app icon with an orange S-curve mountain road on a dark charcoal background">
<p>Look for the orange switchback on the <b>Touge</b> icon.</p>
</div>

<div class="last">Want it? <a href="#get-it">Join the test group, then get the app</a>.</div>

</div>
