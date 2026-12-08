---
theme: ../../theme
colorSchema: dark
transition: none          # no page cross-fade by default: two identical frames cross-faded dip to black (4 Dec: slide 2's last frame to 3's still measured a dip); slides 3, 4, 5 and the credits fade
routerMode: hash
aspectRatio: 16/9
addons:
  - slidev-addon-videos
  - slidev-addon-stage
videos:
  repo: MindaugasSarpis/cern_outreach_talks
  release: videos-2026-00-00-mastertalk
  fit: cover
  transition: fade          # no dust, no pixels (owner, 4 Dec: "The pixels remind me of early pptx"); no clip leaves by exit="push"
stage:
  space: data/space.json
  palette: { base: blue, bg: '#000206' }   # a true black ground, as OpenData's
  sound: { hum: false, flight: false, clip: false }   # no hum, no transition sounds (house rule); the talk's own effects (setup/sfx.js) and the collision's play
  options: { reach: 30, nebula: 0.12, exposure: 1.1, vignette: 0.7, grain: 0.012, aberration: 0, bloom: 0.42, maxBufferWidth: 1920, density: 0.1 }   # maxBufferWidth: a Retina laptop draws at most 1920 wide (Innoday, the M2); density 0.1 (B3 fix): the ambient dust is 12 544 grains, not 123 904 (352²), since every slide of Acts 1-2 shows none of it (`ambient: 0`) and slide 3's 580 000 must stay under 600 000 with it; Act 3 puts it back to 1
  plugins: [lhcb]           # (Act 3, 4 Dec) LHCb's geometry (`src: lhcb-dense`), the cavern's floor and cradles, the person (emblem)
  check: { lang: en }       # the Shift+C check in English; stage.sound.labels left at the engine's English default
  motion: floor             # under reduced motion the world runs, floored; without WebGL2 the slides' recorded plates play (root CLAUDE.md)
title: MasterTalk
info: |
  A 90-minute seminar for the general public, in English, built act by act
  (docs/superpowers/specs/2026-12-03-mastertalk-seminar-design.md), as one
  flow (notes/storyboard-v2.md, 4 Dec; restructured 7 Dec, the talk's
  CLAUDE.md decisions 81-92). Act 1, Out: the zoom's first frame; the zoom
  from FTMC in Vilnius to the cosmic web as one clip, kept on the time of
  „Age of Wonder“; its last frame breaking into grains in a generated web the
  camera flies into; Cassini at Saturn. Act 2, In: the web back from black
  pouring into the funnel on Starfire, down to the CMB, the dive into an atom,
  the proton, the two recipes. Act 3, The machine, on „Age of Wonder“'s
  middle: the way in, the beam pipe, the crossing on a downbeat, LHCb in its
  real geometry, LHCb's people. Act 4, The answer, on a later section of the
  Starfire bed: the readout, the two triggers following our collision's
  packet, the data centre and the grid, the open data, 1964, how you know,
  the 2019 peaks with our collision's dot, the pentaquark's heartbeats, its
  three interiors. Act 5, What it gave: the LHC's ring and four strands to
  four inventions, on a drone. The Close: the globe of institutes, down onto
  Europe, the road, the dive to Vilnius, the flag, the recorded close and
  "Thank you" out of a collision on Starfire; then the credits.
lang: en                  # slides and notes; `pnpm talk lint` reads it
htmlAttrs:
  lang: en
duration: 90min           # the seminar (design, 3 Dec)
sources: notes
layout: default
steps: { crossing: 0 }   # (Act 3) for stage:check's count only: the collision (`crossing`, 82 624 grains) draws nothing until the beam pipe's slide (11 since 7 Dec) starts it on its own bus (components/lhc-opening/bus.js); that slide declares `crossing: 1` (as decision 25's funnel)
space: { path: [[0, { at: [30, 40, -70], dist: 18, yaw: 0, pitch: 0 }]], sway: 0, dim: 0, ambient: 0, hum: false }   # the takeover's pose from the first frame (Karjera's frame: the web, the funnel and the morph line up); the world black: "no blue in the back"
---

<!-- ACT 1, "Out" (notes/storyboard-v2.md, beat 1.1): the zoom's first frame as a still, frame 0 of the next slide's clip (SSIM 0.993), so the press that starts the clip shows no cut. The deck opens in silence; the press unlocks the audio. -->
<img class="act-still" data-full-bleed src="/figures/act1_zoom_first.jpg" alt="FTMC in Saulėtekis, Vilnius, from above" />

<!--
Picture: the first frame of act1_zoom_out.mp4 (FTMC, Google Earth; its attribution is in the frame).

(~0.5 min)
-->

---
space: { path: [[0, { at: [30, 40, -70], dist: 18, yaw: 0, pitch: 0 }]], sway: 0, dim: 0, ambient: 0, hum: false }   # the world rests at the takeover's pose under the clip. (4 Dec, the owner on the preview: the zoom hung again and again from its first seconds) no `recorded:` here: slaving the clip to the music (rate ±10 %, a seek past 1 s off) kept seeking the 60 fps clip while it buffered after the music's start on the press, so it re-buffered and hung; clip and music now start on the same press and run free
---

<!-- Beat 1.2: the zoom as one clip (4:13.45, 60 fps): FTMC, Vilnius, the clouds, the Earth, the Sun's glare, the stars, the Milky Way, other galaxies, the dark flight, the cosmic web (from 225.7 s). Its own low hum at 0.25; „Age of Wonder“ from the piece's 3.0 s starts with the clip, so the piece's arrival (clip 227.2 s) lands on the web. No advance-on-end: it waits for the press on its last frame, which is the next slide's still. -->
<img class="act-under" data-full-bleed src="/figures/act1_zoom_first.jpg" alt="" />   <!-- the clip's frame 0 under it, so its arrival shows no black whatever its load time -->
<VideoPlayer src="act1_zoom_out.mp4" :volume="0.25" />
<StageSoundtrack src="audio/wonder_out.m4a" :level="0.45" start />   <!-- (4 Dec, the owner on the preview: "I don't hear age of wonder") `start`, not `:clip-at="0"`: begun on the press's arrival like slide 3's, not from an animation frame after it, where the browser refused play() and the track waited for the next press (slide 3); the clip runs free of it (no space.recorded) -->

<div class="nums scrim stack" style="--d1: 0s">   <!-- one number at a time, each while its scale is on screen (time codes read off the clip's frames, 4 Dec) -->
  <AtClip :at="56" :until="61"><p><b>12 756</b><span>km</span></p></AtClip>
  <AtClip :at="61" :until="73"><p><b>384 400</b><span>km</span></p></AtClip>
  <AtClip :at="73" :until="104"><p><b>150 000 000</b><span>km</span></p></AtClip>
  <AtClip :at="104" :until="160"><p><b>4.2</b><span>light-years</span></p></AtClip>
  <AtClip :at="190" :until="203"><p><b>100 000</b><span>light-years</span></p></AtClip>
  <AtClip :at="203" :until="225"><p><b>2 500 000</b><span>light-years</span></p></AtClip>
</div>

<!-- facts: earth-diameter-12756-km, moon-distance-384400-km, earth-sun-distance-150-million-km, proxima-centauri-4-25-light-years, milky-way-100000-light-years, andromeda-2-5-million-light-years -->

<!--
Numbers, by the clip's time: the Earth's diameter 56–61 s (the Earth's disc filling the frame); the Moon's distance 61–73 s (the Earth shrinking to a crescent); the Sun's distance 73–104 s (the Sun's glare sweeping past, then the Sun one star with its spikes); the nearest star, Proxima Centauri (4.25 light-years), 104–160 s (the Sun one star among others, then the stars streaking); the Milky Way across 190–203 s (the whole spiral, then edge-on); the Andromeda galaxy's distance 203–225 s (the galaxy a speck, the dark flight).
Sources: NSSDCA Earth, Moon and Sun fact sheets (NASA); NASA Science, Proxima Centauri, the Milky Way, Hubble's Andromeda (M31).

(~4.5 min: the clip runs 4:13)
-->

---
space:
  sway: 0
  dim: 0
  ambient: 0
  hum: false
  steady: true   # no twinkle: the grains hold the picture's light
  clock: music   # the world and the flight keep „Age of Wonder“'s time
  path:   # Innoday's flight (23 Oct) through the web in depth, storyboard v2: 29 s at dist 33, not 25.2 (Karjera's review: 25.2 went through a strand); (7 Dec, the owner: no flat image at the end) from 49 s on through the knot and past the picture's far depth (90 units from its pose) into the generated web beyond, looking deeper in, then a drift there: the camera never returns to the picture's viewpoint, where the still showed soft with straight edges. (rc.6, B3 fix: the first two keys hold the picture's pose while the still dissolves, 0.45 + 2.4 s, as the seamless look wants, in place of B2's cameraRate hold; every later key 3 s on, so the flight keeps its wall times)
    - [0, { at: [30, 40, -70], dist: 18, yaw: 0, pitch: 0 }]
    - [3, { at: [30, 40, -70], dist: 18, yaw: 0, pitch: 0 }]
    - [11, { at: [30.6, 40.8, -86], dist: 40, yaw: 30, pitch: 10 }]
    - [18, { at: [30.6, 40.8, -86], dist: 30, yaw: 70, pitch: 4 }]
    - [25, { at: [10, 36, -112], dist: 34.5, yaw: 60.5, pitch: 2.5 }]
    - [32, { at: [-10, 38, -128], dist: 33, yaw: 61.4, pitch: -6.8 }]
    - [39, { at: [30.6, 40.8, -86], dist: 34.2, yaw: -107.1, pitch: 5.4 }]
    - [49, { at: [30.6, 40.8, -86], dist: 54.9, yaw: -9, pitch: 5.4 }]
    - [66, { at: [30, 40, -176], dist: 22, yaw: 8, pitch: 4 }]
    - [96, { at: [27, 40.5, -182], dist: 20, yaw: 16, pitch: 3 }]
transition: fade   # 3 → 4: a fade through black, a real change of place (storyboard FB)
steps: { cosmos: 1 }   # the generated web round the frame, coming in as the camera leaves the picture's viewpoint (setup/cosmos.js)
---

<!-- Beat 1.3: the zoom's last frame (the clip's own, SSIM 0.985) breaks into 300 000 grains (the engine's <StageTakeover>, look "seamless" since rc.6: the still's own grains at the pose, so the switch does not show, rc.2's bright cloud once the camera moves, its border fraying), and the `cosmos` builder's 280 000 grains stand round it in depth (station `web`); the camera flies through the web, through the knot and on into the generated web beyond the picture's depth, and drifts there (7 Dec). A low swell as the still breaks; „Age of Wonder“'s climax (piece 284.0 s) sends a flare through the filaments (<WebCues>, music.accent on the audio clock). 300 000 grains, not rc.5's 500 000, so the slide stays under ~600 000 with the web round it (storyboard decision 5): size 2.84 (2.2/√0.6, the engine's rule for a share of the grains) and gain 0.5, set 4 Dec on shots against rc.5's 500 000 at size 2.2, gain 0.42 (the hand-over's mean luma 46 at gain 0.42, 59 at 0.52, 56 at 500 000). Visual fixes, 4 Dec: under `seamless` `gain` and `size` are the world grains' only (the pose is the overlay's, the still), and at 0.5 the world set burnt into a white slab seen from the side (4-8 % of the frame at luma >= 200; Innoday's and Karjera's web 0.02-0.42 %); gain 0.3 and the picture's depth 12-90 camera units (near 12, far 90; was 14-46) make it a deeper, dimmer cloud: 0.5-1.0 % at 20-50 s (with the uniform web), the hand-over at the pose SSIM 0.967. -->
<StageTakeover src="figures/act1_web_last.jpg" look="seamless" :n="300000" :size="2.84" :gain="0.3" :near="12" :far="90" alt="The cosmic web" />
<StageSoundtrack src="audio/wonder_out.m4a" :level="0.4" resync tail="audio/wonder_out.m4a" />
<WebCues />

