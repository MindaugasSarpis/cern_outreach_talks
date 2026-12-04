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
  flow (notes/storyboard-v2.md, 4 Dec). Act 1, Out: the zoom's first frame;
  the zoom from FTMC in Vilnius to the cosmic web as one clip, kept on the
  time of „Age of Wonder“; its last frame breaking into grains in a generated
  web the camera flies through; Cassini at Saturn; back at the web, where Act
  2, In, begins. Act 2 (the web pouring into the funnel, down to the CMB, the
  dive into an atom, the proton, the two recipes) follows on Starfire; the
  Act 3, The machine (the way in, the beam pipe, the crossing on a downbeat,
  LHCb in its real geometry, the globe of institutes, LHCb's people) follows on
  „Age of Wonder“'s middle; the later acts' slides wait hidden after the credits.
lang: en                  # slides and notes; `pnpm talk lint` reads it
htmlAttrs:
  lang: en
duration: 90min           # the seminar (design, 3 Dec)
sources: notes
layout: default
steps: { crossing: 0 }   # (Act 3) for stage:check's count only: the collision (`crossing`, 82 624 grains) draws nothing until slide 12 starts it on its own bus (components/lhc-opening/bus.js); slide 12 declares `crossing: 1` (as decision 25's funnel)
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
  path:   # Innoday's flight (23 Oct) through the web in depth, storyboard v2: 29 s at dist 33, not 25.2 (Karjera's review: 25.2 went through a strand); back at the picture's viewpoint at 60 s, then a drift. (rc.6, B3 fix: the first two keys hold the picture's pose while the still dissolves, 0.45 + 2.4 s, as the seamless look wants, in place of B2's cameraRate hold; every later key 3 s on, so the flight keeps its wall times)
    - [0, { at: [30, 40, -70], dist: 18, yaw: 0, pitch: 0 }]
    - [3, { at: [30, 40, -70], dist: 18, yaw: 0, pitch: 0 }]
    - [11, { at: [30.6, 40.8, -86], dist: 40, yaw: 30, pitch: 10 }]
    - [18, { at: [30.6, 40.8, -86], dist: 30, yaw: 70, pitch: 4 }]
    - [25, { at: [10, 36, -112], dist: 34.5, yaw: 60.5, pitch: 2.5 }]
    - [32, { at: [-10, 38, -128], dist: 33, yaw: 61.4, pitch: -6.8 }]
    - [39, { at: [30.6, 40.8, -86], dist: 34.2, yaw: -107.1, pitch: 5.4 }]
    - [49, { at: [30.6, 40.8, -86], dist: 54.9, yaw: -9, pitch: 5.4 }]
    - [63, { at: [30, 40, -70], dist: 18, yaw: 0, pitch: 0 }]
    - [93, { at: [30, 40, -70], dist: 19.5, yaw: 0, pitch: 0 }]
transition: fade   # 3 → 4: a fade through black, a real change of place (storyboard FB)
steps: { cosmos: 1 }   # the generated web round the frame, coming in as the camera leaves the picture's viewpoint (setup/cosmos.js)
---

<!-- Beat 1.3: the zoom's last frame (the clip's own, SSIM 0.985) breaks into 300 000 grains (the engine's <StageTakeover>, look "seamless" since rc.6: the still's own grains at the pose, so the switch does not show, rc.2's bright cloud once the camera moves, its border fraying), and the `cosmos` builder's 280 000 grains stand round it in depth (station `web`); the camera flies through the web and back to the picture's viewpoint. A low swell as the still breaks; „Age of Wonder“'s climax (piece 284.0 s) sends a flare through the filaments (<WebCues>, music.accent on the audio clock). 300 000 grains, not rc.5's 500 000, so the slide stays under ~600 000 with the web round it (storyboard decision 5): size 2.84 (2.2/√0.6, the engine's rule for a share of the grains) and gain 0.5, set 4 Dec on shots against rc.5's 500 000 at size 2.2, gain 0.42 (the hand-over's mean luma 46 at gain 0.42, 59 at 0.52, 56 at 500 000). Visual fixes, 4 Dec: under `seamless` `gain` and `size` are the world grains' only (the pose is the overlay's, the still), and at 0.5 the world set burnt into a white slab seen from the side (4-8 % of the frame at luma >= 200; Innoday's and Karjera's web 0.02-0.42 %); gain 0.3 and the picture's depth 12-90 camera units (near 12, far 90; was 14-46) make it a deeper, dimmer cloud: 0.5-1.0 % at 20-50 s (with the uniform web), the hand-over at the pose SSIM 0.967. -->
<StageTakeover src="figures/act1_web_last.jpg" look="seamless" :n="300000" :size="2.84" :gain="0.3" :near="12" :far="90" alt="The cosmic web" />
<StageSoundtrack src="audio/wonder_out.m4a" :level="0.4" resync tail="audio/wonder_out.m4a" />
<WebCues />

<div class="nums scrim" style="--d1: 0s">   <!-- (4 Dec, visual fixes) up 1-12 s while the picture's pose holds and the camera sets out, gone before the flight (talk-quality 4.4: the camera holds still while text is up); AtClip without a clip runs on the slide's time less 3 s -->
  <AtClip :at="-2" :until="9" still><p><b>46 000 000 000</b><span>light-years</span></p></AtClip>
</div>

<!-- facts: observable-universe-radius-46-gly -->

