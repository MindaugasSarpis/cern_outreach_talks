# MasterTalk (talks/2026_00_00_MasterTalk)

The notes for this talk. Sessions read this file first, then the root
CLAUDE.md. Keep it current: Status after each deploy, Decisions as the owner
makes them, Figures as they are checked. The repo is public: private context
(mail, contacts, drafts the owner shared) goes to
~/.local/share/outreach_talks/briefs/mastertalk.md, never here.

## Brief

Design of 3 Dec 2026 (approved by the owner, 3 Dec, relayed by the Home session): `docs/superpowers/specs/2026-12-03-mastertalk-seminar-design.md`.
The plan for Act 1: `docs/superpowers/plans/2026-12-03-mastertalk-act1.md`.

- What: a 90-minute seminar. The owner, 2 Dec: "mastertalk, which should be
  ~1.5h talk introducing CERN from zoomout to the edge of the universe (full
  length) and then gradual introduction to CERN, particle physics, it's
  knowledge transfer. Like a full scale seminar." Also: "we can use this
  mastertalk as a test bench for the engine".
- Audience and language: general public, English (owner, 3 Dec).
- Success (owner, 3 Dec): "that it was the most incredible presentation they
  have seen and their mind is blown (I got quite a few reactions like this for
  10 years now)".
- The moments that got those reactions (owner, 3 Dec): "the zoomout from the
  building to the universe, LHCb detector (thank_you clip), 3d space views,
  view of mars surface (but that's licenced, can't use anymore), cassini video
  is always great, but also lhcb geometry and collision you built with matched
  audio effects is great".
- Date and venue: none. Maybe the Vilnius Lyceum "in the next few weeks or
  early next year"; "so we have time for iterations" (owner, 3 Dec). Screen
  1920x1080 (design, section 7).
- How it is built: act by act on engine v1 (toolkit `presentation_tools`, pinned
  `v1.0.0-rc.7` since 4 Dec): each act's engine pieces and slides together, deployed for
  the owner's reaction before the next act (owner, 3 Dec).
- The acts (design section 4; minutes are targets, about 90 in all):

| Act | Min | The moment |
| --- | --- | ---------- |
| 1 Out | ~15 | the full-length zoom from the building to the edge of the universe; Cassini |
| 2 In | ~15 | the web breaking into grains and the funnel |
| 3 The machine | ~20 | the LHCb geometry and a collision with matched sound |
| 4 The answer | ~20 | the peaks appearing out of the dots; the Dalitz fly-over |
| 5 What it gave | ~15 | the first website on the first server; a strand from a detector to a hospital |
| Close | ~5 | the LHCb to FCC finale, with its sound |

  Build order: Act 1, the close, Act 3, Act 4, Act 2, Act 5. A later Lyceum cut
  (Acts 1, 3 and the close, Lithuanian, ~30 min) comes from the master.
- Look: slidev-addon-stage, blue palette (scaffold default)
- History: the 25-min "one collision, one shot" keynote pilot is in
  `notes/storyboard.md`; the 40-min master deck plan of 26 Oct is in
  `notes/master.md`.
- Private brief: ~/.local/share/outreach_talks/briefs/mastertalk.md

## Status

- Branch `talk/mastertalk`, worktree `.claude/worktrees/mastertalk` (`pnpm talk open mastertalk`)
- URL: https://mindaugassarpis.github.io/cern_outreach_talks/2026_00_00_MasterTalk/
- 18 Oct: storyboard draft 2 approved (`notes/storyboard.md`). Stations 0–3
  built (the peak out of focus, the dive, the beam pipe, the crossing) with
  the clock; lint 0/0, `pnpm talk check` ok. The collision is still the
  talk's own Λb⁰ candidate event (record 28040, run 124143, event 39463039).
  Review round 1 fixed (53b5b5d). Next: a live run of stations 2→3 (the
  crossing inside the freeze), then stations 4–5, then the Blender hero shots
  (after 26 Oct, with the Scheduler's slot).
- 19 Oct: deployed 6f1880a (stations 0–3; Pages run 39205522850, green; the
  live deck walked clean). Slide 3's camera now stops at 5 s, so the shot tool
  reads the freeze as settled. `pnpm talk status` shows each deploy.
- 19 Oct: deployed f77fbc5, the whole story rough (all 12 stations; Pages run
  39309896624, green; the live deck walked clean). Open: part colours on the
  detector, the route behind the pull-back, slide 9's clicks unseen, the dot
  on slide 10 to check live, the 2→3 join.
- 20 Oct: Tools lifts the detector form (`setup/route.js`, `setup/grains.js`,
  `setup/Grains.vue`, `hero/bake_grains.py`, `hero/build_scene.py`,
  `public/data/lhcb-grains.bin` with its NOTICE), reconciled with Innoday's
  eye-level version, into slidev-addon-stage v0.9.0, reading
  origin/talk/mastertalk with "Talk-owned code" below as its guide (keep it
  current); nothing to change here meanwhile, its questions come through the
  Scheduler. This talk pilots the release: once the Scheduler says v0.9.0 is
  tagged, `pnpm talk pin mastertalk v0.9.0`, drop the copies for the kit's
  builder, `pnpm talk ready mastertalk`, ask the Scheduler for main. The
  cluster's editable slidev-videos CLI moves 0.4.0 → 0.8.1 the same day; the
  19 Oct deploy's videos:check, preflight and venue ran clean before it (the
  baseline), so any change in a videos:* command goes to the Scheduler.
  Checked the same day under 0.8.1: the same results, check 1.4 s.
- 20 Oct, v0.9.0's design (Tools, through the Scheduler), for the pilot:
  `src: 'lhcb'` (this bake) or `'lhcb-dense'` (Innoday's 446 400), fetched
  sha256-pinned from a `geometry-lhcb` release into
  ~/.cache/slidev-addon-stage/ and emitted under stage-data/ with the NOTICE,
  so `public/data/lhcb-grains.*` go; `parts: 'lhcb'` gives the palette above,
  no `parts` keeps one `color`; `near` defaults 48 px / 1.5–5 units
  (grains.js's own); the event through `installLhcb({ event })`; the bus is
  `slidev-stage:steps` (`setStep`, `stepOf`, `onStep`, `setStepLater`) and
  `<Grains>` becomes `<StageSteps :set :clicks>`, so stream, grid, spark and
  histogram move onto that bus in the pilot. Agreed the same day: `import
  { setStep, stepOf, onStep, stepper } from 'slidev-addon-stage'` for
  talk-owned builders (README); `setStepLater(name, k, s)` is grains.js's
  setGrainsLater/tick with the tick in the engine (world time: a frozen world
  holds it; returns a cancel function; `stepWaiting(name)`); `<StageSteps>`
  applies only in the `slide` and `presenter` contexts; a missing or
  mismatched geometry asset fails the build naming the asset, the sha and
  the cache dir, only for decks whose space.json uses `src: lhcb` or
  `lhcb-dense`; stage-data/ rides in build:portable.
- 20 Oct: v0.9.0 tagged (toolkit main 8ecddb8); the pilot: both addons pinned
  v0.9.0, the deck on the kit's lhcb plugin (`plugins: [lhcb]`, `src: lhcb`,
  `parts: lhcb`, `setLhcbTracks`), its steps bus and `<StageSteps>`; the
  talk's detector, bus, Grains.vue, geometry files and hero/ scripts dropped.
  Lint 0/0, check ok (the build fetched the geometry into stage-data/).
  Deployed as bb030e7 (merged with main b7a2172; Pages run 39354502612,
  green; the live walk clean: 12 slides, no failed requests, no lost
  context): the first live run of the geometry fetch on Actions, which
  emitted stage-data/ with the NOTICE; the venue zip (3.2 MB, 77 files)
  carries both, built offline from the warm cache. The pilot is done; the
  shots' review is `notes/review.md` (ship; mediums: the VELO block and the
  pale downstream parts not on screen, both for Tools; the dot's size; the
  store's dimness; the clock unit under the floor). Tools' answer the same
  day: the pale parts are the shared grain shader's double gamma (pale
  colours come out saturated), fixed as an opt-in option in v0.9.x along
  with the VELO's per-part alpha, a stage-data log line and the sheet under
  `shots --changed`; nothing to test here until that tag.

- 26 Oct, iteration 1 of the master deck (merged origin/main 12f5bae; 26bf0f4):
  the prologue and the way in copied from Užsikrauk karjerai, the newest copy
  (slides 2–4: the 49 s zoom from Saulėtekis to the cosmic web, the web
  breaking into grains, the funnel with "13.8 billion years"; slides 6–8: CERN
  from above, the tunnel with "27 km", the dipole), Starfire's bed under them;
  order cover → prologue → dive → way in → beam pipe. 18 slides, 26.5 min
  timed. The three talk-owned cuts are Karjera's encodes, unchanged, on this
  talk's new release videos-2026-00-00-mastertalk. Lint 0/0, check ok, review
  shots taken. `notes/master.md` proposes the whole master (~40 min, five
  parts, the venue cuts) and the spine question (A, B or C), for the owner.
  Next: the owner's answers; then the strands, InsideLhcb, the data and the
  answer slides, and an English take of the close (master.md "Next").