<div class="nums scrim" style="--d1: 0s">   <!-- (4 Dec, visual fixes) up 1-12 s while the picture's pose holds and the camera sets out, gone before the flight (talk-quality 4.4: the camera holds still while text is up); AtClip without a clip runs on the slide's time less 3 s -->
  <AtClip :at="-2" :until="9" still><p><b>46 000 000 000</b><span>light-years</span></p></AtClip>
</div>

<!-- facts: observable-universe-radius-46-gly -->

<!--
Number: the distance to the edge of the observable universe (a radius), on entry.
Picture: the web from a cosmological simulation (NCSA Advanced Visualization Lab, "Cosmic Bubble Bath"), its grains placed in depth along each pixel's line of sight; round it a generated web in the frame's colours (filaments, clusters, voids, warm gas), not a real map of the sky; the flight through it, 66 s, then a drift inside it.
Sources: Davis & Lineweaver 2004 (arXiv astro-ph/0310808).

(~2.5 min)
-->

---
space: { path: [[3, { at: [30, 40, -70], dist: 19.5, yaw: 0, pitch: 0 }]], sway: 0, dim: 1, ambient: 0, hum: false }   # the world to black under the clip; the camera cut, unseen, from inside the web to the picture's pose, where the next slide opens on the generated web alone
transition: fade
steps: { cosmos: 0 }   # the web fades out (1 s) and waits, built, for slide 5
---

<!-- Beat 1.4: Cassini at Saturn, then the Grand Finale's dives (1:47, NASA/JPL; its own score at 0.8). The clip is 1920×810: letterboxed, its number in the black band below. No <StageSoundtrack>: „Age of Wonder“ fades out under Cassini's score. -->
<VideoPlayer src="act1_cassini_dives.mp4" fit="contain" :volume="0.8" transition="fade" />

<div class="nums" style="--d1: 0s; bottom: 6px">   <!-- in the 69 px band below the 1920×810 picture -->
  <AtClip :at="5"><p><b>1 400 000 000</b><span>km</span></p></AtClip>
</div>

<!-- facts: saturn-sun-distance-1432-million-km -->

<!--
Number: Saturn from the Sun (1 432 million km), at 0:05.
Sources: NSSDCA Saturn fact sheet (NASA).

(~2.5 min: the clip runs 1:47)
-->

---
space:
  sway: 0
  dim: 0
  ambient: 0
  hum: false
  clock: music   # the world, the morph and the camera keep Starfire's time
  cameraRate: [[0, 1], [11, 1], [11.3, 0]]   # (7 Dec, slides 5 and 6 merged) the camera drifts back from the web's pose while the web comes up from black, reaches the first key at 11 s and waits there for the morph: <FunnelMorph> lets its clock run again on the morph's start (Starfire's first heard downbeat, file 12.0 s, 12 s after the slide opens), so the keys from 11.6 s count from the morph's start (about camera 11.15 s); any other arrival lets it run at once
  path:   # from the web's pose (where slide 4 cut the camera under the black) a slow drift back while the web comes up; then, timed from the morph's start (M = 11.15 on the camera clock), out to the side while the grains fly (M + 3.5 s), beside the funnel's middle as its body lands (M + 6) and its mesh (M + 9), and low beside the mouth (Karjera's pose, M + 14), so the funnel forms seen from the side, as Innoday's did
    - [0, { at: [30, 40, -70], dist: 19.5, yaw: 0, pitch: 0 }]
    - [11, { at: [30, 40, -70], dist: 21, yaw: 0, pitch: 0 }]
    - [11.6, { at: [30, 40, -70], dist: 21, yaw: 0, pitch: 0 }]
    - [14.6, { at: [30, 40, -108], dist: 40, yaw: -35, pitch: 10 }]
    - [17.2, { at: [30, 40, -119], dist: 30, yaw: -58, pitch: 9 }]
    - [20.2, { at: [30, 39.5, -121], dist: 26, yaw: -70, pitch: 8 }]
    - [25.2, { at: [30, 39.3, -120.5], dist: 23.5, yaw: -78, pitch: 7 }]
transition: fade
steps: { cosmos: 2, funnel: 1 }   # the generated web whole, up from black over 1.5 s (Act 2's morph takes its grains); `funnel: 1` mirrors <FunnelMorph>, which shows the funnel on 5 and 6 (funnel.js reads no step): so slidev-stage-check counts its 212 982 grains on these two slides only
---

<!-- Beats 2.1 and 2.2 (one slide since 7 Dec: no second visit to the web after Cassini): the generated web comes up from black at the picture's pose, alone (cosmos step 2), and Act 2's music starts inside the press: the Starfire bed from its downbeat 27 (bed 81.8 s, public/audio/starfire_act2.m4a), its downbeats heard from 12 s in. The web's grains pour into the funnel: <FunnelMorph> (setup/FunnelMorph.vue) starts funnel.js's morph on Starfire's first heard downbeat (music.accent on the audio clock; `max-wait` 12.5 s lets it wait for the one at 12.0 s, `no-music` 12 s keeps the same timing without music): the 200 000 cosmos grains in view, nearest the web's knot first, fly into the funnel's shape, the knot first (the Big Bang, the CMB disk, then the bell to the mouth), the other 80 000 fade; the funnel's own grains resolve, then its mesh lands three bars later with a low settle (setup/sfx.js), and the number appears. Reached any other way (a jump, a step back) the funnel stands whole. -->
<StageSoundtrack src="audio/starfire_act2.m4a" :level="0.4" start resync tail="audio/starfire_act2.m4a" />   <!-- (7 Dec) from Cassini nothing plays (slide 4 has no soundtrack): `start` begins Starfire from its top inside the press -->
<StageSoundtrack src="audio/starfire_act2.m4a" :level="0.4" :clip-at="0" />   <!-- (Act 3) re-arms Act 2's bed when stepped back into from Act 3 (its track fades out, this one starts); with Starfire already playing it does nothing, and the line above sets the level -->

<div class="nums scrim" style="--d1: 0s">
  <FunnelMorph :max-wait="12.5" :no-music="12"><p><b>13 800 000 000</b><span>years</span></p></FunnelMorph>
</div>

<!-- facts: universe-age-planck-2018 -->

<!--
Number: the age of the Universe (13.787 ± 0.020 billion years, Planck 2018), as the funnel's mesh lands.
Picture: the generated web round the zoom's last frame, in the frame's colours (slide 3's builder, setup/), coming up from black after Cassini; on the music's first heard downbeat it pours into the history of the Universe as a funnel in grains (the NASA/WMAP "timeline of the universe" figure): the Big Bang a point at the narrow end, the CMB disk (the Planck map), the dark ages, the first stars, the galaxies, today's web at the mouth.
Sources: Planck 2018 results VI (A&A 641, A6).

(~2.5 min)
-->

---
space:
  sway: 0
  dim: 0.1
  ambient: 0
  hum: false
  path:   # Innoday 4 then 5: from the side in at the mouth and down the axis, past today's web, the galaxies, the first stars and the dark ages, to the CMB disk
    - [0, { at: [30, 39.3, -120.5], dist: 23.5, yaw: -78, pitch: 7 }]
    - [4, { at: [30, 39, -119], dist: 25, yaw: -72, pitch: 13 }]
    - [12, { at: [30, 40, -112], dist: 6, yaw: 0, pitch: 0 }]
    - [24, { at: [30, 40, -128], dist: 6, yaw: 0, pitch: 0 }]
    - [30, { at: [30, 40, -136], dist: 9.5, yaw: 0, pitch: 0 }]
steps: { cosmos: 0 }   # the web has gone into the funnel
---

<!-- Beat 2.3: down the funnel to the CMB disk; the number at 31 s, once the camera stands before the disk. Since 7 Dec the next slide fades through black into CERN's animation from its first frame (decision 93). -->
<StageSoundtrack src="audio/starfire_act2.m4a" :level="0.4" start resync tail="audio/starfire_act2.m4a" />
<StageSoundtrack src="audio/starfire_act2.m4a" :level="0.4" :clip-at="0" />   <!-- (Act 3) re-arms Act 2's bed when stepped back into from Act 3 (its track fades out, this one starts); with Starfire already playing it does nothing, and the line above sets the level -->

<AfterFlight :delay="31">
<div class="nums scrim" style="--d1: 0s">
  <p><b>380 000</b><span>years</span></p>
</div>
</AfterFlight>

<!-- facts: cmb-formed-380000-years-esa -->

<!--
Number: the Universe's age when the CMB was released (about 380 000 years after the Big Bang).
Picture: the funnel from inside, back in time to the CMB disk: the Planck 2018 SMICA-noSZ map (ESA and the Planck Collaboration), the northern Galactic hemisphere, smoothed to 1 degree, in WMAP-like colours.
Sources: ESA, Planck and the cosmic microwave background.

(~2.5 min)
-->

---
transition: fade   # 6 → 7 (7 Dec, the owner: "transition to slide 8 I didn't understand, should start from the beginning of that clip"): a fade through black from the CMB disk into CERN's animation from its own first frame
space: { path: [[0, { at: proton }]], sway: 0, dim: 1, ambient: 0, hum: false }   # under the clip the world cuts to the proton's pose (the clip's quarks are where the triplet will stand), black
steps: { funnel: 0 }   # (B3 fix) the funnel hidden from here on (FunnelMorph's span), for the check's count
---

<!-- Beat 2.4 (7 Dec, decision 93): CERN's "Voyage into the world of atoms" in its version without labels (OPEN-VIDEO-2018-007-003) from its own first frame to 116.5 s, at 1x (videos/clips/atoms_voyage.sh): a photo of a person, then down through skin, the carbon atom, the nucleus, a proton and its quarks; CERN's scale bar filled from the ground, its grey ground fading to black round the proton over 101.5-107.5 s, so the last frame is slide 8's still (SSIM 0.993 against act2_quarks_last.jpg). Silent: Starfire plays on. Its first frame stands under the player (.act-under), so its arrival shows no black. Before 7 Dec: act2_dive_atoms_clean2.mp4 (videos/clips/dive_atoms.sh: a take diving into the CMB disk, then CERN's from the carbon atom at 1.5x). -->
<img class="act-under" data-full-bleed src="/figures/act2_voyage_first.jpg" alt="" />
<VideoPlayer src="act2_atoms_voyage.mp4" muted />
<StageSoundtrack src="audio/starfire_act2.m4a" :level="0.35" start resync tail="audio/starfire_act2.m4a" />
<StageSoundtrack src="audio/starfire_act2.m4a" :level="0.35" :clip-at="0" />   <!-- (Act 3) re-arms Act 2's bed when stepped back into from Act 3 (its track fades out, this one starts); with Starfire already playing it does nothing, and the line above sets the level -->

<div class="nums soft stack" style="--d1: 0s">   <!-- (4 Dec, visual fixes) `soft`, not `scrim`: the scrim's oval smudged the animation's grey ground behind 0.1 nm -->
  <AtClip :at="72" :until="77"><p><b>0.1</b><span>nm</span></p></AtClip>
  <AtClip :at="107.5"><p><b>0.84</b><span>fm</span></p></AtClip>
</div>

<!-- facts: atom-size-0-1-nm-bohr-radius, proton-charge-radius-0-84-fm-codata-2022 -->