<!--
Number: the distance to the edge of the observable universe (a radius), on entry.
Picture: the web from a cosmological simulation (NCSA Advanced Visualization Lab, "Cosmic Bubble Bath"), its grains placed in depth along each pixel's line of sight; round it a generated web in the frame's colours (filaments, clusters, voids, warm gas), not a real map of the sky; the flight through it, 60 s, then a drift.
Sources: Davis & Lineweaver 2004 (arXiv astro-ph/0310808).

(~2.5 min)
-->

---
space: { path: [[3, { at: [30, 40, -70], dist: 19.5, yaw: 0, pitch: 0 }]], sway: 0, dim: 1, ambient: 0, hum: false }   # the world to black under the clip; the camera back to the web's last pose there, unseen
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
  path:   # back at the web's pose (cut to under the black), then a slow drift; Act 2's morph (slide 6, B3) starts from where this leaves it
    - [0, { at: [30, 40, -70], dist: 19.5, yaw: 0, pitch: 0 }]
    - [80, { at: [30, 40, -70], dist: 21, yaw: 4, pitch: 1.5 }]
transition: fade
steps: { cosmos: 2 }   # the generated web whole, up from black over 1.5 s: Act 2's morph takes its grains
---

<!-- Beat 2.1: back at the web after Cassini, the generated web drifting. Act 2's music starts here: the Starfire bed from its downbeat 27 (bed 81.8 s, public/audio/starfire_act2.m4a), so the morph on the next slide lands on downbeats the music marks (heard from 12 s in; storyboard v2, B2). -->
<StageSoundtrack src="audio/starfire_act2.m4a" :level="0.3" start resync tail="audio/starfire_act2.m4a" />
<StageSoundtrack src="audio/starfire_act2.m4a" :level="0.3" :clip-at="0" />   <!-- (Act 3) re-arms Act 2's bed when stepped back into from Act 3 (its track fades out, this one starts); with Starfire already playing it does nothing, and the line above sets the level -->

