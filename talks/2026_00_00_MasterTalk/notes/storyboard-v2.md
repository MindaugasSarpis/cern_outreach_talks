# MasterTalk, storyboard v2: the seminar as one flow

4 Dec 2026. Replaces Act 1 of `notes/act1.md` (3 Dec) and fills in the acts of the approved design
(`docs/superpowers/specs/2026-12-03-mastertalk-seminar-design.md`), whose acts, minutes and moments still hold;
its "stops cut into the zoom" for Act 1 is overruled. What the reference talks did, with the owner's words:
`notes/study.md`. Facts are cited by id from `research/facts.jsonl`; "new" means not yet in the bank.

The owner's acceptance criteria, 4 Dec:

- "jumping to videos / stills from the zoomout video breaks the flow, it's not a uniform video but these
  transitions with pixels get in the way and look cheap, web of the universe looks like a flat image, we had a
  very nice 3d space which could be traversed, cassini and such are out of place, and the spectrum was just
  static"
- "This pixelated transition I don't like anymore should be more seemless. The pixels remind me of early pptx."
- "Look at them and make a flowing seamless talk with audio soundtrack, some effects, some 3D effects. Has to be
  really incredible."
- "cassini would go as a separate block after the zoomout in order not to break it"

## Rules for every beat

- The camera never jump-cuts out of a 3D scene. A pose change happens only under a clip that covers the world.
- A clip's last frame becomes the next scene (a takeover) or the next clip's first frame. A fade through black
  only where the place really changes. No dust, no pixels: the deck's `videos.transition` becomes `fade`, its
  `dust:` goes, and no clip uses `exit="push"` (its grains stream past the camera: the same look).
- Pictures and numbers only, each number with its unit; no titles or statements; never gold; real imagery;
  credits in tiny print on the last slide; no advance-on-end; no speaker-notes writing; about 600 000 grains a
  slide at most; a heavy finale is a recording.
- One music arc per act. Accents land on measured points of the music, set on the audio clock
  (`music.accent`, `drop`, `clock: music`, a clip slaved to the track), never on the world clock. Effects only
  where something happens: the dive, the grains forming, the collisions. No flight or clip whooshes.

Join codes used in the tables (where each lives: `notes/study.md`, "Joins that work"):
**TK** frame-match takeover · **MO** grain morph · **CM** camera move in one world · **IX** dissolve inside a
recorded clip · **RT** world → recorded take starting on the world's frame (or one take split on a click) ·
**LP** clip → loop · **DD** dark-to-dark fade · **SC** subject continuity under a clip · **FB** fade through
black (a real change of place).

---

## (a) The whole seminar

### Act 1, Out (≈10 min)

| # | On screen | What moves in 3D | Join into the next | Sound | Number (fact) | Min |
|---|---|---|---|---|---|---|
| 1.1 | The zoom's first frame: FTMC from above, still | world black, the camera already at the takeover pose | the press starts the clip on the same frame (the still is frame 0): no visible cut | silence; the press unlocks audio | — | 0.5 |
| 1.2 | `act1_zoom_out.mp4`, 4:13.45, one clip: FTMC, Vilnius, the Earth, the Sun's glare, the stars, the Milky Way, other galaxies, the dark flight, the cosmic web | nothing live; the world waits at the takeover pose | **TK**: the clip's last frame is the next slide's still | „Age of Wonder“ from the piece's 0:03, the clip slaved to it; its arrival (piece 230.0 s) on the web's first frame (clip ≈227 s); the zoom's own low hum baked in | 12 756 km (`earth-diameter-12756-km`), 384 400 km (`moon-distance-384400-km`), 150 000 000 km (`earth-sun-distance-150-million-km`), 4.2 light-years (`proxima-centauri-4-25-light-years`), 100 000 light-years (`milky-way-100000-light-years`), 2 500 000 light-years (`andromeda-2-5-million-light-years`), one at a time | 4.5 |
| 1.3 | The web: the still turns into grains, the generated web round it, then the flight through it and back to the picture's viewpoint | `<StageTakeover look="world">` 300 k + the `cosmos` builder 280 k; Innoday's flight, 60 s | **FB** (from the edge of the observable universe to Saturn): the world dims to black as Cassini fades in | the piece goes on; its climax (piece 284.0 s) fires a flare through the web's filaments by `music.accent`; a low swell as the still breaks; the piece ends on the drift | 46 000 000 000 light-years (`observable-universe-radius-46-gly`) | 2.5 |
| 1.4 | Cassini block: `act1_cassini_dives.mp4` (1:47): Cassini at Saturn, the ring dives, the plunge | world black under the clip, held at the web's pose | **FB** back out to the web (Act 2 opens there) | Cassini's own score at 0.8, no bed | 1 400 000 000 km (`saturn-sun-distance-1432-million-km`) | 2.5 |

### Act 2, In (≈11 min)

| # | On screen | What moves in 3D | Join into the next | Sound | Number (fact) | Min |
|---|---|---|---|---|---|---|
| 2.1 | Back at the web where the flight left it, drifting | `cosmos` 280 k | **MO** on the press | Starfire bed from bed 81.8 s (`starfire_act2.m4a`, B2) at 0.3 | — | 1.0 |
| 2.2 | The web's grains pour into the funnel; its eras light; its mesh comes | `funnelSeq` takes the cosmos into the funnel (9 s); the camera out to the side, then low beside the mouth | **CM** | the morph starts on the bed's next downbeat; a rising low swell; a soft low settle when the mesh lands, three bars later | 13 800 000 000 years (`universe-age-planck-2018`), on the settle | 2.0 |
| 2.3 | Down the funnel: today's galaxies, the first stars, the dark ages, the CMB disk filling the frame | the camera in at the mouth and down the axis | **RT**: the next clip starts on this pose's frame | bed 0.4 | 380 000 years (`cmb-formed-380000-years-esa`) | 2.5 |
| 2.4 | `act2_dive_atoms.mp4`, ≈45 s: the dive into the disk until its grains fill the frame, a dissolve inside the clip into one atom, its nucleus, a proton, its three quarks | nothing live; the world cut to the proton's pose under the clip | **TK**: the clip's last frame becomes grains (the overlay look, an invisible switch) | baked: a low glide through the dive, a soft low landing on the dissolve; bed 0.35 | 0.1 nm (new), 0.84 fm (new), at their time codes | 1.5 |
| 2.5 | The proton: its picture's grains fall back and the proton stands in colour charge (three quarks, gluon curls) where the clip's quarks were; the camera pulls back | takeover 300 k → `triplet` (baryon) | **CM** a short move | three low tones glide into one chord as the triplet gathers, on a downbeat | 3 quarks (`proton-neutron-three-quarks`), 1 % (`proton-mass-quarks-1-percent`) | 2.5 |
| 2.6 | The two recipes: the meson (quark and antiquark) beside the proton | `triplet` ×2 | **FB** into Act 3 (from inside a proton to Geneva) | the bed rides down and fades on leaving | — | 1.5 |

### Act 3, The machine (≈20 min; coarser)

| # | On screen | What moves in 3D | Join into the next | Sound | Number (fact) | Min |
|---|---|---|---|---|---|---|
| 3.1 | `act3_way_in.mp4` (new, ≈40 s): CERN from above → a zoom-dissolve at the ring into the real tunnel → a dissolve into the dipole cutaway, ending inside a beam pipe | nothing live; the world cut to the beam pipe's pose | **DD**: the clip ends in the pipe's dark, the world opens in the pipe | „Age of Wonder“'s middle (Tokyo's `wonder_bed.m4a`) at 0.3; the clip silent | 27 km (`lhc-geneva-27km-100m-four-experiments`), −271.3 °C (`cern-lhc-cold`) | 2.5 |
| 3.2 | The beam pipe: the bunches run in and stop short of each other | `<Crossing>` (pilot station 2) | **CM** | bed 0.3 | 25 ns, 2 500 bunches, 160 000 000 000 protons (`cern-lhc-collisions`, `lhc-bunch-milky-way`) | 2.0 |
| 3.3 | The crossing: time nearly stops, the event's particles fan out | `lhc-collision`, the talk's Λb⁰ event (record 28040) | **CM** pull back through the detector | the bed ducks one bar before; the run-in is started by `music.accent` so the crossing lands on a downbeat; the collision's swell and thump (`components/lhc-opening/sound.js`) | 30 000 000 per second (`lhcb-hlt1-30mhz`); 65 particles (the event file) | 2.5 |
| 3.4 | LHCb's real geometry in grains, a person at 1.83 m, the tracks lighting it part by part | the kit's `lhcb` plugin + Karjera's cavern, supports, person | **CM** up the shaft and through the surface | bed rises; glints where the debris front reaches each part | 100 m (`lhcb-100m-below-ground`), 18.8 m (`lhcb-muon-m5-18p8m`) | 5.0 |
| 3.5 | The Earth: a globe of LHCb's institutes, Vilnius lit | globe in grains | **SC**: under the reel the world cuts to Act 4's first pose | bed | 1 891 members (`lhcb-collaboration-sep-2026`) | 3.0 |
| 3.6 | LHCb's people: the English `lhcb_thanks` reel the owner named (source and licence to find), else `lhcb.mp4` muted | — | **SC**: the reel ends on the detector; Act 4 opens on it | bed 0.4 over the muted reel (`lhcb.mp4`'s score not cleared) | — | 2.0 |
| | the owner's words at the holds | | | | | 3.0 |

### Act 4, The answer (≈24 min; coarser)

The pilot's "one collision" is the thread: from the detector through the trigger and the data centre to its dot
in the 2019 peak. Music: Starfire bed, a later section cut as its own file (`starfire_bed_b.m4a`), so Act 2's
opening does not repeat; the crescendo, the 1:37 arrival and the 2:54.85 downbeat stay held for the close.