<!--
Numbers, by the clip's time: an atom's size (about 0.1 nm; hydrogen's is twice the Bohr radius, 0.106 nm) 72-77 s, while the carbon atom fills the frame; the proton's charge radius (0.84 fm, CODATA 2022) from 107.5 s, the proton on black.
Picture: CERN's animation "Voyage into the world of atoms" (2018, Daniel Dominguez; the version without labels, OPEN-VIDEO-2018-007-003) from its first frame, a person, through skin and the carbon atom to the nucleus, a proton and its quarks; no words or scale bar on the frames.
Sources: CODATA 2022 (NIST): the Bohr radius, the proton rms charge radius.

(~2.5 min: the clip runs 1:56)
-->

---
space:
  sway: 0
  dim: 0
  ambient: 0
  hum: false
  cameraRate: [[0, 0], [4, 0], [6, 1]]   # still while the still lets go into grains (0.45 + 2.4 s), then the pull-back
  path:   # the proton's pose (the clip's framing), then back to twice the distance, turned, so the triplet stands before the picture's grains; then a drift
    - [0, { at: [138.8, 300, 0], dist: 7.7, yaw: 0, pitch: 0 }]
    - [12, { at: [138.8, 300, 0], dist: 15.4, yaw: 20, pitch: 4 }]
    - [30, { at: [138.8, 300, 0], dist: 16.5, yaw: 24, pitch: 5 }]
---

<!-- Beat 2.5: the clip's last frame (its own, SSIM gated) becomes 300 000 grains (the engine's <StageTakeover>, the overlay look: from the pose the grains are the still, an invisible switch). On the first heard downbeat after the dissolve (<DownbeatCue>, music.accent) the baryon `triplet` gathers where the clip's quarks were, three low tones glide into one chord (setup/sfx.js converge), and the numbers come; then the camera pulls back and turns. The picture's grains lie in the triplet's plane (near 7.2, far 8.2: the triplet stands 7.7 from the pose), so the picture's quarks stay under the triplet's as the camera moves (in the default 14-46 depth they stood apart: six quarks on screen); `turned: cloud` lets its dimmer grains go dark as the camera turns, so the proton's skin and the triplet remain. -->
<StageTakeover src="figures/act2_quarks_last.jpg" :n="300000" :near="7.2" :far="8.2" turned="cloud" alt="A proton and its three quarks" />
<StageSoundtrack src="audio/starfire_act2.m4a" :level="0.3" start resync tail="audio/starfire_act2.m4a" />
<StageSoundtrack src="audio/starfire_act2.m4a" :level="0.3" :clip-at="0" />   <!-- (Act 3) re-arms Act 2's bed when stepped back into from Act 3 (its track fades out, this one starts); with Starfire already playing it does nothing, and the line above sets the level -->

<div class="nums scrim" style="--d1: 0s; --d2: 5s">
  <DownbeatCue :after="2.85" :set="{ baryon: 1 }" sound="converge"><p><b>3</b><span>quarks</span></p><p><b>1</b><span>%</span></p></DownbeatCue>
</div>

<!-- facts: proton-neutron-three-quarks, proton-mass-quarks-1-percent -->

<!--
Numbers: a proton is three quarks (two up, one down); their masses are about 1 % of the proton's mass, the rest the energy of their motion and of the gluons that bind them.
Picture: the proton's picture (the clip's last frame) in grains, and the proton in colour charge: three quarks, each a ball of grains in its colour, held by gluon curls.
Sources: home.cern, The Standard Model; Yang et al., PRL 121, 212001 (2018), via BNL.

(~2.5 min)
-->

---
space:
  sway: 0
  dim: 0
  ambient: 0
  hum: false
  path:   # a 3 s flight from wherever slide 9 left the camera to the two recipes side by side (the meson left, the baryon right), then a slow drift; (4 Dec, visual fixes) dist 8, not 10, so each form stands about a third of the frame high and the baryon's right quark stays inside the frame (6.5 cut it) (at 10 the act ended on two small dim clusters, mean luma 1.9)
    - [3, { at: [135, 300, 0], dist: 8, yaw: 0, pitch: 3 }]
    - [60, { at: [135, 300, 0], dist: 8.6, yaw: 4, pitch: 4 }]
steps: { meson: 1, baryon: 1 }
---

<!-- Beat 2.6: the two recipes, a quark and an antiquark (a meson) beside the three quarks of the proton (a baryon), Karjera's `triplet` builder at Tokyo's families station. The bed rides down; Act 2 ends here. -->
<StageSoundtrack src="audio/starfire_act2.m4a" :level="0.2" start resync tail="audio/starfire_act2.m4a" />
<StageSoundtrack src="audio/starfire_act2.m4a" :level="0.2" :clip-at="0" />   <!-- (Act 3) re-arms Act 2's bed when stepped back into from Act 3 (its track fades out, this one starts); with Starfire already playing it does nothing, and the line above sets the level -->

<!--
Picture: the two ways quarks make particles: a quark and an antiquark (a meson, left), three quarks (a baryon, right), each in colour charge.

(~1.5 min)
-->

---
transition: fade   # 10 → 11: a fade through black, a real change of place (storyboard FB: from inside a proton to Geneva)
space: { path: [[3, { at: [0, -400, 0], dist: 7, yaw: 90, pitch: 0 }]], sway: 0, dim: 1, ambient: 0, hum: false }   # the world black under the clip; the camera cut, unseen, to the beam pipe slide's first pose, inside the beam pipe looking along it
steps: { meson: 0, baryon: 0, det: 0, globe: 0 }
---

<!-- ACT 3, "The machine" (since 7 Dec, decision 94: act3_way_in_vac.mp4, 75.4 s, videos/clips/way_in_vac.sh): act3_way_in.mp4's first 31.84 s unchanged (CERN from above and the ring with CERN's own names, a zoom-dissolve into the tunnel, a zoom-dissolve into the dipole cutaway, into one beam pipe's bore), then a dissolve into CERN's "Vacuum Anim [inside a beam pipe]" (CERN-VIDEO-2019-050-008, the scene after its dipole) with its captions, labels, readouts and gauge panel removed (vac_clean.py): the pipe full of air molecules (32.2-37 s), pumping and cool-down at 2x, the gas leaving the inside and freezing onto the cold walls at 1x (50.4-61.6 s), the pipe empty from 64.9 s, the beam's bunches through it from 65.3 s, a push into the pipe's open end on the beam line (71.3 s) fading to black (72.6-74.9 s); the scene's ground keyed down to black (luma 16): dark to dark into the beam pipe slide. Silent; „Age of Wonder“'s middle (Act 3's bed) starts on the press. No advance-on-end. -->
<VideoPlayer src="act3_way_in_vac.mp4" muted :controls="false" />
<StageSoundtrack src="audio/wonder_act3.m4a" :level="0.3" :clip-at="0" />   <!-- `:clip-at="0"`, not `start`: `start` begins a track only with nothing playing, so Act 2's Starfire (the recipes' slide) went on under Act 3 (the walk, 4 Dec); with clip-at 0 the entry fades the other track out (1.2 s) and starts this one inside the press (rc.7) -->
<Clock off />

<div class="nums scrim stack" style="--d1: 0s">   <!-- 27 km while the ring is drawn (clip 8.6-11.4 s), −271.3 °C while the dipole's cryostat is open (22-30 s), 10⁻¹⁰ mbar while the beam runs through the emptied pipe (65.4-71.1 s, 7 Dec); time codes read off the clip's frames -->
  <AtClip :at="8.6" :until="11.4"><p><b>27</b><span>km</span></p></AtClip>
  <AtClip :at="22" :until="30"><p><b>−271.3</b><span>°C</span></p></AtClip>
  <AtClip :at="65.4" :until="71.1"><p><b>10<sup>−10</sup></b><span>mbar</span></p></AtClip>
</div>

<!-- facts: lhc-geneva-27km-100m-four-experiments, cern-lhc-cold, lhc-vacuum-moon -->

<!--
Numbers: the LHC's ring, 27 km round, 100 m under the fields near Geneva; its superconducting magnets at 1.9 K (−271.3 °C).
Picture: CERN from above (the library's cern_overview_short.mp4, CERN), the tunnel (CERN-FOOTAGE-2022-013-001, from 2:35), an LHC dipole cut open to its two beam pipes (CERN-VIDEO-2019-050-008, its first 10.8 s), then into one pipe's bore. CERN's burned-in names (CERN, LHC, the four experiments) and the dipole's small labels are kept, as ruled on 27 Oct.
Sources: home.cern, "The Large Hadron Collider".

(~3 min: the clip runs 75 s)
Vacuum: the beam pipes at 10⁻¹⁰ to 10⁻¹¹ mbar, almost as rarefied as the Moon's surface (home.cern, "A vacuum as empty as interstellar space"); the clip's second half is CERN's own animation of the pump-down (CERN-VIDEO-2019-050-008).
-->

---
transition: fade   # 11 → 12: dark to dark (storyboard DD): the clip's black, then the world opening inside the pipe
space:
  sway: 0
  dim: 0
  ambient: 0
  hum: false
  rate: [[0, 1.4], [1.78, 1.4], [2.58, 0]]   # the pilot's run-in (18 Oct): the bunches run in and stop about 0.27 world-s short of each other
  cameraRate: [[0, 1], [5.5, 1], [6, 0]]
  path:   # inside the pipe looking along the beam (where the clip's bore left the eye), then out to the side, the pipe across the frame
    - [0, { at: [0, -400, 0], dist: 7, yaw: 90, pitch: 0 }]
    - [5, { at: [0, -400.55, 0], dist: 5.5, yaw: 0, pitch: 4 }]
steps: { det: 0, globe: 0, crossing: 1 }
---

<!-- Beat 3.2, the pilot's station 2 (18 Oct) in Act 3: the two bunches run in from both ends of the beam pipe (the shared lhc-collision, this talk's 2012 event, now in LHCb's true proportions: scale 1.2, stretch 1) and stop short of each other; the camera comes out of the pipe to its side and holds while the numbers come. The collision's swell starts with the run (components/lhc-opening/sound.js). -->
<Crossing name="crossing" start />
<StageSoundtrack src="audio/wonder_act3.m4a" :level="0.3" start resync tail="audio/wonder_act3.m4a" />
<StageSoundtrack src="audio/wonder_act3.m4a" :level="0.3" :clip-at="0" />   <!-- (Act 4) re-arms Act 3's bed when stepped back into from Act 4 (as Act 2's slides do); a no-op with it playing -->
<Clock :from="-25" unit="ns" />

<div class="nums seq" style="--d1: 6s; --d2: 16s; --d3: 26s">   <!-- (7 Dec, the visual review) one number at a time beside the clock: each gives way to the next, 10 s apart; the last stays -->
  <p><b>25</b><span>ns</span></p>
  <p><b>2 500</b><span>bunches</span></p>
  <p><b>160 000 000 000</b><span>protons</span></p>
</div>

<!-- facts: cern-lhc-collisions, lhc-bunch-milky-way -->

<!--
Numbers: about 2 500 bunches in each beam, up to 160 billion protons in a bunch, two bunches meeting every 25 ns. The clock in the corner: 25 ns before the crossing.
Sources: home.cern, "The Large Hadron Collider".

(~2 min)
-->