- 27 Oct night, iteration 2 (the Scheduler's provisional answers: spine A,
  ~40 min): the crossing's slides set up their own run (`<Crossing :lead>`);
  words past a unit cut; parts II–V begun from the newest copies: LHCb's
  people (lhcb.mp4) after the detector; the open data's piles (OpenData's, as
  Karjera last had them, bc19a39^); the road round Europe and the dive to
  Vilnius (Karjera 13–14); Tokyo's two recipes and the 1964 papers; Karjera's
  trial plots ("how you know", 8f8eef8^); the flag (Innoday's 20 s
  lis_flag.mp4) and a credits page. Spine A's inventions are **prototyped on
  two slides only** (Timepix out of the VELO, dense; the first website out of
  CERN's store, sparse; `setup/offshoot.js`), held for the owner before the
  others are built (talk-quality §4 rule 2). 31 slides, 36.1 min timed. The
  close is planned, not recorded (v0.11's recorded mode). Clips on the release:
  vilnius_zoom, the tunnel cut, the dipole cut, lhcb (Karjera's cut), lis_flag
  (Innoday's 20 s).
- 27 Oct night, iteration 2's review rounds (shots of every new slide,
  judged by subagents, `notes/review.md`): the crossing's direct entry fixed
  (only the run's phase moves; a negative uStart hid it); the inventions'
  prototypes reframed as one wide shot (the picture a sheet the strand grows
  to); Tokyo's particles on Karjera's still forms (`triplet` with a meson,
  `kpentaquark`); the hadron plugin not needed.
- For the move to v0.11 (the Scheduler, 27 Oct: green, not tagged): a slide's
  `steps:` frontmatter replays on every slide change, so `<Crossing :lead>`
  and `slideNav.js` can give way to it; `<StageSoundtrack>` replaces the copied
  `Soundtrack.vue`; `space.recorded: {kind, music, at}` plays the close;
  `space.steady` and the grain-budget warning come with it. Bump only when
  the Scheduler relays the tag.

- 3 Dec: the 90-minute seminar design approved by the owner (3 Dec, relayed by the Home session)
  (`docs/superpowers/specs/2026-12-03-mastertalk-seminar-design.md`); Act 1 plan
  in `docs/superpowers/plans/2026-12-03-mastertalk-act1.md`; main merged, both
  addons pinned v1.0.0-rc.1, `pnpm talk check` ok.
- 3 Dec: Act 1's footage (`notes/act1.md`: nine slides, numbers with fact ids,
  licences): the zoom cut into `act1_zoom_1_earth` … `act1_zoom_5_web`, the
  stops `act1_mars_curiosity` (NASA SVS, Curiosity), `act1_cassini_dives`,
  `act1_webb_cliffs`, all on videos-2026-00-00-mastertalk (published, preflight
  ok, ≤ 8 Mbps); the takeover still `public/figures/act1_web_last.jpg`; ten
  scale facts in the bank. Their raws are cut here, not on gdrive: never a
  plain `videos:sync`. `videos:check` listed them UNUSED until the slides (Task 5); resolved, the slides are in.
- 3 Dec (superseded by the 3 Dec deploy line below: Act 1 is slides 1–11, credits slide 17): both addons pinned v1.0.0-rc.2 (`<StageTakeover>`). Act 1 built, deck slides 1–10
  (`notes/act1.md`): slide 1 the zoom's first frame as a still (the deck opens quiet; the first
  press starts the zoom and the bed), slides 2–9 the eight clips with their numbers at their time
  codes (`<AtClip>`), slide 10 the web's last frame into 500 000 grains (`<StageTakeover>`, n, size
  and gain tuned by SSIM against the still) with a turn round them; the engine's `<StageSoundtrack>`
  plays Starfire's bed under slides 2–10, at 0.08 under Cassini's own score. Acts 2–5 and the
  close are one still each (slides 11–15: the funnel, CERN from above, the 2019 peaks, Artemis I,
  LHCb's grains), the credits slide 16. The 26–27 Oct slides stay in the deck hidden (`hide: true`)
  under the act they will feed: the prologue zoom, its WebTakeover, the funnel and Tokyo's two
  slides under Act 2; the way in, the beam pipe, the crossing, the detector and LHCb's people
  under Act 3; the cover peak, the dive, the stations, the data, Europe, the trial and the peak
  under Act 4; the two inventions' prototypes under Act 5; the flag under the close. Undo: drop
  `hide: true` and move them back (git log of deck.md, 3 Dec).
- 3 Dec: `stage.motion: floor` in the headmatter; plates recorded (`pnpm talk record mastertalk
  --plates`, the take in `videos/plates.json`) and the venue zip built (`pnpm venue`). The publish,
  the no-WebGL2 shots and the file:// walk of the zip: the zip was walked over file:// with slides
  1–11 playing locally; plates are published with `--only` and never pruned; the no-WebGL2 shots
  showed the takeover's plate playing. (Superseded: "Not deployed" held until the 3 Dec deploy line below.)
- 3 Dec: Opportunity's last frame and "45 km" after the Curiosity clip (deck slide 4, the owner's
  request); Act 1 is deck slides 1–11, the deck 17 visible slides. Plates re-recorded (1, 4, 11–17;
  the takeover's is 11) and the changed ones published; the venue zip (483.5 MB) on the release,
  linked by `videos/venue.json`. (Superseded: "Not deployed" held until the 3 Dec deploy line below.)
- 3 Dec: deployed, both deploys green. cde857a (Act 1, slides 1–10) went out through main 230fbbc in
  Pages run 47163779551; f67fb63 (the Opportunity slide at 4, so Act 1 = slides 1–11, and the venue
  zip linked on the landing page) in Pages run 47173508074. URL
  https://mindaugassarpis.github.io/cern_outreach_talks/2026_00_00_MasterTalk/ answers 200. The live
  walk found 17 visible slides and nothing failed. The engine stays on rc.2 until the Home session
  says rc.4; then the talk drops `:size="2.2" :gain="0.42"` on the takeover, keeps `:n="500000"` and
  re-records the takeover slide's plate.
- 4 Dec: rc.5 pass held on the owner's review; plates/zip not published from this pass, but for one
  plate. Done: both addons pinned v1.0.0-rc.5 (the lock's 2705aa12 block kept main's `path:
  /packages/stage`); the takeover `look="world" :n="500000" :size="2.2" :gain="0.42"` (look A,
  superseding the 3 Dec line's plan to drop size and gain); pictures back to `src="/figures/…"`; all
  nine plates re-recorded, only `11-plate.mp4` changed bytes. Already published before the hold:
  `11-plate.mp4` (17 173 821 bytes, rc.5 look world) on videos-2026-00-00-mastertalk, so the release
  now holds that take (`videos/plates.json`), while the live deploy (f67fb63) still runs rc.2. The
  venue zip was rebuilt locally (506 983 685 bytes) but not uploaded; `videos/venue.json` still
  names the 3 Dec zip. `ready` not run. Not deployed. Open: the credits slide (17) in the zip shows
  blank when reached by a step from 16 (its text at opacity 0.01 after 6 s; fine on a direct load); not checked whether rc.2 did the same.
- 4 Dec, B2: Act 1 rebuilt as one flow (`notes/storyboard-v2.md`, its "Built (B2)" section); not deployed.
  The deck: 1 the zoom's first frame, 2 the zoom as one clip on „Age of Wonder“'s time with six numbers one at a
  time, 3 the web (the engine's takeover, 300 000 grains, and the talk's `cosmos` builder, 280 000; Innoday's
  flight; the flare on the music's climax), 4 Cassini, 5 back at the web with Starfire from bed 81.8 s, 6 the
  credits; the 24 slides kept for later acts hidden after them. No dust, no push, no page cross-fade on the
  joins; the engine's master `+` `-` `0`. Lint 0/0, `pnpm talk check` ok, review shots of slides 1–6, a
  Playwright walk 1→5 and back on a local build. Plates not recorded (after the rc.6 pin), nothing published.
  Next: B3, Act 2 (slides 6–10).
- 4 Dec, B3: Act 2 built (`notes/storyboard-v2.md`, "Built (B3)"); not deployed. (Fix round 1 the same day, below.) 6 the web's grains pour into the
  funnel on Starfire's heard downbeat (`<FunnelMorph>`: 200 000 cosmos grains fly, the mesh and 13 800 000 000 years
  three bars later with a low settle), 7 down the funnel to the CMB disk (380 000 years), 8 `act2_dive_atoms.mp4`
  (37.8 s: a take of this deck diving into the disk, a dissolve inside the clip into CERN's "Voyage into the world of
  atoms" at 1.5×, its grey ground fading to black round the proton; 0.1 nm, 0.84 fm; published with `--only`),
  9 the proton (the engine's takeover, 300 000 grains, overlay look; the baryon `triplet` gathering on a downbeat with
  three tones into one chord; 3 quarks, 1 %), 10 the meson beside the proton, 11 the credits (+ the Planck line). The
  funnel un-parked: no slide-number literal left in setup/. Lint 0/0, `pnpm talk check` ok, review shots, a Playwright
  walk 1→11 and back to 5 and direct loads of 1–11; the morph lands 7.7 ms after its downbeat. Plates not recorded
  (after the rc.6 pin). Next: the owner's reaction to Acts 1–2; rc.6; plates 1, 3, 5–11.
- 4 Dec, B3 fix round 1 (the coordinator's three fixes): space.json holds only Acts 1–2's stations (the rest in
  `notes/space.later.json`, `plugins: [lhcb]` out), so every visible slide lights ≤ 600 000 grains at tier 0 (per
  slide in "Built (B3)"); the dive re-cut from CERN's version without labels as `act2_dive_atoms_clean.mp4` (published
  with `--only`; the old asset stays on the release); slides 3 and 5–10 start their own music on a back arrival
  (`resync tail=`). Lint, check, review of the changed slides and the walk again. In the same round both addons
  pinned v1.0.0-rc.6; slide 3's takeover `look="seamless"` (300 000, size 2.84, gain 0.5) with a path that holds the
  pose 3 s; the ambient dust thinned to 12 544 grains (`density: 0.1`, none of it shown in Acts 1–2), so rc.6's
  stage:check (which counts the takeover) reads at most 592 544 grains (slide 3). Plates not recorded (next step).
  Open: rc.6's shots tool photographs slide 3 black under `seamless` (live it shows the web): for Tools, and check
  slide 3's plate before publishing it (storyboard v2, "B3 fix round 1").
- 4 Dec, visual fixes (the visual review of Acts 1–2 and the owner's two notes on the preview; numbers before and after
  in `notes/storyboard-v2.md`, "Fixed (visual)"); not deployed. Slide 2 starts „Age of Wonder“ on the press (`start`,
  not `:clip-at`: the owner heard it only from slide 3). The generated web is uniform (no bulge at the knot). Slide 3:
  the takeover's world set at gain 0.3 and 12–90 units deep, no white slab (≤ 1 % of the frame at luma ≥ 200 at 20–50 s,
  was 4–8 %), the flare along the strands, the number 1–12 s. Slide 6: the camera waits for the morph and swings to the
  side while the grains land (no dark stretch; the funnel reads by ≈ 6 s, was ≈ 22 s). Slide 7: no burn-out (0.3 %, was
  8.3 %). Slide 8: `act2_dive_atoms_clean2.mp4` without CERN's scale bar (published with `--only`; the old asset stays),
  0.1 nm without the scrim's smudge. Slide 10: the two recipes closer and denser. Lint 0/0, `pnpm talk check` ok, review
  shots, timed Playwright frames of 3, 6–10. Plates not recorded (after rc.7).

- 4 Dec, Act 3 built, not deployed (`notes/storyboard-v2.md`, "Built (Act 3)"; decisions 34–46). First, both addons pinned
  v1.0.0-rc.7 (the lock's 2705aa12 block kept main's `path: /packages/stage`, the frozen install clean) and slide 2's zoom
  freed from the music (decision 34: no `space.recorded`; music to the clip's first frame 20 ms, 0.34 s on a press 0.8 s after
  load, no stall in 60 s, Pages base, cold cache). Then deck slides 11–16: 11 `act3_way_in.mp4` (published with `--only`),
  12 the beam pipe, 13 the crossing on a downbeat of `wonder_act3.m4a`, 14 LHCb (`lhcb-dense`, true proportions, the cavern
  and a person), 15 the globe of institutes, 16 `lhcb.mp4` muted; the credits 17 with Act 3's lines. Lint 0/0, `pnpm talk
  check` ok, most grains on a slide 592 568 (14) by stage:check's rule; review shots of 2, 10–17; a Playwright walk 9→17
  and back on a local build: the crossing 6.5 ms before its downbeat (12.1 ms on a direct load), 11→12 SSIM 0.988 at 0.08 s
  (dark to dark, luma 0.39 → 0.27), every slide 11–17 loaded directly with its own state and no error but the Wake Lock
  message. Open: slide 14's vertex glow.
- 4 Dec, Act 3 fix round (the coordinator's two): the credits' text came 6 s late (`.credit`'s `animation: nums-in 1.5s ease
  6s`), so a stepped-to last page read blank for 6–7.5 s (also the rc.5 open item's zip "blank credits"); now 0.3 s + 1.2 s.
  A walk 1→17 by presses, then 17→16→17 twice: the credits' world at luma 9.9–10.2 from 80 ms, its text in by 1.5 s each
  time (no hidden ancestor), the direct load the same. Act 2's slides 5–10 carry a second `<StageSoundtrack … :clip-at="0">`
  that restarts Starfire when stepped back into from Act 3 (walk 16→5: wonder_act3 on 11–16, starfire_act2 on 10–5 at each
  slide's level). Lint 0/0, check ok. Not deployed.
  Plates not recorded (one pass at the end of the deck). Next: the owner's reaction; Act 4.

- 4 Dec, Act 4 built, not deployed (`notes/storyboard-v2.md`, "Built (Act 4)"; decisions 47–62). Deck slides 17–27 before the
  credits (28): 17 the readout (4 TB/s), 18 HLT1 (500 GPUs, 30 → 1 MHz), 19 the buffer and HLT2 (30 PB, 10 GB/s), 20 the
  data centre and the grid (1 EB, 170 sites, the thread to Vilnius), 21 the open data (1 TB → 800 TB), 22 how you know
  (4 days, 100 days), 23 1964, 24 the 2019 peaks (`data2019e.mp4` and its loop, published with `--only`; our dot; 246 000
  Λb⁰, 7.3 σ), 25 the Dalitz plot, 26 the pentaquark and its heartbeats (5 quarks), 27 its three interiors; Act 4's bed
  `starfire_bed_b.m4a`. About 24 min by the notes. Lint 0/0, `pnpm talk check` ok (at most ~593k grains a slide by
  stage:check's count, slide 3); review shots of every slide; a Playwright walk 16→28 and back to 16 on a local build: the
  clip's hit 18–24 ms after its downbeat, the heartbeats 1–19 ms after theirs, every slide 17–28 loaded directly with its
  own state and no error but the Wake Lock message. Plates not recorded (one pass at the end of the deck). Next: the owner's
  reaction; Act 5.

- 4 Dec, Acts 5 and Close built; the seminar complete, not deployed (`notes/storyboard-v2.md`, "Built (Act 5, Close)";
  decisions 63–74). Deck slides 28–35 Act 5 (the LHC ring in grains and six strands to the first web server, the
  touchscreen, hadron therapy, PET and Timepix, White Rabbit, the superconducting line; then all of them in one frame; the
  drone, no bed), 36–40 the Close (Karjera's road and dive to Vilnius on Starfire's opening, `lis_flag_50.mp4`, the recorded
  close `mt_close.mp4` with Starfire's arrival on LHCb's collision, `mt_close_thanks.mp4` with "Thank you" on the 2:54.85
  downbeat and its loop), the credits 41 over the loop; four clips published with `--only`. 41 slides, about 81.5 min by
  the notes. Lint 0/0, `pnpm talk check` ok (at most ~593k grains a slide, slide 3); review shots of the new slides; a
  Playwright walk 27→41 and back to 27: the close's hit 0–20 ms after Starfire's arrival and the thanks' flash 20 ms after
  its downbeat (in the files), the flag → close join SSIM 0.98 at 0.6 s, every slide 28–41 loaded directly with its own
  state. Plates not recorded (one plate pass for the whole deck follows). Next: the owner's reaction; the plate pass.

- 4 Dec, final pass: the seminar complete on rc.7, plates and zip done; not deployed. The Close without gold
  (`mt_close_blue.mp4`, `mt_close_thanks_blue.mp4`, `mt_close_loop_blue.mp4`, decision 75) and Act 5's two photo records
  (decision 76). 31 plates recorded on rc.7 and published with `--only` (decision 77); slides 3, 6, 14 show their plates
  and 39 its clip under `--force no-webgl2`. The venue zip (1 333 604 045 bytes, 129 files, built from 9c57cc7) walked
  1→41 over file:// in Chromium (d3d12): every clip from its local file, no request to github.com, the takeovers (3, 9)
  breaking into grains, the credits shown over the loop; uploaded to videos-2026-00-00-mastertalk and linked by
  `videos/venue.json` (decision 78). Then `pnpm talk lint` and `pnpm talk ready`. Next: the owner's reaction ("Open for
  the owner" below), then `pnpm talk deploy mastertalk` under the standing rule.

- 7 Dec: deployed 20ed6dd, the complete seminar (Pages run 47799259845, green; the URL returns 200; a walk of the
  live deck 1→41 without a failed request): 41 slides, about 81.5 min. Parked on two things from the owner: his
  review of the deck, and his SpaceEngine recapture of the zoom (decision 80, with its capture brief). Moved on 7 Dec:
  decision 80 and this line had been filed under "To lift into the engine".
- 7 Dec, the owner on the live deck (the web): the zoom's music plays well, but the clip hangs every few seconds at the
  start. Reproduced on the live deck (Chromium on the RTX 5080, d3d12), slide 1 for 6 s, then the press: unthrottled, no
  stall (12 dropped frames of 2400 in 40 s); at 20 Mbit/s three stalls in the first 12 s, at 12 Mbit/s four (up to 6.7 s
  each), smooth after ~20 s. At 12 Mbit/s with the other loads blocked: no stall in 40 s. The cause is not the clip (a
  steady 6.4–10.7 Mbit/s a second, no `recorded:` slaving since 3ad3bfc) but what loads beside it at the start: on the
  press all five music tracks (17.5 MB), the Cassini clip's prefetch (3.9 MB), the dense LHCb geometry (3.6 MB) and the
  later acts' pictures (≈5 MB), ≈31 MB against the zoom's first seconds. 30 s on slide 1 before the press at 12 Mbit/s:
  one 0.4 s stall at 18 s. The venue zip plays local files and is not affected. For Tools (through Home): load the
  soundtrack's other tracks, the next clip and later slides' data after the playing clip has its buffer.

- 7 Dec, the restructure the owner picked (decisions 81–92), not deployed: 36 slides, about 81.7 min by the notes (was
  41, 88.2). Act 1: the web's flight ends inside the generated web; Cassini; then one slide (5) where the web comes up
  from black and pours into the funnel on Starfire's first heard downbeat; the web without its bulge, crisper. Act 3:
  the detector straight into LHCb's people. Act 4: 4 TB/s; HLT1 and the buffer with HLT2 on one slide following our
  packet (30 → 1 MHz); 1 EB; 800 TB; 1964; how you know; the 2019 peaks; the pentaquark (the Dalitz plot cut). Act
  5: four inventions, each reached along its strand and seen square-on; all four from above. The Close: the globe of
  institutes, the camera down onto Europe, the road, the dive, the flag, the close, "Thank you", the credits on a
  black page. Lint 0/0, `pnpm talk check` ok (at most ~593k grains a slide); Playwright walks on local builds
  (numbers in the decisions). Not done here: slides 7's and 10's new clips (the lead wires them in), the plates (31
  on the release are the old numbering: re-record the whole deck), the venue zip. Commits 9d38478, d98d0a0, 8b4e578
  and the last one; undo any group from the commit before it.

- 8 Dec, PAUSED by the owner (through Home). State: 36 slides, 83.2 min; lint 0/0, `pnpm talk check` ok on
  v1.0.0-rc.8 (pinned in 6686fe2; the lock's 2705aa12 stage line restored from HEAD by hand); the two new clips
  re-cut after the visual review (e410d52) and published with `--only` (`act2_atoms_voyage.mp4`,
  `act3_way_in_vac.mp4`; the old assets stay). Not deployed: the live deck is still 20ed6dd (41 slides, rc.7).
  A throttled walk of a release-first build (20 Mbit/s, Chromium d3d12, 12 s a slide, 25 s a clip slide) was
  stopped at the pause on slide 31: no stall and 60 fps on slides 1-31 (one `waiting` of 0 ms on slide 21).
  Next steps, in order: (1) the walks again, each as its own command: 20 Mbit/s, 12 Mbit/s, and 12 Mbit/s with
  2.5 s presses through the clip slides (Home: rc.8 sets the next clip back to preload=metadata when a clip
  slide arrives with under 12 s buffered, which stalled a clip-heavy deck on fast presses; report what this
  deck does); the script was /tmp/mtdbg/walkall.mjs (not kept: CDP Network.emulateNetworkConditions, `waiting`
  events and frame times per slide); (2) `pnpm talk record mastertalk --plates` (the 31 plates on the release
  are the old numbering), publish them with `--only`; (3) `pnpm venue`, walk and upload the zip,
  `videos/venue.json`; (4) `pnpm talk ready mastertalk`; (5) push, then ask Home for main only after the owner
  has chosen. Open for the owner: rc.8 now or wait for rc.9 (the fast-press stall, a start-up buffer, the
  stage's data and later pictures at boot); whether CERN's atoms animation (slide 7) is graded from its
  mid-grey ground toward black, and its flash at 80-81 s limited (left as CERN's; a faint trace of the
  scale-bar fill can show at the bottom edge during that flash); the questions of decisions 81-101 (the globe
  hanging over the map, the inventions' leaning pictures, the web's brightness, the 1 EB slide's clock,
  slide 17's single click); his SpaceEngine Pillars capture (decision 80). Not re-reviewed after the second fix
  round: the clips' frames and slides 11, 12, 17, 19, 22, 23, 25, 31, 32 were checked by the agents that
  changed them, not by an independent pass.
- 21 Dec: toolkit pin v1.0.0-rc.8 → v1.0.0-rc.10 (f892b9a, after a merge of main; Home's go-ahead, the owner's pause
  on content stands). `pnpm talk ready` passed on f892b9a: lint 0/0, check, shots, pages (the headless walk, 36 slides,
  nothing failed), preflight, venue; plates ok with 5 warnings (the old-numbering plates above). rc.10 adds the
  presenter's sound line, the audience window's "Click once to enable sound" and two tones in Shift+C (Y/1/2/N);
  `stage:check` now names six registered types no slide uses (histogram, pairs, streams, ghost, quintet, spark).
  The open steps above (walks, plates, zip) are unchanged. Not deployed.
- 23 Dec, lane `talk/mastertalk-rc11` (worktree `mastertalk-rc11`, from talk/mastertalk da79784), for the owner's Mac
  sound check of rc.11: toolkit pin v1.0.0-rc.10 → v1.0.0-rc.11 (2cb515e; the lock keeps every `path: /packages/stage`).
  Lint 0/0, `pnpm talk check` ok, `pnpm venue` ok (preflight clean; zip 1 438 769 130 bytes, 133 files, not uploaded).
  A file:// walk in Chromium 1→31: no failed request but clip-preload aborts, only Google Fonts from the web; the
  presenter window drives the audience window, its line "No press in the audience window yet…", then
  "Music: wonder_out.m4a, 45 %" on slide 2. Not deployed, not merged; content unchanged.

## Arc

Acts 1 and 2 as one flow, slide by slide, with the clips, the music and its measured points: `notes/storyboard-v2.md` (4 Dec; `notes/act1.md` is the superseded 3 Dec plan); the six acts are in the design spec
(`docs/superpowers/specs/2026-12-03-mastertalk-seminar-design.md`). The 25-min pilot's timeline is in
`notes/storyboard.md` (12 stations).

## Figures

Act 1's numbers and fact ids are in the deck (slides 2–4) and `notes/storyboard-v2.md`. Every number on a slide, with its source. Search the facts bank first
(`pnpm talk facts search <words>`); cite its ids in the slide notes as
`<!-- facts: id1, id2 -->`.

| Value | Claim | Source (URL) | Accessed | Fact id | OK / CHECK |
| ----- | ----- | ------------ | -------- | ------- | ---------- |
| 25 ns · 2 500 · 160 000 000 000 | bunch spacing, bunches per beam, protons per bunch | home.cern LHC page | 2026-10 | cern-lhc-collisions, lhc-bunch-milky-way | OK |
| 5 · 30 000 000 per second | collisions per crossing; non-empty crossings | arXiv:2412.05041; Starterkit | 2026-10 | lhcb-trigger-5tbs-10gbs, lhcb-hlt1-30mhz | OK |
| 63 ns (clock) | light time to M5 at 18.8 m | arXiv:1005.2585 | 2026-10-18 | lhcb-muon-m5-18p8m | OK |
| 246 000 | Λb⁰ decays in the 2019 analysis | arXiv:1904.03947 | 2026-10-18 | lhcb-pentaquark-2019-yield | OK |
| 1 MHz | HLT1 output | arXiv:2408.03881 | 2026-10-18 | lhcb-run3-hlt1-1mhz-out | OK |
| 500 GPUs | HLT1 cards | arXiv:2606.14480 | 2026-10-18 | lhcb-hlt1-500-cards-89khz | OK |
| 80 hours | buffer capacity at 1 MHz (a capacity, not a wait) | arXiv:2305.10515 | 2026-10-18 | lhcb-buffer-80-hours | OK |
| 800 TB (open data, slide 21) | LHCb's whole Run 1 data, opened 20 Dec 2023: the official figure (others: 900 TB reconstructed, over 1 PB with everything) | lhcb-outreach.web.cern.ch, 2023/12/20 | 2026-12-04 | lhcb-run1-full-release-2023, lhcb-run1-volume-sources-differ | OK (decision 49) |
| 2019 bins licence | HEPData ins1728691 Table 3 (the data take's bins) | hepdata.net | | | CC0 credited (HEPData's terms, as the brief states; not re-read 4 Dec) |
| 4 TB/s · 30 PB · 10 GB/s · 1 EB · 170 sites | readout; buffer; to storage; CERN's stored data; WLCG sites | the facts' sources | 2026-10 / 12 | lhcb-run3-readout-4tbs, lhcb-trigger-5tbs-10gbs, cern-exabyte, cern-wlcg | OK |
| 5 quarks · 246 000 Λb⁰ · 7.3 σ · 1964 | Act 4's | PRL 122 (2019) 222001; Phys. Lett. 8 (1964) 214 | 2026-10 | lhcb-pentaquark-2019, lhcb-pentaquark-2019-yield, quark-model-1964-papers | OK |

## Talk-owned code

Files of this talk's own (setup/, styles/, vite.config.ts) and what each does.
A piece a second talk needs moves to the shared kit instead of being copied.

- `setup/grains.js`: `histogram`, copied from Užsikrauk karjerai (18 Oct)
  with a `focus` per step (blur 1 → 0: the open and the close, one object);
  its steps come from the kit's bus (`onStep`, `stepOf` from
  `slidev-addon-stage`). Move it to components/ after 26 Oct, so both talks
  share one copy.
- `setup/clock.js`, `setup/Clock.vue`: the running clock, one element outside
  the slides; `<Clock :keys="[[s, value], …]" unit="ns" />` or `<Clock off />`.
- `setup/Crossing.vue`: starts or continues the shared `lhc-collision` run
  without `<LhcOpening>`'s Lithuanian captions.
- `<StageSteps :set :clicks>` (the kit's, v0.9.0) sets each named form's step
  on slide enter and per click; it replaced this talk's `setup/Grains.vue` on
  20 Oct.
- `setup/route.js`: stations 5–11's forms, registered by
  `installRoute(registerBuilder)`, all in lhc-collision's frame
  (W(x, y, z) = [z·S, y·S·T, x·S·T], S 0.5 units/m, T 2.4 across the beam):
  `stream` (packets through two trigger gates, ours white), `grid` (store, 42
  sites, the thread to Vilnius), `spark` (the one dot); their steps from the
  kit's `stepper(name)`.
- The detector (station 4) is the kit's since v0.9.0 (20 Oct): `plugins:
  [lhcb]` in the deck's `stage:` block; `src: lhcb` (93 000 grains) and
  `parts: lhcb` in space.json, with this talk's `sweep`, `alpha` 0.32, `size`
  1.3 and `out`; its hits from `setLhcbTracks(trajectories(event).tracks.map(t
  => t.pts))` in setup/main.ts. The build fetches the geometry sha256-pinned
  from slidev-videos' geometry-lhcb release (cache ~/.cache/slidev-addon-stage;
  a failed fetch fails the build) and writes it to stage-data/ with its
  NOTICE (DD4hep GPL-3.0, Phoenix Apache-2.0); dev serves it from the cache;
  the last slide keeps the tiny credit. `parts: lhcb` is this talk's palette,
  white and light blue only, neighbours along the beam set apart, the
  trackers brightest and the magnet a frame: 0 velo #e6efff, 1 pipe #5b93ff,
  2 rich1 #7fa9ff, 3 ut #cfe2ff, 4 magnet #5b93ff at the lowest alpha, 5
  scifi #dce9ff, 6 rich2 #7fa9ff, 7 ecal #b8d2ff, 8 hcal #8fb6ff, 9 muon
  #cfe2ff (the collision's own muon tone); hits stay `hot` white.
- Inherited 26 Oct from Užsikrauk karjerai (its setup/, the newest copies; the
  toolkit takes them over in v0.11, so nothing is reworked here):
  `WebTakeover.vue` + `takeover.js` (the web still into grains, then a web round
  it: here 220 000 + 300 000 grains, under the ~600 000 a slide), `funnel.js`
  (registered as `funnel`, station `funnel` in space.json; `funnelSeq.span`, new
  here, shows it for that many slides after `funnelSeq.at`, the takeover's slide, and hides it again
  after, since the peak's slides look its way),
  `afterCover.js` (the CMB decode's latch; since B3 its slide comes from `funnelSeq.at` at run time), `AfterFlight.vue`,
  `Soundtrack.vue` + `soundLevel.js` (Innoday's player, Starfire's bed in
  public/audio, `+`/`-`), `slideHooks.js` (an onSlideEnter that does not re-run on
  a click), `view.js`. public/figures: `opener_last.jpg`, the CMB pictures.
  public/video-frames: Karjera's strips for the four clips.
- 27 Oct, more from Karjera on the kit's bus: `kgrains.js` is Karjera's
  setup/grains.js with its bus mapped onto the kit's (`setGrains` = `setStep`,
  `listen` = `onStep`, `tick` = `tickSteps`, …), so `<StageSteps>` drives every
  copied form; its histogram registers as `khistogram` (this talk's `histogram`
  keeps `focus`). From it: `path` and `map` (the Europe route, station
  `europe`), `khistogram` (the trial, station `trial`). `piles.js` (`floor`,
  `lineup`, station `store`, without Karjera's dataspace and sun), `Count.vue`,
  `FillClock.vue` (English units: `unit="day,days"`). Tokyo's `families` and
  `paper` stations are the kit's own builders, moved to y 300.
- `setup/offshoot.js` (27 Oct): spine A's inventions, Innoday's `strands` cut to
  one arc from a part to a product, named, step ≥ 1 shown; the picture is a
  StagePhoto place (`group="inventions"`, `places:` in the frontmatter).
- `setup/Crossing.vue` + `setup/slideNav.js` (27 Oct): `:lead` restarts the run
  `lead` engine-s in unless the deck stepped forward from the slide before.
- `styles/index.css`: `.nums` (numbers low left, white with light-blue
  words, staggered by `--d1…--d3`) and the clock; `.act-still` (3 Dec), a still that fills the
  slide (Act 1's first frame, the placeholder acts); `.act-frame` (3 Dec), a picture shown whole,
  centred on black at the slide's height, never cropped (Opportunity's last frame, deck slide 4), in
  `.act-frame-box` with `.act-frame-edge`: a 1 px light-blue hairline at 0.45 alpha drawn inside the
  picture's square, so its unfinished black band reads as part of it.
- `setup/AtClip.vue` (3 Dec; `:until` 4 Dec): `<AtClip :at="56" :until="61">…</AtClip>` shows what it holds while
  the slide's clip is between those seconds of its own time and fades it (0.6 s) after `until`, so slide 2's six
  numbers give way to each other in one place (`.nums.stack`); without `until` it keeps the number once shown.
  Read every frame, so a paused or moved clip keeps the right number; outside the live slide a number with
  `until` shows only with `still`.
- `setup/cosmos.js` (4 Dec): the `cosmos` builder, Karjera's `buildCosmos` / `makeCosmos` (takeover.js, 9ee4187)
  as a world object in station `web` (space.json, `grains: 280000`): the generated web round the zoom's last
  frame, coloured from the still, placed from its `pose`. Steps on the bus (`cosmos`): 0 hidden (1 s out), 1 in
  as the camera leaves the picture's viewpoint (slide 3), 2 whole, up from black over 1.5 s (slide 5; Act 2's
  morph source). `flareCosmos(k)` runs a flare out from the knot through the strands on the world clock. It hands
  its `ctx` to sfx.js.
- `setup/sfx.js` (4 Dec): the talk's effects on the stage's output (`ctx.audio()`; never an AudioContext of its
  own): `swell` (38 Hz and its octave over brown noise under 140 Hz), `settle` (92 → 36 Hz, 2 s) and `converge`
  (three tones into B minor); B2 plays the swell, B3 the other two.
- `setup/WebCues.vue` (4 Dec), on slide 3: the swell 0.45 s in, and `music.accent('wonder_out', 281.0, { call })`
  for the flare, cancelled on leaving; the call checks the slide and the music's clock (rc.5 fires a call at once
  when its track stops; rc.6 fixes that).
- Unregistered 4 Dec (in git, unused): `WebTakeover.vue`, `takeover.js`, `Soundtrack.vue`, `soundLevel.js`. The
  music is the engine's `<StageSoundtrack>` and the engine's master control owns `+` `-` `0`.
- Music files: `public/audio/wonder_out.m4a` (Act 1, `videos/music/wonder_out.py`), `starfire_act2.m4a` (Act 2,
  the bed from 81.834 s, `videos/music/starfire_act2.py`), `starfire_bed.m4a` (the hidden slides).
- `styles/index.css` (4 Dec): `.nums.stack` (numbers in one place), `.act-under` (a clip's frame 0 under its player).
- Un-parked funnel (B3, 4 Dec; parked 3 Dec): `funnelSeq.at` starts null (the funnel on no slide) and
  `<FunnelMorph>` sets it to the slide before its own, `span` 2; afterCover's latch flips on the slide before that
  (the Cassini clip), read from `funnelSeq.at` at run time (`armAfterCover(router, from)`, `checkAfterCover(n)`).
- `setup/funnel.js` (B3 adaptation of Karjera's 24 Oct copy): `funnelSeq.source` (the cosmos's points, driven in
  every mode through `uMorph` and `uHand`), `targetsPolar(rho, th, n)` (the cosmos's grains by distance from the knot
  and angle), `place()` split out of `targets()`, STEPS 0–5.4 / 4.4–7.0 / 5.2–7.6 / 7.0–9.0 s (the mesh on the third
  Starfire downbeat), `sync()` keyed on the hash and `at`, an empty draw range while hidden.
- `setup/cosmos.js` (B3): the morph in the grains' shader (Karjera's takeover.js VERT, its disk check and
  `diskCheck`), `prepareCosmosMorph()` (200 000 fly, `MOVERS`: the nearest the knot until 4 Dec, since then those in view from slide 5's pose first), `uHand`.
- `setup/FunnelMorph.vue` (B3): on slide 6, the morph on the next heard downbeat of `starfire_act2` (`music.accent`),
  the settle and its slot (the number) three bars later; whole on any other arrival; `window.__mtMorph`,
  `window.__mtFunnel` for the walk. `:span` 3 in the dive's take deck.
- Visual fixes (4 Dec): `<FunnelMorph>` lets slide 6's camera clock run on the morph's start (`release()`,
  `window.__stage.space.setRate(1, { camera: 1 })`; any other arrival at once, a guard after `maxWait` + 1 s);
  `funnel.js` reads `inside` (its grains' light inside the tube); `styles/index.css` `.nums.soft` (numbers with a close
  shadow, no ground).
- `setup/DownbeatCue.vue` (B3): on slide 9, steps, a sound (`converge`) and its slot on the first heard downbeat at
  least `after` s in. `setup/bars.js`: a bars file's downbeats and `nextDownbeat()`.
- `videos/clips/dive_atoms.sh`, `dive_take.py`, `dive_key.py`, `riser.py`, `lowbang.py` (B3), `dive_bar.py` (4 Dec, the scale bar
  filled from the ground round it, one mask from the source): slide 8's clip
  (manifest `act2_dive_atoms_clean2.mp4` since the visual fixes, `act2_dive_atoms_clean.mp4` in the fix round; the take deck, the key to black, the sound). `space.json`: the named pose
  `proton`; the baryon's colours follow the clip's quarks, `delay` 0.2.
- Pictures in templates are written `src="/figures/…"` (4 Dec). Before rc.4 the venue build pointed
  root-absolute `/figures` paths above the zip folder and the slide went black over file://, so the
  talk wrote `:src="'figures/…'"`; rc.4 fixed `src`, rc.5 CSS `url(/…)`, and the workaround is gone.
- Slide-number literals (each must be re-derived whenever slides are inserted): none left in setup/ (B3, 4 Dec):
  `funnelSeq.at` comes from `<FunnelMorph>`'s own slide and afterCover's latch from `funnelSeq.at`. Left: the plate
  names `NN-plate.mp4` on the release, still the 3 Dec order's (01, 04, 11–17: re-record after the rc.6 pin with
  `pnpm talk record mastertalk --plates`, publish with `--only`); the dive's take deck (`videos/clips/dive_take.py`)
  records its own slide 4 and finds deck slide 7's last key by its time (`- [30, …`). The slides' `steps:` and paths
  are per slide, no numbers.
  Act 3 (4 Dec) adds none: `<CrossingCue>` acts on its own slide (`$page`), the globe and the detector on step names. The
  plates' `NN` now name slides 11–17 differently again (11 the way in, 12–15 the world, 16 the reel, 17 the credits): the
  one plate pass at the end of the deck re-records them; until then `11-plate.mp4` … `17-plate.mp4` on the release are
  stale for these slides.
  Act 4 (4 Dec) adds none in setup/: `<ClipCue>`, `<HeartCue>` and `<FillTicks>` act on their own slide; the walk's
  numbers (17–28) are in /tmp only. The notes say "slide 24" (the 2019 peaks) in slide 22's and 25's comments; the
  plates `NN-plate.mp4` for 17–28 do not exist yet (one plate pass at the end of the deck), and `17-plate.mp4` on the
  release is the old credits'.
  Act 5 and the Close (4 Dec) add none in setup/: the offshoots, the ring, the drone and BlackDip act on step names and their
  own slide. The notes say "slides 29–34" in slide 35's comment. The deck now runs 1–41 (28–35 Act 5, 36–40 the Close, 41
  the credits); the plates for 28–41 do not exist (one plate pass at the end of the deck), and `28-plate.mp4` on the release
  (if any) is not this order's. The close's take records Karjera's slide 16 (its own numbering, in the manifest's notes).
- `package.json`: both addons pinned v1.0.0-rc.7 (4 Dec, Act 3; the lock's 2705aa12 block kept as main has it, `path: /packages/stage`; the frozen install clean); before it v1.0.0-rc.6 (4 Dec, the B3 fix round; the lock's 2705aa12 blocks kept as main has them, `path: /packages/stage`; the frozen install clean); `stage:check --types funnel,triplet,cosmos` since the B3
  fix (4 Dec): only what slides 1–11 build. Since Act 3 (4 Dec) the full list and `collab-globe`.
- Act 3 (4 Dec): `setup/CrossingCue.vue` (slide 13): the bunches cross on a heard downbeat of `wonder_act3` (music.accent on
  the audio clock: the release 1.5 s before, bullet time on it, the burst 3.5 s on, rate 1 at 7 s, the bed's duck), the
  run's phase set from `setup/Crossing.vue`'s uniforms (`uTc`, `uStart`), the world and camera released through
  `window.__stage.space.setRate`; `window.__mtCross` keeps the downbeat and the music's clock at the `cross` event.
  `setup/globe.js`: Innoday's `collab-globe` (df30e62) without its photo, on the kit's steps (`stepper`), with `delay` and
  `spacing`; data `public/data/globe.json` (Innoday's: Natural Earth, the Greybook's institutes, Vilnius marked).
  `public/figures/person_grains.png` (Innoday's 1.83 m figure, drawn as the kit's `emblem` of `det`).
  `videos/clips/way_in.sh` (act3_way_in.mp4) and `videos/music/wonder_act3.py` (`public/audio/wonder_act3.m4a` and its
  `.bars.json`). space.json: the station `opening` back (the collision `crossing` and the detector `det` at scale 1.2,
  stretch 1, `src: lhcb-dense`; Innoday's `supports` `cradles`, `floor` `cavern` and `emblem` `person`, all `of: det`), the
  station `globe` (pos [10, −336, 0]) and the pose `lhcb` (the whole detector: Act 4's first pose, the reel's and the
  credits'). `plugins: [lhcb]` in the deck's `stage:` block again. The kit's `floor` (the plugin's) and this talk's `floor`
  (setup/piles.js, the hidden store slides) share a type name: whichever registers last wins; the store station is still in
  notes/space.later.json, so nothing uses piles' `floor` now (check when Act 4 brings the store back).
- `public/data/space.json` held only `web`, `funnel` and `families` (and the pose `proton`), `hero: web`, from the
  B3 fix (4 Dec) to Act 3 (which brought `opening` back and added `globe` and the pose `lhcb`): the other eight stations (`peak`, `opening`, `stream`, `grid`, `trial`, `europe`, `store`, `paper`)
  and the pose `whole` are in `notes/space.later.json`, unchanged, its header naming which hidden slides and acts need
  each; `hero` was `peak`. `plugins: [lhcb]` left the deck's `stage:` block with them (no geometry fetch at build);
  `setLhcbTracks` in main.ts stays. Act 3 merges them back, with the plugin and the types above. The hidden slides
  build without them (stage:check skips hidden slides).
- Act 4 (4 Dec), copied with a provenance header each (all from talks/2026_11_18_Tokyo/setup/ at 238c22d, identical in
  talks/2026_12_02_Licejus/setup/, unless named): `setup/pentaquarkcc.js` (`pentaquark-cc`, the bus and drawing from
  kgrains.js, no tick of its own), `setup/interiors.js` (`interior`, with a step by `name`: 0 hidden, ≥ 1 shown, 1.5 s
  fades), `setup/Dalitz3D.vue` (axes named GeV²; `public/data/dalitz-2019.json`, `public/figures/dalitz_end.jpg`),
  `setup/ClipLoop.vue`, `setup/EndDrift.vue`, `setup/AtClipEnd.vue`; `styles/index.css` `.spec-axis`, `.spec-names`
  (Tokyo's) and `.our-dot` (the collision's dot over the take's end, 4437.5 MeV at x 509.2, y 76 in slide units). The
  talk's own: `setup/ClipCue.vue` (a clip's baked hit on a heard downbeat: the clip held on frame 0, played at the
  downbeat minus the hit by music.accent; `window.__mtClip`), `setup/HeartCue.vue` (four heartbeats on the bed's beats,
  a duck; `window.__mtHeart`), `setup/FillTicks.vue` (a tick per landed grain of a `khistogram`, from Karjera's DataSfx;
  not `LandingTicks`, which Slidev's icon resolver reads as `la:nding-ticks`), `setup/sfx.js` `heartbeat()` (Tokyo's
  heartbeat.js, one a call) and `tick()` (Karjera's DataSfx click), both on `ctx.audio()`; `setup/kgrains.js`
  `material(…, { crisp })` (Tokyo's); `setup/piles.js` registers `store-floor`. `videos/music/starfire_act4.py`
  (`public/audio/starfire_bed_b.m4a` and its bars). Clips `data2019e.mp4` and `data_loopb.mp4`: Licėjus' release assets,
  copied into the raw bank and published here with `--only`. space.json: `stream`, `grid`, `store`, `trial`, `paper`
  back from notes/space.later.json (moved, decision 48) and the new `answer`; the pose `pq` (the pentaquark close up; a pose named as its station, `answer`, resolved to the station).
- Act 5 and the Close (4 Dec): `setup/offshoot.js` (spine A's strand) takes `photo2` (a second picture at one end: PET and
  Timepix), `photo.step` (the pictures show from that step: the strands on at 1, each picture at 2) and rings `glint()` as a
  picture arrives; its `ring-grains` builder is Act 5's LHC (a stepped cut-down `collider`: the engine's has no step and would
  light its grains on every slide). `setup/sfx.js` `glint()` and `drone()` / `droneOff()` (Innoday's Drone.vue voice on
  `ctx.audio()`, held across consecutive slides; `window.__mtDrone`, `window.__mtGlints` for the walk); `setup/Drone.vue`
  (provenance header: Innoday's); `setup/BlackDip.vue` (a fade through black on arrival, the camera's path cutting under it,
  for a change of place inside the world). space.json: the station `gave` ([500, −412, 0]: `ring-grains` `lhcring`, six
  offshoots `gweb` … `gcold` round it 60° apart), the poses `at-web` … `at-cold`, and `europe` back from
  notes/space.later.json unchanged; the hidden prototypes' `timepix` offshoot at `opening` removed. Photos copied from
  Innoday's public/figures (downscaled to 1600 px): `hero_next`, `hero_stumpe`, `hero_hadron`, `hero_pet`, `white_rabbit`,
  `hero_cold` (`hero_artemis` was here). Clips: `lis_flag_50.mp4` (Karjera's, from the repo raw bank), `mt_close.mp4`,
  `mt_close_thanks.mp4`, `mt_close_loop.mp4` (recorded here: the manifest's notes), published with `--only`.
- The 7 Dec restructure (decisions 81–92): `setup/ClickPose.vue` (`<ClickPose :at pose :flight>`: from a click on, the
  camera flies to a named pose through `space.setPose` with the slide's own `space`; the engine's `stops` hide the
  layout), `setup/Clock.vue` `click` (a clock set from a click on), `setup/route.js` `buffer.slow`/`hold` (the packets
  HLT1 kept wait in the buffer), `setup/offshoot.js` `photo.pitch` (a picture leaning back), `setup/FunnelMorph.vue`
  (waits up to 2 s for the music's clock; targets under Cassini only), `setup/funnel.js` (smooth `inside` ramps, 24 px
  cap, smaller galaxy cores), `setup/cosmos.js` (an ordinary hub, crisper grains), `styles/index.css` (the credits'
  black page). `setup/Dalitz3D.vue` is unregistered. Space: named poses `hlt1`, `hlt2`, `at-web` … `at-pet` (no
  `at-wr`, `at-cold`); stations `globe` [1200, 18, −8], `paper` x 260, `trial` x 310.
- The bake and the hero shots' Blender scene are the kit's
  `tools/lhcb/bake_grains.py` and `tools/lhcb/build_scene.py` (slidev-videos
  v0.9.0): this talk's `hero/` copies until 20 Oct, lifted unchanged but for a
  budget multiplier `k` on the bake; run headless in Blender 4.5
  (~/talks/.cache/blender), shots `crossing` and `side`, the event's tracks
  grown to `--t` ns by light time. The .glb stays outside git
  (~/talks/.cache/opendata/mastertalk-geometry/), renders in
  ~/talks/.cache/mastertalk-hero/. Blender 4.5's glTF importer leaves every
  collection but one excluded; the script re-includes them all after the
  import. Coordinates: Blender (X, Y, Z) mm = LHCb (x, −z, y).

## Decisions

The owner's decisions, dated, newest last.

- 2026-10-18: name MasterTalk; the pitch "one collision, one shot"; no audience
  participation in a keynote.
- 2026-10-18: the running clock (mt-clock) goes on screen (owner: "Clock on
  screen").
- 2026-10-18: the event is "something like Innoday": a business and policy
  audience; 25 min and a 16:9 projector assumed from Innoday.
- 2026-10-18: storyboard draft 2 approved; English (owner: "Approved, English").
- 2026-10-18: the collision is an anti-Λb⁰ → J/ψ p̄ K⁺ candidate from the 2012
  DIMUON stream (record 28040, CC0), chosen by our own selection; station 3
  shows its 65 particles in place of "5 collisions" (it has one collision).
  Undo: setup/data/event-lb.json and the `event` in setup/main.ts.
- 2026-10-18: hero shots in the look of CERN's B⁰ → K*μμ film (the owner:
  "geant rendering as in that lhcb thanks video", "Might have been geant +
  blender"): Phoenix's LHCb.glb (DD4hep, GPL-3.0 + Apache-2.0) → Blender
  Cycles on CPU. Proposed, not started; renders after 26 Oct.
- 2026-10-19: go-ahead for the Blender hero shots; "numbers are ok" (owner).
  Test stills now (short drafts through `pnpm talk render`); the full shots'
  renders after 26 Oct with the Scheduler's slot. Blender 4.5.14 LTS lives in
  ~/talks/.cache/blender (outside the toolkit); the scene is `hero/build_scene.py`.
- 2026-10-19: "the one for the future": no deadline, to be reworked many
  times; the whole story goes into the deck now, rough, rather than station by
  station (owner: "I just see 4 slides now, the second slide is dark, need the
  full story"). All 12 stations drafted the same day; the dive now ends on a
  white dot (our collision) in its bin instead of fading to black early.
- 2026-10-20: this talk, and every incarnation of it, is the showcase: it
  "should present CERN and LHCb in a very cool way, gaining inspiration and
  lifting off of all of the other talks in storytelling, visuals, effects,
  impact" (owner). When a move works in another talk, consider bringing it
  here; the house rules still hold.

- 2026-10-26, provisional (Scheduler, 27 Oct night), owner to confirm:
  `duration: 40min`, the master's length (`notes/master.md`); the Brief's 25,
  15 and 7 min are venue cuts. Undo: the headmatter's `duration`.
- 2026-10-26 (provisional, for the owner): the order cover → prologue → dive
  → way in → beam pipe, so the dive answers the cover and the way in answers
  the dive. Holds under any answer to the spine question. Undo: move slides
  2–4 and 6–8.
- 2026-10-26: the three talk-owned cuts (zoom, tunnel, dipole) are Karjera's
  encodes published unchanged on this talk's release (`generated`, no raw
  here), until the library takes them (v0.11).
- 2026-10-27, provisional (Scheduler, 27 Oct night), owner to confirm: the
  spine is **A** (`notes/master.md`): one collision is the thread, "one shot"
  the camera's rule (it always follows something; joins in dust or black), the
  inventions hang off the stations whose problems forced them. B (strict one
  shot, no clips) and C (two halves) stay described there.
- 2026-10-27, provisional (Scheduler, 27 Oct night), owner to confirm: the
  words left past a unit cut to a number and its unit (root rule). Slide 11
  "11 000 km of fibre" → "11 000 km"; slide 12 "3 % of the internet" → "3 %";
  slide 14 "1 in 500 bytes kept" → "1/500 bytes". Undo: the old spans.
- 2026-10-27 (Scheduler): the dipole clip keeps CERN's burned-in labels; the
  close is planned (an English take of Karjera's live close, muted, Soundtrack's
  drop slaving it to Starfire) but not recorded until v0.11's recorded mode.
- 2026-10-27 (Scheduler: "a slide must set up its own state when entered
  directly or out of order"): `<Crossing :lead>` restarts the collision `lead`
  engine-s in unless the deck stepped forward from the slide before (slide 10
  was black opened directly); `setup/slideNav.js` keeps the slide the deck came
  from.
- 2026-12-02 (owner): a ~1.5 h seminar, from the zoom out to the edge of the
  universe (full length), then CERN, particle physics and its knowledge
  transfer; MasterTalk is the test bench for the engine.
- 2026-12-03: the 26-27 Oct provisional entries above, the spine and the length
  (40 min), are superseded by the 3 Dec design: 90 minutes, the spine below.
  They stay as history.
- 2026-12-03 (owner): audience general public, English; success is "mind
  blown"; no date, maybe the Vilnius Lyceum in weeks or early 2027; built act
  by act (approach C), the owner reacting after each act.
- 2026-12-03 (Home session's call, 3 Dec; the owner can overrule): the spine
  follows the owner's order (out, then CERN, particle physics, knowledge
  transfer); "one collision" becomes the thread inside Acts 3-4 (beam pipe,
  detector, trigger, data centre, the dot in the 2019 peak); the pilot's
  stations 2-10 fold in there, stations 0-1 give way to Act 1; "the camera
  always follows something" stays as a camera rule.
- 2026-12-03 (Home session's call, 3 Dec; the owner can overrule): Act 1's
  zoom is the owner's SpaceEngine edit from FTMC in Saulėtekis to the cosmic
  web (4 min 27 s, 1080p); FTMC is the master's building, a venue cut may swap
  in its own. Stops (Mars, Saturn and Cassini, the galaxy) are real footage:
  NASA/ESA imagery for Mars, `cassini_grand_finale.mp4`, `webb_reel.mp4`; the
  engine's scale axis is glue and the grains takeover only, never in place of
  real imagery. No new SpaceEngine render.
- 2026-12-03 (Home session's call, 3 Dec; the owner can overrule): review
  builds. Each act is deployed on Pages at 1920x1080 with sound, recorded
  plates and the Shift+C check; "act done" = deployed (green run + 200), shots
  reviewed, the owner's reaction recorded here.
- 2026-12-03 (Home session's call, 3 Dec; the owner can overrule): engine
  timing. The Tools session follows the act order; an act that needs an engine
  piece waits for its rc, no talk-owned copies. Act 1 needs nothing beyond
  rc.1 except the grains takeover, which becomes the first element
  (`takeover`).
- 2026-12-03 (Home session's call, 3 Dec; the owner can overrule): new
  on-screen numbers are researched with sources into `research/facts.jsonl`;
  the owner's earlier tracks are reused, a new track needs its licence checked
  first; no words baked into recordings except the finale's closing word,
  recorded per language, and on-screen words stay HTML so a Lithuanian cut
  swaps them.
- 2026-12-03 (owner, in chat): the Mars stop gets Opportunity: "Also opportunity 'my battery is
  low and it's getting dark'". Deck slide 4, after the Curiosity clip: the rover's last Pancam frame
  (PIA22929, sol 5111, 10 June 2018) whole on black, and "45 km" (its total distance); the owner
  says the line himself, nothing on screen but the number. Provenance: the line is journalist Jacob
  Margolis's interpretation (a tweet of 12 Feb 2019, of what two of the rover team told him), not
  words the rover sent; its last data that day were a noisy, incomplete image, tau 10.5 and
  21 watt-hours (`opportunity-battery-low-line-is-margolis-interpretation`,
  `opportunity-tau-10-5-energy-21-wh-2018-06-10`). Every later slide moved down by one, to a higher number; Act 1 is deck
  slides 1–11. Undo: delete deck slide 4, then `pnpm talk record mastertalk --plates`.

- 2026-12-04, storyboard v2 (`notes/storyboard-v2.md` (c); the Home session's calls on the owner's 4 Dec
  words, "a flowing seamless talk", built in B2; the owner can overrule each), with their undos:
  1. Cassini goes after the web flight (slide 4); Act 2 opens back on the web (slide 5) and morphs it into the
     funnel there. Undo: move slide 4 after Act 2 or delete it; slide 5 merges into 6.
  2. The zoom is one new cut from the raw (`act1_zoom_out.mp4`, 4:13.45). Undo: the five `act1_zoom_*` cuts are
     on the release; restore their slides from git (3 Dec).
  3. Mars, Opportunity and Webb leave the deck (this supersedes the 3 Dec Opportunity slide). Undo: restore the
     3 Dec slides from git; facts and assets are in place (the web copies moved to
     ~/.local/share/outreach_talks/archive/mastertalk-act1-3dec-web/, `videos:pull` fetches them again).
  4. The web's depth is the talk-owned `cosmos` builder round the engine's `<StageTakeover look="world">`.
     Undo: the hidden 26 Oct `<WebTakeover>` slide from git (WebTakeover.vue registered again), Cassini moved
     after Act 2.
  5. 300 000 takeover grains + 280 000 cosmos on slide 3 (size 2.84, gain 0.5, tuned against rc.5's 500 000).
     Undo: `:n`, `:size`, `:gain` on slide 3.
  6. „Age of Wonder“ for Act 1, the Starfire bed for Act 2 (from bed 81.834 s, `starfire_act2.m4a`, so the
     morph lands on heard downbeats). Undo: the `src` on slides 2, 3 and 5.
  7. No dust, no push anywhere; `videos.transition: fade`; no page cross-fade on the joins (`transition: none`
     in the headmatter, `fade` on slides 3, 4, 5 and the credits). Undo: the headmatter.
  8. Act 2's dive into atoms is a recorded clip with the dissolve inside it (B3). Undo: slide 8 back to
     `atoms_fast.mp4` with a fade.
  9. Act 2's quarks stand in the world (`triplet`); Tokyo's `QuarkRecipes` waits for Act 4 (B3). Undo: a
     `<QuarkRecipes nopenta>` slide from Licėjus.
  10. Vilnius's part moves from Act 4 to the close. Undo: move C.1–C.2 into Act 4.
  11. The zoom waits for the press at its end (house rule: no advance-on-end). Undo: `advance-on-end` on slide 2
      if the owner asks for it by name.
  12. The engine's music player only: `Soundtrack.vue`, `soundLevel.js` and `installSoundKeys()` unregistered,
      the engine's master `+` `-` `0`. Undo: the files are in git; register them again in setup/main.ts.
- 2026-12-04, B3 (the builder's calls on storyboard v2 for Act 2; the owner can overrule each), with their undos:
  13. Slide 6's camera holds to 7 s, not 12, and reaches the side view at 14 s, not 16: end-on from the web's pose
      the funnel is about 210 px wide and the mesh landed unseen. Undo: the keys on slide 6 (12 / 16 / 24 s).
  14. The dive clip is 37.8 s, not ≈45: the take 8.4 s, the animation from its carbon atom (70.0 s) to 116.5 s at
      1.5×. Undo: an earlier start in `dive_atoms.sh` (66 s: the molecules), or 1.25×.
  15. The animation's grey ground and scale bar fade to black over clip 27.8–31.8 s (`dive_key.py`), so slide 9's
      grains stand on the world's black. Since the fix round the clip is cut from CERN's version without labels
      (OPEN-VIDEO-2018-007-003, `act2_dive_atoms_clean.mp4`): no "Proton 1fm" beside our 0.84 fm. Undo: drop the key
      from the atoms step; `ATOMS=` the library's labelled atoms.mp4 for the labels.
  16. The atoms animation is CERN's, so no credit line (house rule), though the brief listed one. Undo: a line on
      the credits slide.
  17. Slide 9's picture lies in the triplet's plane (`near` 7.2, `far` 8.2, `turned: cloud`): in the default depth
      the pull-back showed six quarks. Undo: drop the three props.
  18. The baryon's quark colours follow the clip's (top green, lower left blue, lower right red). Undo: the
      `colors` on `baryon` in space.json.
  19. 0.84 fm appears at 30 s of the clip (as the labels fade), 0.1 nm at 8.4–13.4 s. Undo: the `AtClip`s on slide 8.
  20. The credits stand at slide 10's last pose (the recipes resting behind at dim 0.7), not the web's. Undo: the
      credits' `space`.
- 2026-12-04, B3 fix round 1 (the coordinator's rulings), with their undos:
  21. space.json builds only the stations slides 1–11 use; the pilot's eight others wait in `notes/space.later.json`
      with `plugins: [lhcb]` and the full stage:check types. Undo: merge the file's `stations` and `poses` back,
      `hero: peak`, the plugin and the types.
  22. A slide of Act 1's web and Act 2 (3, 5–10) starts its own track from the top on a back arrival with nothing
      playing (`<StageSoundtrack … resync tail="…same file…">`, the engine's "opened here with nothing playing,
      `tail`"): back from the credits the bed returns. Undo: drop `resync tail=` on those slides.
  23. Slide 3 is rc.6's `look="seamless"` (invisible switch, then the bright cloud; the border frays turned). Its path
      holds the pose 0–3 s in place of B2's `cameraRate [[0,0],[4,0],[6,1]]`, every later key 3 s later (11, 18, 25,
      32, 39, 49, 63, 93 s). Undo: `look="world"`, the old keys and the cameraRate.
  24. The ambient dust at `density: 0.1` (12 544 grains, not 123 904): every slide of Acts 1–2 has `ambient: 0`, so
      none of it shows, and slide 3's takeover and cosmos (580 000) fit under 600 000 with it. The coordinator's
      options were a thinner cosmos, lighter dust or a lower takeover n; the dust costs no picture. Undo: drop
      `density` (Act 3, whose stations show the dust, puts it back).
  25. The funnel object is named `funnel` and slides 6 and 8 declare `steps: { funnel: 1 }` / `{ funnel: 0 }`: funnel.js
      reads no step (FunnelMorph drives it), the steps mirror it so the check counts its 212 982 grains on 6–7 only.
      Undo: drop the two `steps` and the object's `grains` and `name`.

- 2026-12-04, visual fixes (the coordinator's brief on the visual review and the owner's preview notes; the owner can
  overrule each), with their undos:
  26. Slide 2's `<StageSoundtrack>` is `start`, not `:clip-at="0"` (the music begins on the press's arrival; `space.recorded`
      keeps the clip on its time). Undo: `:clip-at="0"`.
  27. The generated web is uniform: no richness falloff from the knot, no thinned cone, nodes on a jittered 24-unit
      lattice with masses 1–4; slide 6's morph takes the grains in view from slide 5's pose first. Undo: `buildCosmos`
      and `prepareCosmosMorph` in setup/cosmos.js from b28a62e^.
  28. Slide 3's takeover `:gain="0.3" :near="12" :far="90"` (was gain 0.5, depth 14–46); the flare 1 + 0.6 fl, size
      1 + 0.15 fl, front 40 units/s (was 0.9, 0.2, 80). Undo: the props; the three numbers in cosmos.js's shader.
  29. Slide 3's number shows 1–12 s (`<AtClip :at="-2" :until="9" still>`), not through the flight. Undo: the plain `<p>`
      with `--d1: 1s`.
  30. Slide 6's camera waits at its first key for the morph (`cameraRate`) and `<FunnelMorph>` lets it run on the
      morph's start through `window.__stage.space.setRate`; keys M+3.5 / 6 / 9 / 14 s to the side. Undo: drop the
      `cameraRate` and `release()` calls; the keys 2 / 7 / 14 / 22 s.
  31. The funnel's `inside` 0.65 dims its grains while the camera is inside the tube, more than 11 units from the CMB
      disk (slide 7). Undo: drop `inside` from space.json.
  32. Slide 8 plays `act2_dive_atoms_clean2.mp4` (the scale bar filled, `dive_bar.py`); its numbers on `.nums.soft`,
      not `.scrim`. Undo: `act2_dive_atoms_clean.mp4` (on the release, entry in 52a9aca) and the class.
  33. Slide 10 at dist 8 → 8.6 (was 10 → 11), the credits at its last pose; the triplets 2 400 grains a quark, gluons
      1 600 / 1 500 (was 600, 420 / 380). Undo: the keys, the credits' `space`, the four numbers in space.json.

- 2026-12-04, Act 3 (the builder's calls under the AFK protocol, "Just push to completion of a presentable version, we will
  then iterate" (owner, 4 Dec); the owner can overrule each), with alternatives and undos:
  34. (The coordinator's ruling on the owner's preview: the zoom hung again and again from its first seconds.) Slide 2 has no
      `space.recorded`: the clip runs free of the music, both started by the same press. Measured on a Pages-base build, cold
      cache: 20 ms (0.34 s for a press 0.8 s after load) from the music to the clip's first frame, no waiting or seeking in
      60 s. Alternative not needed: warming the clip on slide 1 (the player's look-ahead preloads it already). Undo: `recorded:
      { kind: clip, music: wonder_out, at: 0 }` back in slide 2's `space`.
  35. Slide 11 is one clip, `act3_way_in.mp4` (33.2 s, not ≈40): the overview whole (11.2 s), 12 s of the tunnel, the dipole's
      10.8 s and 2 s into the bore; CERN's burned-in names on the ring (CERN, LHC, the four experiments) are kept, as the 27 Oct
      ruling kept the dipole's labels. Alternatives: cut the overview at 7 s, before its labels (no ring, so no "27 km"
      picture); a longer tunnel. Undo: the three hidden way-in slides from git (a1a5e20).
  36. Act 3's music is a cut made here, `wonder_act3.m4a` (videos/music/wonder_act3.py: „Age of Wonder“ from the piece's 52.8 s,
      then its 105.3–210.6 s middle looped on whole bars, ridden to one loudness, −16 LUFS, 22.9 min), not Tokyo's
      `wonder_bed.m4a` byte for byte: Tokyo's starts at the piece's opening, which Act 1 plays. Its downbeats are read from the
      master (the bar's phase 2.183 s; the strongest beat 34.1 against 28.7–29.9). Alternatives: Tokyo's file from its 99.6 s;
      Starfire. Undo: the `src` on slides 11–16.
  37. The collision and the detector stand in LHCb's true proportions (`scale: 1.2, stretch: 1`, as Innoday's and Karjera's
      closes), not the pilot's 0.5 and 2.4: a person for scale means nothing beside a detector stretched 2.4× across the beam.
      The crossing's look changes with it (tracks along the beam 2.4× longer, the fan narrower). Alternative: a stretched
      crossing (12–13) and a second, true-scale detector elsewhere (a flight between them). Undo: drop `scale` and `stretch`
      from `crossing` and `det` in space.json (the hidden Act 4 slides' poses were set in the stretched frame).
  38. The detector is `lhcb-dense` (446 400 grains, Innoday's), with Innoday's cradles (18 000), a lighter floor (24 000, was
      44 000) and its 1.83 m person (9 000): slide 14 lights 592 568 grains with the collision (82 624) and the dust. Alternative:
      `src: lhcb` (93 000) with room for more floor. Undo: `src`, the floor's `grains` and `area` in space.json.
  39. The crossing lands on a downbeat by holding slide 13's world and camera (`rate: 0`, `cameraRate: 0`) and letting them go
      from `setup/CrossingCue.vue` on `music.accent` calls: the run-in at R/1.5 (R the world-seconds left, about 0.27, so the
      bunches do not jump) 1.5 s before the downbeat, bullet time on it, the burst 3.5 s on, rate 1 at 7 s; the bed ducks to
      0.16 a bar before and returns at 3.5 s. Alternative: start the slide's own rate keys on the accent (they count from the
      slide's opening, so they would have to be rewritten as calls anyway). Undo: the pilot's slide (rate keys, `<Crossing
      :lead="3.05">`, the clock's keys) from git (a1a5e20).
  40. The globe is Innoday's `collab-globe` (setup/globe.js), not Tokyo's (its tour, strand and pentaquark are not needed): no
      photo, on the kit's steps, forming 5.5 s after the slide opens as the camera arrives from the detector (up, looking down
      on it, then on to the globe 60 units above), turning 0.3°/s, Europe at the middle (`lon` 22). Alternative logged by the
      brief: a camera move up the shaft instead. Undo: delete slide 15 and the `globe` station.
  41. LHCb's people (slide 16) is `lhcb.mp4` muted (Karjera's 39 s cut), not the `lhcb_thanks` reel: that reel is
      WorldOfParticles' (talks/2026_09_10_WorldOfParticles/videos/manifest.toml, 2:28 with audio, raw on gdrive), its music's
      terms are not stated and it ends on the word "Thanks", a close, not a mid-talk beat. Undo: `src` on slide 16 once its
      terms are known.
  42. The credits page stands at the whole detector (`at: lhcb`, dim 0.7), where slide 16's reel leaves the world, not at the
      two recipes (decision 20). Act 3's lines added: the geometry (GPL-3.0, Apache-2.0), Natural Earth and the Greybook, the
      2012 event (CC0). Undo: the credits' `space` and the three lines.
  43. The ambient dust stays at `density: 0.1` (decision 24): no Act 3 slide shows the ambient world (`ambient: 0`), so putting it
      back to 1 would cost 111 360 grains for nothing. Undo: drop `density`.
  44. `steps: { crossing: 0 }` in the headmatter and `crossing: 1` on slide 12, for stage:check's count only (as decision 25's
      funnel): the collision listens to its own bus and draws nothing until slide 12 starts it. Undo: drop both and the object's
      `grains`.
  45. The hidden pilot slides that Act 3 now shows (the way in ×3, the beam pipe, the crossing, the detector, LHCb's people)
      left the hidden block: they are deck slides 11–16. The other hidden slides (Acts 4, 5, the close) stay after the credits.
      Undo: git (a1a5e20).
  46. Slide 11 starts its bed with `:clip-at="0"`, not `start`: `start` begins a track only with nothing playing, so in the first
      walk Act 2's Starfire went on under all of Act 3; with clip-at 0 the entry fades Starfire out (1.2 s) and starts
      `wonder_act3` inside the press. Undo: `start`, with a slide of no music between the acts.
- 2026-12-04, Act 4 (the builder's calls under the AFK protocol, "Just push to completion of a presentable version, we will
  then iterate" (owner, 4 Dec); the owner can overrule each), with alternatives and undos:
  47. Act 4's music is `starfire_bed_b.m4a` (videos/music/starfire_act4.py): the Starfire bed from its downbeat 78 (bed
      234.860 s, where the walk's first AGAIN part begins: the piece's quiet opening material) to downbeat 300 (bed 900.970 s,
      the next AGAIN start, the same music), three times over, 33.3 min, the bed's own gain. Act 2 opens on a SECOND part's
      breakdown, so Act 4's opening does not repeat it; the piece's crescendo, 1:37 arrival and first climax are not in the
      bed, so the close keeps them. Heard downbeats: 81.0–222.0 s, 303.0–444.1 s, 525.1–666.1 s of each 666.1 s copy.
      Alternatives: from a later SECOND part (bed 525.9 s, the breakdown Act 2 opens on); `wonder_act3.m4a` on. Undo: the
      `src` on slides 17–27.
  48. The stations Act 4 brings back from notes/space.later.json move: `stream` and `grid` 9 units downstream (x 49 and 127),
      out of the detector now in true proportions (decision 37); `store` (x 200), `trial` (260) and `paper` (310) beside
      the grid at y −412, so each join is a camera move of 50–80 units (was 1 400–2 500 units through the other acts'
      stations); a new station `answer` (x 380): Tokyo's `pentaquark-cc` (`pqcc`) 7.5 units above Tokyo's three
      `interior`s (`inside`). The grid's first-website offshoot waits for Act 5. Undo: the positions in space.later.json.
  49. The open-data volume on screen is 800 TB (`lhcb-run1-full-release-2023`, LHCb's 20 Dec 2023 release, the official
      figure; `lhcb-run1-volume-sources-differ`): the Run 1 data our 2012 collision is in. One slide: in close on the 1 TB
      sphere, back to the pile of 800. Alternatives: 900 TB (reconstructed), over 1 PB (with everything), the pilot's
      800 → 4 000 TB (ntupling service, Run 2) → > 100 000 TB piles. Undo: the hidden 4 PB and 100 PB slides from git
      (cd13453) and the store's balls 2–3.
  50. The Dalitz plot (slide 25) is Tokyo's `<Dalitz3D>` on its own canvas over the dark world, not a world builder; the join
      into the pentaquark is a page fade (the plot's canvas out, the particle gathering), not a grain morph. Alternative: port
      it to a builder whose bands' grains gather into the particle (the storyboard's MO; a day's work). Undo: none needed;
      the port replaces the tag.
  51. The 2019 peaks (slide 24) are Tokyo's data take as Licėjus re-cut it (`data2019e.mp4`, its smooth low hit) with its
      loop and drift, not the live `histogram` with `focus`: reliable, with its own sound, at no grain cost; our collision is
      an HTML dot falling into its bin (4437.5 MeV) over the loop, placed on the clip's last frame. Alternative: the pilot's
      stations 9–10 (live histogram and `spark`, hidden after the credits, in the stretched frame). Undo: those slides.
  52. `<ClipCue>` holds the take on its first frame for up to a bar and starts it so its hit (10.65 s) lands on a downbeat
      of the bed (music.accent); once the clip runs, its rate is set (±6 %, pitch kept, back to 1 at the hit) to take up the
      player's start latency (0.14 s in the walk: the hit 148 ms late without it, 18–24 ms with it). Alternative: start on entry, the hit anywhere in the bar. Undo: drop the tag and
      `:autoplay="false"`.
  53. The buffer slide (19) shows 30 PB and 10 GB/s; the storyboard's 80 hours is said, not shown (a capacity beside a
      clock in hours reads as a wait). Undo: a third `<p>` with 80 hours.
  54. The grid slide (20) shows 1 EB and, on click 1, 170 sites (`cern-wlcg`; was 42 countries); click 2 lights the thread to
      Vilnius with no number (the pilot's 100 000 files go with the open data's story, said). The readout (17) shows 4 TB/s
      alone (the pilot's 3 % dropped). Undo: the pilot's spans (git cd13453).
  55. Slide 17 stops the collision's own tracks (`<Crossing stop>`): its hits stay lit in the detector (`det: 2`) and leave as
      the stream's first packet; the slide lights about 525 000 grains, not about 607 000. Undo: drop the tag.
  56. The pilot's "cut three" (Stonkus' 16 400 Λb⁰) and the pull-back stay hidden: the storyboard's Act 4 has neither.
  57. The four heartbeats (slide 26) fall on the bed's beats, 2, 2 and 4 beats apart (slowing), the first on a heard downbeat
      at least 4 s in (`<HeartCue>`), not Tokyo's 1.3 s gaps growing 1.12×. Undo: Tokyo's `heartbeat(0.9, 4)` on a timer.
  58. The pentaquark stands above the three interiors: slide 27 draws back and up over them as it fades (a camera move),
      then the 96 s orbit. Undo: the station's `pqcc` pos and slide 27's first keys.
  59. The credits stand at the interiors (dim 0.7), where slide 27's orbit ends (was the whole detector, decision 42); the fade
      through black into Act 5 (CERN's ring) is built with Act 5. Undo: the credits' `space`.
  60. setup/piles.js registers `store-floor`, not `floor` (the kit's lhcb plugin owns `floor`, the cavern; Act 3's concern 7).
      Undo: the name in piles.js and space.json.
  61. The Dalitz plot's axes are named by their unit, GeV² (docs/talk-quality.md), not m²(K⁻p) and m²(J/ψp); the 2019
      spectrum's by MeV. The speaker names the pairs. Undo: the two `lab()` lines in setup/Dalitz3D.vue, the `<b>`.
  62. Act 3's slides 12–15 carry a second `<StageSoundtrack src="audio/wonder_act3.m4a" … :clip-at="0">` that re-arms Act 3's
      bed when stepped back into from Act 4 (as Act 2's do); slide 16 (the reel) does not (on a clip slide `clip-at` waits for
      the clip), so a step back plays Act 4's bed under the reel until 15. Undo: drop the four lines.
  Act 5 and the Close (4 Dec; the owner: "Just push to completion of a presentable version, we will then iterate"; AFK):
  63. Act 5's strands are spine A's `offshoot`s (the hidden prototypes' builder) from a talk-owned ring (`ring-grains`) at a
      new station `gave`, each ending in its photo as a sheet in the world, seen in a wide pose that holds the ring's part,
      the strand and the picture (the 27 Oct review: a StagePhoto place hands over to a full-screen image and the strand
      went out of frame). Alternative: Innoday's `strands` with StagePhoto places (the photo fills the frame on arrival,
      ~86k grains a picture). Undo: the station `gave`, its poses and slides 28–35.
  64. All six inventions are kept, none cut (13.5 min by the notes with 5.1 and 5.8, about 60k grains a slide): the first web
      server, the touchscreen, hadron therapy, PET and Timepix (two pictures on the detectors' strand), White Rabbit, the
      superconducting line, in that order round the ring, 60° apart, so each move is one step round it. Alternative: the four
      strongest (web, touchscreen, hadron therapy, PET/Timepix). Undo: drop a slide and its offshoot.
  65. The six strands come on with 5.1 (empty ends); each picture comes on its own slide (step 2) with a soft glint (B4, F♯5,
      B3, level 0.12, on ctx.audio()) and stays. Alternative: strands one by one. Undo: slide 28's steps; offshoot `glint: false`.
  66. 5.8, "the whole route in one frame", is the ring with its six strands and seven pictures seen whole as the camera draws
      back and turns, not every station of the deck lit at once (the dense detector, 446k, and the cosmos, 280k, together pass
      600k). Alternative: a far pose over the whole world with only light forms lit. Undo: slide 35's path.
  67. The joins into Act 5 (27→28) and into the Close (35→36) are fades through black (`<BlackDip>`: 0.7 s down, 0.9 s held,
      1.6 s up), the camera's path cutting under the black: both are real changes of place, and a flight of 120 or 700 units
      would be an empty flight. Alternative: the dim at 1 for a slide (a black slide). Undo: the tag and the paths' first keys.
  68. Act 5 has no music: Innoday's constant drone (its voice moved into sfx.js on ctx.audio(), held across 28–35 with no dip,
      faded over 1.5 s on 36) at Innoday's 0.22; its loudness was not measured against the storyboard's −29 LUFS. Undo: drop
      the `<Drone />` tags.
  69. Act 5's numbers: 1990 first website; 1972 touchscreen (the notes say it was not the first: E. A. Johnson, 1965);
      10 000 patients; 1977 PET and 2006 Timepix; 2008 White Rabbit; 20 kA superconducting line (the storyboard's
      `gave-cryo-lhc` holds no figure for the line: the MgB₂ line's 2014 record, `hllhc-mgb2-line-2014`). Undo: the `.nums`.
  70. The Close's road and dive are Karjera's slides 13–14, live (the hidden copies, unhidden; `europe` back in space.json), on
      `starfire_bed.m4a` from its start (the quiet opening) at 0.3; the dive adds 2024 LHCb Vilnius. The flag is
      `lis_flag_50.mp4` (Karjera's cut, whose last frame is the take's first), not the library's `lis_flag.mp4`, and it fades
      in over the map (a change of place) rather than the storyboard's RT (no take starts on the dive's last frame).
      Undo: the slides' tags; the library clip in the player.
  71. The recorded close is Karjera's live close (its slide 16 and its click) recorded on that deck's v0.8.3 pin from a scratch
      copy, Licėjus' recipe: the ring labels in English (LHC 27 km, FCC 90.7 km), the 100 m and ~200 m labels gone, the person
      at weight 0.3, the word "Thank you", and Licėjus' after-gather motion rebuilt in the word shader (its 1 Dec scratch code
      was not kept). The sound is Licėjus' close6 and close_thanks6 mixes copied as they are: the take matches close6 frame for
      frame (SSIM 0.986 at the collision), so Starfire's 1:37.38 arrival, the riser and the low hit land where Licėjus measured
      them. Alternative: this deck's own world (the rc.7 lhcb plugin, `<StageDepthGrains>` for the flag, Karjera's accel map
      ported) recorded with a new offline mix (Licėjus' riser.py and lowbang.py): a day's work. Undo: the manifest's entries.
  72. The close arrives by a cut on the flag's last frame (the take starts on it); the thanks clip fades in from the close's
      last frame (Licėjus' way: the click take from 1.8 s, the camera's flight to the word cut off); the thanks clip's loop
      takes over as it ends (`<ClipLoop>`), and the credits page plays the same loop. Undo: the players' `transition`.
  73. Starfire ends with the thanks clip's own mix (out over 40–43 s); the loop and the credits are silent, not "Starfire to
      its end". Alternative: a `<StageSoundtrack>` of the downbeat file's tail on 40–41. Undo: none needed.
  74. Removed hidden slides: the two inventions prototypes (now Act 5), the hidden road and dive (now 36–37) and the hidden
      flag (now 38, with Karjera's cut); the `timepix` offshoot at `opening`. The pilot's stations 9–11 stay hidden after the
      credits (decision 56). Undo: git 182fa52.
  75. (Final pass, 4 Dec) Never gold in the Close: `mt_close_blue.mp4`, `mt_close_thanks_blue.mp4` and
      `mt_close_loop_blue.mp4` replace the three Karjera-take clips on slides 39–41 (`videos/clips/close_blue.sh`). A 3D LUT
      (`close_blue_lut.py`, 65³) moves saturated reds, oranges and yellows (hue about 315°–75°, saturation above about 0.2)
      to light blue (hue 218°, #7fa9ff–#cfe2ff, the pixel's value kept): the FCC ring's orange dashes, the red shafts, the
      CMS event's gold tracks and its flash. On the close only from 36 s: the flag's grains and the small flag in the
      detector (0–35 s) keep their colours, and no warm pixel above 0.01 % of the frame shows between 3 and 36 s anyway.
      Saturated warm pixels after the flag: 3.5–4 % of the frame before, ≤ 0.01 % after. Audio stream-copied (same md5),
      frame counts unchanged (3750, 2150, 1150), so Starfire's arrival (18.758 s) and the 2:54.85 downbeat (0.70 s) land on
      the same frames. x264 crf 18 at most 7.5 Mbit/s (7.3, 7.8, 7.7 Mbit/s overall). Joins (last → first frame, SSIM,
      original → blue): flag → close 0.973 → 0.968, close → thanks 0.443 → 0.467 (a fade, decision 72), thanks → loop
      0.943 → 0.935, loop → itself 0.916 → 0.902. Published with `--only`; the old three assets stay on the release.
      Alternatives: ffmpeg `huesaturation` (one hue rotation sends reds to cyan and golds to violet); a native rc.7 close
      (a day). Undo: the three names back in the deck and the manifest (the old assets are on the release, the raws in the
      raw bank).
  76. Act 5's two photo records (`assets/photos/photos.toml`), each matched to the deck's copy by a thumbnail:
      `hero_artemis.jpg` is NASA's SLS_MAF_20260401_ArtemisIILaunch_05 (Artemis II's launch, 1 Apr 2026, NASA/Michael
      DeMocker; public domain per NASA's media guidelines and its Commons record), so the credits page now names DeMocker;
      `hero_cold.jpg` is CERN-PHOTO-201904-080-8 (the HL-LHC superconducting link demonstrator on its SM18 test bench, April
      2019, Maximilien Brice/CERN, CERN terms, no line on the credits by the house rule). Both licences usable: no swap.
      The photo is the 2019 MgB₂ demonstrator, while slide 34's number is the 2014 record (the same line's technology).
      Undo: the two records and the credits' "Artemis II: NASA/Michael DeMocker".
  77. The plate pass for the whole deck on rc.7: `pnpm talk record mastertalk --plates` (31 plates, the ten clip slides
      have none), then `-- --slides 12,13,27 --max 180`. 27 now settles at 102 s with its 20 s hold (cut at 120 s
      before). 12 and 13 never settle in 180 s (the recorder keeps them "running": their crossing waits on the bed's
      music cue, which a recording does not give), so they stay capped and `ready` warns; their plates show the held
      world. Over the 40 MB a plate may take: 05 (47.8 MB, 100 s) and 27 (51.8 MB, 122 s), warnings; 410 MB in all,
      under the deck's 600. Mean luma at mid-length (Y, 16 = black): the takeovers 03 30.0 and 09 17.7 (the proton on
      black, 2.2 % of the frame above 40), so neither is black; 01 and 25 are black by design (a still and the Dalitz
      canvas cover the world there); the rest 16.2–67.6. All 31 differ from the release's bytes (new numbering) and
      were published with `--only`; the stale plates under old numbers stay (no prune). The recorder logged one page
      error under its fake clock ("timer created with requestAnimationFrame() but cleared with clearTimeout()"), not
      seen live: for Tools. No `public/stills/` exist for this talk, so the no-WebGL2 shots log 404s for the stills
      and a plate plays without its poster. Undo: `git checkout 9931f05 -- videos/plates.json videos/manifest.toml`.
  78. The venue zip (`pnpm venue`, built from 9c57cc7): 1.33 GB (act1_zoom_out.mp4 250 MB, venue-assets.js 178 MB,
      the plates 410 MB, and clips that hidden slides reference). The file:// walk 1→41 (/tmp/mtz/zipwalk.mjs, not
      kept) found every clip on `file:`, no request to github.com, 13 aborted loads (clips and blobs unloaded on a
      step), and two requests to Google Fonts (the theme's PT Serif and PT Mono; offline the browser falls back to
      another font). Uploaded with `gh release upload … --clobber` over the 3 Dec zip; `videos/venue.json` names it.
      Undo: venue.json from git (the 3 Dec zip itself is replaced on the release).
  79. The plates' take re-stamped (as on 3 Dec, f67fb63): after the plate commit only notes changed (this file,
      `videos/venue.json`), which no plate shows, so `videos/plates.json`'s fingerprint was set to the talk's
      content fingerprint after those edits instead of recording 31 plates again for an hour. Check:
      `git diff 9c57cc7 HEAD --stat -- talks/2026_00_00_MasterTalk` lists only CLAUDE.md, venue.json and plates.json.
      Undo: re-record (`pnpm talk record mastertalk --plates`).
  80. (7 Dec, owner through Home) The zoom's nebula in the SpaceEngine recapture is the Pillars of Creation (owner:
      "Pillars"), not Orion; the recapture is rendered at a fixed 60 fps, which removes the source's judder (its last
      ~28 s, 3:45 to the end, where frames advance every 2–3 frames, and ~1:49–1:50). Nothing is re-cut until the
      capture arrives; then `act1_zoom_out.mp4` is cut again under a new name and the two stills
      (`act1_zoom_first.jpg`, `act1_web_last.jpg`) are re-exported from its first and last frames. Undo: keep
      `act1_zoom_out.mp4`.
      **Capture brief** (sent to the owner on 7 Dec):
      - Content: the current route from FTMC out to the cosmic web, with a Saturn flyby and the Pillars of Creation
        (M16, the Eagle Nebula) added. The Google Earth opening stays, with its attribution, as now.
      - Frame rate: a fixed 60 fps from SpaceEngine's frame-by-frame video export, not a real-time screen capture; no
        dropped or doubled frames.
      - Resolution: 1920×1080 at least; a 3840×2160 master is better (the web copy is encoded here).
      - End frame: the cosmic web, framed like the current cut's last frame (`act1_web_last.jpg`, source frame
        15 206, 253.433 s), held still for at least the last 2 s. It need not match the old frame exactly: the
        takeover's still is re-exported from the new clip's last frame.
      - Timing: the web's first frame about 3:45–3:47 into the edit (now 225.7 s), so „Age of Wonder“'s arrival
        (piece 230.0 s, offset 3.0 s) lands on it. If the additions move the web later, the music's offset moves
        with it.
      - Length: up to about 4:45 (the current cut is 4:13.45, 15 207 frames).
      - Sound: none in the export; the hum and the music are added here.
      - Format and name: H.264 MP4 at 50 Mbit/s or more for 1080p, or ProRes 422 HQ `.mov`, named
        `nftmc_zoom_v2.mp4` (or `.mov`), in the main checkout's `videos/raw/spaceengine/` beside `nftmc_zoom.mp4`
        (the current raw: HEVC 1920×1080 at 60 fps, 4:27.6, 67 Mbit/s, with an audio track that is not used).
- 2026-12-07, the restructure (the owner picked every change on 7 Dec, relayed by the lead session; with alternatives and
  undos; "undo" names the commit to restore from):
  81. (A1) The web's own slide after Cassini (old 5) merged into the morph's (old 6, now 5): no second visit to the web.
      The generated web comes up from black at the picture's pose (cosmos step 2), Starfire starts inside the press
      (`start`; from Cassini nothing plays) and the web pours into the funnel on Starfire's first heard downbeat (file
      12.0 s): `<FunnelMorph :max-wait="12.5" :no-music="12">`, the camera drifting back to dist 21 by 11 s and held
      there (`cameraRate`) until the morph releases it; its later keys moved 9 s on. FunnelMorph now waits up to 2 s for
      the music's clock before it counts the music as silent, and works out the morph's targets under Cassini only (it
      did so also two slides back, now the web's flight); the CMB decode's latch flips on Cassini (`funnelSeq.at`, not
      `at - 1`, which is now the takeover). The re-arm line (`:clip-at="0"`) stays for back-steps from Act 3. Walk on a
      local build, Cassini → press: the music's clock 0 at the slide, the downbeat 12.002 s, the morph called 12.005 s,
      the mesh landed 21.014 s. Alternative: keep a silent web drift before the music (the old slide 5's role). Undo:
      aec58ce (deck slides 5–6, setup/FunnelMorph.vue, setup/main.ts).
  82. (A2) Slide 3's flight no longer returns to the picture's viewpoint: from 49 s it goes through the knot and past the
      picture's far depth (90 units from its pose) to [30, 40, −176] at 66 s, looking deeper into the generated web, and
      drifts to 96 s; the still's soft, straight-edged slab is behind the camera. Cassini's slide cuts the camera back to
      the pose under the black (slide 5 opens there on the web alone). End frames: mean luma 5.7–7.6 at 64–100 s, a 3D
      web of knots and strands. Alternative: end side-on to the slab (its straight edge shows). Undo: aec58ce (the two
      last keys 63/93 s at the pose).
  83. (A3) The "bulge" (owner: "don't want this bulging here") was the hub: mass 3.5 with four strands, its grains within
      5 units of the knot 1.83x a typical inner node's. The hub is now an ordinary node (mass 2, strands by mass like any
      node): 1.02x within 5 units, 1.04x at 5–20, 1.07x at 20–40. The web's layout changes with it (the strands drawn
      from the same seed in a different order). Undo: aec58ce (setup/cosmos.js `m: 3.5`, `a.hub ? 4`).
  84. (A4) The globe of institutes moved from Act 3 (old 15) to open the Close: the LHCb detector (13) goes straight into
      LHCb's people (14, the reel) and the readout (15). The station `globe` moved from [10, −336, 0] to [1200, 18, −8],
      18 units above the Europe map's north (first 40 units above its middle: the frame went black for 2 s between the
      globe leaving and the map arriving), `delay` 3 (was 5.5). The globe slide (34) arrives by `<BlackDip>` from the
      inventions' ring (a change of place) and starts the Close's Starfire; the road slide (35) has no dip now: its
      camera goes down from the globe onto Europe in 4.5 s, tilting from level to 60° down, the globe leaving the top of
      the frame (it is hidden from the dive slide, 32 after group C); the city names wait until 4.9/5.5 s. Walk: mean luma
      3.9–5.4 through the move (the globe still in the top of the frame at 1.5 s, the coasts already below it). A seamless move in one world,
      the globe a separate object above the map (not Europe's grains turning into the map: the globe is 3.8 units
      across, the map's Europe about 40). Alternative: a scaled globe whose Europe lands on the map (90 units radius,
      grain sizes and spin to retune): more than this pass. Undo: aec58ce (deck slides 15, 36; space.json `globe`).
  85. (B5) Act 4's order: 1964 (19) → "how you know" (20) → the 2019 peaks (21). The toy already reads as 2003's Θ⁺: a
      bump in 140 entries over 4 days (LEPS-like, 19 events), gone in 3 500 entries over 100 days; its notes now point at
      the next slide. The stations `paper` and `trial` swapped places (paper x 260, trial x 310, as decision 48 moved
      them), so the camera keeps going forward: store → papers → trial → (black) → the clip. Alternative: keep the
      stations and fly back 50 units. Undo: 9d38478 (deck slides 19–20, space.json `paper`, `trial`).
  86. (B6) The data chain, one number a slide: 4 TB/s (15), 30 → 1 MHz (16), 1 EB (17), 800 TB (18). HLT1 and the
      buffer with HLT2 are one slide (16, `clicks: 1`): the camera flies in close behind our packet as it glides to the
      first gate (named pose `hlt1`, dist 5; was dist 10 from the side), and on the click `<ClickPose>` (new,
      setup/ClickPose.vue) follows it through the buffer to the second gate (pose `hlt2`, a three-quarter view), while
      the clock turns from ms to hours (`<Clock :click="1">`, new prop). The buffer now reads as one: the packets HLT1
      kept slow to 0.06 of the speed across the disc's span (route.js `buffer.slow`, `hold` 2.2 units) and gather there
      before the second gate. Off the screen, said (the notes keep them): 500 GPUs, 30 PB, 10 GB/s, and the grid's 170
      sites. The grid's running clock (0 → 11 years over 25 s, "5 years" while the data had only reached the grid) is
      off; the open data slide shows the clock at 11 years (2012 to the 2023 release). The engine's `space.stops` was
      not used: a stop hides the slide's layout (the number) and a `path` overrides its pose. Walk: HLT1's gate fills
      most of the frame with ours white at its middle (was a few pixels), the clock 16 → 46 ms, then 2 → 4 h after the
      click. Alternative: one timed path through both gates without a click. Undo: 9d38478 (deck slides 16–19,
      setup/route.js, setup/Clock.vue, space.json `stream`, the poses).
  87. (B7) The Dalitz plot's slide is cut (one plot of the same decays for this audience): deleted, not hidden (the
      hidden slides after the credits are the pilot's stations, decision 56). `<Dalitz3D>` is unregistered in
      setup/main.ts (the file and `public/data/dalitz-2019.json` stay in git). The 2019 spectrum's loop now fades
      straight into the pentaquark (a page fade: from the plot to the particle). The credits drop "Dalitz plot". Undo:
      9d38478 (the slide between the peaks and the pentaquark, main.ts).
  88. (C8) Four inventions, not six: the first web server (25), the touchscreen (26), hadron therapy (27), PET and Timepix
      (28); White Rabbit and the superconducting line are cut (deleted; their offshoots `gwr`, `gcold`, poses and slides,
      undo d98d0a0; the photos stay in public/figures, unused). The four strands stand 90° apart (45°, −45°, −135°,
      135° round the ring). Each picture leans back 45° facing the ring's middle (offshoot.js `photo.pitch`, new) and
      each arrival is a path along its strand: over the strand's root on the ring looking out along it (2.4 s), then out
      to the picture, square-on at 45° down, the picture about half the frame's height (dist = height / tan 25°) and a
      tenth of the frame above the middle so the number below stays clear (4.8 s; poses `at-web` … `at-pet`); the
      numbers come at 4.8 s. The overview (29) goes high over the ring (pitch 78, dist 36 → 38, a quarter turn): from
      there every picture shows its face (a picture facing the ring is seen from behind from a low side pose). Walk:
      each picture whole, square-on, about half the frame high; PET and Artemis side by side inside the frame (the NeXT
      photo was cut off at the right before). Alternative: pictures facing outward, the camera outside looking back at
      the ring (the strand then comes toward the camera, not along its way). Undo: d98d0a0 (deck slides 24–31,
      space.json `gave` and the poses, setup/offshoot.js).
  89. (C9) The credits on their own black page after "Thank you" (36): the loop no longer plays behind them
      (`.credits-page` black, the palette's #000206), the small print centred in the lower half at 10 px (was 9 px over
      the loop at 0.32). Lines: "Dalitz plot" out of the 2019 paper's line; White Rabbit and the MgB₂ line never had a
      line (CERN's); the new CERN clips need none. Undo: d98d0a0 (the credits slide, styles/index.css).
  90. (D10) Slide 6's flight down the funnel to the CMB disk, the owner's brightness fluctuations: the funnel's `inside`
      dimming (0.65) was a switch (`inTube` 0 or 1 at the mouth's plane) and came back over 4 units near the disk; now
      it eases in over the 10 units before the mouth and with the distance from the axis, and the light comes back over
      9 units (18 → 9 from the disk); the funnel's grains are capped at 24 px (was 48) and the body's fade near the
      camera reaches out to 1.2–2.8 units (was 0.6–1.1). The path stays on the axis (it already ran down it from 12 s).
      Mean luma of 137 frames, 0.25 s apart, Chromium on d3d12 at 1280×720: before, 14.3–54.1, the largest step
      between frames 23.1 (44.8 → 21.7 at the mouth, 14 s), mean step 0.85, up to 3.1 % of the frame at luma ≥ 200;
      after, 12.3–42.6, largest step 2.9, mean step 0.36, at most 0.2 % ≥ 200; the last frame (the dive's first)
      42.9 → 42.6. Alternative: a camera path that slows at the mouth. Undo: 8b4e578 (setup/funnel.js).
  91. (D11) Sharper galaxies within what the engine has (no textured-sprite or picture-plane builder for galaxies; the
      kit's `galaxy` is one spiral of grains): the web's grains crisper (full to 0.08 of the sprite, out by 0.36; was a
      soft 0.05 → 0.5), its knots' grains 0.6 (were 0.9), size 1.35 (was 1.55), gain 4.2 (was 2.6; crisper grains carry
      about half the light); the funnel's galaxy cores 1.7 / 1.3 (were 3.0 / 2.2), their stars 0.7 / 0.6 (0.85 / 0.7).
      The web after Cassini: mean luma 9.0 (6.0 before, 3.7 with the crisper grains at the old gain); slide 3's end
      13.2 (5.9). A Hubble-deep-field look would need a builder that draws each node as a textured sprite (an atlas of
      real galaxy shapes, ellipticals and spirals at random angles, sized by distance, alpha-blended rather than
      added), lifted into the kit: for Tools. Undo: 8b4e578 (setup/cosmos.js, setup/funnel.js, space.json `web`).
  92. (D12) Slide 13, the detector: the white blob at the vertex was the detector's own grains (hiding it took that
      region from mean luma 77 to 0.5), the VELO, the pipe and RICH1 piled up at true scale: per-part alpha (VELO 0.3,
      was 1; pipe 0.3, was 0.5; RICH1 0.5, was 0.85; the kit's `parts` object over the `lhcb` preset); the region
      76 → 29, the frame's share at luma ≥ 240 0.79 → 0.56 %. The tracks lighter (the collision's `tone` #cfe2ff, was
      #9cc4ff; `muonTone` #e6efff, was #cfe2ff; also on slides 11–12), the cavern's floor at alpha 0.45 (was 0.9).
      Undo: 8b4e578 (space.json `opening`).
  93. (7 Dec, the owner: "transition to slide 8 I didn't understand, should start from the beginning of that clip"; he chose
      "CERN clip from its start" over keeping the dive or a loading fix) Deck slide 7 (was 8) plays CERN's "Voyage into the
      world of atoms" (without labels, OPEN-VIDEO-2018-007-003) from its own first frame to 116.5 s at 1x as
      `act2_atoms_voyage.mp4` (videos/clips/atoms_voyage.sh, voyage_bar.py; silent, 116.5 s, 6.3 Mbit/s), arriving by a
      fade through black from the CMB disk (`transition: fade`: a real change of place). Its last frame matches slide 8's
      still (SSIM 0.993), so the proton's takeover is unchanged. 0.1 nm at 72-77 s, 0.84 fm from 107.5 s. The slide
      runs ~2.5 min (was 1.5). Undo: `act2_dive_atoms_clean2.mp4` and its numbers (8.4-13.4 s, 30 s) back from e7647a8
      (deck slide 7 and the manifest entry; the asset is on the release).
  94. (7 Dec, the owner: "on slide 11 can show how the molecules are evacuated from the beam pipe (one of CERN videos, then
      zoom in for collision)"; he chose "into slide 11's clip" over its own slide or keeping CERN's captions) Deck slide 10
      plays `act3_way_in_vac.mp4` (videos/clips/way_in_vac.sh, vac_clean.py; 69.3 s, silent): today's way in to the dipole's
      bore (0-31.84 s unchanged), then CERN's "Vacuum Anim [inside a beam pipe]" (CERN-VIDEO-2019-050-008, the scene after
      its dipole) with its captions, labels, temperature readouts and gauge panel replaced by a clean frame of its own
      ground: the pipe full of air, the pumping, cool-down and the gas freezing onto the walls at 2x, the emptied pipe, the
      beam's bunches through it, a push into the pipe's open end fading to black, dark to dark into the beam pipe slide
      (11), whose camera runs in to the crossing (12). New number `10⁻¹⁰ mbar` at 59.3-65 s (fact `lhc-vacuum-moon`:
      10⁻¹⁰ to 10⁻¹¹ mbar). Not used: CERN's "emptier than the interstellar void" (10⁻¹⁰ mbar is about 10⁶ molecules/cm³
      against about 1 per cm³ between the stars). Left as before: the dipole's small labels and the "CERN Control Centre"
      panel in the dipole footage (29-31 s); a faint streak where a removed leader line crossed the molecules (34-45 s).
      The join to slide 11 is dark to dark, not a takeover of the pipe's picture (the clip's push ends inside the pipe on
      the beam line, where slide 11's world opens). Undo: `act3_way_in.mp4` and its two numbers back from e7647a8.

- 2026-12-07, the 7 Dec visual review (seven findings on the 36-slide deck, slide numbers as `pnpm talk map` prints them;
  undo: fd1b7f8, the commit before them):
  95. Slide 19 (1964): the two passages of full sentences on pale cards (Zweig's type about 8 canvas px) are one line
      each, light on black: `figures/gellmann_quarks_line.png` (Gell-Mann.png's line 'the triplet as "quarks"') and
      `figures/zweig_aces_line.png` (Zweig.png's 'of three aces, AAA,', upscaled 2x): #e6eefa ink, its alpha the
      scan's ink, no ground, on `page`s 6.6 units wide without a `paper` sheet (tone #9aa0a8; type about 30 canvas px
      at the station's dist 11). A dark `paper` sheet was tried first: the lit sheet's specular sheen showed it as a
      grey slab. Rows at y 4.75 and 1.75 with the portraits 2 units high, the names under them, the
      five-quark particle at y 3.2: the lower third clear. "1964 quarks" low left (was top right). The full-passage
      scans stay in public/figures, unused. Alternative: the portraits alone. Undo: fd1b7f8 (space.json `paper`, deck
      slide 19).
  96. Slide 22 (the pentaquark): pose `pq` at dist 15 (was 9.5), its target 1.6 units below the particle (y −406.1):
      all five quarks in frame, the balls between y 61 and 360 of 551 canvas px over a full turn and tumble (were 36–546,
      cut at the bottom); gluons at alpha 0.4 (were 0.9, read as scribbles); `inside: 0` until slide 23, so the
      interiors and their names no longer poke in at the bottom. Undo: fd1b7f8 (space.json `pq`, `pqcc`; slide 22's steps).
  97. Slide 23: the interiors' names at height 1.3 (was 0.85; about 28 canvas px a glyph line at dist 18.5, was ~10)
      with a dark halo drawn into the sprite (`shadow: true`), on the interiors' step (`name: inside`, a 1.5 s fade),
      at y −3.1 (was −2.9). New `setup/namelabel.js` re-registers the kit's `label` with these two options; without
      them a label is the kit's own (`ctx.helpers.makeLabel`). Undo: fd1b7f8 (space.json `answer`, setup/main.ts).
  98. Slides 31–32: "CERN" left of its node (left 282, was 421: it sat on the comet's head), "Vilnius" right of its node
      (812/124, was 742/153) and on the dive right of Lithuania's outline (752/226, was 718/230); every city name on a
      darker, closer ground (four #000206 shadows, 6–30 px). Positions from the station's pose projected (fov 50).
      Undo: fd1b7f8 (deck slides 31–32, styles/index.css `.city`).
  99. Slide 17 (1 EB): the grid's sites and threads light 4.5 s in on the world clock (`<StepLater>`, new,
      setup/StepLater.vue, the kit's `setStepLater`), as the camera draws back from the store, so the number (8.5 s)
      arrives on the store and its grid, not a faint ball and a dot; the click left is the thread to Vilnius
      (`clicks: 1`, was 2). Alternative: a brighter, larger store with the sites still on a click. Undo: fd1b7f8 (deck
      slide 17).
  100. Slides 25–28: an invention's strand fades out below 70 % of the frame's height (gone by 85 %) while the camera is
      within 12 units of its end (none beyond 20: the ring's views 24 and 29 unchanged); it ran to the bottom edge
      through the lower third beside the number. Undo: fd1b7f8 (setup/offshoot.js `uLow`).
  101. Slides 11–12: one number at a time beside the clock (`.nums.seq`: each in the same place, leaving as the next comes;
      the last stays): 11 at 6, 16, 26 s (25 ns, 2 500 bunches, 160 000 000 000 protons; were 6, 7.2, 8.4 s, all three
      up together), 12 at 13 and 23 s (65 particles, 30 000 000 crossings/s; were 13, 14.2). Undo: fd1b7f8 (deck slides
      11–12, styles/index.css).

## To lift into the engine

Talk-owned pieces another talk would want; each goes to the toolkit (through the Scheduler), not into a copy.

- `setup/cosmos.js`: a procedural cosmic web round a takeover's frame as a world object (steps, a tier share,
  a flare on the world clock), the depth that makes `look: 'world'` traversable. With it, rc.5's `look:
  'world'` wants Karjera's border feather (`aEdge`): seen from the side, its grains end in the picture's
  straight edge (slide 3's flight, 40–52 s).
- `setup/sfx.js`: the effects voices (`swell`, `settle`, `converge`) on `ctx.audio()`, next to the collision's
  sound in `stage/sound.js`; and a way for a slide component to reach `ctx.audio()` without a builder.
- `setup/AtClip.vue` with `:until`: numbers at a clip's time codes (with `music.accent` for the music's).
- `setup/WebCues.vue`'s guard: a `music.accent` call that checks its slide and the clip (rc.6, pinned 4 Dec, fixes
  the early call on a held track; the guard stays harmless).
- `setup/FunnelMorph.vue` with the adapted `setup/funnel.js` (and the cosmos's morph in `setup/cosmos.js`): a grain
  morph from one world object into another, started on a music downbeat the bars file marks heard, landing three
  bars later; the target slide found from the component's own slide; a source driven in every mode so direct loads
  never show both. With them `setup/bars.js` / `DownbeatCue.vue` (cues on heard downbeats) and the take-deck recipe
  of `videos/clips/dive_take.py` (a recorded take that starts on a live slide's last frame).
- Hidden forms with an empty draw range: the parked funnel cost 212 982 vertices a frame on every slide.
- Act 3 (4 Dec): `setup/globe.js` (a globe of grains with lit places; Innoday, Tokyo and this talk each hold a copy) as a kit
  builder on the steps bus; `setup/CrossingCue.vue` (a collision's crossing put on a music downbeat: a held world released by
  accents, a duck) next to `music.accent`, with a public way to set an lhc-collision run's phase (it reaches into the
  uniforms today, as Crossing.vue does); `videos/music/wonder_act3.py`'s bar-phase reading (a bars file for any track);
  `videos/clips/way_in.sh`'s zoom-dissolves (zoompan on a 2× upscale, xfade) as a recipe beside Licėjus' and Karjera's; a
  stage:check `steps` mirror for forms driven on their own bus (the collision, the funnel); the person for scale as a shipped
  emblem asset.

- Act 4 (4 Dec): `setup/ClipCue.vue` (a recorded clip's baked hit put on a music downbeat: the generic form of
  CrossingCue) and `setup/HeartCue.vue` (a few accents on the bed's beats with a duck) next to `music.accent`; `sfx.js`'s
  `heartbeat` and `tick` with the other voices; `setup/FillTicks.vue` (a plot's landing patter, Karjera's and this talk's);
  Tokyo's `ClipLoop`, `EndDrift`, `AtClipEnd` (Tokyo, Licėjus and this talk hold copies) as kit components; `Dalitz3D` as a
  world builder (a 2D histogram in columns whose grains can morph into another form); `pentaquark-cc` and `interior` with the
  hadron plugin's forms, on the steps bus; `kpentaquark` and `pentaquark-cc` are two copies of one form; a `grains` count
  that stage:check reads apart from a builder's own `grains` option (`stream`, `interior` and `pentaquark-cc` use `grains`
  as a per-part size, so the check cannot be told their totals).

- Act 5 and the Close (4 Dec): `setup/BlackDip.vue` (a fade through black with the camera cut under it: a `space` option,
  `cut: { at, down, hold, up }`, would serve every deck); `ring-grains` (a `step` for the engine's `collider` and every form);
  `offshoot` with pictures (Innoday's `strands` and spine A's strand as one kit builder, StagePhoto places at its ends as an
  option); `drone()` held across slides (Innoday's Drone) as a stage sound next to the hum; Karjera's `word` with the
  after-gather motion (a word out of a collision) and the close's `accel` map as kit forms; the scratch-copy recipe (an older
  deck's slide recorded on its own pin) in the recorder's README.

## Open for the owner

One list (final pass, 4 Dec; slide numbers since the 7 Dec restructure): every question still open from the act
reports, storyboard v2's own five and the items before. Answered and dropped: the spine and the length (3 Dec design),
the close's English take (decision 71), the photo records (decision 76), the inventions' prototype (built as Act 5),
Opportunity's number (out of the deck); on 7 Dec, slide 14's vertex glow (decision 92), the web's gain (decision 91),
the Dalitz join (decision 87), how many inventions (decision 88).

**By ear** (nobody has heard these):
1. „Age of Wonder“'s peak (3:50 or 4:44 by its loudness) against slide 3's flare; the swell at 0.5; Starfire's cold
   start; the funnel's settle, the triplet chord, the dive's riser and landing.
2. Act 3–4's beds: the 105 s loop (about 11 times) and its downbeat phase; Act 4's clip and heartbeats sit on grid
   downbeats, not heard ones.
3. Act 5's drone at Innoday's 0.22 (not measured against −29 LUFS) and its four glints.
4. Starfire ends with the thanks clip's mix (40–43 s); the loop and the credits are silent. Keep, or Starfire to its end?
5. On a Mac (WebKit, not testable here): does slide 2 start its music on the press?

**Look**:
6. The close is Karjera's take recoloured (decision 75), not this deck's LHCb; its depths are drawn about 20× deeper than
   true. A native rc.7 close is about a day.
7. Bright or dim: slide 3's picture (a dim blue shaped cloud); Act 4's grid (17) before its sites light (decision 99); slide 13's VELO
   after decision 92 (still the brightest spot); the web on 3 and 5 after decision 91 (luma 9–13, was 6).
8. Joins that are fades, not the storyboard's: 21→22 (the 2019 spectrum's loop to the pentaquark), 32→33 (the dive to
   the flag), 35→36 ("Thank you" to the credits).
9. Burned-in labels kept: the way-in clip (CERN's names), the atoms clip's "Proton 1fm" for 4 s before our 0.84 fm,
   the dipole clip (hidden slides).
10. Slide 29 shows only the inventions' ring, not every station (all at once would pass 600 000 grains). The four
    pictures lean back 45° toward the ring (decision 88): from a low side view they would show their backs.

**Content**:
11. Storyboard v2: Cassini after the web; Opportunity back as a still; `advance-on-end` from the zoom into the web;
    the English `lhcb_thanks` reel he named on 3 Dec (its file, its terms).
12. Timepix's strand leaves the VELO (Medipix → Timepix → VeloPix, simplified): keep, or root it elsewhere?
13. Faces at the pull-back to Vilnius: who, with whose consent.
14. The zoom's dark flight (204–225.6 s, the music's quiet middle): keep, or trim under a new name?
15. Hidden slides (27 Oct numbering): the three cut phrases (11, 12, 14), the dipole clip's crop.

**Licences**:
16. Tokyo's Gell-Mann and Zweig portraits and passage scans (Act 4, open in Tokyo); Act 3's still, a frame of the
    library's `cern_overview_short.mp4` (licence not stated); HEPData's CC0, credited from the brief, not re-read.
17. Colours inherited as they are: the funnel's CMB map and `lis_flag_50.mp4`'s warm copper (slide 38).

## Verify

```bash
pnpm talk check mastertalk     # videos:check, stage:check, a build into /tmp/talk-mastertalk/site
pnpm talk review mastertalk    # check, then shots of the changed slides and a contact sheet
pnpm talk ready mastertalk     # before the venue: lint --release, check, shots, preflight, venue --dry-run
```