| # | On screen | What moves in 3D | Join into the next | Sound | Number (fact) | Min |
|---|---|---|---|---|---|---|
| 4.1 | The readout: the event's data leaving the detector | `stream` (pilot st. 5) | **CM** | bed 0.3 | 4 TB/s (`lhcb-run3-readout-4tbs`) | 2.0 |
| 4.2 | HLT1 | `stream` gate 1 (st. 6) | **CM** | bed | 500 GPUs (`lhcb-hlt1-500-cards-89khz`), 1 MHz (`lhcb-run3-hlt1-1mhz-out`) | 2.0 |
| 4.3 | The buffer and HLT2 | gate 2 (st. 7) | **CM** | bed | 80 hours (`lhcb-buffer-80-hours`) | 2.0 |
| 4.4 | The data centre and the grid, a thread to Vilnius | `grid` (st. 8) | **CM** | bed | 1 EB (`cern-exabyte`), 170 sites (`cern-wlcg`) | 2.5 |
| 4.5 | Open data as piles of 1 TB spheres | `floor`, `lineup` (OpenData's) | **CM** | bed | `lhcb-open-data`, `lhcb-ntupling-service-4pb` | 2.0 |
| 4.6 | How you know: a bump that fills in days and goes away | `khistogram` ×2 (trial) | **CM** | landing clicks (Karjera's `DataSfx`) | `stonkus-bsc-2026-yield` | 2.0 |
| 4.7 | 1964: the quark papers allow five; the colour-charge pentaquark gathers beside them | `page` ×4, `kpentaquark` | **CM** | bed | 1964 (`quark-model-1964-papers`, `pentaquark-idea-1964`) | 2.0 |
| 4.8 | The 2019 peaks fill from the detector: grains arc from LHCb into the J/ψ p bins, the fit, three narrow peaks, our dot in its bin; the camera moves over it the whole time | live `histogram` with `focus` or Tokyo's data take (`data2019e.mp4` + `<ClipLoop>` + `<EndDrift>`) | **TK** (the plot's last frame) or **CM** to the Dalitz plane beside it | a low hit on the crossing frame (baked or live on the music); clicks as grains land; the peaks rung in B minor | 246 000 Λb⁰ (`lhcb-pentaquark-2019-yield`), 7.3 σ (`lhcb-pentaquark-2019`) | 3.5 |
| 4.9 | Dalitz plot in 3D: candidates fall in, columns rise, the camera glides over the bands, then draws back | Dalitz3D as a world builder (not its own canvas) | **MO**: the bands' grains gather into the pentaquark | bed | 2019 (`lhcb-pentaquark-2019`) | 2.5 |
| 4.10 | The pentaquark close up, four heartbeats | `pentaquark-cc` | **CM** to the three interiors | heartbeat (`heartbeat.js`), Act 4's last accent | 5 quarks | 1.5 |
| 4.11 | What they could be: molecule, compact, hadroquarkonium, moving | `interior` ×3, one slow orbit | **FB** into Act 5 (from a particle's inside back to CERN's ring) | the bed fades | — | 2.0 |

### Act 5, What it gave (≈14 min; coarser)

No bed: the stage's low drone (Innoday's constant `Drone.vue`, about −29 LUFS) under speech, for contrast before
the close. Each invention is a strand of grains from the part of the machine whose problem forced it to its photo
standing in the world (spine A's prototypes, hidden slides 43–44), the camera along the strand (**CM**).

| # | On screen | Strand from → to | Join | Sound | Number (fact) | Min |
|---|---|---|---|---|---|---|
| 5.1 | LHC ring in grains, six strands | `collider` + `strands` | **CM** | drone | — | 1.0 |
| 5.2 | the first website on the first server | the grid → the web | **CM** | a soft glint on arrival | 1990 (`gave-www-first-site-date`) | 2.0 |
| 5.3 | the touchscreen | the SPS control room → the screen | **CM** | glint | 1972 (`ktbest-touchscreen`) | 2.0 |
| 5.4 | hadron therapy | the beam → a treatment room | **CM** | glint | 10 000 patients (`hadron-therapy-10000-patients-2020`) | 2.0 |
| 5.5 | PET and Timepix | the calorimeters / the VELO → a scanner, the chip in space | **CM** | glint | 1977 (`gave-pet-mouse-1977`), 2006 (`gave-timepix-2006`) | 2.5 |
| 5.6 | White Rabbit | the 25 ns clock → the timing network | **CM** | glint | 2008 (`gave-white-rabbit-2008`) | 1.5 |
| 5.7 | Superconducting lines | the dipole → a power line | **CM** | glint | `gave-cryo-lhc` | 1.5 |
| 5.8 | The whole route in one frame: every station still running | one pose beyond every station | **CM** onto the Europe map | drone fades | — | 1.5 |

### Close (≈6 min)

| # | On screen | What moves | Join | Sound | Number (fact) | Min |
|---|---|---|---|---|---|---|
| C.1 | The road round Europe, names with their trail, then the dive to Vilnius | `map`, `path` (Karjera 13–14) | **RT**: the flag clip is recorded to start on the dive's last frame | Starfire's quiet opening | `lhcb-vilnius-joined` | 2.0 |
| C.2 | The SciFi module, its cold box, the flag | `lis_flag.mp4` | **TK** into the recorded close (as Licėjus' close6) | Starfire continues | `lhcb-vilnius-scifi-lis` | 0.5 |
| C.3 | The recorded close: the flag's grains into LHCb's point cloud, a person for scale, LHCb's collision on Starfire's 1:37.38 arrival, the glow, the climb to the LHC and the FCC rings | one take (Karjera's live close, English labels) | **RT**: the next clip is the same take after its click | mixed offline into the clip: Starfire at its measured level, the riser, the low hit on the crossing | LHC 27 km, FCC (`cern-fcc-study`, value to check) | 2.0 |
| C.4 | "Thank you" out of a collision on Starfire's 2:54.85 downbeat, then its loop | `close_thanks` take + `<ClipLoop>` | **LP**; the credits page plays the same loop | baked downbeat and hit | — | 1.0 |
| C.5 | Credits, tiny print, over the same loop | — | — | Starfire to its end | — | 0.5 |

---

## (b) Acts 1 and 2 in build detail

### The deck after Acts 1–2

| Deck slide | Beat | Kind | Grains (tier 0) | Plate |
|---|---|---|---|---|
| 1 | 1.1 cold open | still `figures/act1_zoom_first.jpg` | dust only | yes |
| 2 | 1.2 the zoom | clip `act1_zoom_out.mp4` | `cosmos` held at step 0 (not drawn) | no (clip) |
| 3 | 1.3 the web | `<StageTakeover look="world" :n="300000">` + `cosmos` | 300 k + 280 k = 580 k | yes |
| 4 | 1.4 Cassini | clip `act1_cassini_dives.mp4` | world dimmed to black, `cosmos` 280 k | no (clip) |
| 5 | 2.1 back at the web | world | `cosmos` 280 k | yes |
| 6 | 2.2 the morph | world, `<FunnelMorph>` | 280 k morphing + funnel ≈200 k = ≈480 k at the hand-over, ≈200 k after | yes |
| 7 | 2.3 down the funnel | world | funnel ≈200 k (`cosmos` at 0) | yes |
| 8 | 2.4 the dive into atoms | clip `act2_dive_atoms.mp4` | `triplet` ×2, small | no (clip) |
| 9 | 2.5 the proton | `<StageTakeover src="figures/act2_quarks_last.jpg" :n="300000">` (overlay look) + `triplet` | ≈330 k | yes |
| 10 | 2.6 the two recipes | world | `triplet` ×2, ≈30 k | yes |
| 11 | credits | world resting, black | — | yes |

Ten slides of content, 21 minutes with the owner's words. Hidden slides kept for later acts move after the
credits, so they never shift the built slides' numbers (plates, `funnelSeq.at`, afterCover's latch).

### The clips

**The zoom: one new single cut from the raw, `act1_zoom_out.mp4`.**

- Source: the owner's `spaceengine/nftmc_zoom.mp4` (main checkout `videos/raw/`), 0 to 253.45 s, 60 fps kept,
  video only from the source; its audio track is the new zoom hum (below), at −16 LUFS, played `:volume="0.25"`.
  Profile `high-motion`, at most 8 Mbit/s (≈250 MB). In the render slot:
  `ffmpeg -i nftmc_zoom.mp4 -i zoom_hum_out.wav -t 253.45 -map 0:v:0 -map 1:a:0 -map_metadata -1 -write_tmcd 0
  -c:v libx264 -preset slow -crf 14 -profile:v high -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart
  act1_zoom_out.mp4`, then `slidev-videos encode --only act1_zoom_out.mp4`.
- Why this and not the others. Innoday's `nftmc_zoom_web.mp4` (4:13) has the same frames, but it carries the
  Resolve edit's own music (licence not checked) with a 3 s fade, and it sits on Innoday's release. Re-joining
  this talk's five `act1_zoom_*` cuts gives four joins and a second encode for no gain. A remap with warps
  (Licėjus) changes the owner's edit and its pace, and he asked for the whole length; it stays an option if he
  wants it shorter. One cut from the raw is the zoom as he made it, one encode, no join, no unlicensed sound.
- The last frame: the cut ends on source 253.433 s (frame 15 206 at 60 fps), the frame
  `public/figures/act1_web_last.jpg` was taken from (`notes/act1.md` (d): SSIM 0.98 against the encoded
  `act1_zoom_5_web.mp4`, which ended on the same source frame). Innoday measured 253.40–253.43 s as the best match
  for its takeover still (correlation 0.996). Gate after the encode: SSIM ≥ 0.98 of the clip's last frame
  against `act1_web_last.jpg`, and of its first frame against `act1_zoom_first.jpg`.
- The five `act1_zoom_*` cuts, `act1_mars_curiosity.mp4` and `act1_webb_cliffs.mp4` leave `videos/manifest.toml`
  (their assets stay on the release; no prune), so `videos:check` stays clean.

**Cassini: `act1_cassini_dives.mp4`, unchanged** (1:47, its score, letterboxed `fit="contain"`, `:volume="0.8"`,
`transition="fade"`).

**The dive into atoms: `act2_dive_atoms.mp4` (new, ≈45 s).**

1. A take recorded from this deck (`slidev-stage-record`, 1080p50): from slide 7's last pose on the CMB disk
   ([30, 40, −136] dist 9.5) the camera dives in to dist 0.6 over 6 s until the disk fills the frame. An empty
   slide before the take (Tokyo pitfall 7).
2. The library's `atoms.mp4` (presentation_tools `videos/raw/`) from the first frame where one atom fills the
   frame (read off a contact sheet) to 116.5 s (before its fade to black), at 1.5× with frames blended (as Tokyo's
   `atoms_fast.mp4`, but without the hair).
3. A 1.6 s dissolve inside the clip between the two (Tokyo's `videos/finale/segments.sh` xfade), x264 crf 17,
   aq-mode 3 (no blocking in the dark), at most 8 Mbit/s.
4. Its sound, mixed offline: Licėjus' `riser.py` (the low tone 38 → 66 Hz, the noise band kept under 500 Hz) over
   the dive's 6 s, stopping at the dissolve; `lowbang.py` without `--boom`'s rush, 8 dB down, as a soft landing on
   the dissolve's middle frame; −16 LUFS, played at `:volume="0.5"`.
5. The still for slide 9: its last frame, `public/figures/act2_quarks_last.jpg`; gate SSIM ≥ 0.98.

### The setup/ files

Each copy keeps a provenance header (source path, commit, date, what changed).

| File | Source to copy | What it does here |
|---|---|---|
| `setup/cosmos.js` (new) | `talks/2026_10_26_UzsikraukKarjerai/setup/takeover.js` `buildCosmos` and `makeCosmos` (lines 141–414; this talk's `setup/takeover.js` is identical) | registers the `cosmos` builder: the generated web round the frame, coloured from the still's sample, placed from the frame's pose; steps 0 hidden, 1 shown, 2 the morph's source; `flare(k)` brightens the filaments (0.6 s up, 6 s down); declares `grains` so the check counts it |
| `setup/funnel.js` (here, Karjera's 24 Oct copy) | — | `funnelSeq.play` takes the cosmos's grains (the 200 k nearest the hub, targets set with `takeover.js` `setTargets`; the rest fade); STEPS stretched to land the mesh on the third downbeat: morph 0–5.4 s, body 4.4–7.0, fade 5.2–7.6, mesh 7.0–9.0 |
| `setup/FunnelMorph.vue` (new) | the driving part of `setup/WebTakeover.vue` (lines 270–325) | on slide 6: sets `funnelSeq.at` from its own slide (no literal), reads `musicClock('starfire_bed')`, starts the morph on the next downbeat at least 0.3 s ahead and schedules the settle and the number on `music.accent` three bars later |
| `setup/afterCover.js` (here) | — | the CMB disk's decode armed under the Cassini clip (slide 4), the slide found at run time |
| `setup/AtClip.vue` (here) | — | gains `:until`: each zoom number gives way to the next |
| `setup/sfx.js` (new) | the swell of `components/lhc-opening/sound.js` and the voice shape of `talks/2026_11_18_Tokyo/setup/heartbeat.js` | three Web Audio voices on the stage's `ctx.audio()` output (so `+`, `-`, `0` and the output follow reach them): `swell(level, rise, fall)` (38 Hz sine and octave over brown noise low-passed at 140 Hz), `settle(level)` (a glide 92 → 36 Hz with its harmonics, 2 s, nothing above 200 Hz), `converge(chord)` (three tones gliding into B minor) |
| `setup/triplet.js` (here, Karjera's) | — | unchanged; the baryon placed where the dive clip's three quarks stand from slide 9's pose |
| offline `videos/clips/zoom_hum_out.py` (new) | `talks/2026_10_26_UzsikraukKarjerai/scripts/zoom_hum.py` | the hum retimed to 253.45 s: ~41 Hz drone with harmonics, nothing above ~400 Hz, swells at the scale changes (≈30 s clouds, 56 s the whole Earth, 70–87 s the Sun's glare, 132–154 s the stars streaking, 189 s the whole galaxy), thinning to near silence over the dark flight (205–225 s), a low swell on the web (≈227 s) |
| offline `videos/clips/riser.py`, `lowbang.py` | `talks/2026_12_02_Licejus/videos/clips/` | the dive's sound |
| offline `videos/clips/dive_atoms.sh` (new) | `talks/2026_11_18_Tokyo/videos/finale/segments.sh` | the take, the atoms section, the xfade and the mux |
| offline `videos/music/wonder_out.py` (new) | `talks/2026_11_18_Tokyo/videos/music/wonder_bed.py` (its grid and loudness steps, no walk) | `public/audio/wonder_out.m4a`: „Age of Wonder“ from the offset to its end, one gain, −16 LUFS, true peak under −1.5 dBFS |
| offline `videos/music/starfire_bars.py` (new) | the anchor in `talks/2026_10_26_UzsikraukKarjerai/scripts/starfire_bed.py` | `public/audio/starfire_bed.bars.json`: the bed's downbeats |

Removed from `setup/main.ts` once Acts 1–2 pass review: the parking line `funnelSeq.at = Number.MAX_SAFE_INTEGER`
(FunnelMorph sets it), `installSoundKeys()` and the `Soundtrack` and `WebTakeover` registrations. The talk's
own `+` / `-` keys would take the presses the engine's master control needs: the Licėjus failure ("+- also
didn't work"). `package.json`'s `stage:check --types` gains `cosmos`.

**Taken from the engine as it is (rc.5, rc.6 when tagged):** `<StageTakeover>` (both uses), `<StageSoundtrack>`
(`clipAt`, `level`, `drop`), `music.accent`, `musicClock`, `space.clock: music`, `space.recorded: { kind:
'clip', music, at }`, plates, `R`, `Shift+C`, the master `+` `-` `0`, outputs followed on `devicechange`. The
`sync-to` of Karjera's `InsideLhcb.vue` is `music.accent` with a `call`: nothing to copy.

### space.json and the camera

Stations (all in Karjera's frame, so the web, the funnel and the morph line up as they did there):

| Station | At | Objects |
|---|---|---|
| `web` (new) | [30, 40, −70] | `cosmos` `{ name: 'cosmos', src: 'figures/act1_web_last.jpg', pose: { at: [30, 40, -70], dist: 18, yaw: 0, pitch: 0 }, hub: [0.5, 0.8, -34], box: [[-110, 90], [-62, 62], [-190, 30]], n: 280000, size: 1.55, gain: 2.6, grains: 280000 }` (this talk's 26 Oct tuning of Karjera's) |
| `funnel` (here) | [30, 40, −110] | `funnel` (pos [0, 0, −26], axis z+, length 26, mouth 6.3, neck 3.4, the CMB disk) |
| `families` (here) | Tokyo's, y 300 | `triplet` meson, `triplet` baryon; a named pose `proton` that frames the baryon as the clip frames the quarks |

Camera, by slide (seconds from the slide's entry; keys written every ~1.5 s along these routes by a small script,
since the stage runs each segment at constant pace):

| Slide | Path |
|---|---|
| 1, 2 | `[[0, { at: [30, 40, -70], dist: 18, yaw: 0, pitch: 0 }]]`, `sway: 0, dim: 0, ambient: 0` (Karjera: "no blue in the back") |
| 3 | `cameraRate: [[0, 0], [4, 0], [6, 1]]`; 0 the picture's pose · 8 the knot [30.6, 40.8, −86] dist 40 yaw 30 pitch 10 · 15 knot dist 30 yaw 70 pitch 4 · 22 [10, 36, −112] dist 34.5 yaw 60.5 pitch 2.5 · 29 [−10, 38, −128] dist 33 yaw 61.4 pitch −6.8 (33, not 25.2: Karjera's review found 25.2 went through a strand) · 36 knot dist 34.2 yaw −107.1 pitch 5.4 · 46 knot dist 54.9 yaw −9 pitch 5.4 (the whole web) · 60 [30, 40, −70] dist 18 yaw 0 pitch 0 (the picture's viewpoint, where the morph is seen best) · 90 dist 19.5 (drift); `clock: music` |
| 4 | held at slide 3's last pose, `dim: 1` |
| 5 | held at [30, 40, −70] dist 19.5; the world comes up from black over 1.5 s as Cassini fades out |
| 6 | 0 dist 19.5 · 2 dist 21 · held to 12 (the morph lands within it) · 16 [30, 40, −116] dist 50 yaw −58 pitch 12 · 24 [30, 39.3, −120.5] dist 23.5 yaw −78 pitch 7 (Karjera's, its hold lengthened for the downbeat wait) |
| 7 | 0 slide 6's last pose · 4 [30, 39, −119] dist 25 yaw −72 pitch 13 (Innoday 4) · 12 at the mouth [30, 40, −112] dist 6 yaw 0 · 24 [30, 40, −128] dist 6 (the dark ages) · 30 [30, 40, −136] dist 9.5 yaw 0 pitch 0 (the disk, Innoday 5), `dim: 0.1`; the number at 31 |
| 8 | cut to the `proton` pose under the clip |
| 9 | `cameraRate: [[0, 0], [4, 0], [6, 1]]`; 0 `proton` · 12 twice the distance, yaw 20 · 30 drift |
| 10 | a 3 s flight to a pose showing the meson (left) and the baryon (right), then a slow drift |

### The soundtrack

**Act 1: „Age of Wonder“** (Scott Buckley, CC BY 4.0, 5:51; 82 bpm, a bar 2.925 s, a four-bar phrase 11.7 s,
measured for Tokyo's `wonder_bed.py`). `public/audio/wonder_out.m4a` is the piece from 3.0 s to its end, so the
piece's arrival after its quiet middle (230.0 s) lands on the web's first frame in the zoom (≈227 s, Innoday's
notes put the web at ~3:47). Both times are read again off the files before the cut. On slide 2:
`<StageSoundtrack src="audio/wonder_out.m4a" :level="0.45" :clip-at="0" />` and `space.recorded: { kind:
'clip', music: 'wonder_out', at: 0 }`, so the clip keeps the track's time (±10 %).

| Piece s | Clip s (slide 2) | What it meets | Source of the time |
|---|---|---|---|
| 24.9 | 21.9 | the phrase turn where the piece settles: the climb out of Vilnius | Licėjus, `licejus_zoom.py` |
| 36–41 | 33–38 | the swell: into the clouds | Licėjus |
| 99.6 | 96.6 | the opening ends: the Sun becoming one star | Tokyo, `wonder_bed.py` |
| ≈105–160 | ≈102–157 | the first swell: the stars streaking (from ≈132 s) | Tokyo |
| 230.0 | ≈227 | the arrival: the cosmic web appears | Tokyo, 13 Nov (a loudness reading, to confirm by ear) |
| 284.0 | slide 3, ≈28 s in if the press comes on time | the climax where the low end comes in: `music.accent('wonder_out', 281.0, { call: flare })` lights the web's filaments wherever the camera is | Tokyo, 14 Nov (a loudness reading, to confirm by ear) |
| 351 | slide 3, ≈95 s in | the piece ends on the drift | the file |

Slide 3 level 0.4; slide 4 has no `<StageSoundtrack>`, so the piece fades out under Cassini's score.

**Act 2: Starfire bed** (Scott Buckley, CC BY 4.0; `public/audio/starfire_bed.m4a`, already here: Karjera's
walk, 17.6 min, the crescendo, the 1:37 arrival and the first climax left out for the close). 80 bpm, a bar
3.0005 s; the downbeats sit at ≈0.82 + 3.0005·k s of the file (174.85 s, the anchor, minus 58 bars; the walk's
joins keep the grid), checked by `starfire_bars.py` against the file. Levels: 0.3 on slide 5, 0.4 on 6 and 7,
0.35 on 8, 0.3 on 9, 0.2 on 10, `start` on each. Accents: the morph's start and settle (slide 6) and the
proton's chord (slide 9), each on a downbeat through `music.accent`.

### The sound effects (Acts 1–2)

| Effect | Made by | Where and when | Level |
|---|---|---|---|
| The zoom's hum | `zoom_hum_out.py`, baked into `act1_zoom_out.mp4` | slide 2, swells at the scale changes, near silence over the dark flight | file −16 LUFS, played 0.25 |
| The web forming | `sfx.swell` | slide 3, as the still breaks (0.45 s in), 3 s up, 4 s down | 0.5 of the effects' level |
| The web's flare | the music itself (no extra sound) | slide 3, on the piece's 284.0 s | — |
| The grains pouring into the funnel | `sfx.swell` over the morph, `sfx.settle` on the mesh | slide 6, on the bed's downbeats | 0.6; the settle 8 dB under the bed's peak |
| The dive into the disk | `riser.py` + a soft `lowbang.py`, baked | slide 8 | 0.5 |
| The proton forming | `sfx.converge` (three tones into one chord) | slide 9, on the downbeat after the takeover's dissolve | 0.4 |

No hum, no flight whoosh, no clip rise (`stage.sound: { hum: false, flight: false, clip: false }` as now).

### Plates

`motion: floor` stays. After the order is fixed and the engine pinned at rc.6, `pnpm talk record mastertalk
--plates` records slides 1, 3, 5, 6, 7, 9, 10 and 11 (the clip slides 2, 4 and 8 have none), and `videos:publish
--only` the changed `NN-plate.mp4`. Slide 3's flight is 90 s: at the 4 Mbit/s cap ≈45 MB, over the 40 MB plate
budget, so its plate holds the first 60 s and then its pose. The plates keep their `NN` names: check them from a
fresh browser profile (a release name keeps its old file in a browser's cache, Tokyo pitfall 5).

### Removed from the deck

- Act 1's stop slides: deck 3 (Mars), 4 (Opportunity), 5, 7, 9, 10 (four of the five zoom segments; slide 2 is
  rewritten for the single cut), 8 (Webb). Slide 6 (Cassini) moves to slide 4. The Act 1 pose
  [−600, 120, −30] goes.
- The act stills: 12 (`act2_funnel.jpg`), 18 (`act3_cern_above.jpg`), 26 (`act4_peaks.jpg`), 42
  (`hero_artemis.jpg`), 45 (`close_lhcb.jpg`). The files stay in `public/figures/` where a hidden slide uses
  them.
- Hidden slides that the built beats replace: 13 (`vilnius_zoom.mp4`), 14 (`<WebTakeover>`), 15 (the funnel),
  16 (the families: rebuilt as slide 10). Hidden 27 and 28 (the pilot's stations 0 and 1, the peak out of focus
  and the dive into a bin): the design gives them up for Act 1.

Kept hidden, after the credits, for later acts: 17 (1964 papers and the pentaquark, Act 4), 19–21 (CERN from
above, the tunnel, the dipole: the sources of `act3_way_in.mp4`), 22–24 (beam pipe, crossing, detector, Act 3),
25 (LHCb's people, Act 3), 29–32 (readout, HLT1, buffer and HLT2, data centre and grid, Act 4), 33–35 (open data,
Act 4), 36–37 (Europe route and Vilnius, the close), 38–41 (how you know, cut three, the peak, the pull-back, Act
4), 43–44 (the two invention prototypes, Act 5), 46 (the flag, the close).

### The deck's end state after Acts 1–2

Headmatter: `videos.transition: fade`, `dust:` removed, `stage.options.maxBufferWidth: 1920` added, `info`
rewritten for the two acts. Slides 1–10 as in the table above; slide 11 the credits, the last slide shown, with
only what slides 1–10 show: the zoom (the speaker's SpaceEngine edit), Google Earth and its providers, the cosmic
web (NCSA AVL "Cosmic Bubble Bath", NSF), Cassini (NASA/JPL-Caltech; film by Erik Wernquist, music by Cristian
Sandquist), the Planck CMB map (ESA and the Planck Collaboration, CC BY-NC 3.0 IGO, reprojected, smoothed,
recoloured), the atoms clip (its source to state), music by Scott Buckley, „Age of Wonder“ and „Starfire“
(CC BY 4.0, cut and joined). Mars, Opportunity, Webb, Artemis and the LHCb lines leave until their slides return.

---

## (c) Decisions

| # | Decision | Alternatives weighed | Why | Undo |
|---|---|---|---|---|
| 1 | **Cassini goes after the web flight (slide 4); Act 2 opens back on the web and morphs it into the funnel there.** | (a) the coordinator's zoom → web → Cassini → funnel straight from Cassini; (b) Cassini between the zoom and the takeover; (c) Cassini after Act 2 | The owner wants it "after the zoomout"; (b) would break the one join the zoom exists for, the last frame becoming the web. The web's grains morphing into the funnel (Innoday 3→4) is the other seamless join, and (a) would cut it; returning to the web after Cassini keeps it, at the price of two fades through black, both real changes of place (the edge of the observable universe to Saturn and back). (c) puts Saturn in the middle of a descent into matter. | move slide 4 after slide 10 or delete it; slide 5 merges into 6 |
| 2 | **The zoom is one new single cut from the raw** | Innoday's `nftmc_zoom_web.mp4`; the five `act1_zoom_*` re-joined; a remap with warps (Licėjus) | the owner's edit at its length and pace, one encode, no join, no unlicensed music | the five cuts stay on the release; restore slides 2, 5, 7, 9, 10 from git |
| 3 | **Mars, Opportunity and Webb leave the deck** | a Solar System block before Cassini (Curiosity 1:00, Opportunity's last frame, then Cassini), each joined by a fade through black | "cassini and such are out of place"; three more fades in a row read as slides again. Opportunity was the owner's own ask on 3 Dec, so it is the first to offer back | restore deck slides 3, 4, 8 from git (3 Dec); facts and assets are in place |
| 4 | **The web's depth is a talk-owned `cosmos` builder round the engine's `<StageTakeover look="world">`** | Karjera's `<WebTakeover>` (does both and the morph, but morphs only when the funnel's slide follows at once, and opens a second WebGL context for 3 s); `<StageTakeover>` alone (what the owner called "a flat image") | the cosmos is what made Innoday's web traversable; as a world object it outlives the slide, so the morph still has its grains after Cassini | hidden slide 14's `<WebTakeover>` line from git, Cassini moved after Act 2 |
| 5 | **300 k frame grains + 280 k cosmos on slide 3** | 500 k + a thin 100 k cosmos; 500 k + 300 k = 800 k as a recorded slide | under ~600 k a slide (Karjera's white screen); look A's size and gain raised for fewer grains, compared on shots against rc.5 at 500 k | `:n` and `gain` on the slide |
| 6 | **„Age of Wonder“ for Act 1, the Starfire bed for Act 2** | Starfire under both (Karjera); „Age of Wonder“ walked under both (Tokyo) | one arc per act; Age of Wonder's arrival lands on the web inside the zoom, a measured hit; Starfire's arrival and downbeat stay unheard until the close | the `src` on slides 2–10 |
| 7 | **No dust, no push anywhere; `videos.transition: fade`** | keep dust on clip arrivals only | the owner's words | the headmatter |
| 8 | **The dive into atoms is a recorded clip with the dissolve inside it** | a live flight into the disk then a fade through black into `atoms_fast.mp4`; the atoms clip arriving by dust (Licėjus) | the join is part of one picture; the take starts on the live slide's frame | slide 8 back to `atoms_fast.mp4` with a fade |
| 9 | **Act 2's quarks stand in the world (`triplet`); Tokyo's glass `QuarkRecipes` waits for Act 4, lifted into the engine so it draws in the stage's renderer** | `QuarkRecipes nopenta` on its own canvas | its own canvas fades in over a darkened world: the flat overlay the study rejects | a `<QuarkRecipes nopenta>` slide from Licėjus |
| 10 | **Vilnius's part moves from Act 4 to the close** (route, dive, flag, close) | the design's Act 4 | Karjera's order already flows: 13→14 on one pose, 15→16 by the flag's last frame | move C.1–C.2 into Act 4 |
| 11 | **The zoom waits for the press at its end** (house rule) | `advance-on-end` on this clip, as Innoday did when the owner named it | the rule; the clip's last frame is the next still, so the press shows nothing | `advance-on-end` on slide 2 if the owner asks for it by name |
| 12 | **The engine's music player only** | keep the talk's `Soundtrack.vue` and `soundLevel.js` | the engine carries Licėjus' fixes; the talk's keys would take the master control's presses | the files stay in git |

---

## (d) Risks

| Risk | What could happen | What covers it |
|---|---|---|
| **The M2 Mac, live grains** | slide 3 (580 k) and slide 6 (≈480 k at the hand-over) run live; Karjera's 1.1 M went white on it while filmed, with no context-lost event | plates on every world slide (`motion: floor`), `R` for recorded mode, `maxBufferWidth: 1920`, the `Shift+C` check; rehearse slides 3 and 6 on the M2 from the venue zip and log it before the talk |
| **No WebGL2** | the takeover, the flight, the morph and the proton play as plates; the flare and the morph's downbeat are not on the music there (a plate keeps its recorded time) | plates recorded after the rc.6 pin; the clips and music do not depend on WebGL |
| **The venue zip** | size: the zoom ≈250 MB, Cassini, the dive clip, the plates and two audio files; python's http.server has no byte ranges, so no seeks | every music file starts at its top (`wonder_out.m4a`, the bed); stills, not clips, feed both takeovers (a clip over `file://` cannot be read back); `zip-parity` over `file://` before the talk |
| **Audio over HDMI on the Mac** | Licėjus' silence: "the entire soundtrack didn't work just the way effect"; "+- also didn't work" | the engine (rc.1 on) plays the music on its own `<audio>`, moves it and the effects to a new output on `devicechange`, and owns `+` `-` `0`; the talk drops its own keys and player; the effects go through `ctx.audio()`, never a context of their own; baked sounds are clip audio. Not yet heard on the Mac over HDMI, and Licėjus' fix was tested in Chromium only. At the venue: HDMI connected and chosen as output before the deck opens, Chrome not Safari, the check's test tone heard in the room. Also to verify on rc.6: a press during a fade does not throw (Tokyo's `holdOnOverlap`) |
| **The grain budget** | `cosmos` uncounted by the check if its object lacks `grains`; the morph's peak | `grains: 280000` in space.json; the check run with `--tier 0`; shots of slide 6 mid-morph |
| **Timing** | Age of Wonder's 230.0 s and 284.0 s are loudness readings from Tokyo, not confirmed by ear; the web's first frame ≈227 s is from Innoday's notes | read both again off the files; the owner listens to slide 2's last 40 s before the deploy |
| **rc.6** | if it slips, look "world" shows the still-to-grains switch (rc.5) | build on rc.5, pin rc.6 before the plates |
| **Licences** | the cosmic web (NCSA AVL) has no stated licence (open since Innoday); Cassini's score is public domain only by its Commons tag (a named composer); `atoms.mp4`'s origin is not stated in the library; `lhcb.mp4`'s score is probably a commercial film score (not cleared: mute it); `cern_overview_short.mp4`'s terms are not stated; the CMB map is CC BY-NC | listed for the owner; nothing unclear plays with its own sound except Cassini |

---

## (e) Minutes against 90

| Act | Minutes |
|---|---|
| 1 Out (incl. the Cassini block) | 10.0 |
| 2 In | 11.0 |
| 3 The machine | 20.0 |
| 4 The answer | 24.0 |
| 5 What it gave | 14.0 |
| Close | 6.0 |
| **Total** | **85.0** |

About 5 minutes are left for the owner's pace and questions inside 90. Acts 1–2 come to 21 minutes against
the design's 30. What can go in if the owner wants it, each already licensed or at hand: the Solar System block
before Cassini (+2.5), the whole Cassini film by name, `cassini_grand_finale.mp4`, 3:41 with its cards (+1.9), a
held stop on the first stars inside the funnel (+1.5), two more inventions in Act 5 (+3 to 4).

## Open for the owner

1. Cassini after the web, with the return to the web before the funnel (decision 1)?
2. Opportunity back as a still before Cassini (decision 3)?
3. `advance-on-end` from the zoom into the web, as Innoday had it (decision 11)?
4. Where „Age of Wonder“ peaks: 3:50 and 4:44 are readings of its loudness; the owner's ear decides.
5. The English `lhcb_thanks` reel he named on 3 Dec: where its file is and under what terms.

---

## Measured (B1), 4 Dec

**The zoom's frames** (low-res frames of `spaceengine/nftmc_zoom.mp4` at the listed times and between, and its
mean luma every 0.1 s, per frame over 212–235 s). The scale changes the hum swells at, source = clip seconds:
the clouds 28–36 s (the zoom's brightest); the whole Earth shrinking to a crescent 56–62 s; the Sun's glare
sweeping past 64–74 s and again, one star with its spikes, 88–97 s (the table's "70–87 s" was off); the stars
streaking 136–158 s (not from 132 s); into the Milky Way's dust 160–180 s; the whole galaxy 189–193 s, edge-on by
200 s, a speck by 205 s; the dark flight 204–225.6 s (luma at the black floor, 16.0–17.4); **the web's first
frame 225.7 s** (luma leaves its 16.0 low at 225.70 s, clearly above the flight's floor from 226.13 s; the web is
faint on the 226.0 s frame, half-way in at 227.05 s, fully in by ≈227.6 s). `videos/clips/zoom_hum_out.py` swells
on these.

**„Age of Wonder“** (`videos/music/wonder_out.py measure`: EBU R128 momentary loudness sampled every 0.5 s and the
energy below 100 Hz in the same blocks, on `public/audio/wonder_out.m4a`; then the momentary loudness every 0.1 s
and the spectral-flux onsets over piece 223–239 s). Piece seconds; file/clip = piece − 3.0.

| Moment | Piece s | Clip s | How it reads |
|---|---|---|---|
| The quiet middle's trough | 225–226.5 | 222–223.5 | −25 LUFS momentary |
| Its end: the new section enters | 227.5 (onsets 227.42, 227.61) | 224.5 | −25 → −18.6 LUFS by 227.7 |
| **The arrival** (the loudness step) | **230.2** (230.1–230.4) | **227.2** | −19.6 → −16.5 LUFS in 0.3 s, one bar (2.925 s) after the entry |
| **The climax, the low end comes in** | **284.0** (the rise 284–286.5) | slide 3 | below 100 Hz −31 dB at 282.0 → −25.5 at 285.0 → −22.4 at 286.5 (the largest 3 s rise, +3.9 dB, from 284.0); full band −12.4 LUFS at 285.0 |

Tokyo's 230.0 s and 284.0 s hold. **The offset stays 3.0 s**: the arrival lands at clip 227.2 s, 1.5 s after the
web's first frame (225.7 s) and as it finishes fading in (≈227.6 s); the trough's end (clip 224.5 s) comes under
the last of the dark flight. `music.accent('wonder_out', 281.0, …)` for the climax stands (file 281.0 = piece
284.0). The file: 347.95 s, −16.10 LUFS integrated, true peak −2.80 dBFS, one gain −3.52 dB.

**`act1_zoom_out.mp4`**: 15 207 frames at 60 fps (253.45 s), H.264 high 1920×1080, video 7.67 Mbit/s (7.87 with
the audio), 237.9 MB, faststart, no tags but the muxer's; its hum −15.9 LUFS, true peak −1.4 dBFS (the encode's
loudnorm). SSIM gates, the clip's own decoded frames against the stills:

| | Against the 3 Dec stills | Against the source frame (PNG) | Against the re-exported stills |
|---|---|---|---|
| first frame vs `act1_zoom_first.jpg` | 0.9796 | 0.9786 (frame 0) | **0.9933** |
| last frame vs `act1_web_last.jpg` | 0.9719 | 0.9800 (frame 15 206) | **0.9845** |

The cut is right: of the source's frames 253.20–253.48 s, frame 15 206 (253.433 s) matches the old still best
(0.984; SpaceEngine's frames come in pairs and threes, so 15 204–15 206 tie), and the clip ends on it. The loss
is the web tier's (7.7 Mbit/s against the source frame: 0.980) and the old stills' own JPEGs (made from the
source and from `act1_zoom_1_earth.mp4`). So the two stills were **re-exported from the clip's own first and last
frames** (`-q:v 2`): what is on screen when the clip ends is what the takeover and the cosmos read. The new stills
against the old: 0.976 (web), 0.981 (first). The takeover's and the cosmos's tuning was set on the old web still;
slide 1's plate shows the old first still until the plates are recorded again.

**`public/audio/starfire_bed.bars.json`**: 375 downbeats, 0.821 s + k·3.0005 s (Karjera's 174.85 s anchor carried
through its walk, whose joins are whole bars). Checked against the file's onsets (spectral flux, per 16 bars and
per walk part): every SECOND part (master 2:27.8–5:00.9) sits on the grid, the bar's strongest onset on the
downbeat within 10 ms, the downbeats 2.8–3.4 times the other beats, the eighths within +10 to +20 ms (the onset
curve's lag); its first 12 s, the breakdown, accent beat 3. The opening's material (master 0:00–1:21.8: bed
0–81.8 s and each AGAIN part) has no steady pulse in its onsets (the eighth phase wanders −160 to +155 ms,
downbeats 0.84–1.13 times the other beats): there the downbeats are the grid, not heard. Slide 6's morph starts
about a minute into the bed (bed ≈60–100 s), across the join at 81.8 s: a downbeat it lands on is heard from bed
93.8 s; before that it is on the grid but the music does not mark it.

---

## Built (B2), 4 Dec: the deck and Act 1

The deck is slides 1–5 and the credits (6), then the 24 hidden slides kept for later acts, in their old order.
What B2 settled or changed against the plan above:

**Act 2's music starts on slide 5, from bed 81.834 s.** `public/audio/starfire_act2.m4a` is the Starfire bed
from its downbeat 27 (bed 0.821 + 27·3.0005 = 81.834 s, the walk's first join, where the piece's SECOND part
begins) to its end, at the bed's gain (`videos/music/starfire_act2.py`, with `starfire_act2.bars.json`: file s
= bed s − 81.834; downbeats at 0 + k·3.0005 s; heard in 12.0–153.0, 234.0–375.1, 456.1–597.1, 678.1–819.1 and
900.1–1041.2 s). Slide 5 opens with it at 0.3 (`start`). Why slide 5 and why this offset: from the bed's top,
the morph on slide 6 (about a minute in) would land at bed ≈60–100 s, where the downbeats are the grid but not
heard (heard only from bed 93.8 s); started on slide 6 from the top it would land in the first seconds, the
same. From 81.834 s the breakdown opens slide 5 and the downbeats are heard from 12 s on, so the morph lands on
heard downbeats for any stay on slide 5 between 12 s and ≈2 min 20 s. B3's `FunnelMorph` reads
`musicClock('starfire_act2')` and the new bars file (or the bed's, minus 81.834 s). Undo: slide 5's `src` back
to `audio/starfire_bed.m4a`.

**The joins.** The deck's page transition is `none` (headmatter), with `transition: fade` on slides 3, 4, 5 and
the credits: Slidev fades a page by the slide being left (forward), and two identical frames cross-faded dip
toward black (slide 2's last frame against slide 3's first, SSIM 0.42 with the fade; 0.918 without). Slide 2
carries frame 0 as a still under its player (`.act-under`), so the clip's own 0.45 s fade-in starts from the
same picture. Undo: `transition: fade` in the headmatter.

**The numbers on slide 2** (`<AtClip :at :until>`, read off the clip's frames, 4 Dec): 12 756 km 56–61 s (the
Earth's disc), 384 400 km 61–73 s (the Earth to a crescent), 150 000 000 km 73–104 s (the Sun's glare, then the
Sun a star with spikes), 4.2 light-years 104–160 s (the Sun one star among others, the stars streaking),
100 000 light-years 190–203 s (the whole spiral, edge-on), 2 500 000 light-years 203–225 s (a speck, the dark
flight). One at a time in one place (`.nums.stack`).

**Slide 3.** `<StageTakeover look="world" :n="300000" :size="2.84" :gain="0.5">`: size 2.2/√0.6 (the engine's
own rule for a share of the grains), gain from shots against rc.5's 500 000 at 2.2/0.42 (mean luma of the
hand-over: 46 at gain 0.42, 59 at 0.52, 56 at 500 000; SSIM to the 500 000 frame 0.76 at 0.42, 0.86 at 0.52).
The path is the knots above as written: rc.5's `pathAt` is a time-parametrised Catmull-Rom (eased at its two
ends), so the camera keeps its speed through the knots and no 1.5 s keys are needed. The flare: each grain of
a strand or knot up in 0.6 s and down over 6 s as a front from the frame's knot passes at 80 units a second, at
1.9× its light (2.6× washed the frame white under the bloom). `steps: { cosmos: 1 }`.

**Slide 4** sets `cosmos: 0` (the web fades out over 1 s under Cassini's fade) and moves the camera to slide
5's pose over 3 s from 3 s in, under the clip; **slide 5** sets `cosmos: 2` (whole wherever the camera stands,
up from black over 1.5 s) and drifts from dist 19.5 to 21, yaw 4, pitch 1.5 over 80 s: B3's slide 6 should
start its path from where slide 5 leaves it (a first key later than 0), not cut back to dist 19.5.

**Measured on a local build** (Playwright, d3d12 on the RTX 5080, 1920×1080): the zoom and the music within
0.1 s (the clip's rate 1.00–1.10 while it catches up); a press mid-zoom on slide 3 in 26 ms; slide 3's 300 000
takeover grains and the 280 000 of the web standing; the flare's accent cancelled on 3 → 2 (the music run past
281 s on slide 2: no flare) and fired on 3; slide 4 with the music faded out and the web at 0; slide 5 with the
web whole and `starfire_act2.m4a` playing; `+` / `-` the master level (the music sounding 0.40 → 0.44 → 0.36).

**Open after B2.** Seen from the side, the takeover's 300 000 grains end in the picture's straight border (a
block at 40–52 s of the flight): rc.5's `look: 'world'` has no border feather (Karjera's `aEdge` did); for the
engine (rc.6), not a talk-owned copy. Plates: the release's `NN-plate.mp4` are the 3 Dec order's; record them
after the rc.6 pin (slides 1, 3, 5, 6).

---

## Built (B3), 4 Dec: Act 2

The deck is slides 1–10 and the credits (11), then the 24 hidden slides kept for later acts. What B3 settled or
changed against the plan above:

**Slide 6, the morph** (`setup/FunnelMorph.vue`, `setup/funnel.js` adapted, `setup/cosmos.js`). `funnelSeq.at` is
the slide before FunnelMorph's own (null until it mounts: the funnel on no slide); `span` 2 shows the funnel on 6 and
7. The cosmos's 200 000 grains nearest the knot (by their distance from it, `aDist`) fly into the funnel, placed by
`funnelSeq.targetsPolar` (the distance's rank is the place in the history, the knot first; the angle round the view
axis is kept); the other 80 000 fade over the morph's first 1.35 s. The cosmos registers its points as
`funnelSeq.source`, which sets their `uMorph` and `uHand` in every mode, so a funnel that stands hides the cosmos
however the slide is reached. STEPS: morph 0–5.4 s, body 4.4–7.0, fade 5.2–7.6, mesh 7.0–9.0. The start is a
`music.accent` on `starfire_act2` at the first downbeat the bars file marks heard at least 0.3 s ahead (the next grid
downbeat if that is more than 6.6 s away); the settle (`sfx.settle`, 0.4) and the number at the downbeat three bars on
(`downbeats[i + 3]`); a swell (0.6, 5.4 s up, 3.6 s down) under the morph; `space.clock: music` keeps the world and
its STEPS on the track. Any other arrival finds the funnel whole and the number shown; without music the morph starts
0.6 s in. The targets are worked out 1.2 s after the Cassini slide is reached (the world black under the clip), or on
the way to 6. Hidden, the funnel's 212 982 grains have an empty draw range (its CMB picture still warms).

The camera: storyboard 12 / 16 / 24 s became **7 / 14 / 22 s** (first key at 2 s, dist 21, from where slide 5's
drift leaves it). Seen from the web's pose the funnel is 60–84 units away and about 210 px wide: with the hold to 12 s
the mesh landed end-on and small; now the camera swings out to the side while the funnel's own grains and its mesh
land. Undo: the keys on slide 6.

**Slide 7** as planned (Innoday 4 then 5), `steps: { cosmos: 0 }`, the number at 31 s (`<AfterFlight :delay="31">`).

**Slide 8, `act2_dive_atoms.mp4`** (`videos/clips/dive_atoms.sh`, `dive_take.py`, `dive_key.py`; `riser.py` and
`lowbang.py` copied from Licėjus): 37.8 s, not ≈45. 0–8.4 s the take (dive_take.py writes a four-slide deck: the web
pose, deck slide 6 with `<FunnelMorph :span="3">`, deck slide 7, the dive; `slidev-stage-record --slides 4 --hold 2`,
d3d12, 450 frames): held 1 s at slide 7's last pose, then to dist 0.6 over 6 s. A 1.6 s xfade at 6.8 s into the
atoms animation from 70.0 s (the carbon atom fills the frame) to 116.5 s at 1.5× (`framerate=fps=50`, blended),
31.0 s. **Its source:** CERN's "Voyage into the world of atoms" (OPEN-VIDEO-2018-007-001, 8 Mar 2018, creator Daniel
Dominguez, © CERN, CERN's terms: videos.cern.ch's record, read 4 Dec); the library's `atoms.mp4` is a Resolve
re-export of it (the same frames as the library's `voyage_in_to_the_world_of_atoms.mp4`). CERN also publishes a
version without labels (OPEN-VIDEO-2018-007-003). As CERN's, it takes no credit line (house rule).

The animation's end is a proton over a grey ground with its labels ("Proton 1fm", "Up Quarks", "Down Quark") and a
scale bar. A grey sheet of grains on slide 9 would be the flat picture the owner rejected, and its "Proton 1fm" stood
beside our 0.84 fm. So over its source 101.5–107.5 s (clip 27.8–31.8 s, the camera still) the ground, the labels and
the bar fade to black: a pixel kept by its saturation, inside the proton's disc also by its lightness (the quarks'
pale cores), the labels' strokes first filled from their neighbours (`dive_key.py`). Undo: drop the `dive_key.py` pipe
in the atoms step (slide 9's still then has the grey ground).

Sound: riser 1.0–6.8 s (low-passed at 500 Hz in the mix), lowbang without `--boom` 8 dB down landing at 7.6 s (the
dissolve's middle), one measured gain to −16 LUFS (two-pass loudnorm's linear mode fell back to dynamic and landed at
−14.8). The encode: 1890 frames, 6.4 Mbit/s, −16.1 LUFS, peak −3.6 dBFS, 30 155 422 bytes; profile `remux` (the raw
is the web encode); published with `--only`. Numbers: 0.1 nm 8.4–13.4 s (the carbon atom), 0.84 fm from 30 s (as the
labels fade). Its first frame stands under the player (`act2_dive_first.jpg`, `.act-under`), so the clip's own fade
starts from the same picture. The world cuts to the `proton` pose under it.

Gates: the still `act2_quarks_last.jpg` against the clip's decoded last frame **0.9933**; the under-still against
frame 0, 0.9875; frame 0 against the take's, 0.9971.

**Slide 9.** `<StageTakeover :n="300000" :near="7.2" :far="8.2" turned="cloud">` (overlay look). The named pose
`proton` (station `families` + [3.8, 0, 0], dist 7.7): the clip's quarks stand 196 px from their centroid at
(959, 544), the triplet's spread 1.3 at fov 50 gives that at 7.7. The baryon's colours follow the clip's quarks (top
green, lower left blue, lower right red) and its `delay` is 0.2 s. With the takeover's default depth (14–46) the
pull-back showed six quarks, the picture's behind the triplet's; in the triplet's plane they stay one proton.
`<DownbeatCue :after="2.85" :set="{ baryon: 1 }" sound="converge">` sets the baryon, the chord and the numbers on the
first heard downbeat 2.85 s (the still's hold and dissolve) or more after entry.

**Slide 10**: a 3 s flight (first key at 3 s) to the families station, dist 10, then to dist 11, yaw 6 by 60 s;
`steps: { meson: 1, baryon: 1 }`; the bed at 0.2. **Credits** stand at slide 10's last pose (dim 0.7, the recipes
resting behind), and gain the Planck line.

**Measured on a local build** (Playwright, d3d12 on the RTX 5080, 1920×1080, `VITE_VIDEOS_LOCAL_FIRST=1`):

| | |
|---|---|
| the morph's start against its downbeat | music clock 15.0097 s at the call, downbeat 15.002 s (heard): **+7.7 ms** (the first run +10.7 ms) |
| the mesh's settle | 24.019 s against 24.004 s: +15 ms |
| slide 9's chord | 75.0217 s against 75.013 s: +8.7 ms |
| grains at the hand-over | the cosmos 280 000 + the funnel 212 982 = **492 982** Act 2 grains; with the rest of the scene about 827 000 points (computed: those and the 333 998 measured lit on slides 8 and 9, the dust and other stations' undriven forms; before B3's empty draw range the hidden funnel's 212 982 were sent through the vertex shader on every slide, the parked one too) |
| 7 → 8 (SSIM, luma) | slide 7's last frame against slide 8 at the press **0.943** (0.958 without the number's corner), 0.893 half a second into the clip (the map's fine grain and the twinkle; to the eye the same picture); against the clip's decoded frame 0, 0.965 (0.982) |
| 8 → 9 | slide 8 at the clip's end against slide 9 at the press **0.962** (0.968 without the numbers' corner); slide 9 at 0.5 s against the still 0.996 |

Walked 1 → 11 and back 11 → 5; each slide loaded directly (`#/1` … `#/11`): the funnel hidden on 1–5 and 8–11 and
whole on 6 and 7 (the number shown on 6), the cosmos whole on 5, the triplets present on 9 (baryon) and 10 (both);
nothing thrown but the headless "Wake Lock permission request denied", and media requests aborted on leaving a slide.

**Open after B3.** Back from the credits the bed stays off (StageSoundtrack's `start` begins only on a forward
arrival). Plates for 6–11 after the rc.6 pin. `dive_take.py` finds slide 7's last key by its time (`- [30, …`).

### B3 fix round 1, 4 Dec (the coordinator's six fixes)

**The world holds only Acts 1–2.** `public/data/space.json` keeps the stations `web`, `funnel` and `families` and the
pose `proton` (`hero: web`); the pilot's eight others and the pose `whole` wait unchanged in `notes/space.later.json`,
its header naming which hidden slides and acts need each. `plugins: [lhcb]` left the deck (no geometry fetch at
build), `stage:check --types` is `funnel,triplet,cosmos`. The ambient dust is `density: 0.1` (12 544 grains, not
123 904: every slide of Acts 1–2 has `ambient: 0`, so none of it shows). The funnel is named and slides 6 and 8 set
`steps: { funnel: 1 }` / `{ funnel: 0 }` so the check counts it on 6–7 only (funnel.js reads no step).

| slide | rc.6 stage:check (tier 0) | live, on a local build (vertices of every visible Points, max of 1.5–12 s) |
|---|---|---|
| 1, 2, 4, 8, 11 | 12 544 (dust); 11: 13 744 with the two triplets | 17 104 |
| 3 | **592 544** (takeover 300 000, cosmos 280 000, dust) | 597 134 outside the seamless cross-fade; during it (≈3.5–5.5 s) both takeover sets are submitted, 897 134 vertices, the engine drawing at most `n` of them |
| 5 | 292 544 (cosmos) | 297 104 |
| 6 | 505 526 (cosmos, funnel, dust) | 230 086 standing; **510 086** through the morph |
| 7 | 225 526 | 230 086 |
| 9 | 312 544 (takeover) | 317 134 |
| 10 | 13 744 | 17 104 |

**The dive re-cut from CERN's version without labels**, `act2_dive_atoms_clean.mp4` (a new name; the first cut's
asset stays on the release, its manifest entry left): OPEN-VIDEO-2018-007-003's master from videos.cern.ch (1080p25
H.264, 121.16 s, 572 MB; in the main checkout's raw bank as `cern_open_video_2018_007_003_atoms_nolabels.mp4`, not
symlinked into the worktree's: no manifest entry, videos:check would call it an orphan). Its frames keep the labelled
version's timing to the frame (a luma signature, 0 frames apart), so the recipe is unchanged; only the scale bar is on
its frames until the key takes it. 1890 frames, 6.8 Mbit/s, −16.1 LUFS, peak −3.6 dBFS, 32 177 218 bytes; published
with `--only`. Gates: the still against its last frame **0.9932**, the under-still against frame 0 0.9875. Joins on a
local build: 7 → 8 **0.943** at the press (0.958 without the number's corner; 0.893 half a second in), 8 → 9 **0.954**
(0.959), slide 9 at 0.5 s against the still 0.995.

**Music on a back arrival.** Slides 3 and 5–10 carry `resync tail="<the same file>"` on their `<StageSoundtrack>`:
opened with nothing playing (a step back from the credits, from Cassini), the slide starts its track from the top.
Walked: back 11 → 10 the bed plays from 0 s at 0.2, 9 at 0.3, … 6 → 5 at 0.3.

**rc.6.** Both addons pinned v1.0.0-rc.6 (the lock's 2705aa12 tarball blocks kept with `gitHosted: true, path:
/packages/stage` as main has them; `pnpm install --frozen-lockfile` clean). Slide 3 is `look="seamless"` with
`:n="300000" :size="2.84" :gain="0.5"`; its path holds the pose 0–3 s (the dissolve is 0.45 + 2.4 s) in place of
B2's `cameraRate` hold, every later key 3 s later. At the pose, at the dissolve's end (2.95 s after the press from
slide 2), the grains against the still on screen SSIM **0.975**, against the still file 0.963 (the number's corner
left out; rc.6's own reading at 300 000: 0.964); mean luma 37.5 against the still's 35.2. Turned (14 s, 20 s) the
picture's border thins out grain by grain: no straight edge on the shots. The cross-fade measured: the world set
comes in at 3.5–5.5 s (`uDepart` 0.19 at 4 s, 1 by 6 s), and from then the overlay set is hidden.

The morph on rc.6: +17.6 ms after its downbeat (+14.2 and +0.7 ms in the runs before); slide 9's chord +7.0 ms.

**Open after the fix round (for the engine, before the plates).** `slidev-stage-shots` photographs slide 3 black on
rc.6's `look="seamless"` (mean luma 2.7, the number alone; settled at 92.9 engine-s), reproduced alone (`shots.mjs
<site> <out> --slides 3`), while a live browser on the same build shows the web there (mean luma 41.8 at 85, 92 and
96 s; the world set drawn, `uDepart` 0.92, the overlay set hidden). The edge's fraying was checked on Playwright frames
(14 s, 20 s), not on the review shot. The plates' recorder may meet the same: check slide 3's plate before publishing it.

## Fixed (visual), 4 Dec: the review of Acts 1–2 and the owner's preview

The visual review of 4 Dec (Playwright frames at 1920×1080, d3d12) and the owner's two notes on the preview ("I don't
hear age of wonder, just some effects zooming… only on the 3rd slide"; "the web has a weird bulge, it should be more
uniform"). Every number below is measured the review's way: timed frames of a walk on the dev server (slide 3 entered
from the zoom's end with the music at 254 s; slides 6–10 walked on from slide 5 after 14 s of Starfire), mean luma and
the share of pixels at luma ≥ 200. "Before" is HEAD 607791d (slide 3 re-shot, the same numbers as the review's) and the
review's own frames for 6–10.

| finding | before | after | what changed |
|---|---|---|---|
| slide 2: „Age of Wonder“ silent | the track begun from an animation frame once the clip reported 0 s (`:clip-at="0"`); a refused `play()` waits for the next press (slide 3) | playing 0.3 s after the 1 → 2 press (Chromium, autoplay policy document-user-activation-required, a Pages-base build) | `start` on slide 2's `<StageSoundtrack>` |
| H1 slide 3, ≥ 200 at 20 / 30 / 42 / 50 s | 4.8 / 4.4 / 7.6 / 3.9 % | 0.65 / 0.49 / 0.97 / 0.79 % | the takeover's world set `gain` 0.5 → 0.3, its depth `near` 12, `far` 90 (was 14–46); the uniform web; the flare 1 + 0.6 fl (was 0.9), size 1 + 0.15 fl (was 0.2), its front 40 units/s (was 80) |
| H1 the hand-over at the pose (SSIM, 2.95 s against 0.1 s, the number's corner left out) | 0.973 | 0.967 | (under `seamless` `gain`, `size` are the world set's; the pose is the overlay's) |
| H1 the cross-fade (mean luma, 2.95 → 4.5 s) | 36 → 55 (lights up) | 36 → 28 | |
| the flare (mean luma 27 → 30 s) | 34 → 72 (the whole frame) | 11 → 32 (the strands) | |
| slide 3's number | up 1–60 s over the flight | 1–12 s (`<AtClip :at="-2" :until="9" still>`) | |
| the web's bulge (world space, 280 000 grains) | voxel CoV 1.95; 3×3×3 regions CoV 0.40, densest 2.02× the mean; within 20 units of the knot 2.67× | 1.02; 0.21, 1.54×; 1.36× | `buildCosmos`: no falloff from the knot, no thinned cone, a jittered 24-unit lattice of nodes, masses 1–4 (was a power law to 25), the hub 3.5 with 4 strands (was 12 with 7) |
| the web on screen (16×9 tiles of mean luma, CoV) | slide 3 20 / 30 / 42 s 1.07 / 0.68 / 1.16; slide 6 at 1 s 1.16 | 1.14 / 0.74 / 1.56; 1.15 | (on screen the picture's cloud, now among a dimmer web, sets the spread; the screen metric does not see a bulge in depth) |
| H2 slide 6: the longest stretch under mean luma 8 | ≈ 7 s (8–14 s at 2.7–6.1) | none (lowest 8.6, at 1 s, the web before the morph) | the camera clock waits at the path's first key (`cameraRate [[0,1],[2,1],[2.3,0]]`) and `<FunnelMorph>` lets it run on the morph's start (`window.__stage.space.setRate(1, { camera: 1 })`); the keys from 2.6 s count from the morph's start |
| H2 the funnel legible | ≈ 22 s | ≈ 6 s (the morph on the downbeat at 1.1 s; the funnel's body seen from the side at 6–8 s, the mesh and the number at 10 s) | keys M+3.5 [30,40,−108] d40 y−35 p10, M+6 [30,40,−119] d30 y−58 p9, M+9 [30,39.5,−121] d26 y−70 p8, M+14 Karjera's pose |
| M2 slide 7 at 16 / 20 / 22 / 24 s | 57 / 87 / 96 / 82 mean; 4.5 / 8.5 / 7.1 / 3.7 % | 27 / 41 / 48 / 50; 0.12 / 0.27 / 0.36 / 0.46 % | the funnel's new `inside` 0.65 (space.json, setup/funnel.js): its grains' light inside the tube, full again within 11 units of the CMB disk |
| the flight's last frame (7 → 8 join, SSIM against the clip's frame 0) | 0.982 | 0.983 | unchanged: `inside` is 1 at the last pose |
| M3a slide 8: CERN's scale bar | on the frames ≈ 7–28 s | gone | `act2_dive_atoms_clean2.mp4`: `videos/clips/dive_bar.py` fills the bar from the ground round it (one mask from the source) before `dive_key.py`; 37.8 s, 6.9 Mbit/s, −16.1 LUFS, peak −3.6 dBFS; published with `--only`; the old asset stays |
| M3a the gates | still 0.9932, under-still 0.9875 | still 0.9932, under-still 0.9875 (the new still against the old 0.9954); 8 → 9 at the press 0.962 (0.961 before); slide 9 at 0.2 s against the still 0.995 | |
| M3b slide 8's 0.1 nm | a dark oval on the grey | no ground, a close shadow (`.nums.soft`) | |
| M4 slide 10 at 5 s | mean 1.9, 0.0 % | mean 9.8, 0.8 %; the baryon about 45 % of the frame's height, the meson about 20 % | dist 10 → 8 (drift to 8.6, yaw 4); the triplets 2 400 grains a quark (was 600), gluons 1 600 / 1 500 (was 420 / 380); the credits at the new last pose |
| music across 2 → 3, no seek (the zoom and the music at 8× together, then 1×) | the review's one restart came in a walk with five seeks | one element, one `play()`: 259.3 s at the press, 262.2 s at +0.1 s, 301.7 s at +40 s | nothing to change: slide 3's `resync tail=` continues a playing track |

Grains by rc.6's check: slide 3 592 544, 6 505 526, 9 312 544, 10 17 344 (the check counts a triplet's `grains`
once; drawn: about 15 100 for the two). Slide 9's baryon is denser too: at 6 s 1.8 % ≥ 200 (the quarks' cores).

Not fixed here: L2 (the under-still after a seek), L4–L6, M5 (the plates: after rc.7). WebKit was not checked: Playwright's
webkit is installed but the host lacks its libraries.

## Built (Act 3), 4 Dec: The machine

Built after the rc.7 pin (both addons `v1.0.0-rc.7`). The deck is slides 1–16 and the credits (17); the hidden
slides of Acts 4, 5 and the close follow them. Act 3 is deck slides 11–16 (decisions 34–45 in the talk's CLAUDE.md).

| Deck | Beat | On screen | Join into the next | Sound |
|---|---|---|---|---|
| 11 | 3.1 | `act3_way_in.mp4` (33.24 s): CERN from above and the ring, a zoom-dissolve at LHCb's point into the tunnel, a zoom-dissolve into the dipole, into one pipe's bore, black; 27 km (clip 8.6–11.4 s), −271.3 °C (22–30 s) | **DD**: the clip's black, then (page fade) the world inside the pipe | `wonder_act3.m4a` starts on the press at 0.3; the clip silent |
| 12 | 3.2 | the beam pipe: the bunches run in and stop short; the camera from inside the pipe out to its side; 25 ns, 2 500 bunches, 160 000 000 000 protons | **CM** | the collision's swell (sound.js); bed 0.3 |
| 13 | 3.3 | the crossing on a downbeat (`<CrossingCue>`), bullet time, the fly-out; 65 particles, 30 000 000 crossings/s | **CM** pull back | bed ducked to 0.16 a bar before, back at 3.5 s; the thump on the crossing |
| 14 | 3.4 | LHCb (`lhcb-dense`, true proportions) lit from the collision part by part, the floor, the cradles, the 1.83 m person; 100 m, 18.8 m | **CM** up and on to the globe | bed 0.36 |
| 15 | 3.5 | the globe of institutes forming as the camera arrives, Vilnius last; 1 891 members | **SC**: under the reel the world cuts to the whole detector | bed 0.36 |
| 16 | 3.6 | `lhcb.mp4` muted (39 s, ends on the detector) | **SC**: the credits over the same detector (Act 4 opens there) | bed 0.4 |

**The way in** (`videos/clips/way_in.sh`, from the library's raws): the overview's 11.24 s with its last 1.4 s zooming 1→3×
about LHCb's point (0.65, 0.80); the tunnel (CERN-FOOTAGE-2022-013-001 from 2:35, 12 s) in from 1.5× and out 1→3× about its
vanishing point (0.44, 0.53); the dipole's first 10.8 s in from 1.5×, its last frame held 2 s while the zoom goes 1→10× into
the bore at the frame's middle; a 0.8 s fade to black. Dissolves 1.4 s (xfade). Its mean luma falls from 150 (frame 774) to
17 at the last frame. Published with `--only` on videos-2026-00-00-mastertalk.

**The music** (`videos/music/wonder_act3.py`): the piece from 52.8 s to 163.8 s, then its 105.3–210.6 s eleven more times
(one-bar equal-power joins on its grid), ridden, −16 LUFS (−3.37 dB from −12.6), 1 374.6 s; 470 downbeats from the bar's
phase read off the master (2.183 s). Not heard by anyone: the cut's joins and whether the read phase is the downbeat by ear.

**The crossing** (`setup/CrossingCue.vue`): on entry the run is put where slide 12 leaves it (0.27 world-s short) if it is
not there; the first heard downbeat at least 2.4 s ahead is the crossing; 1.5 s before it the world and the camera run at
R/1.5; on it 0.03; 3.5 s on 2.2; 7 s on 1. The clock's keys start at the release. Without music: timers, the crossing 2.4 s in.

**The world**: `opening` back from `notes/space.later.json` at scale 1.2, stretch 1 (the crossing's camera keys kept from the
pilot); the detector at alpha 0.85, size 1.2 (0.4 read too dim in the first shots: the dense grains are fine); Innoday's
cradles, floor (24 000) and person; the globe 60 units above at [10, −336, 0]. Grains lit (stage:check's rule, tier 0):
slides 12–13 95 168 (collision 82 624, dust 12 544); 14 592 568 (+ detector 446 400, floor 24 000, cradles 18 000, person
9 000); 15 141 168 (collision, globe ≤ 46 000, dust; the detector fading out); 16 and the credits 592 568. The deck's most is
slide 3's 592 544 or 14's 592 568: under 600 000.

**Measured** (a local build at base `/`, Playwright, d3d12, 1920×1080; the walk 9→17 and back to 9, then each of 11–17 loaded
directly in a fresh page):

| What | Result |
|---|---|
| The crossing against its downbeat (the music's clock at the run's `cross` event, which plays the thump) | −6.5 ms in the walk (downbeat 19.582 s, cross 19.5755 s); −12.1 ms on a direct load of 13 (4.958 s, 4.9459 s) |
| 11 → 12, the clip's black into the world in the pipe (SSIM of the clip's last frame against the page after the press) | 0.988 at 0.08 s, 0.836 at 0.6 s, 0.808 at 2.1 s; mean luma 0.39 → 0.27 → 0.09 → 0.80 |
| 16 → 17, the reel's end (the detector) into the credits over the world's detector | 0.07 (a change of picture by design, SC, not a frame match); luma 18.3 → 8–10 in two probes; black (0.0 for ≥ 2.1 s) in both long walks: open |
| The music across the act | `wonder_act3` from 11's press to 16 (levels 0.3, 0.3, 0.3, 0.36, 0.36, 0.4); Starfire faded out on 11 (after the fix, decision 46) |
| Direct loads 11–17 | each in its own state (11 the clip and the bed, 13 the crossing on a downbeat, 14 the lit detector, 15 the globe, 16 the reel, 17 the credits); no page error but Chromium's Wake Lock refusal; aborted requests only for media left behind |
| Slide 2 (decision 34) | music → the clip's first frame 20 ms (press 3 s after load) and 343 ms (0.8 s); no `waiting`, `seeking` or rate change in 60 s; music − clip −0.040 s at 1 s, −0.042 s at 60 s |

Seen in the shots: the way in's frames (the ring, the two zoom-dissolves, the bore's dark); the beam pipe dark with the two
bunches as streaks (the pipe itself hardly shows at this scale); the crossing's fan; LHCb's grains lit, the floor's grid,
the cradles and the person at the muon wall's foot (the detector first read too dim at alpha 0.4: now 0.85); the vertex's
glow bright on the left of 14; the globe with Europe's institutes lit. Not seen: the act in motion as a whole, by ear.

## Built (Act 4), 4 Dec: The answer

Deck slides 17–27, the credits 28 (decisions 47–62 in CLAUDE.md). Music: `starfire_bed_b.m4a` (videos/music/starfire_act4.py:
the bed from downbeat 78, bed 234.860 s, the first AGAIN part, to downbeat 300, three times, 33.3 min, the bed's gain); slide 17
starts it inside the press (`:clip-at="0"`), 18–27 carry `start resync tail` and a re-arm line; the credits let it fade.

| # | Beat | What | Join in | Number (fact) | Min |
|---|---|---|---|---|---|
| 17 | 4.1 | the whole detector (`lhcb`), our hits white (`det: 2`), the collision's own tracks stopped; the hits leave as the stream; clock µs | **SC** from 16's reel (the world already at `lhcb` under it) | 4 TB/s (`lhcb-run3-readout-4tbs`) | 2 |
| 18 | 4.2 | HLT1: the gate, ours passes; clock ms | **CM** | 500 GPUs, 30 → 1 MHz | 2 |
| 19 | 4.3 | the buffer's disc and HLT2; clock h | **CM** | 30 PB, 10 GB/s (`lhcb-trigger-5tbs-10gbs`; 80 hours said) | 2 |
| 20 | 4.4 | the store, the sites (click 1), the thread to Vilnius (click 2); clock years | **CM** | 1 EB, 170 sites | 2.5 |
| 21 | 4.5 | in close on one 1 TB sphere, back to the pile of 800 | **CM** (80 units) | 800 TB (`lhcb-run1-full-release-2023`) | 2 |
| 22 | 4.6 | Karjera's trial, two clicks; each landing a tick (`<FillTicks>`) | **CM** (flight) | 4 days, 100 days | 2 |
| 23 | 4.7 | Gell-Mann, Zweig, their passages; `kpentaquark` gathering | **CM** (flight) | 1964 | 2 |
| 24 | 4.8 | `data2019e.mp4` (34.2 s, its hit on a downbeat by `<ClipCue>`), its loop and drift; ticks, MeV, three names, our dot at 4437.5 MeV | **FB**-like: the clip fades in over the papers going black (a change of place) | 246 000 Λb⁰, 7.3 σ | 3.5 |
| 25 | 4.9 | `<Dalitz3D>` (own canvas, axes GeV²) | page fade (the same decays, a second plot) | — | 2.5 |
| 26 | 4.10 | `pentaquark-cc` close up (pose `pq`), four heartbeats on the bed's beats (`<HeartCue>`) | page fade (the plot's canvas out, the particle gathering): not the storyboard's MO | 5 quarks | 1.5 |
| 27 | 4.11 | the particle fades as the camera draws back over the three `interior`s, then once round them in 96 s | **CM** | — | 2 |
| 28 | | credits over the interiors (dim 0.7) | page fade | — | 0 |

About 24 min by the notes' minutes. The world: stations `stream` (x 49), `grid` (127), `store` (200, y −412), `trial` (260),
`paper` (310), `answer` (380; the particle 7.5 above the three); a camera move of 50–80 units between each.

Grains (stage:check counts at most ~593k on any slide, slide 3; it cannot count `stream`, `interior`, `pentaquark-cc`,
`khistogram`, `kpentaquark`, `grid`, `page`, `label`, whose `grains` option is a per-part size, so these are sums by hand):
17 ≈ 524k (the dense detector 446 400, its cradles, cavern and person 51 000, the stream ≈ 14 500, the dust 12 544; the
collision's 82 624 fade out over its stop); 18–20 under ≈ 80k if the detector at step 0 draws nothing, as its event latch should (the stream or the grid with the dust and the always-counted
cradles, cavern and person); 21–23 under ≈ 70k; 24–25 the world dark; 26 ≈ 205k (the particle 97 600, the three interiors
43 720, the cradles et al., the dust); 27 and 28 ≈ 107k.

Measured on a local build (d3d12, 1920×1080; the walk's scripts in /tmp/mt4, not kept):

- The clip's hit on its downbeat: 148 ms late before the fix (the player starts ≈ 0.14 s after `play()`); with the rate nudge
  (×1.011–1.013 until the hit) 24 ms and 18 ms late (a press into 24, then a step back and forward). The downbeats picked (bed
  file 39.0 s, 102.0 s) were on the grid, not in a heard stretch (`maxWait` 6.6 s chose the grid's).
- The heartbeats: beats 141.024, 142.524, 144.024, 147.025 s of the music; heard at +6, +15, +1, +19 ms.
- Joins (SSIM of the outgoing slide's last frame against the next at 0.08 / 0.6 / 2.1 s; luma 0–255): 16→17 0.23 / 0.23 / 0.21
  (the reel's rendered detector to the grains detector: a change of picture, as 16→17 of Act 3's credits was 0.07); 20→21
  0.94 / 0.87 / 0.82; 21→22 0.99 / 0.96 / 0.97; 23→24 0.48 / 0.36 / 0.35 (luma 46.9 → 27.9, the clip on its first frame);
  24→25 0.52 / 0.50 / 0.40; 25→26 0.98 / 0.66 / 0.37; 26→27 0.53 / 0.33 / 0.31; 27→28 0.92 / 0.65 / 0.56.
- Music by slide on the walk: `starfire_bed_b` on 17–27 at 0.3, 0.3, 0.3, 0.32, 0.32, 0.26, 0.3, 0.26, 0.32, 0.3, 0.36; none on
  the credits. Back 27→16: `starfire_bed_b` throughout (restarted from its top on 27, nothing playing after the credits);
  a second walk 18→15: Act 4's bed on 17 and 16, `wonder_act3` on 15 (Act 3's re-arm; the reel's slide 16 has none).
- Direct loads of 17–28: each in its own state, the bed at its level, no error but Chromium's Wake Lock refusal; luma 16–54.
- Fixed during the walk: the pose `answer` shared its name with the station, and `at: answer` went to the station's look (the
  particle at the frame's top edge): the pose is `pq`. Slide 21's piles took no list step from the frontmatter (`scale: [0, 1]`):
  `<StageSteps :set>` now (the pile of 800 gathers by 4 s, the camera on it by 13 s). Slide 24's two numbers moved top right
  (low left they crossed the 4300 tick under the drift).

Seen in the shots: the detector with the white hits and the stream leaving it; the two gates; the buffer's ring; the store and
the sites; the sphere and the pile; the toy plot; the portraits, passages and the five quarks; the take's histogram with the
names, MeV and our dot on the Pc(4440)⁺ flank; the Dalitz columns rising; the pentaquark close; the three interiors; the credits.
Not seen: the act in motion as a whole, by ear; the grid's click 2 thread in a still; the Dalitz plot's end labels.

## Built (Act 5, Close), 4 Dec: What it gave, and the close

Deck slides 28–40, the credits 41 (decisions 63–74 in CLAUDE.md). The seminar runs from start to end: 41 slides, about
81.5 min by the notes' minutes (72 on the slides' notes plus the three clip slides' 4.5, 2.5 and 2.5), against 90.

| # | Beat | What | Join in | Number (fact) | Min |
|---|---|---|---|---|---|
| 28 | 5.1 | the LHC as a ring of grains (`ring-grains`, station `gave` [500, −412, 0]), six strands to empty ends; the drone starts | **FB** (`<BlackDip>`: the interiors to black, the camera cut under it, the ring) | — | 1 |
| 29 | 5.2 | the strand from the information side to the first web server (NeXT, 1990) | **CM** (60° round the ring) | 1990 first website | 2 |
| 30 | 5.3 | the control room's strand to Stumpe with his touchscreen panel | **CM** | 1972 touchscreen (Johnson 1965 in the notes) | 2 |
| 31 | 5.4 | the beams' strand to MedAustron's synchrotron | **CM** | 10 000 patients | 2 |
| 32 | 5.5 | the detectors' strand to two pictures: a PET-CT room and Artemis | **CM** | 1977 PET, 2006 Timepix | 2.5 |
| 33 | 5.6 | the timing's strand to a White Rabbit switch | **CM** | 2008 White Rabbit | 1.5 |
| 34 | 5.7 | the cold magnets' strand to the MgB₂ line | **CM** | 20 kA superconducting line | 1.5 |
| 35 | 5.8 | the ring, six strands and seven pictures, the camera drawing back and turning | **CM** | — | 1.5 |
| 36 | C.1 | Karjera's road round Europe, 5 clicks; Starfire's opening (`starfire_bed.m4a` from 0, 0.3) | **FB** (`<BlackDip>`) | — | 1 |
| 37 | C.1 | the last legs, the dive to Vilnius, Lithuania's outline | **CM** | 2024 LHCb Vilnius | 1 |
| 38 | C.2 | `lis_flag_50.mp4`: the SciFi module, its cold box, the flag | the clip fades in over the map (a change of place) | SciFi (a name) | 0.5 |
| 39 | C.3 | `mt_close.mp4`, 75 s: the flag's grains into LHCb, a person, the collision on Starfire's arrival, the climb to the LHC (27 km) and the FCC (90.7 km) | **TK** (the take starts on the flag's last frame; a cut) | 27 km, 90.7 km | 2 |
| 40 | C.4 | `mt_close_thanks.mp4`, 43 s: a CMS collision on the 2:54.85 downbeat, "Thank you" out of its debris; then `mt_close_loop.mp4` | the clip fades in (the take's camera flight cut off) → **LP** | — | 1 |
| 41 | C.5 | the credits over the same loop | page fade | — | 0 |

The close is Karjera's live close recorded on its own v0.8.3 pin from a scratch copy (Licėjus' recipe; English labels,
the word "Thank you", Licėjus' after-gather motion rebuilt, the collision at 2.6× and the camera at 18), with Licėjus'
close6 and close_thanks6 mixes copied onto it (decision 71).

Grains: Act 5's slides light the ring (24 000), six strands (11 160) and the dust (12 544), with the always-counted
cradles, cavern and person under ≈ 100k by hand (stage:check: at most ~593k on any slide, slide 3, unchanged); the road and the dive Karjera's map and route (about 60k); 38–41 clips.

Measured (local build, d3d12, 1920×1080; the walk's script /tmp/mtc/walk.mjs, not kept):

- The close's sound against its picture (in the file): Starfire's 1:37.38 arrival at 18.758 s of mt_close.mp4 (the mix
  correlated with `starfire_finale.m4a`, whose arrival is its 16.02 s: offset 2.738 s); the low hit enters at 18.76 s (the
  riser's notch at 18.74 s, the hit −19 → −13 dB by 18.80 s, 20 ms windows): 0–20 ms after the arrival. The picture's light
  rises from 19.00 s (the frame's centre, luma 33 → 37 by 19.16 s), 0.24 s after it; Licėjus put the crossing at 18.75 s.
- The thanks: Starfire's 2:54.85 downbeat at 0.70 s of mt_close_thanks.mp4 (close_thanks6's mix); the hit enters 0.70–0.72 s
  (−24 → −16 dB); the collision's flash, the frame's largest luma rise, at 0.72 s: 20 ms after the downbeat. The take
  against Licėjus' close: SSIM 0.986 at 18.7 and 19.0 s, 0.988 at 12 and 30 s (the same frames but the labels).
- Clip joins in the files (SSIM, 640 px): the flag's last frame → the close's first 0.976; the thanks' last → the loop's
  first 0.982; the loop's last → its first 0.966; the close's last → the thanks' first 0.41 (a fade).
- Joins on the walk (the outgoing slide's last frame against the next at 0.08 / 0.6 / 2.1 s): 27→28 0.80 / 0.37 / 0.36 (the
  black dip; luma 28.7 → 18.8 at 0.6 s); 28→29 0.98 / 0.90 / 0.11; 29→30 0.97 / 0.83 / 0.45; 30→31 0.96 / 0.84 / 0.52;
  31→32 0.96 / 0.86 / 0.47; 32→33 0.94 / 0.75 / 0.39; 33→34 0.95 / 0.79 / 0.55; 34→35 0.36 / 0.36 / 0.39 (the pull-back
  starts at its first key); 35→36 0.66 / 0.34 / 0.30 (the black dip); 36→37 0.97 / 0.91 / 0.70; 37→38 0.50 / 0.32 / 0.35
  (the clip fading in); 38→39 0.93 / 0.98 / 0.26 (the take on the flag's frame, then breaking into grains); 39→40 0.45 /
  0.43 / 0.41 (the fade); 40→41 0.46 / 0.51 / 0.53 (the loop under the credits).
- Sound on the walk: the drone on 28–35 at 0.22 (one voice, no dip between slides), off on 36; a glint as each of 29–34's
  pictures came (six); `starfire_bed.m4a` at 0.3 on 36–38; none of the deck's music on 39–41 (the clips carry theirs); back
  41→27: the clips on 40 and 39, the Close's bed on 38–36, the drone on 35–28, Act 4's bed on 27 at 0.36.
- The close clip ended at 75 s and held its last frame; the thanks clip ended at 43 s and its loop took over; the credits
  page plays the loop.
- Direct loads of 28–41: each in its own state (the ring and its pictures, the map, the clips running), no error but the
  Wake Lock refusal; no drone or glint before a press (no audio context yet, as designed).
- Fixed during the walk: the NeXT's and the White Rabbit switch's white photos bloomed (luma 61 on 29 at 2.1 s): their sheets
  at alpha 0.62 and 0.7.
- Fixed in the review: `<BlackDip>`'s layer ran 98 px past the frame (inset −60 px; the shots' overflow check failed 28 and
  36): inset 0. Slide 35's pull-back ends at 36 units, not 46 (the set filled a quarter of the frame). The credits page's
  loop is dimmed to 0.32 so the tiny print reads over the word and the ring.
- Seen in the shots (review, 41 frames, all settled, no page error): the ring and its six empty strands; each picture at its
  strand's end with its number low left (1990 first website, 1972 touchscreen, 10 000 patients, 1977 PET and 2006 Timepix,
  2008 White Rabbit, 20 kA superconducting line); the whole set; the road (Vilnius, CERN); the dive with 2024 LHCb Vilnius;
  the module with SciFi; the take's first frame (the flag); the thanks' collision; the credits over the dimmed loop with the
  word. In the takes' frames: the rings labelled "LHC 27 km" and "FCC 90.7 km", "Thank you" under the CMS collision. Not
  seen or heard: the act in motion by ear (the drone's and glints' levels), the plates.