---
space:
  sway: 0
  dim: 0
  ambient: 0
  hum: false
  rate: 0         # world and camera held where the beam pipe's slide left them, until <CrossingCue> lets them go on the music
  cameraRate: 0
  path:   # the pilot's crossing (18 Oct), its seconds now from the release (the crossing at 1.5 s, on a downbeat)
    - [0, { at: [0, -400.55, 0], dist: 5.5, yaw: 0, pitch: 4 }]
    - [1.5, { at: [0, -400, 0], dist: 2.3, yaw: 16, pitch: 6 }]
    - [5, { at: [0, -400, 0], dist: 2.0, yaw: -24, pitch: 13 }]
    - [7.5, { at: [2.4, -400.6, 0], dist: 6.0, yaw: -30, pitch: 12 }]
    - [10, { at: [3.4, -400.9, 0], dist: 8.4, yaw: -32, pitch: 13 }]
steps: { det: 0, globe: 0 }
---

<!-- Beat 3.3: the crossing. <CrossingCue> (setup/CrossingCue.vue) picks the bed's next heard downbeat at least 2.4 s ahead and, 1.5 s before it (music.accent on the audio clock), lets the bunches run in so they cross on it: the collision's thump with the downbeat, the bed ducked from a bar before; then time nearly stops (bullet time, the camera orbiting), and after 3.5 s the debris flies out through the detector. The clock: −25 ns to 0 at the crossing, 63 ns as the debris reaches the last muon station. -->
<CrossingCue />
<StageSoundtrack src="audio/wonder_act3.m4a" :level="0.3" start resync tail="audio/wonder_act3.m4a" />
<StageSoundtrack src="audio/wonder_act3.m4a" :level="0.3" :clip-at="0" />   <!-- (Act 4) re-arms Act 3's bed when stepped back into from Act 4 (as Act 2's slides do); a no-op with it playing -->
<Clock :from="-25" unit="ns" />

<div class="nums seq" style="--d1: 13s; --d2: 23s">   <!-- (7 Dec, the visual review) one number at a time beside the clock -->
  <p><b>65</b><span>particles</span></p>
  <p><b>30 000 000</b><span>crossings/s</span></p>
</div>

<!-- facts: lhcb-hlt1-30mhz, lhcb-muon-m5-18p8m -->

<!--
Numbers: the 65 particles of this collision (its good tracks); 30 million crossings a second with collisions in them at LHCb (Run 3).
The event: CERN Open Data record 28040 (LHCb 2012, 8 TeV, DIMUON stream, CC0), run 124143, event 39463039, 29 July 2012; an anti-Λb⁰ → J/ψ p̄ K⁺ candidate, our own selection (setup/main.ts).
Sources: CERN Open Data record 28040; LHCb Starterkit, Run 3 data flow; arXiv:1005.2585 (M5 at 18.8 m, the clock's 63 ns).

(~2.5 min)
-->

---
space:
  sway: 0
  dim: 0
  ambient: 0
  hum: false
  path:   # from where the crossing's slide left the camera, back through the detector as its parts light, to the whole of it with the cavern's floor and a person at the muon wall's foot; then a slow turn toward side on
    - [0, { at: [3.4, -400.9, 0], dist: 8.4, yaw: -32, pitch: 13 }]
    - [8, { at: [9, -401.2, 0], dist: 20, yaw: -26, pitch: 12 }]
    - [16, { at: [11.5, -401.5, 0], dist: 27, yaw: -20, pitch: 9 }]
    - [70, { at: [11.5, -401.5, 0], dist: 26, yaw: -8, pitch: 7 }]
steps: { det: 1, globe: 0 }
---

<!-- Beat 3.4: LHCb in its real geometry (the kit's lhcb plugin, `src: lhcb-dense`, 446 400 grains from LHCb's DD4hep description via HSF Phoenix; true proportions, scale 1.2 and stretch 1, as Innoday's close) lights behind a front running out from the collision, part by part; the cavern's floor, the cradles the sub-detectors stand on, and a 1.83 m person in grains at the muon wall's foot (Innoday's, 22 Oct) come with it; the camera pulls back through it. -->
<Crossing name="crossing" :lead="40" />
<StageSoundtrack src="audio/wonder_act3.m4a" :level="0.36" start resync tail="audio/wonder_act3.m4a" />
<StageSoundtrack src="audio/wonder_act3.m4a" :level="0.36" :clip-at="0" />   <!-- (Act 4) re-arms Act 3's bed when stepped back into from Act 4 (as Act 2's slides do); a no-op with it playing -->
<Clock :from="63" unit="ns" />

<div class="nums" style="--d1: 17s; --d2: 18.2s">
  <p><b>100</b><span>m</span></p>
  <p><b>18.8</b><span>m</span></p>
</div>

<!-- facts: lhcb-100m-below-ground, lhcb-muon-m5-18p8m, lhcb-detector-size -->

<!--
Numbers: LHCb stands 100 m below ground near Ferney-Voltaire; the last muon station is 18.8 m from the collision.
Picture: LHCb's Run 3 geometry as grains, coloured by sub-detector (white and light blue), lit from the collision outward; the person is 1.83 m.
Sources: home.cern, "LHCb"; X. Cid Vidal for LHCb, arXiv:1005.2585 (M5 at 18.8 m).

(~5 min)
-->

---
space: { path: [[3, { at: lhcb }]], sway: 0, dim: 1, ambient: 0, hum: false }   # under the reel the world cuts, unseen, to the whole detector (Act 4's first pose, storyboard SC): the reel ends on the detector. (7 Dec) straight after the detector (slide 14): the globe moved to open the Close
steps: { globe: 0, det: 1 }
---

<!-- Beat 3.6: LHCb's people, the reel Karjera and OpenData cut from the library's lhcb.mp4 (39 s): from the shafts above the cavern down to the detector. Muted: its score's licence is not cleared (storyboard v2); the bed goes on under it at 0.4. The `lhcb_thanks` reel the owner named is WorldOfParticles' (2:28, ending on "Thanks", its music's terms not stated), so not used (Decisions). No advance-on-end. -->
<VideoPlayer src="lhcb.mp4" muted />
<StageSoundtrack src="audio/wonder_act3.m4a" :level="0.4" start resync tail="audio/wonder_act3.m4a" />
<Clock off />

<!--
Picture: the LHCb reel (39 s, muted): the shafts, the cavern, the detector; the speaker names the collaboration over it. The world waits behind it on the whole detector, where Act 4 opens.
Source: the library's lhcb.mp4 (CERN), cut as OpenData's and Karjera's.

(~2 min)
-->

---
space:
  dim: 0
  ambient: 0
  hum: false
  sway: 0
  path:
    - [0, { at: lhcb }]
    - [8, { at: [21, -402, 0], dist: 18, yaw: -40, pitch: 10 }]
steps: { crossing: 0, det: 2, data: 1, grid: 0, scale: 0, 'scale:labels': 0, th1: 0, th2: 0, pq5: 0, pqcc: 0, inside: 0, globe: 0 }   # (Act 4) the collision's own tracks fade (<Crossing stop>): its hits stay lit in the detector (det 2), and leave it as the stream
---

<!-- ACT 4, "The answer" (notes/storyboard-v2.md beat 4.1; built 4 Dec, "Built (Act 4)"): subject continuity from the reel on the slide before, which ends on the detector: the world stands at the same whole detector (pose `lhcb`). The grains our tracks passed through turn white, the rest dims, and the hits leave downstream as the first packet of the stream (setup/route.js `stream`, the pilot's station 5, moved 9 units downstream for the detector's true proportions). Act 4's bed starts inside the press: `starfire_bed_b.m4a`, a later section of the Starfire bed (videos/music/starfire_act4.py), so Act 2's opening does not repeat. -->
<Crossing name="crossing" stop />
<StageSoundtrack src="audio/starfire_bed_b.m4a" :level="0.3" :clip-at="0" />
<Clock :from="1" :to="900" :run="105" unit="µs" />

<div class="nums" style="--d1: 9.5s">
  <p><b>4</b><span>TB/s</span></p>
</div>

<!-- facts: lhcb-run3-readout-4tbs -->

<!--
Picture: the whole detector as the reel left it; our collision's hits white, the rest dimming; the camera moves downstream as the hits leave the detector, the stream of crossings behind them. The clock runs in µs without stopping on a value (no public source gives the readout's latency).
Source: LHCb, EPJ Web Conf. 251 (2021) 04009 (4 TB/s on average in Run 3, the whole detector read out for every crossing).

(~2 min)
-->

---
clicks: 1
space: { at: hlt1, flight: 3.5, sway: 0, dim: 0, ambient: 0, hum: false }   # (7 Dec) in close behind our packet as it glides to the first gate (the glide 3.5 s, the flight 3.5 s); on the click <ClickPose> follows it through the buffer and the second gate (named poses `hlt1`, `hlt2`, space.json)
steps: { crossing: 0, det: 0, data: 2, grid: 0, scale: 0, th1: 0, th2: 0, pq5: 0, pqcc: 0, inside: 0 }
---

<!-- Beats 4.2 and 4.3, the pilot's stations 6 and 7, one slide since 7 Dec (the same gesture twice): HLT1, the first cut: at the gate the crossings burst into dust, about one in thirty passes, and ours (the white packet) stays lit just past it, the camera close behind it. Click: the second step, ours glides on into the buffer (the disc round the lane, where the packets HLT1 kept slow down and gather: route.js `buffer.slow`) and through HLT2, the second gate; the camera follows it (<ClickPose>) and the clock turns from ms to hours. One number on screen. -->
<StageSteps :clicks="{ 1: { data: 3 } }" />
<ClickPose :at="1" pose="hlt2" :flight="3.5" />
<StageSoundtrack src="audio/starfire_bed_b.m4a" :level="0.3" start resync tail="audio/starfire_bed_b.m4a" />
<StageSoundtrack src="audio/starfire_bed_b.m4a" :level="0.3" :clip-at="0" />   <!-- re-arms Act 4's bed when stepped back into from a later act (as Act 2's slides do) -->
<Clock :from="1" :to="900" :run="120" unit="ms" />
<Clock :click="1" :from="1" :to="48" :run="110" unit="h" />

<div class="nums" style="--d1: 5s">
  <p><b>30 → 1</b><span>MHz</span></p>
</div>

<!-- facts: lhcb-hlt1-500-cards-89khz, lhcb-run3-hlt1-1mhz-out, lhcb-hlt1-30mhz, lhcb-trigger-5tbs-10gbs, lhcb-buffer-80-hours, lhcb-upgrade1-trigger -->

<!--
Picture: the stream of crossings through the first gate; most burst into dust, ours passes, the camera just behind it. The clock runs on in ms. Click: the survivors gather in the disk buffer, then the second gate; ours passes again. The clock turns to hours: the final decision comes hours to days later. Said, not shown (7 Dec, one number a slide): about 500 GPU cards run HLT1; the buffer holds 30 PB, about 80 hours of HLT1's output (a capacity, not a wait); 10 GB/s go to storage.
Sources: arXiv:2606.14480 (about 500 GPU cards in HLT1); arXiv:2408.03881 (HLT1 output about 1 MHz); LHCb Starterkit (30 MHz of non-empty crossings); arXiv:2412.05041 (30 PB buffer, 10 GB/s to storage, one byte in 500; hours to days); arXiv:2305.10515 (80 hours at 1 MHz).

(~3.5 min)
-->

---
clicks: 1
space:
  dim: 0
  ambient: 0.06
  hum: false
  sway: 0
  path:   # (7 Dec) no key at 0: the camera flies on from wherever the trigger slide's click left it (pose `hlt2`), after our packet to the store
    - [3.5, { at: [104, -400, 0], dist: 12, yaw: -36, pitch: 12 }]
    - [8, { at: [127, -404.5, 0], dist: 30, yaw: -30, pitch: 18 }]
steps: { crossing: 0, det: 0, scale: 0, th1: 0, th2: 0, pq5: 0, pqcc: 0, inside: 0 }
---