<!--
Picture: the generated web round the zoom's last frame, in the frame's colours (slide 3's builder, setup/).

(~1 min)
-->

---
space:
  sway: 0
  dim: 0
  ambient: 0
  hum: false
  clock: music   # the world, the morph and the camera keep Starfire's time
  cameraRate: [[0, 1], [2, 1], [2.3, 0]]   # (4 Dec, visual fixes) the camera flies to the first key and waits there for the morph: <FunnelMorph> lets its clock run again on the morph's start (the next heard downbeat, 0.3-3.3 s in), so the keys below from 2.6 s count from the morph's start (about camera 2.15 s); any other arrival lets it run at once
  path:   # from where slide 5's drift leaves it (a first key later than 0: the camera flies there); then, timed from the morph's start (M = 2.15 on the camera clock), out to the side while the grains fly (M + 3.5 s), beside the funnel's middle as its body lands (M + 6) and its mesh (M + 9), and low beside the mouth (Karjera's pose, M + 14), so the funnel forms seen from the side, as Innoday's did (B3's 7/14/22 s on the slide's clock reached the side only after the grains had landed, end-on and nearly black)
    - [2, { at: [30, 40, -70], dist: 21, yaw: 0, pitch: 0 }]
    - [2.6, { at: [30, 40, -70], dist: 21, yaw: 0, pitch: 0 }]
    - [5.6, { at: [30, 40, -108], dist: 40, yaw: -35, pitch: 10 }]
    - [8.2, { at: [30, 40, -119], dist: 30, yaw: -58, pitch: 9 }]
    - [11.2, { at: [30, 39.5, -121], dist: 26, yaw: -70, pitch: 8 }]
    - [16.2, { at: [30, 39.3, -120.5], dist: 23.5, yaw: -78, pitch: 7 }]
steps: { funnel: 1 }   # (B3 fix) mirrors <FunnelMorph>, which shows the funnel on 6 and 7 (funnel.js reads no step): so slidev-stage-check counts its 212 982 grains on these two slides only
---

<!-- Beat 2.2: the web's grains pour into the funnel. <FunnelMorph> (setup/FunnelMorph.vue) starts funnel.js's morph on Starfire's next heard downbeat (music.accent on the audio clock): the 200 000 cosmos grains nearest the web's knot fly into the funnel's shape, the knot first (the Big Bang, the CMB disk, then the bell to the mouth), the other 80 000 fade; the funnel's own grains resolve, then its mesh lands three bars later with a low settle (setup/sfx.js), and the number appears. Reached any other way (a jump, a step back) the funnel stands whole. -->
<StageSoundtrack src="audio/starfire_act2.m4a" :level="0.4" start resync tail="audio/starfire_act2.m4a" />
<StageSoundtrack src="audio/starfire_act2.m4a" :level="0.4" :clip-at="0" />   <!-- (Act 3) re-arms Act 2's bed when stepped back into from Act 3 (its track fades out, this one starts); with Starfire already playing it does nothing, and the line above sets the level -->

<div class="nums scrim" style="--d1: 0s">
  <FunnelMorph><p><b>13 800 000 000</b><span>years</span></p></FunnelMorph>
</div>

<!-- facts: universe-age-planck-2018 -->

<!--
Number: the age of the Universe (13.787 ± 0.020 billion years, Planck 2018), as the funnel's mesh lands.
Picture: the history of the Universe as a funnel in grains (the NASA/WMAP "timeline of the universe" figure): the Big Bang a point at the narrow end, the CMB disk (the Planck map), the dark ages, the first stars, the galaxies, today's web at the mouth.
Sources: Planck 2018 results VI (A&A 641, A6).

(~2 min)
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

<!-- Beat 2.3: down the funnel to the CMB disk; the number at 31 s, once the camera stands before the disk. The next slide's clip starts on this slide's last frame (a take recorded from this deck, videos/clips/dive_atoms.sh). -->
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
space: { path: [[0, { at: proton }]], sway: 0, dim: 1, ambient: 0, hum: false }   # under the clip the world cuts to the proton's pose (the clip's quarks are where the triplet will stand), black
steps: { funnel: 0 }   # (B3 fix) the funnel hidden from here on (FunnelMorph's span), for the check's count
---

<!-- Beat 2.4: the dive into atoms, one clip (videos/clips/dive_atoms.sh): a take from this deck diving from slide 7's last pose into the CMB disk, dissolving (1.6 s, inside the clip) into CERN's "Voyage into the world of atoms" in its version without labels (OPEN-VIDEO-2018-007-003), its scale bar filled from the ground round it (4 Dec), from the carbon atom on at 1.5x, its grey ground fading to black over its last seconds round the proton and its quarks. Its first frame stands under the player (.act-under), so its arrival shows no black. Its sound is baked in (a low riser over the dive, a soft low landing on the dissolve), played at 0.5. -->
<img class="act-under" data-full-bleed src="/figures/act2_dive_first.jpg" alt="" />
<VideoPlayer src="act2_dive_atoms_clean2.mp4" :volume="0.5" />
<StageSoundtrack src="audio/starfire_act2.m4a" :level="0.35" start resync tail="audio/starfire_act2.m4a" />
<StageSoundtrack src="audio/starfire_act2.m4a" :level="0.35" :clip-at="0" />   <!-- (Act 3) re-arms Act 2's bed when stepped back into from Act 3 (its track fades out, this one starts); with Starfire already playing it does nothing, and the line above sets the level -->

<div class="nums soft stack" style="--d1: 0s">   <!-- (4 Dec, visual fixes) `soft`, not `scrim`: the scrim's oval smudged the animation's grey ground behind 0.1 nm -->
  <AtClip :at="8.4" :until="13.4"><p><b>0.1</b><span>nm</span></p></AtClip>
  <AtClip :at="30"><p><b>0.84</b><span>fm</span></p></AtClip>
</div>

<!-- facts: atom-size-0-1-nm-bohr-radius, proton-charge-radius-0-84-fm-codata-2022 -->

<!--
Numbers, by the clip's time: an atom's size (about 0.1 nm; hydrogen's is twice the Bohr radius, 0.106 nm) 8.4-13.4 s, while the carbon atom fills the frame; the proton's charge radius (0.84 fm, CODATA 2022) from 30 s, as the grey ground fades round the proton.
Picture: the dive into the CMB disk (this deck, recorded), then CERN's animation "Voyage into the world of atoms" (2018, Daniel Dominguez; the version without labels, OPEN-VIDEO-2018-007-003) from the carbon atom through the nucleus to a proton and its quarks; no words or scale bar on the frames.
Sources: CODATA 2022 (NIST): the Bohr radius, the proton rms charge radius.

(~1.5 min)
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
space: { path: [[3, { at: [0, -400, 0], dist: 7, yaw: 90, pitch: 0 }]], sway: 0, dim: 1, ambient: 0, hum: false }   # the world black under the clip; the camera cut, unseen, to slide 12's first pose, inside the beam pipe looking along it
steps: { meson: 0, baryon: 0, det: 0, globe: 0 }
---

<!-- ACT 3, "The machine" (notes/storyboard-v2.md beat 3.1; built 4 Dec, "Built (Act 3)"): act3_way_in.mp4, one clip (33.2 s, videos/clips/way_in.sh) with its joins inside it: CERN from above and the LHC ring drawn over the fields (CERN's own names on it), a zoom-dissolve at LHCb's point into the real tunnel, a zoom-dissolve at the tunnel's vanishing point into CERN's dipole cutaway, which ends square on one beam pipe; the camera goes on into its bore until its dark fills the frame and fades to black. Silent; „Age of Wonder“'s middle (Act 3's bed, wonder_act3.m4a) starts on the press. No advance-on-end: the black waits for the press. -->
<VideoPlayer src="act3_way_in.mp4" muted :controls="false" />
<StageSoundtrack src="audio/wonder_act3.m4a" :level="0.3" :clip-at="0" />   <!-- `:clip-at="0"`, not `start`: `start` begins a track only with nothing playing, so Act 2's Starfire (slide 10) went on under Act 3 (the walk, 4 Dec); with clip-at 0 the entry fades the other track out (1.2 s) and starts this one inside the press (rc.7) -->
<Clock off />

<div class="nums scrim stack" style="--d1: 0s">   <!-- 27 km while the ring is drawn (clip 8.6-11.4 s), −271.3 °C while the dipole's cryostat is open (22-30 s); time codes read off the clip's frames -->
  <AtClip :at="8.6" :until="11.4"><p><b>27</b><span>km</span></p></AtClip>
  <AtClip :at="22" :until="30"><p><b>−271.3</b><span>°C</span></p></AtClip>
</div>

<!-- facts: lhc-geneva-27km-100m-four-experiments, cern-lhc-cold -->

<!--
Numbers: the LHC's ring, 27 km round, 100 m under the fields near Geneva; its superconducting magnets at 1.9 K (−271.3 °C).
Picture: CERN from above (the library's cern_overview_short.mp4, CERN), the tunnel (CERN-FOOTAGE-2022-013-001, from 2:35), an LHC dipole cut open to its two beam pipes (CERN-VIDEO-2019-050-008, its first 10.8 s), then into one pipe's bore. CERN's burned-in names (CERN, LHC, the four experiments) and the dipole's small labels are kept, as ruled on 27 Oct.
Sources: home.cern, "The Large Hadron Collider".

(~2.5 min: the clip runs 33 s)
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
<Clock :from="-25" unit="ns" />

<div class="nums" style="--d1: 6s; --d2: 7.2s; --d3: 8.4s">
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
  rate: 0         # world and camera held where slide 12 left them, until <CrossingCue> lets them go on the music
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
<Clock :from="-25" unit="ns" />

<div class="nums" style="--d1: 13s; --d2: 14.2s">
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
  path:   # from where slide 13 left the camera, back through the detector as its parts light, to the whole of it with the cavern's floor and a person at the muon wall's foot; then a slow turn toward side on
    - [0, { at: [3.4, -400.9, 0], dist: 8.4, yaw: -32, pitch: 13 }]
    - [8, { at: [9, -401.2, 0], dist: 20, yaw: -26, pitch: 12 }]
    - [16, { at: [11.5, -401.5, 0], dist: 27, yaw: -20, pitch: 9 }]
    - [70, { at: [11.5, -401.5, 0], dist: 26, yaw: -8, pitch: 7 }]
steps: { det: 1, globe: 0 }
---

<!-- Beat 3.4: LHCb in its real geometry (the kit's lhcb plugin, `src: lhcb-dense`, 446 400 grains from LHCb's DD4hep description via HSF Phoenix; true proportions, scale 1.2 and stretch 1, as Innoday's close) lights behind a front running out from the collision, part by part; the cavern's floor, the cradles the sub-detectors stand on, and a 1.83 m person in grains at the muon wall's foot (Innoday's, 22 Oct) come with it; the camera pulls back through it. -->
<Crossing name="crossing" :lead="40" />
<StageSoundtrack src="audio/wonder_act3.m4a" :level="0.36" start resync tail="audio/wonder_act3.m4a" />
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
space:
  sway: 0
  dim: 0
  ambient: 0
  hum: false
  path:   # up from the detector, looking down on it as it goes, then on to the globe above, which forms as the camera arrives
    - [0, { at: [11.5, -401.5, 0], dist: 26, yaw: -8, pitch: 7 }]
    - [4, { at: [11, -396, 0], dist: 46, yaw: -8, pitch: 62 }]
    - [9, { at: [10, -336, 0], dist: 13, yaw: 0, pitch: 0 }]
    - [60, { at: [10, -336, 0], dist: 12.4, yaw: 4, pitch: 2 }]
steps: { det: 0, globe: 1 }
---

<!-- Beat 3.5: the globe of LHCb's institutes (setup/globe.js, Innoday's builder, 22 Oct): the Earth's coasts and land in grains, the institutes' cities lighting one after another, Vilnius last and brightest, forming from 5.5 s as the camera arrives. -->
<StageSoundtrack src="audio/wonder_act3.m4a" :level="0.36" start resync tail="audio/wonder_act3.m4a" />
<Clock off />

<div class="nums" style="--d1: 10s">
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
space: { path: [[3, { at: lhcb }]], sway: 0, dim: 1, ambient: 0, hum: false }   # under the reel the world cuts, unseen, to the whole detector (Act 4's first pose, storyboard SC): the reel ends on the detector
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
class: credits-page
transition: fade
space: { at: lhcb, sway: 0, dim: 0.7, ambient: 0, hum: false }   # (Act 3) the whole detector resting behind the page, where slide 16's reel left the world (was slide 10's recipes, B3 decision 20): no flight to a page not shown in the room
steps: { cosmos: 0, det: 1, globe: 0 }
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
  music: Scott Buckley, "Age of Wonder" and "Starfire" (scottbuckley.com.au), CC BY 4.0 (cut and joined)
</div>

<!--
The licence credits, on a page of their own after the last slide shown (as Innoday and Karjera do); only what slides 1–16 show (storyboard v2, the deck's end state). Act 2 adds the Planck map; Act 3 the LHCb geometry (its GPL-3.0 and Apache-2.0 licences ask for the line), the globe's data and the event (CC0); its clips are CERN's; its atoms animation is CERN's ("Voyage into the world of atoms", 2018, Daniel Dominguez, OPEN-VIDEO-2018-007-001), and CERN's need no line (house rule). The later acts' lines come back with their slides.

(~0 min)
-->

---
hide: true
space: { at: paper, dim: 0.06, ambient: 0 }   # Tokyo's slide 7
---

<StageSteps :set="{ pq5: 1, meson: 0, baryon: 0, th1: 0, th2: 0, dot: 0, det: 0, data: 0, grid: 0 }" />
<Clock off />

<div class="nums tr" style="--d1: 2s">
  <p><b>1964</b><span>quarks</span></p>
</div>

<!-- facts: quark-model-1964-papers, pentaquark-idea-1964 -->

<!--
Message: the quark idea came in 1964 from Gell-Mann and, independently, Zweig at CERN; both papers already allow four quarks and an antiquark, a pentaquark. Whether one exists took the rest of the century, and a false alarm (next).
Picture: Tokyo's two portraits with their papers' passages, and beside them Karjera's cover particle (uudc c̄ in colour charge, setup/pentaquark.js) gathering.
Sources: M. Gell-Mann, Phys. Lett. 8 (1964) 214; G. Zweig, CERN-TH-401 (1964). The portraits' and scans' licence is open (Tokyo's Figures; Open for the owner).

(~1.5 min)
-->

---
hide: true
space:
  at: [12, -402, 0]
  dist: 17
  yaw: -42
  pitch: 10
  dim: 0
  ambient: 0
  hum: false
  path:
    - [0, { at: [4.0, -400.8, 0], dist: 19, yaw: -20, pitch: 12 }]
    - [3, { at: [5.5, -400, 0], dist: 17, yaw: -24, pitch: 11 }]
    - [9, { at: [12, -402, 0], dist: 17, yaw: -42, pitch: 10 }]
---

<Crossing name="crossing" :lead="40" />
<StageSteps :set="{ dot: 0, det: 2, data: 1, grid: 0, timepix: 0 }" />
<Clock :from="1" :to="900" :run="105" unit="µs" />

<div class="nums" style="--d1: 9.5s; --d2: 10.7s">
  <p><b>4</b><span>TB/s</span></p>
  <p><b>3</b><span>%</span></p>
</div>

<!-- facts: lhcb-run3-readout-4tbs, internet-intl-bandwidth-2022 -->

<!--
Station 5, the readout (7:15–9:00): hits become bytes.

Message: every crossing is read out whole, and that is a flood of data.

Say: "Every place a particle touched is now a number. LHCb reads out the
whole detector for every crossing, thirty million times a second: about four
terabytes every second. That is about three percent of all the internet
traffic that crosses the world's borders, from one experiment."

The grains our tracks passed through (its hits) turn white, the rest of the
detector dims, and the hits leave downstream; the stream of crossings starts.
The clock runs on in µs without stopping on a value: no public source gives
the readout's latency (storyboard, "The clock").

Sources: arXiv:2105.04031 (4 TB/s average in Run 3); TeleGeography 2022
(997 Tbps of international bandwidth: 4 TB/s is 32 Tbps, about 3 %).

(~1.75 min)
-->

---
hide: true
space:
  at: [30, -401.5, 0]
  dist: 10
  yaw: -35
  pitch: 8
  dim: 0
  ambient: 0
  hum: false
  path:
    - [0, { at: [12, -402, 0], dist: 17, yaw: -42, pitch: 10 }]
    - [4, { at: [30, -401.5, 0], dist: 10, yaw: -35, pitch: 8 }]
---

<StageSteps :set="{ dot: 0, det: 0, data: 2, grid: 0 }" />
<Clock :from="1" :to="900" :run="120" unit="ms" />

<div class="nums" style="--d1: 5.5s; --d2: 6.7s">
  <p><b>500</b><span>GPUs</span></p>
  <p><b>30 → 1</b><span>MHz</span></p>
</div>

<!-- facts: lhcb-hlt1-500-cards-89khz, lhcb-run3-hlt1-1mhz-out, lhcb-hlt1-30mhz -->

<!--
Station 6, HLT1, cut one (9:00–11:00).

Message: the first cut keeps one crossing in thirty, and ours survives.

Say: "Nobody can store that. So the first filter runs on about five hundred
graphics cards, the same chips as in a gaming PC, and looks at every crossing
in real time. Of thirty million a second, it keeps about one million. Ours is
one of them."

The trigger's gesture, the first of three: at the gate the crossings burst
into dust, about one in thirty passes, and ours (the white packet) stays lit
just past it. The clock runs on in ms without stopping on a value.

Sources: arXiv:2606.14480 (about 500 GPU cards in HLT1); arXiv:2408.03881
(HLT1 output about 1 MHz); LHCb Starterkit (30 MHz of non-empty crossings).

(~2 min)
-->

---
hide: true
space:
  at: [56.5, -401.5, 0]
  dist: 17
  yaw: -40
  pitch: 12
  dim: 0
  ambient: 0
  hum: false
  path:
    - [0, { at: [30, -401.5, 0], dist: 10, yaw: -35, pitch: 8 }]
    - [5, { at: [56.5, -401.5, 0], dist: 17, yaw: -40, pitch: 12 }]
---

<StageSteps :set="{ dot: 0, det: 0, data: 3, grid: 0 }" />
<Clock :from="1" :to="48" :run="110" unit="h" />

<div class="nums" style="--d1: 6s; --d2: 7.2s; --d3: 8.4s">
  <p><b>30</b><span>PB</span></p>
  <p><b>10</b><span>GB/s</span></p>
  <p><b>1 in 500</b><span>bytes</span></p>
</div>

<!-- facts: lhcb-trigger-5tbs-10gbs, lhcb-buffer-80-hours, lhcb-upgrade1-trigger -->

<!--
Station 7, the buffer and HLT2, cut two (11:00–13:00): the same gesture.

Message: the survivors wait on disk while the detector is calibrated, then a
second, slower cut decides; one byte in five hundred is kept.

Say: "What survives waits in a buffer of thirty petabytes of disk, for hours,
sometimes days, while we calibrate the detector precisely. Then the second
filter looks at each crossing in full detail. In the end LHCb writes about ten
gigabytes a second to storage: of every five hundred bytes the detector
produced, one is kept. Ours, again, is that one."

The disc round the lane is the disk buffer; the second gate is the same
gesture as the first. The clock turns to hours: the final decision comes
hours to days later (the buffer could hold about 80 hours at 1 MHz: a
capacity, not a wait).

Sources: arXiv:2412.05041 (30 PB buffer, 10 GB/s to storage, one byte in
500; hours to days); arXiv:2305.10515 (80 hours at 1 MHz).

(~2 min)
-->

---
hide: true
clicks: 2
space:
  at: [118, -404.5, 0]
  dist: 30
  yaw: -30
  pitch: 18
  dim: 0
  ambient: 0.06
  hum: false
  path:
    - [0, { at: [56.5, -401.5, 0], dist: 17, yaw: -40, pitch: 12 }]
    - [3.5, { at: [95, -400, 0], dist: 12, yaw: -36, pitch: 12 }]
    - [8, { at: [118, -404.5, 0], dist: 30, yaw: -30, pitch: 18 }]
---

<StageSteps :set="{ dot: 0, det: 0, data: 4, grid: 1 }" :clicks="{ 1: { grid: 2 }, 2: { grid: 3 } }" />
<Clock :keys="[[0, 0], [25, 11]]" unit="years" />

<div class="nums" style="--d1: 8.5s; --d2: 0.4s; --d3: 0.4s">
  <p><b>1</b><span>EB</span></p>
  <p v-click="1"><b>42</b><span>countries</span></p>
  <p v-click="2"><b>100 000</b><span>files</span></p>
</div>

<!-- facts: cern-exabyte, cern-wlcg, lhcb-open-data, lhcb-run1-release-sarpis, sarpis-interview-run1-1-5-years, lhcb-run1-volume-sources-differ -->

<!--
Station 8, the data centre, the grid and the open data (13:00–15:30).

Message: the kept data are stored for decades, shared across the world, and
then opened to everyone; Vilnius did that last step.

Say: "The data that survive go to CERN's data centre. In December last year
CERN passed one exabyte of stored data, a million terabytes, mostly on
magnetic tape. [click] From there they go out to the computing grid: more than
170 sites in 42 countries share the work. [click] And then, years later, the
data are opened to anyone. Our collision was recorded in 2012. Here in
Vilnius we prepared LHCb's whole Run 1 data for release: more than a hundred
thousand files, found, checked and copied one by one, a year and a half of
work. In December 2023 it went public, and our collision with it."

The store gathers as the stream ends in it; click 1: the 42 sites and their
threads; click 2: the thread to Vilnius turns white. The clock turns to years:
recorded 2012, released 2023 (11 years). "1 EB" is all of CERN's stored LHC
data, not LHCb's alone. The open-data volume differs by source (800 TB
official, over 1 PB with everything, 100 000+ files): the screen shows the
files.

Sources: home.cern, December 2025 (one exabyte); WLCG (170 sites, 42
countries); Vilnius University (Run 1 release: over 100 000 files);
VU Library interview, 5 March 2026 (a year and a half).

(~2.5 min)
-->

---
hide: true
space: { path: [[3, { at: [2603.2, 0.1, 6.0], dist: 2.4, yaw: -10, pitch: 8 }], [7.5, { at: [2603.2, 0.1, 6.0], dist: 2.4, yaw: -10, pitch: 8 }], [11.5, { at: [2598.3, 0.6, 5.0], dist: 10, yaw: -10, pitch: 8 }]], dim: 0.15, ambient: 0 }   # Karjera's (23 Oct): in close on the 1 TB sphere, held while it is named, then back to the 800 pile
---

<!-- Part III's open data (master.md 18): OpenData's piles as Karjera last had them (bc19a39^, its slides 15–17), the open data white and all of LHCb's blue (gold in both talks). One sphere is 1 TB. -->
<StageSteps :set="{ scale: [0, 1], 'scale:labels': 1, dot: 0, det: 0, data: 0, grid: 0 }" />
<Clock off />

<div class="nums" style="--d1: 8s">
  <p><b><Count name="open" :from="0" :to="800" :delay="8000" /></b><span>TB</span></p>
</div>

<!-- facts: laptop-stack-over-1km-worked, lhcb-run1-full-release-2023, sarpis-interview-run1-1-5-years, lhcb-pentaquark-2015-run1-data, lhcb-open-data -->

<!--
Message: data you can hold: one sphere is a terabyte; the pile is the 800 TB of Run 1 that LHCb opened in 2023, the data the 2015 pentaquarks were found in.
Picture: in close on the 1 TB sphere (named "1 TB"), then drawn back to the pile of 800 such spheres as the count runs to 800 TB. The Run 1 volume differs between sources (Figures: CHECK); the notes keep "about 800 TB".

(~0.6 min)
-->

---
hide: true
space: { at: [2591.5, 2.0, 1.5], dist: 20.8, yaw: 54.8, pitch: 2.8, flight: 5, dim: 0.15, ambient: 0 }   # OpenData's 4 PB pose (its slide 8)
---

<StageSteps :set="{ scale: [0, 1, 2], 'scale:labels': 0, dot: 0, det: 0, data: 0, grid: 0 }" />
<Clock off />

<div class="nums" style="--d1: 5.2s">
  <p><b><Count name="open" :from="800" :to="4000" :delay="5200" :ms="900" /></b><span>TB open data</span></p>
</div>

<!-- facts: lhcb-ntupling-service-4pb, lhcb-open-data -->

<!--
Message: what LHCb has opened to anyone: about 4 000 TB, through its ntupling service.
Picture: five copies of the pile merge into one of 4 000 spheres; the count runs from 800 to 4 000 TB.

(~0.4 min)
-->

---
hide: true
space: { at: [2570.5, 6.5, -7], dist: 65, yaw: 21.8, pitch: 7.1, sway: 4, dim: 0.15, ambient: 0 }   # OpenData's 100 PB pose (its slide 9), Karjera's x
---

<StageSteps :set="{ scale: [0, 1, 2, 3], 'scale:labels': 0, dot: 0, det: 0, data: 0, grid: 0 }" />
<Clock off />

<div class="nums" style="--d1: 2.4s">
  <p><b>&gt;&thinsp;<Count name="lhcb" :from="0" :to="100000" :delay="2400" /></b><span>TB all LHCb data</span></p>
</div>

<!-- facts: lhcb-data-100pb, lhcb-data-total-2026, laptop-stack-over-1km-worked, lhcb-ntupling-service-4pb, lhcb-open-data-policy -->

<!--
Message: all the data LHCb has collected, more than 100 000 TB (a stack of 1 TB laptops over a kilometre high); the white pile in front is open.
Picture: the camera pulls far back; a blue pile of 100 000 spheres rises behind the white one; "> 100 000 TB" counts up (a lower bound: LHCb's 100 PB is its March 2025 figure).
Sources: B. Couturier, ISGC 2025; LHCb, arXiv:2504.00610 (the open data policy).

(~0.45 min)
-->

---
hide: true
space: { at: [1199.83, 0, 1.06], dist: 29.07, yaw: 0, pitch: 60, sway: 0, dim: 0.05, flight: 1.3, ambient: 0 }   # Karjera's slide 13 (23–25 Oct): the Europe pose its names are projected from
clicks: 5
---

<!-- Part III's Vilnius (master.md 19), from Užsikrauk karjerai's slides 13–14: the speaker's road round Europe, Vilnius → CERN → Glasgow → CERN → Ireland → Vilnius → Heidelberg → CERN → Bonn → CERN → Vilnius → Manchester → CERN, in 5 clicks; the trail in the master's light blue (gold in Karjera). -->
<StageSteps :set="{ route: 1, lietuva: 0, th1: 0, th2: 0, dot: 0, det: 0, data: 0, grid: 0 }" :clicks="{ 1: { route: 3 }, 2: { route: 5 }, 3: { route: 7 }, 4: { route: 9 }, 5: { route: 10 } }" />
<Clock off />

<div class="city late" style="left: 742px; top: 153px; animation-delay: 1.9s">Vilnius</div>
<div class="city late" style="left: 421px; top: 344px; animation-delay: 2.5s">CERN</div>
<div v-click="1" class="city step" style="left: 138px; top: 56px; --step-delay: 0.15s">Glasgow</div>
<div v-click="2" class="city step" style="left: 102px; top: 116px; --step-delay: 0.15s">Ireland</div>
<div v-click="3" class="city step" style="left: 500px; top: 285px; --step-delay: 0.15s">Heidelberg</div>
<div v-click="4" class="city step" style="left: 337px; top: 180px; --step-delay: 0.15s">Bonn</div>

<!-- facts: lhcb-vilnius-joined -->

<!--
Message: the people behind the dot: the speaker's road through LHCb's institutes, out from Vilnius and back.
Picture: Europe's outline in grains from above; the route draws from Vilnius to CERN, then one leg pair per click (Glasgow, Ireland, Heidelberg, Bonn); each place named as the trail reaches it. The owner's slots to tell are his (Karjera's notes).

(~0.6 min)
-->

---
hide: true
space: { path: [[0, { at: [1199.83, 0, 1.06], dist: 29.07, yaw: 0, pitch: 60 }], [4.4, { at: [1199.83, 0, 1.06], dist: 29.07, yaw: 0, pitch: 60 }], [8.2, { at: [1210.6, 0.25, -6.5], dist: 15, yaw: 0, pitch: 62 }]], sway: 0.3, dim: 0.35, ambient: 0 }   # Karjera's slide 14: holds the Europe view while the last legs draw (Manchester), then dives to Vilnius
---

<StageSteps :set="{ route: 14, lietuva: 1, th1: 0, th2: 0, dot: 0, det: 0, data: 0, grid: 0 }" />
<Clock off />

<div class="city held" style="left: 742px; top: 153px">Vilnius</div>
<div class="city held" style="left: 421px; top: 344px">CERN</div>
<div class="city held" style="left: 138px; top: 56px">Glasgow</div>
<div class="city held" style="left: 102px; top: 116px">Ireland</div>
<div class="city held" style="left: 500px; top: 285px">Heidelberg</div>
<div class="city held" style="left: 337px; top: 180px">Bonn</div>
<div class="city held manc" style="left: 282px; top: 113px">Manchester</div>
<div class="city dive" style="left: 718px; top: 230px">Vilnius</div>

<!-- facts: lhcb-vilnius-joined -->

<!--
Message: home: the group in Vilnius, where the open data's analysis that ends this story was done.
Picture: the last legs draw (Manchester, 2 s in), the names go at 4.4 s, the camera dives to Vilnius and Lithuania's outline comes up.

(~0.65 min)
-->

---
hide: true
space: { at: [1500, 2.4, 0], dist: 19.8, yaw: 0, pitch: 3, sway: 0.4, dim: 0.05, ambient: 0 }   # Karjera's trial slide (24 Oct, before it was cut there for time), its pose
clicks: 2
---

<!-- Part IV's "how you know" (master.md 20), from Užsikrauk karjerai's history (8f8eef8^, its slide 11): 140 dots in four days make a bump (th1); click 1 lights its bin; click 2, 3 500 dots in 100 days (th2): the bump is gone. In the master's blues. -->
<StageSteps :set="{ th1: 1, th2: 0, dot: 0, det: 0, data: 0, grid: 0 }" :clicks="{ 1: { th1: 2 }, 2: { th1: 0, th2: 1 } }" />
<Clock off />

<AfterFlight :delay="4.6"><div v-click.hide="2" class="nums" style="--d1: 0s"><p><FillClock name="th1" :to="4" unit="day,days" :fill="7" /></p></div></AfterFlight>
<div v-click="2" class="nums" style="--d1: 0.6s"><p><FillClock name="th2" :to="100" unit="day,days" :at="2" :delay="0.6" :fill="12" /></p></div>

<!-- facts: particle-decay-reconstructed-mass, theta-toy-140-entries, chance-bumps-shrink-with-data, poisson-fluctuation-sqrt-n, theta-plus-2003-false-alarm, theta-plus-leps-japan-19-events, theta-plus-clas-2006-null -->

<!--
Message: how you know you have found something: a bump in four days of data can be chance; with a hundred days a chance bump goes away and a real one stays. The audience judges the first plot before the second.
Picture: a toy mass plot fills grain by grain as its days tick (140 entries, 4 days); click 1 lights the bump's bin; click 2 empties it and a second plot fills with 3 500 entries in 100 days, flat where the bump was. The toy is shaped on the Θ⁺ of 2003 (LEPS, 19 events), which later data (CLAS, 2006) did not confirm.
Sources: the facts above (Karjera's notes hold the toy's construction).

(~1.6 min)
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

---
hide: true
space: { at: [-0.8, -398.0, 0.9], dist: 15.5, yaw: -15, pitch: 5, flight: 2.2, dim: 0, ambient: 0, hum: false }   # wide: the VELO lower right, the strand climbing to the picture upper left (27 Oct review: the place's front view hid both)
---

<!-- Spine A's inventions, PROTOTYPE 1 of 2 (dense: over the lit detector), for the owner before any other invention is built: a strand of grains grows out of the VELO's pixels to the Timepix chip's best-known use (setup/offshoot.js, `timepix` at the opening station). Innoday's Timepix slide's picture. -->
<Crossing name="crossing" :lead="40" />
<StageSteps :set="{ dot: 0, det: 1, timepix: 1, data: 0, grid: 0 }" />
<Clock off />

<div class="nums" style="--d1: 2.6s">
  <p><b>2006</b><span>Timepix</span></p>
</div>

<!-- facts: gave-timepix-artemis, ktbest-advacam, gave-timepix-2006, lhcb-velopix -->

<!--
Message: the hybrid pixel chips CERN's collaborations made for particle tracking (the Medipix family) gave Timepix (2006), which now flies on NASA's Artemis to count radiation; and it came back: the VELO's own chip, VeloPix, is built on Timepix3. The strand leaves the VELO as that family's place in LHCb, a simplification the notes say once (Open for the owner).
Picture: a strand of light-blue grains grows from the VELO at the vertex up to a slow cluster where the picture stands as a sheet in the world; one wide frame holds the VELO, the strand and the picture; "2006 Timepix" low left. The detector stays lit behind.
Sources: the facts above (Innoday's notes hold them). Picture credit: NASA (public domain).

(~0.5 min)
-->

---
hide: true
space: { at: [113.5, -394.8, 1.8], dist: 19, yaw: -20, pitch: 8, flight: 2.2, dim: 0, ambient: 0, hum: false }   # wide: CERN's store lower right, the strand climbing to the page upper left
---

<!-- Spine A's inventions, PROTOTYPE 2 of 2 (sparse: the grid round CERN's store): a strand grows out of CERN's store to the first website, the problem the data's sharing forced (setup/offshoot.js, `web` at the grid station). Karjera's picture. -->
<StageSteps :set="{ dot: 0, det: 0, data: 4, grid: 2, web: 1 }" />   <!-- grid 2: the sites without the thread to Vilnius, so one strand leaves the store -->
<Clock off />

<div class="nums" style="--d1: 2.6s">
  <p><b>1990</b><span>first website</span></p>
</div>

<!-- facts: gave-www-proposal-lhc, gave-www-next-server, gave-www-first-site-date, gave-www-first-site-text, gave-www-pellow-1991 -->

<!--
Message: sharing the data of a lab spread over the world was the problem the web was made for, at CERN: the first website went up in 1990.
Picture: a strand of grains grows out of CERN's store at the grid's centre to the first website's page standing as a sheet in the world; one wide frame holds the store, the strand and the page; "1990 first website" low left.
Sources: home.cern, "The birth of the web" and info.cern.ch (the facts above). The picture: a capture of info.cern.ch (CERN; no credit).

(~0.5 min)
-->

---
hide: true
space: { at: [0, 4.2, 0], dist: 52, yaw: 18, pitch: 10, dim: 0, ambient: 0 }   # the pull-back's last pose, resting under the clip
---

<!-- Part V's flag (master.md 27): the library's lis_flag.mp4 (Innoday's render, 20 s, silent): the whole SciFi module, its cold box with the light injection system, a laser writing the Lithuanian flag. The recorded close follows it once v0.11's recorded mode is out (the Scheduler, 27 Oct). -->
<VideoPlayer src="lis_flag.mp4" muted :controls="false" transition="fade" />
<StageSteps :set="{ jp: 0, dot: 0, det: 0, data: 0, grid: 0 }" />
<Clock off />

<!-- facts: lhcb-scifi, lhcb-scifi-lis, lhcb-vilnius-scifi-lis -->

<!--
Message: the part of LHCb the group in Vilnius works on: the SciFi tracker's light injection system.
Picture: a Blender render after the SciFi drawing (not a photograph): the module panning down, the cold box outlined (~7 s), the flag written on it (12–17.6 s), held on its last frame.
Source: Innoday's notes (lis_flag.mp4 in its manifest).

(~0.4 min)
-->