<!-- Beat 4.4, the pilot's station 8: the stream ends in CERN's store (data 4); the 42 countries' sites and their threads (grid 2, click 1; their number said, not shown since 7 Dec: one number a slide); the thread to Vilnius turns white (grid 3, click 2). The clock: off (7 Dec; it ran 0 → 11 years here, passing "5 years" while the data had only reached the grid; the 11 years stand on the open-data slide, where they belong: recorded 2012, released 2023). -->
<StageSteps :set="{ data: 4, grid: 1 }" :clicks="{ 1: { grid: 3 } }" />
<StepLater :after="4.5" :set="{ grid: 2 }" />   <!-- (7 Dec, the visual review) the sites light 4.5 s in, as the camera draws back from the store, so "1 EB" (8.5 s) arrives on the store and its grid; was a click (the number came on a faint ball) -->
<StageSoundtrack src="audio/starfire_bed_b.m4a" :level="0.32" start resync tail="audio/starfire_bed_b.m4a" />
<StageSoundtrack src="audio/starfire_bed_b.m4a" :level="0.32" :clip-at="0" />
<Clock off />

<div class="nums" style="--d1: 8.5s">
  <p><b>1</b><span>EB</span></p>
</div>

<!-- facts: cern-exabyte, cern-wlcg, lhcb-open-data -->

<!--
Picture: the store gathers as the stream ends in it, the sites and their threads light as the camera draws back (over 170 sites, said); click 1, the thread to Vilnius white. "1 EB" is all of CERN's stored LHC data, not LHCb's alone.
Sources: home.cern, December 2025 (one exabyte); home.cern, the Worldwide LHC Computing Grid (over 170 sites in 42 countries).

(~2.5 min)
-->

---
space:
  dim: 0.15
  ambient: 0
  hum: false
  sway: 0
  path:
    - [0, { at: [127, -404.5, 0], dist: 30, yaw: -30, pitch: 18 }]
    - [6, { at: [203.2, -411.9, 6.0], dist: 2.4, yaw: -10, pitch: 8 }]
    - [10, { at: [203.2, -411.9, 6.0], dist: 2.4, yaw: -10, pitch: 8 }]
    - [14, { at: [198.3, -411.4, 5.0], dist: 10, yaw: -10, pitch: 8 }]
steps: { crossing: 0, det: 0, data: 0, grid: 3, th1: 0, th2: 0, pq5: 0, pqcc: 0, inside: 0 }
---

<!-- Beat 4.5: the open data as a pile of 1 TB spheres (OpenData's piles as Karjera last had them, setup/piles.js; the store station moved beside the grid, `store-floor` 30 units): in close on one sphere ("1 TB"), held while it is named, then back to the pile of 800 as the count runs. One figure for the open-data volume: 800 TB, the official one (Decisions). -->
<StageSteps :set="{ scale: [0, 1], 'scale:labels': 1 }" />   <!-- the piles' steps as lists go through <StageSteps> (the frontmatter's `steps:` showed the label but gathered no pile in the walk) -->
<StageSoundtrack src="audio/starfire_bed_b.m4a" :level="0.32" start resync tail="audio/starfire_bed_b.m4a" />
<StageSoundtrack src="audio/starfire_bed_b.m4a" :level="0.32" :clip-at="0" />
<Clock :from="11" unit="years" />   <!-- (7 Dec) the running clock's last value: our 2012 collision, released with Run 1 in December 2023 -->

<div class="nums" style="--d1: 11s">
  <p><b><Count name="open" :from="0" :to="800" :delay="11000" /></b><span>TB</span></p>
</div>

<!-- facts: lhcb-run1-full-release-2023, lhcb-run1-volume-sources-differ, lhcb-open-data, lhcb-pentaquark-2015-run1-data -->

<!--
Picture: from the grid the camera comes in close on one sphere, a terabyte, then draws back to the pile of 800 such spheres: LHCb's whole Run 1 data, opened to anyone in December 2023, the data our 2012 collision is in. Sources differ on its volume (800 TB official; 900 TB reconstructed; over 1 PB with everything): the screen shows 800 TB.
Source: LHCb, "LHCb releases the entire Run 1 dataset", 20 December 2023 (about 800 TB). The clock: 11 years, our collision's 2012 to the release in 2023.

(~2 min)
-->

---
space: { at: paper, dim: 0.06, ambient: 0, flight: 5 }   # Tokyo's slide 7, the paper station beside the store (7 Dec: x 260, before the trial)
steps: { crossing: 0, det: 0, data: 0, grid: 0, scale: 0, th1: 0, th2: 0, pq5: 1, pqcc: 0, inside: 0 }
---

<!-- Beat 4.7, 1964: the two papers that allow five quarks (Tokyo's portraits and passages, kit `page`s) and beside them Karjera's colour-charge pentaquark (`kpentaquark`, uudc c̄) gathering. -->
<StageSoundtrack src="audio/starfire_bed_b.m4a" :level="0.3" start resync tail="audio/starfire_bed_b.m4a" />
<StageSoundtrack src="audio/starfire_bed_b.m4a" :level="0.3" :clip-at="0" />
<Clock off />

<div class="nums" style="--d1: 2s">   <!-- (7 Dec, the visual review) low left as on every other slide (was top right) -->
  <p><b>1964</b><span>quarks</span></p>
</div>

<!-- facts: quark-model-1964-papers, pentaquark-idea-1964 -->

<!--
Picture: Gell-Mann's and Zweig's portraits, each with the one line of his paper that names them ("the triplet as "quarks"", "of three aces, AAA"; both papers allow four quarks and an antiquark); beside them the five-quark particle in colour charge gathering.
Sources: M. Gell-Mann, Phys. Lett. 8 (1964) 214; G. Zweig, CERN-TH-401 (1964). The portraits' and scans' licence: Open for the owner (item 9).

(~2 min)
-->

---
clicks: 2
space: { at: [310, -409.6, 0], dist: 19.8, yaw: 0, pitch: 3, sway: 0.4, dim: 0.05, ambient: 0, flight: 5 }   # the trial station beside the store (Karjera's pose, moved; 7 Dec: after the papers, at x 310, the papers' old place)
steps: { crossing: 0, det: 0, data: 0, grid: 0, scale: 0, 'scale:labels': 0, pq5: 0, pqcc: 0, inside: 0 }
---

<!-- Beat 4.6, how you know (Užsikrauk karjerai's trial, 8f8eef8^; since 7 Dec after 1964 and before the 2019 peaks, modelled on 2003's Θ⁺: a bump that went away with more data): 140 dots in four days make a bump (th1); click 1 lights its bin; click 2, 3 500 dots in 100 days (th2): the bump is gone. Each grain's landing a tiny tick (<FillTicks>, Karjera's DataSfx's data voice on the stage's output). -->
<StageSteps :set="{ th1: 1, th2: 0 }" :clicks="{ 1: { th1: 2 }, 2: { th1: 0, th2: 1 } }" />
<StageSoundtrack src="audio/starfire_bed_b.m4a" :level="0.26" start resync tail="audio/starfire_bed_b.m4a" />
<StageSoundtrack src="audio/starfire_bed_b.m4a" :level="0.26" :clip-at="0" />
<FillTicks name="th1" :n="140" />
<FillTicks name="th2" :n="350" :gain="0.06" />
<Clock off />

<AfterFlight :delay="4.6"><div v-click.hide="2" class="nums" style="--d1: 0s"><p><FillClock name="th1" :to="4" unit="day,days" :fill="7" /></p></div></AfterFlight>
<div v-click="2" class="nums" style="--d1: 0.6s"><p><FillClock name="th2" :to="100" unit="day,days" :at="2" :delay="0.6" :fill="12" /></p></div>

<!-- facts: particle-decay-reconstructed-mass, theta-toy-140-entries, chance-bumps-shrink-with-data, poisson-fluctuation-sqrt-n, theta-plus-2003-false-alarm, theta-plus-leps-japan-19-events, theta-plus-clas-2006-null -->

<!--
Picture: a toy mass plot fills grain by grain as its days tick (140 entries, 4 days); click 1 lights the bump's bin; click 2 empties it and a second plot fills with 3 500 entries in 100 days, flat where the bump was. The toy is shaped on the Θ⁺ of 2003 (LEPS, 19 events), which later data (CLAS, 2006) did not confirm. This slide introduces the mass plot the 2019 peaks are read on (the next slide).
Sources: the facts above (Karjera's notes hold the toy's construction).

(~2 min)
-->

---
space: { path: [[3, { at: pq }]], sway: 0, dim: 1, ambient: 0, hum: false }   # the world black under the clip; the camera cut, unseen, to the pentaquark's pose (the next slide)
steps: { crossing: 0, det: 0, data: 0, grid: 0, scale: 0, th1: 0, th2: 0, pq5: 0, pqcc: 0, inside: 0 }
---

<!-- Beat 4.8: Tokyo's data take as Licėjus re-cut it (data2019e.mp4, 34.2 s, its own sound: the smooth low hit on the crossing at 10.65 s): LHCb close at eye level with a person for scale, a collision, its grains landing as the 2019 J/ψ p mass histogram, the fit in white, three narrow peaks. <ClipCue> starts it so that its hit lands on a downbeat of the bed (it waits on its first frame for up to a bar). As it ends its loop takes over and the picture drifts (<ClipLoop>, <EndDrift>, Tokyo's). Over the settled end: the axis's ticks and unit, the peaks' names, and our 2012 collision's dot falling into its bin at 4437.5 MeV. A change of place from the papers: the clip fades in over the world going black. No advance-on-end. -->
<VideoPlayer src="data2019e.mp4" :controls="false" :autoplay="false" transition="fade" />
<ClipCue :hit="10.65" />
<!-- (for videos:check, which reads a clip's use from a player tag: <VideoPlayer src="data_loopb.mp4" muted loop />) -->
<ClipLoop src="data_loopb.mp4" />
<EndDrift :at="[50, 42]" :zoom="1.3" :sway="4.5" :period="20" :seconds="100" />
<StageSoundtrack src="audio/starfire_bed_b.m4a" :level="0.26" start resync tail="audio/starfire_bed_b.m4a" />
<Clock off />
<AtClipEnd :lead="5"><div class="spec-axis"><i style="left: 283.6px">4300</i><i style="left: 447.7px">4400</i><i style="left: 611.7px">4500</i><b>MeV</b></div></AtClipEnd>
<AtClipEnd :lead="4"><div class="spec-names"><i class="c" style="left: 300px; top: 112px">P<sub>c</sub>(4312)<sup>+</sup></i><i class="r" style="left: 498px; top: 44px">P<sub>c</sub>(4440)<sup>+</sup></i><i class="l" style="left: 556px; top: 22px">P<sub>c</sub>(4457)<sup>+</sup></i></div></AtClipEnd>
<AtClipEnd :lead="3"><i class="our-dot" /></AtClipEnd>
<AtClipEnd :lead="1"><div class="nums tr" style="--d1: 2s; --d2: 3.2s"><p><b>246 000</b><span>Λ<sub>b</sub><sup>0</sup></span></p><p><b>7.3</b><span>σ</span></p></div></AtClipEnd>

<!-- facts: lhcb-pentaquark-2019-yield, lhcb-pentaquark-2019, lambda-b-contains-b, lhcb-pentaquark-2015 -->

<!--
Picture: data2019e.mp4 (34.2 s): LHCb close at eye level, a person for scale, a collision (the low hit on a downbeat of the bed), its grains landing as the histogram of the J/ψ p mass, the fit drawn in white and the three narrow peaks lit; then the loop, slowly turning, with the ticks (4300, 4400, 4500 MeV), the three names and a white dot, our collision (m(J/ψ p̄) = 4437.5 MeV, record 28040), falling into its bin. Our dot is a candidate from our own selection, 2012 data; the plot is the 2019 spectrum (246 000 Λb⁰ decays, Run 1 and 2015–2016); about half the candidates at its mass are random combinations.
Sources: LHCb, PRL 122 (2019) 222001 (Pc(4312)⁺ at 7.3σ; 246 000 Λb⁰ → J/ψ p K⁻); HEPData ins1728691, Table 3 (the bins); CERN Open Data record 28040.

(~3.5 min)
-->

---
transition: fade   # (7 Dec, the Dalitz plot cut) the page fades from the 2019 spectrum's loop to the world: a change of place, from the plot to the particle
space: { at: pq, sway: 0.6, dim: 0, ambient: 0, hum: false }   # the pentaquark close up, above the three interiors (hidden until the next slide); (7 Dec) pose `pq` at dist 15 with the particle above the middle, all five quarks in frame
steps: { crossing: 0, det: 0, data: 0, grid: 0, scale: 0, th1: 0, th2: 0, pq5: 0, pqcc: 1, inside: 0 }   # (7 Dec) the interiors and their names wait for the next slide (they poked in at the bottom)
---

<!-- Beat 4.10: the pentaquark close up (Tokyo's cover particle, `pentaquark-cc`, u u d c c̄ in colour charge, its quarks moving inside it) gathers as the 2019 spectrum's loop fades (7 Dec: the Dalitz plot between them cut); four heartbeats on the bed's beats (<HeartCue>: the first on a heard downbeat ≥ 4 s in, then 2, 2 and 4 beats later), Act 4's last accent. -->
<HeartCue />
<StageSoundtrack src="audio/starfire_bed_b.m4a" :level="0.3" start resync tail="audio/starfire_bed_b.m4a" />
<StageSoundtrack src="audio/starfire_bed_b.m4a" :level="0.3" :clip-at="0" />
<Clock off />

<div class="nums" style="--d1: 3s">
  <p><b>5</b><span>quarks</span></p>
</div>

<!-- facts: lhcb-pentaquark-2019, proton-neutron-three-quarks -->

<!--
Picture: the pentaquark, two up quarks, a down, a charm and an anticharm, in colour charge: five balls with gluon curls between them, the sea's pairs and a skin, turning; four slow heartbeats on the music's beats.
Source: LHCb, PRL 122 (2019) 222001.

(~1.5 min)
-->

---
space:
  dim: 0.15
  ambient: 0
  hum: false
  sway: 0
  path:
    - [0, { at: pq }]
    - [6, { at: [380, -412.2, 0], dist: 18.5, yaw: 0, pitch: 28 }]
    - [18, { at: [380, -412.2, 0], dist: 18.5, yaw: 45, pitch: 28 }]
    - [30, { at: [380, -412.2, 0], dist: 18.5, yaw: 90, pitch: 28 }]
    - [42, { at: [380, -412.2, 0], dist: 18.5, yaw: 135, pitch: 28 }]
    - [54, { at: [380, -412.2, 0], dist: 18.5, yaw: 180, pitch: 28 }]
    - [66, { at: [380, -412.2, 0], dist: 18.5, yaw: 225, pitch: 28 }]
    - [78, { at: [380, -412.2, 0], dist: 18.5, yaw: 270, pitch: 28 }]
    - [90, { at: [380, -412.2, 0], dist: 18.5, yaw: 315, pitch: 28 }]
    - [102, { at: [380, -412.2, 0], dist: 18.5, yaw: 360, pitch: 28 }]
steps: { crossing: 0, det: 0, data: 0, grid: 0, scale: 0, th1: 0, th2: 0, pq5: 0, pqcc: 0, inside: 1 }
---

<!-- Beat 4.11: what it could be inside (Tokyo's `interior` ×3, setup/interiors.js): the pentaquark fades as the camera draws back and up over the three, then goes once round them in 96 s, 28° above. The bed goes on; it fades on the credits. -->
<StageSoundtrack src="audio/starfire_bed_b.m4a" :level="0.36" start resync tail="audio/starfire_bed_b.m4a" />
<StageSoundtrack src="audio/starfire_bed_b.m4a" :level="0.36" :clip-at="0" />
<Clock off />

<!-- facts: lhcb-pentaquark-2019, pc-hadrocharmonium-picture -->

<!--
Picture: three pictures of how the five quarks may be bound, named under them: a molecule (a baryon and a meson, each in its own skin, circling, exchanging grains), compact (five quarks in one skin), hadroquarkonium (a tight c c̄ core inside the three light quarks' cloud).
Sources: LHCb, PRL 122 (2019) 222001; S. Dubynskiy and M. B. Voloshin, PLB 666 (2008) 344; M. I. Eides, V. Yu. Petrov and M. V. Polyakov, PRD 93 (2016) 054039.

(~2 min)
-->
---
space:
  dim: 0
  ambient: 0
  hum: false
  sway: 0.5
  path:
    - [0.6, { at: [380, -412.2, 0], dist: 18.5, yaw: 360, pitch: 28 }]   # the interiors' slide's last pose, held while the picture goes to black (<BlackDip>)
    - [1.5, { at: [500, -411.5, 0], dist: 38, yaw: -20, pitch: 50 }]    # unseen, under the black: CERN's ring (station gave)
    - [40, { at: [500, -411.5, 0], dist: 34, yaw: 25, pitch: 42 }]      # a slow turn above the ring and its four strands
steps: { crossing: 0, det: 0, data: 0, grid: 0, scale: 0, th1: 0, th2: 0, pq5: 0, pqcc: 0, inside: 0, lhcring: 1, gweb: 1, gtouch: 1, ghadron: 1, gpet: 1 }
---

<!-- Beat 5.1: a fade through black (a change of place: from inside a particle back to CERN's ring): the LHC in grains, its two beams running both ways, and four strands of grains (six until 7 Dec) flowing out of it to four empty ends where the inventions will stand. No bed from here: the constant low drone (Innoday's, setup/Drone.vue, on ctx.audio()) under the speech. -->
<BlackDip />
<Drone />
<Clock off />

<!--
Picture: the LHC as a ring of grains, its two beams running both ways and two bunches meeting twice a lap; four strands of grains flow out of it, each from the part of the machine whose problem forced an invention (the information, the control room, the beams, the detectors), each ending in a small cluster.
Sources: storyboard v2, Act 5 (the inventions; facts on the next slides).

(~1 min)
-->

---
space:
  sway: 0.3
  dim: 0
  ambient: 0
  hum: false
  path:   # (7 Dec) along the strand: over its root on the ring looking out along it (2.4 s), then out to the picture, square-on to it at about half the frame's height, a tenth of the frame above the middle so the number below stays clear (4.8 s; pose `at-web`, the picture leaning back 45° to face it)
    - [2.4, { at: [506.51, -410.7, 6.51], dist: 9, yaw: -135, pitch: 48 }]
    - [4.8, { at: at-web }]
steps: { gweb: 2 }
---

<!-- Beat 5.2: the camera along the strand from the ring to its picture, square-on to it at the end; the picture comes as the camera arrives (a soft glint on ctx.audio(), setup/offshoot.js). The drone goes on. -->
<Drone />
<Clock off />

<div class="nums" style="--d1: 4.8s; --d2: 5.8s">
  <p><b>1990</b><span>first website</span></p>
</div>

<!-- facts: gave-www-proposal-lhc, gave-www-next-server, gave-www-first-site-date, gave-www-first-site-text -->

<!--
Picture: the strand from the ring's information side to the NeXT computer that served the first website, with its 'This machine is a server. DO NOT POWER IT DOWN!!' sticker (CERN, 6 Dec 1990). CERN made the web (the proposal 1989, the first browser, server and site by Christmas 1990), not the internet.
Sources: home.cern, "The birth of the web"; CERN Web@30 timeline (December 1990). Photo: Patrice Loïez/CERN, CC BY-SA 4.0 (CDS CERN-CO-0108006-1).

(~2 min)
-->

---
space:
  sway: 0.3
  dim: 0
  ambient: 0
  hum: false
  path:   # (7 Dec) along the strand: over its root on the ring looking out along it (2.4 s), then out to the picture, square-on to it at about half the frame's height, a tenth of the frame above the middle so the number below stays clear (4.8 s; pose `at-touch`, the picture leaning back 45° to face it)
    - [2.4, { at: [506.51, -410.7, -6.51], dist: 9, yaw: -45, pitch: 48 }]
    - [4.8, { at: at-touch }]
steps: { gtouch: 2 }
---

<!-- Beat 5.3: the camera along the strand from the ring to its picture, square-on to it at the end; the picture comes as the camera arrives (a soft glint on ctx.audio(), setup/offshoot.js). The drone goes on. -->
<Drone />
<Clock off />

<div class="nums" style="--d1: 4.8s; --d2: 5.8s">
  <p><b>1972</b><span>touchscreen</span></p>
</div>

<!-- facts: ktbest-touchscreen, gave-touch-stumpe-1972, gave-touch-sps-1976, gave-touch-johnson-1965 -->

<!--
Picture: the strand from the control room's side to Bent Stumpe holding one of his CERN touchscreen panels beside a smartphone (2016). The SPS's control room needed more buttons than its desks held: Stumpe's 1972 proposal, a capacitive screen of programmable buttons, in the SPS's consoles by 1976. Not the first touchscreen: E. A. Johnson (UK) described a capacitive one in 1965; CERN's was among the first.
Sources: CERN Courier and CERN KT (the facts above); Johnson, Electronics Letters 1 (1965) 219. Photo: Sophia Elizabeth Bennett/CERN, CC BY 4.0 (Wikimedia Commons).

(~2 min)
-->

---
space:
  sway: 0.3
  dim: 0
  ambient: 0
  hum: false
  path:   # (7 Dec) along the strand: over its root on the ring looking out along it (2.4 s), then out to the picture, square-on to it at about half the frame's height, a tenth of the frame above the middle so the number below stays clear (4.8 s; pose `at-hadron`, the picture leaning back 45° to face it)
    - [2.4, { at: [493.49, -410.7, -6.51], dist: 9, yaw: 45, pitch: 48 }]
    - [4.8, { at: at-hadron }]
steps: { ghadron: 2 }
---

<!-- Beat 5.4: the camera along the strand from the ring to its picture, square-on to it at the end; the picture comes as the camera arrives (a soft glint on ctx.audio(), setup/offshoot.js). The drone goes on. -->
<Drone />
<Clock off />

<div class="nums" style="--d1: 4.8s; --d2: 5.8s">
  <p><b>10 000</b><span>patients</span></p>
</div>

<!-- facts: hadron-therapy-10000-patients-2020, gave-hadron-pimms, gave-hadron-medaustron-2000 -->

<!--
Picture: the strand from the beams' side to MedAustron's synchrotron, a treatment centre's accelerator built on CERN's PIMMS design. The four European ion-therapy centres linked to PIMMS (CNAO, MedAustron; HIT and MIT, from GSI's line) had treated more than 10 000 patients by 2020.
Sources: the facts above. Photo: MedAustron's synchrotron (CERN, CDS CERN-HOMEWEB-PHO-2021-020-1).

(~2 min)
-->

---
space:
  sway: 0.3
  dim: 0
  ambient: 0
  hum: false
  path:   # (7 Dec) along the strand: over its root on the ring looking out along it (2.4 s), then out to the picture, square-on to it at about half the frame's height, a tenth of the frame above the middle so the number below stays clear (4.8 s; pose `at-pet`, the picture leaning back 45° to face it)
    - [2.4, { at: [493.49, -410.7, 6.51], dist: 9, yaw: 135, pitch: 48 }]
    - [4.8, { at: at-pet }]
steps: { gpet: 2 }
---

<!-- Beat 5.5: the camera along the strand from the ring to its picture, square-on to it at the end; the picture comes as the camera arrives (a soft glint on ctx.audio(), setup/offshoot.js). The drone goes on. -->
<Drone />
<Clock off />

<div class="nums" style="--d1: 4.8s; --d2: 5.8s">
  <p><b>1977</b><span>PET</span></p>
  <p><b>2006</b><span>Timepix</span></p>
</div>

<!-- facts: gave-pet-mouse-1977, ktbest-pet-1977, gave-timepix-2006, gave-timepix-artemis, lhcb-velopix -->

<!--
Picture: the strand from the detectors' side to two pictures: a PET-CT scanner (left; the first PET image at CERN, of a mouse, early summer 1977: PET was not invented at CERN, but CERN's detector and reconstruction work fed it) and NASA's Artemis rocket (right; Timepix, 2006, from CERN's hybrid pixel chips, counts radiation on Artemis; LHCb's VELO reads out with VeloPix, built on Timepix3).
Sources: the facts above. Photos: a PET-CT scanner room at CERMEP, Lyon, by Romainbehar, CC0 (Wikimedia Commons); Artemis II launch, NASA/Michael DeMocker (public domain; NASA ID SLS_MAF_20260401_ArtemisIILaunch_05).

(~2.5 min)
-->

---
space:
  dim: 0
  ambient: 0
  hum: false
  sway: 0.3
  path:   # (7 Dec) up and back from the last picture to high over the ring (pitch 78: from there every picture, leaning back 45°, shows its face), then a slow quarter turn
    - [5, { at: [500, -410.5, 0], dist: 36, yaw: 20, pitch: 78 }]
    - [60, { at: [500, -410.5, 0], dist: 38, yaw: -70, pitch: 78 }]
---

<!-- Beat 5.8: the whole set in one frame: the camera draws back and up over the ring and turns slowly, every strand flowing and every picture standing at its end (four since 7 Dec). The drone fades on leaving. -->
<Drone />
<Clock off />

<!--
Picture: the LHC's ring, its four strands and the five pictures at their ends (the first web server, Stumpe's touchscreen, MedAustron's synchrotron, a PET scanner and Artemis), seen whole from above as the camera turns.
Sources: those of the four slides before.

(~1.5 min)
-->

---
space:
  sway: 0
  dim: 0
  ambient: 0
  hum: false
  path:
    - [0.6, { at: [500, -410.5, 0], dist: 38, yaw: -70, pitch: 78 }]   # the inventions' overview's last pose, held while the picture goes to black (<BlackDip>)
    - [1.5, { at: globe, dist: 17, yaw: -14, pitch: 6 }]                # unseen, under the black: before the globe, which hangs 18 units above the Europe map's north (station `globe`, 7 Dec)
    - [6, { at: globe, dist: 13, yaw: 0, pitch: 0 }]                    # in to the globe as it forms, Europe at its middle
    - [60, { at: globe, dist: 12.4, yaw: 4, pitch: 2 }]
steps: { lhcring: 0, gweb: 0, gtouch: 0, ghadron: 0, gpet: 0, globe: 1 }
---

<!-- Beat C.0 (7 Dec: the globe of LHCb's institutes, Act 3's slide 15 until then, opens the Close): a fade through black (a change of place: from CERN's ring of inventions to the globe), then the Earth's coasts and land in grains, the institutes' cities lighting one after another, Vilnius last and brightest (setup/globe.js, Innoday's builder, 22 Oct), forming from 3 s (`delay`) as the camera comes in. The globe hangs above the Europe map's north (station `globe` at [1200, 18, −8], moved from Act 3's [10, −336, 0]), so the next slide's camera goes down from it onto Europe without a cut. Starfire from its quiet opening (the bed's first second), started inside the press; Act 5's drone fades out. -->
<BlackDip />
<StageSoundtrack src="audio/starfire_bed.m4a" :level="0.3" start />
<Clock off />

<div class="nums" style="--d1: 8s">
  <p><b>1 891</b><span>members</span></p>
</div>

<!-- facts: lhcb-collaboration-sep-2026 -->

<!--
Number: the LHCb collaboration, September 2026: 1 891 members from 112 institutes in 28 countries.
Picture: the institutes' cities from CERN's Greybook (21 Oct 2026; 111 institutes at 92 places), Vilnius University's the brightest; coastlines and land from Natural Earth.
Sources: T. Gershon, LHCb report to CERN's Scientific Policy Committee, 22 Sept 2026; CERN Greybook.

(~3 min)
-->

---
space:
  sway: 0
  dim: 0.05
  ambient: 0
  path:
    - [0, { at: globe, dist: 12.4, yaw: 4, pitch: 2 }]                    # the globe slide's last pose
    - [4.5, { at: [1199.83, 0, 1.06], dist: 29.07, yaw: 0, pitch: 60 }]    # (7 Dec) down from the globe onto the Europe map below it, tilting to look down: Karjera's slide 13, the Europe pose its names are projected from; the globe goes up out of the frame
steps: { globe: 1 }   # the globe stays (out of frame from 3 s); hidden on the next slide
clicks: 5
---

<!-- Beat C.1 (1 of 2), from Užsikrauk karjerai's slides 13–14: (7 Dec) the camera goes down from the globe onto Europe (one world: the globe hangs above the map), then the speaker's road round Europe, Vilnius → CERN → Glasgow → CERN → Ireland → Vilnius → Heidelberg → CERN → Bonn → CERN → Vilnius → Manchester → CERN, in 5 clicks; the trail in light blue. The names come once the camera stands over the map (4.5 s). Starfire goes on from the globe's slide. -->
<StageSteps :set="{ route: 1, lietuva: 0, th1: 0, th2: 0, dot: 0, det: 0, data: 0, grid: 0 }" :clicks="{ 1: { route: 3 }, 2: { route: 5 }, 3: { route: 7 }, 4: { route: 9 }, 5: { route: 10 } }" />
<StageSoundtrack src="audio/starfire_bed.m4a" :level="0.3" start />
<StageSoundtrack src="audio/starfire_bed.m4a" :level="0.3" :clip-at="0" />
<Clock off />

<div class="city late" style="left: 812px; top: 124px; animation-delay: 4.9s">Vilnius</div>   <!-- (7 Dec, the visual review) beside its node (761, 141), not on its glow -->
<div class="city late" style="left: 282px; top: 350px; animation-delay: 5.5s">CERN</div>   <!-- (7 Dec) left of its node (407, 369), off the comet's head -->
<div v-click="1" class="city step" style="left: 138px; top: 56px; --step-delay: 0.15s">Glasgow</div>
<div v-click="2" class="city step" style="left: 102px; top: 116px; --step-delay: 0.15s">Ireland</div>
<div v-click="3" class="city step" style="left: 500px; top: 285px; --step-delay: 0.15s">Heidelberg</div>
<div v-click="4" class="city step" style="left: 337px; top: 180px; --step-delay: 0.15s">Bonn</div>

<!-- facts: lhcb-vilnius-joined, sarpis-glasgow-study-and-job, sarpis-phd-heidelberg-to-bonn -->

<!--
Picture: from the globe the camera goes down onto Europe's outline in grains, seen from above; the route draws from Vilnius to CERN, then one leg pair a click (Glasgow, Ireland, Heidelberg, Bonn), each place named as the trail reaches it.
Sources: Užsikrauk karjerai's slide 13 (Natural Earth outlines).

(~1 min)
-->

---
space: { path: [[0, { at: [1199.83, 0, 1.06], dist: 29.07, yaw: 0, pitch: 60 }], [4.4, { at: [1199.83, 0, 1.06], dist: 29.07, yaw: 0, pitch: 60 }], [8.2, { at: [1210.6, 0.25, -6.5], dist: 15, yaw: 0, pitch: 62 }]], sway: 0.3, dim: 0.35, ambient: 0 }   # Karjera's slide 14: holds the Europe view while the last legs draw (Manchester), then dives to Vilnius
steps: { globe: 0 }   # (7 Dec) the globe above, out of frame, hidden from here on
---

<!-- Beat C.1 (2 of 2): the last legs draw (Manchester, 2 s in), the names go at 4.4 s, the camera dives to Vilnius and Lithuania's outline comes up; LHCb Vilnius, since 2024. -->
<StageSteps :set="{ route: 14, lietuva: 1, th1: 0, th2: 0, dot: 0, det: 0, data: 0, grid: 0 }" />
<StageSoundtrack src="audio/starfire_bed.m4a" :level="0.3" start />
<StageSoundtrack src="audio/starfire_bed.m4a" :level="0.3" :clip-at="0" />
<Clock off />

<div class="city held" style="left: 812px; top: 124px">Vilnius</div>
<div class="city held" style="left: 282px; top: 350px">CERN</div>
<div class="city held" style="left: 138px; top: 56px">Glasgow</div>
<div class="city held" style="left: 102px; top: 116px">Ireland</div>
<div class="city held" style="left: 500px; top: 285px">Heidelberg</div>
<div class="city held" style="left: 337px; top: 180px">Bonn</div>
<div class="city held manc" style="left: 282px; top: 113px">Manchester</div>
<div class="city dive" style="left: 752px; top: 226px">Vilnius</div>   <!-- (7 Dec) right of Lithuania's outline (its east edge at x 707), off its glow -->

<div class="nums" style="--d1: 9.4s">
  <p><b>2024</b><span>LHCb Vilnius</span></p>
</div>

<!-- facts: lhcb-vilnius-joined -->

<!--
Picture: the last legs draw (Manchester), the names go, the camera dives to Vilnius and Lithuania's outline comes up; 2024, the year LHCb's Collaboration Board accepted Vilnius University as an LHCb institute (2 Sept 2024).
Sources: lhcb-vilnius-joined (LHCb Collaboration Board, 2 Sept 2024).

(~1 min)
-->

---
space: { path: [[3, { at: [1210.6, 0.25, -6.5], dist: 15, yaw: 0, pitch: 62 }]], sway: 0, dim: 1, ambient: 0, hum: false }   # the world black under the clip
---

<!-- Beat C.2: the SciFi module, its cold box with the light injection system, a laser writing the Lithuanian flag (Užsikrauk karjerai's lis_flag_50.mp4, 16.4 s, silent; its last frame is the recorded close's first). A change of place from the map (Vilnius to the detector's module): the clip fades in. Starfire goes on. -->
<VideoPlayer src="lis_flag_50.mp4" muted :controls="false" transition="fade" />
<StageSoundtrack src="audio/starfire_bed.m4a" :level="0.3" start />
<StageSoundtrack src="audio/starfire_bed.m4a" :level="0.3" :clip-at="0" />
<Clock off />

<div class="nums" style="--d1: 2s">
  <p><span>SciFi</span></p>
</div>

<!-- facts: lhcb-scifi, lhcb-scifi-lis, lhcb-vilnius-scifi-lis -->

<!--
Picture: a Blender render after the SciFi drawing (not a photograph): the whole module panning down, its cold box outlined (~7 s), the flag written on it by the light injection system's laser (12–16 s): the part of LHCb the Vilnius group works on (its service task: the SciFi and its light injection system).
Sources: the facts above; the clip: Innoday's render, cut by Užsikrauk karjerai.

(~0.5 min)
-->

---
space: { at: [1210.6, 0.25, -6.5], dist: 15, yaw: 0, pitch: 62, sway: 0, dim: 1, ambient: 0, hum: false }   # the world black under the take
---

<!-- Beat C.3: the recorded close (mt_close_blue.mp4, 75 s, with its sound mixed offline): it starts on the flag clip's last frame; the flag's grains fall into LHCb's point cloud, the camera draws back past a 1.83 m person, LHCb's collision crosses on Starfire's 1:37.38 arrival (18.75 s), the crossings come faster until the detector glows, then the climb out of the cavern to the LHC and the FCC rings, 27 km and 90.7 km. Užsikrauk karjerai's live close recorded on its own pin with English labels (notes/storyboard-v2.md, "Built (Act 5, Close)"). No advance-on-end: it holds on its last frame. -->
<VideoPlayer src="mt_close_blue.mp4" :controls="false" :volume="0.5" transition="cut" />
<Clock off />

<!-- facts: lhc-geneva-27km-100m-four-experiments, cern-fcc-study, lt-fcc-unis -->

<!--
Picture: one take: the flag's frame breaks into grains in LHCb's SciFi and shrinks as the camera draws back through the detector, its real geometry in grains, a 1.83 m person beside it; a real LHCb collision crosses at 18.75 s on Starfire's arrival, a low hit under it; the crossings come faster until the detector glows evenly; the camera climbs out beside Point 8's shaft to the map above it: the LHC (27 km) with its two beams and the proposed FCC (90.7 km, about 200 m down; the depths drawn about 20 times deeper than true so the two levels read), the rings labelled, turning slowly.
Sources: the facts above (the FCC feasibility study, 31 Mar 2025: 90.7 km). The take: Užsikrauk karjerai's slide 16 on its v0.8.3 pin; the map: OpenStreetMap (ODbL), as Innoday's.

(~2 min)
-->

---
space: { at: [1210.6, 0.25, -6.5], dist: 15, yaw: 0, pitch: 62, sway: 0, dim: 1, ambient: 0, hum: false }
---

<!-- Beat C.4: the same take after its click (mt_close_thanks_blue.mp4, 43 s, its sound mixed offline): the camera to the FCC's middle, a CMS collision crossing on Starfire's 2:54.85 downbeat (0.70 s), its debris gathering into "Thank you", the grains drifting, some orbiting the word, a few streaming out and back; then its loop (<ClipLoop>, mt_close_loop_blue.mp4). A cut from the close's last frame (the same take, the camera's flight to the word cut off: its first 1.8 s). -->
<VideoPlayer src="mt_close_thanks_blue.mp4" :controls="false" :volume="0.55" transition="fade" />
<!-- (for videos:check, which reads a clip's use from a player tag: <VideoPlayer src="mt_close_loop_blue.mp4" muted loop />) -->
<ClipLoop src="mt_close_loop_blue.mp4" />
<Clock off />

<!-- facts: cern-fcc-study -->

<!--
Picture: a CMS collision (CERN Open Data, record 300) crosses over the FCC's middle and its tracks' grains gather into "Thank you"; the grains go on moving (a sixth orbit the word on tilted ellipses, a tenth stream out as sparks and come back); then the loop.

(~1 min)
-->

---
class: credits-page
transition: fade   # (7 Dec) from the "Thank you" loop to a black page: the credits on their own, not over the loop
space: { at: [1210.6, 0.25, -6.5], dist: 15, yaw: 0, pitch: 62, sway: 0, dim: 1, ambient: 0, hum: false }   # (Close) the world black
steps: { cosmos: 0, det: 0, globe: 0, crossing: 0, data: 0, grid: 0, scale: 0, th1: 0, th2: 0, pq5: 0, pqcc: 0, inside: 0 }
---

<Clock off />

<div class="credits credit">
  zoom: the speaker's SpaceEngine edit (spaceengine.org) · Earth imagery: Google Earth; Landsat / Copernicus; Airbus, CNES / Airbus, Maxar Technologies ·
  cosmic web: NCSA Advanced Visualization Lab ("Cosmic Bubble Bath", NSF) ·
  Cassini: NASA/JPL-Caltech, "Cassini's Grand Finale" (2017; film by Erik Wernquist, music by Cristian Sandquist) ·
  CMB: Planck 2018 SMICA-noSZ map, ESA and the Planck Collaboration, CC BY-NC 3.0 IGO (reprojected, smoothed, recoloured) ·
  LHCb geometry: the LHCb Collaboration's DD4hep description (© CERN for the benefit of the LHCb Collaboration), GPL-3.0, converted by HSF Phoenix (Apache-2.0) ·
  globe: Natural Earth (public domain); LHCb institutes: CERN Greybook ·
  collision: CERN Open Data, LHCb 2012, record 28040 (CC0) ·
  J/ψ p spectrum: LHCb, Phys. Rev. Lett. 122 (2019) 222001, CC BY 4.0; spectrum bins: HEPData ins1728691 (CC0) · data take's person: Blender Human Base Meshes (CC0) ·
  first web server: Patrice Loïez/CERN, CC BY-SA 4.0 · touchscreen: Sophia Elizabeth Bennett/CERN, CC BY 4.0 · PET-CT scanner: Romainbehar, CC0 · Artemis II: NASA/Michael DeMocker (public domain) ·
  Europe and Lithuania: Natural Earth (public domain) · the close's map: © OpenStreetMap contributors (ODbL) · CMS collision: CERN Open Data, record 300 (CC0) · SciFi module and the close: after Innoday and Užsikrauk karjerai (Blender; LHCb geometry above) ·
  music: Scott Buckley, "Age of Wonder" and "Starfire" (scottbuckley.com.au), CC BY 4.0 (cut and joined)
</div>

<!--
The licence credits, on a page of their own after the last slide shown (as Innoday and Karjera do); only what slides 1–16 show (storyboard v2, the deck's end state). Act 2 adds the Planck map; Act 3 the LHCb geometry (its GPL-3.0 and Apache-2.0 licences ask for the line), the globe's data and the event (CC0); its clips are CERN's; its atoms animation is CERN's ("Voyage into the world of atoms", 2018, Daniel Dominguez, OPEN-VIDEO-2018-007-001), and CERN's need no line (house rule). Act 4 adds the 2019 paper's spectrum (CC BY 4.0, the bins from HEPData, CC0; its Dalitz plot left with its slide, 7 Dec) and the data take's human model (CC0, credited as Tokyo did); the Gell-Mann and Zweig portraits and scans wait on their licence (Open for the owner, item 16). Act 5 adds its four non-CERN photos (the first web server's CC BY-SA 4.0, Stumpe's CC BY 4.0, the scanner's CC0, NASA/Michael DeMocker's public domain); MedAustron's synchrotron is CERN's (no line); the White Rabbit switch and the MgB₂ line left with their slides (7 Dec). The Close adds the map outlines (Natural Earth), the close's accelerator map (OpenStreetMap, ODbL, as Innoday's), the CMS event (CC0). The new CERN clips of 7 Dec (slides 7 and 10) are CERN's (no line). Since 7 Dec the page is black, after the "Thank you" loop, not over it.

(~0 min)
-->

---
hide: true
space:
  at: [-6.4, 4.44, 0]
  dist: 23
  yaw: 0
  pitch: 2
  dim: 0
  ambient: [[0, 0], [3, 0.15]]
---

<StageSteps :set="{ jp: 1, dot: 2, det: 0, data: 0, grid: 3 }" />
<Clock :keys="[[0, 11], [6, 14]]" unit="years" />

<div class="nums" style="--d1: 6.5s; --d2: 7.7s">
  <p><b>16 400</b><span>Λb⁰</span></p>
  <p><b>4 437.5</b><span>MeV</span></p>
</div>

<!-- facts: stonkus-bsc-2026-yield -->

<!--
Station 9, cut three, the analysis (15:30–18:00).

Message: a student in Vilnius ran the last cut on the open data, and our
collision is one dot in his plot.

Say: "This year Dominykas Stonkus, a student in our group, made the last cut
himself, on the open data, for his bachelor thesis. Out of all those
collisions he kept about 16 400 in which a Λb⁰ particle decayed the way we
want. Each of them becomes one dot. Ours lands here, at 4437 and a half MeV.
Fourteen years after it happened."

The dot falls into its bin of the spectrum (still out of focus). The clock
counts 11 → 14 years (2012 → 2026) and stops as the dot lands.

Caveats, said once if asked: the plot on screen is the 2019 spectrum (246 000
Λb⁰, next slide), the thesis's 16 400 are from 2012 open data alone. Our
collision is a candidate from our own selection, like the thesis's (not yet
matched against its list: run 124143, event 39463039), and about half the
candidates at its mass are random combinations. To come: the thesis's own
Λb⁰ mass peak, with the dot landing in it (needs the thesis's data and the
author's agreement).

Sources: D. Stonkus, VU bachelor thesis 2026 (N_sig = 16 406.6 ± 161.7);
CERN Open Data record 28040 (the event: m(J/ψ p̄) = 4437.5 MeV).

(~2.5 min)
-->

---
hide: true
space:
  at: [-6.4, 4.44, 0]
  dist: 23
  yaw: 0
  pitch: 2
  dim: 0
  ambient: 0.15
---

<StageSteps :set="{ jp: 2, dot: 1, det: 0, data: 0, grid: 0 }" />
<Clock off />

<div class="nums" style="--d1: 7s; --d2: 8.2s">
  <p><b>246 000</b><span>Λb⁰</span></p>
  <p><b>7.3</b><span>σ</span></p>
</div>

<!-- facts: lhcb-pentaquark-2019-yield, lhcb-pentaquark-2019 -->

<!--
Station 10, the peak, now sharp (18:00–21:00): station 0's frame, in focus.

Message: now you can read the picture we started with: a new particle, a
pentaquark, found in a quarter of a million collisions like ours.

Say: "Now look again at the picture we started with. Every dot is one
collision like ours, 246 000 of them. Where the dots pile up higher than they
should, nature made something: a particle of five quarks, a pentaquark. The
narrow peak on the left was found in 2019 at 7.3 sigma: the chance that it is
a fluke is less than one in a trillion. And our dot sits right in the middle
of the other two."

The same object and the same frame as station 9 (the plot right of the
numbers): the grains pull into focus, the axis lights,
and the three peaks get their ticks (Pc(4312), Pc(4440), Pc(4457)); the white
dot stays in its bin by Pc(4440).

Sources: LHCb, arXiv:1904.03947 (246 000 Λb⁰ → J/ψ p K⁻; Pc(4312)⁺ at 7.3σ);
HEPData ins1728691 (the spectrum's bins).

(~3 min)
-->

---
hide: true
space:
  at: [0, 4.2, 0]
  dist: 52
  yaw: 18
  pitch: 10
  dim: 0
  ambient: [[0, 0.15], [8, 0.45]]
  path:
    - [0, { at: [-6.4, 4.44, 0], dist: 23, yaw: 0, pitch: 2 }]
    - [14, { at: [0, 4.2, 0], dist: 52, yaw: 18, pitch: 10 }]
---

<StageSteps :set="{ jp: 2, dot: 1, det: 0, data: 0, grid: 0 }" />
<Clock off />


<!--
Station 11, the pull-back (21:00–23:30).

Message: one collision, followed for fourteen years and through three
countries' worth of machines, ends as one dot in a discovery, and the last
steps were taken here, in Vilnius.

Say: "So that is the life of one collision. Twenty-five nanoseconds before
it, two bunches of protons. Sixty-three nanoseconds after it, a whole detector
lit. Then three cuts, a million terabytes, forty-two countries, and fourteen
years later one dot in a plot that a student made here in Vilnius, from data
anyone can download. Thank you."

The camera pulls back from the plot, the world comes up round it. To come:
the whole route behind (the detector, the stream, the grid), and faces from
the group if they agree (storyboard, "For the owner to judge").

Sources: those of stations 2–10 (the numbers said here are theirs).

(~2.5 min)
-->
