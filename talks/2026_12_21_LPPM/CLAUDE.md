# LHCb Week and the LHCb Vilnius group (talks/2026_12_21_LPPM)

The notes for this talk. Sessions read this file first, then the root
CLAUDE.md. Keep it current: Status after each deploy, Decisions as the owner
makes them, Figures as they are checked. The repo is public: private context
(mail, contacts, drafts the owner shared) goes to
~/.local/share/outreach_talks/briefs/lppm.md, never here.

## Brief

- Event: the Sixth Lithuanian Particle Physics Meeting (LPPM2026), https://indico.cern.ch/e/LPPM2026.
  The programme has short overviews of the Lithuanian particle physics consortium, LHCb Week in
  Vilnius and Lithuania's bid for full CERN membership (its own slot), and short scientific talks.
- Date and slot: Mon 2026-12-21, afternoon session; talk ~15 min (questions in or out: asked).
- Venue and screen: room D401, NFTMC (Saulėtekio al. 3, Vilnius), hybrid with remote participants
  on Zoom. The owner's Mac on the projector, sharing to Zoom (optimized for video); 16:9.
- Audience: particle physicists with Lithuanian connections, undergraduates to professors. They
  know the physics; the talk tells the community story (LHCb Week, the group).
- Language: English for slides and notes (`lang: en`); chat with the owner in English.
- The owner's ask (7 Dec): introduce LHCb Week and the LHCb Vilnius group, a short talk of
  ~15 min, "not too many numbers".
- Look: slidev-addon-stage on toolkit v1.0.0-rc.7 (rc.8 to follow); palette classic. Few
  slides, each a picture with at most one number; one flow, no dust or pixel transitions.
- Over Zoom: light music and clips; a static PDF and the venue zip as fallbacks (LDFK, 2 Dec:
  Teams sharing lagged and echoed).
- Reuse, with provenance, never editing the other talks' directories: Innoday's LHCb point
  cloud with the 1.83 m person; the globe of LHCb institutes with Vilnius last (`setup/globe.js`);
  the SciFi module (the flag clip `lis_flag_50.mp4` was cut on 10 Dec); LDFK's LHCb
  Week stills (`lw_*.jpg`) and group portraits (`public/team/`).
- Facts bank, first: lhcb-week-vilnius, lhcb-week-vilnius-attendance-sources (the attendance
  forecasts disagree), lhcb-vilnius-joined, lhcb-vilnius-associate-institute, lhcb-vilnius-racz,
  lhcb-vilnius-scifi-lis, lhcb-vilnius-students, lhcb-vilnius-work, lhcb-collaboration-sep-2026.
- Private context (the invitation, contacts): `~/.local/share/outreach_talks/briefs/lppm.md`.

Open questions (asked 7 Dec 2026, answered the same day: see Decisions; defaults in brackets):

1. Is ~15 min with questions or without? [15 min of talk, questions after]
2. Room PC or the owner's laptop, and who shares to Zoom? [web deck on the room's Windows PC,
   shared from it; the zip on a stick, the PDF as the last fallback]
3. Which LHCb Week photos and which group photos; has each person shown agreed? [LDFK's
   aftermovie stills and the portraits LDFK used, if the owner confirms consent]
4. Anything on the CERN membership bid? [nothing: it has its own slot; at most one line
   pointing to it]
5. The one thing to leave with? [Vilnius is now an LHCb institute with a young group that
   hosted LHCb Week; students can join]
6. Music: one bed, or silent over Zoom? [silent in the deck, one short clip with sound at most]

## Status

- Branch `talk/lppm`, worktree `.claude/worktrees/lppm` (`pnpm talk open lppm`)
- URL: https://mindaugassarpis.github.io/cern_outreach_talks/2026_12_21_LPPM/
- 7 Dec 2026: scaffolded (`pnpm talk new`, stage, classic), pinned to v1.0.0-rc.7 (the
  lockfile keeps the other talks' `path: /packages/stage` keys); `pnpm talk check lppm` ok.
  Brief filled; the owner answered the same day.
- 7 Dec 2026: design approved by the owner (`docs/superpowers/specs/2026-12-07-lppm-design.md`);
  build plan `docs/superpowers/plans/2026-12-07-lppm-build.md` (8 tasks). Next: Task 1. Bump to
  rc.8 when Home says.
- 7 Dec 2026: the plan's Tasks 1-7 built (10 slides, 12.0 min timed); the owner said "run and
  deploy". Two review rounds by a subagent on the contact sheets, fixes in 1ffe39c and 86a98bb.
  The light pulse on slide 8 is new (house rule §4.2): the owner sees it after the deploy; without
  the click slide 8 shows the block and fibre lit, still.

- 7 Dec 2026, the Zoom-quality test: slides 3, 4, 5, 8 and 9 recorded (`pnpm talk record`), re-encoded
  as a Zoom share would send them (1280×720, 30 fps, H.264 1.5 Mbps, veryfast, zero latency), and
  judged against the recordings by a subagent. Everything that matters survives: the globe's
  outlines, LHCb and the person, the three SciFi sheets and "SciFi", the pulse and "LIS", every
  name on the honeycomb. Losses: the faint far grains of slides 4 and 5 soften into haze (low);
  the alumni names are a little soft (low). SSIM against the recordings 0.965 to 0.998 (lowest on
  4 and 5, the slides with camera motion). No change made.

Before the day, on the owner's Mac (the show machine):

1. Chrome, not Safari. Connect the projector's HDMI and pick it as the sound output before the
   deck opens (Licėjus, 2 Dec).
2. The venue zip from the Pages site (or `pnpm venue`), unpacked on the Mac; the web deck as
   the second copy; the PDF (`pnpm -C talks/2026_12_21_LPPM export`) as the last.
3. Zoom: share the screen with "Share sound" and "Optimize for video clip" on; mute the Mac's
   own speakers in the room if Zoom echoes (LDFK, 2 Dec).
4. Rehearse slide 4 (LHCb, the heaviest) and slide 8 (the pulse) start to end and back with
   Zoom sharing on; write the result here. If slide 4 stutters, it becomes a recorded clip.
- 7 Dec 2026: deployed b7f3d73 (Pages run 47899099799 green; the URL returned 200; the live deck
  walked clean). `ready` passed with nothing skipped (pptx: none). On rc.7; rc.8 comes later as its
  own redeploy (Home).
- 8 Dec 2026: pinned v1.0.0-rc.8 (clip-first loading, the audience window's audio unlock; the
  lockfile's other talks keep `path: /packages/stage`, restored by hand once more), plates
  re-recorded on rc.8 and published, `ready` passed on 1f48609 with nothing skipped. Redeployed
  1f48609: Pages run 47945011273 green, the URL returned 200, the live walk clean. A headless
  press on the live cover went to slide 2 and the aftermovie played from the release, unmuted,
  volume 1, its audio decoding (155 kB in 6 s).
- 8 Dec 2026: the owner's new order (above) deployed 60c71bc: Pages run 48059166811 green, the URL 200,
  the live walk clean; on the live site a press from the cover started the aftermovie, unmuted, its
  audio decoding. Open for the owner's iteration: Lithuania reads as a bright patch rather than a
  thin ring at the globe's size; the three Brussels arcs crowd near Vilnius; slide 7's plate is cut
  off unsettled (the honeycomb's world is black).
- 8 Dec 2026, the owner's iterations (institute points sharper; slide 8 re-imagined on Innoday's detector; the last
  slide a look to the future; a quiet soundtrack): deployed f2e5167, Pages run 48065102018 green, the URL 200, the live
  walk clean. Live check: a press from the cover plays the aftermovie with sound; on slide 3 the Starfire bed plays at
  0.15 and goes on into slide 4. `ready` passed with nothing skipped and no plate warnings.
- 8 Dec 2026, evening: slide 3 close on Europe (the Earth fills the frame), AUGUSTAS spelt out on slide 6, and the
  hang on entering slide 4 (the owner: "A hang when switching to slide 4"): reproduced on the live deck as eight frames
  over 100 ms, worst 233 ms, on an RTX 5080 with no long task (19 tiles of 9 clipped 3D layers, 19 portraits decoded on
  arrival); HexTile's depth 3 and the portraits decoded ahead (setup/main.ts) bring it to no frame over 100 ms, worst
  83 ms, measured again on the live site. Deployed c51f250: Pages run 48122364314 green, the URL 200, the live walk
  clean; `ready` with nothing skipped. Not measured on the owner's Mac: the rehearsal decides.
- 8 Dec 2026, late: the cover re-made (Tokyo's pentaquark, a moving camera), no credits on "Thank you" and a
  credits slide after it, AUGUSTAS in detail, a results slide (three pentaquark pictures, Penta-Charm). Deployed
  6580ce8: Pages run 48137018498 green, the URL 200, the live walk clean; `ready` with nothing skipped (one plate
  warning, unsettled). 13.8 min timed: little left for questions.
- 8 Dec 2026, night: "Slide 8 not showing on iphone" (the owner). In fallback mode the talk had no `public/stills`
  (404s) and slide 8's plate was 32 MB: black until it came. Stills for all 14 slides (`shots --stills`), plates
  capped at 30 s (`record --plates -- --max 30`: 57 MB in all, was 156; their "unsettled" warnings are expected).
  Deployed c4e4497: Pages run 48141783613 green, the URL 200. Phone-sized Chromium in fallback mode on the live
  site: slides 1, 3, 8, 9, 12 each show their still at once and a plate loaded, no failed request. Not tested on a
  real iPhone or in WebKit: the owner's phone decides. After any change to a world slide: stills and plates again.
- Open at the hand-over of 8 Dec 2026 (the live site is c4e4497; the next session starts here):
  1. The owner's retest of slide 8 on his iPhone (stills and 30 s plates are live; only a phone-sized Chromium in
     fallback mode was checked). If still black: ask what slides 3 and 9 show there.
  2. Timing: 13.8 min timed in a 15-min slot; candidates to cut: the flag clip (slide 11), merging slides 9 and 10.
  3. The owner has not yet said: the pulse on slide 12, the title's wording, consent for the honeycomb's people,
     the music's level (0.15), Penta-Charm's arc ending at Nagoya, the AUGUSTAS wording.
  4. Known rough spots: Lithuania's ring reads as a bright patch; the Brussels arcs crowd near Vilnius; the cover's
     title did not grow with the CSS change (cause not found); the person on slide 9 stands at the muon end (baked
     into Innoday's grains).
  5. The Mac rehearsal before 21 Dec (the checklist above), slide 4's entry and slide 9 with Zoom sharing on.
  6. Plates' "cut off unsettled" warnings are expected with `--max 30`; stills and plates are re-made after any
     change to a world slide (`shots --stills` into public/stills, `record --plates -- --max 30`, publish).
  7. Commit trailers: `Co-Authored-By: Claude <noreply@anthropic.com>`, no model name, until the owner reviews the rule.
- 8 Dec 2026, late: two LRT clips (slides 5, 6) and two photo slides added; plates re-recorded for 18 slides at the
  default --max (not 30), published with the two clips. Deployed d7f5d06: Pages run 48163773454 green, the URL 200;
  live walk: slides 1-18 load without console errors, slides 5 and 6 play with sound (muted false, volume 1).
  Then stills for all 18 slides and plates at --max 30 (13 plates, 55 MB), published; redeployed 7cd603c, Pages run
  48167118378 green, the URL 200. Live, iPhone 15 emulation with ?stage-force=no-webgl2: slide 8 shows 08.jpg and
  its plate loaded (stands at its end frame, 25.4 s); slides 5 and 6 show their stills and the clip does not start
  on a tap or a key (no controls; ArrowRight goes to the next slide). Not seen on a real phone.
- 10 Dec 2026: run sheet A (the owner via Home): 16 slides, 15.8 min timed. Stills for all 16 and plates at --max 30
  (12 plates, 55.9 MB) re-made, the renumbered plates published. Deployed e2e99b0 (merge of origin/main): Pages run
  48655988817 green, the URL 200, the live walk 16/16 slides with no failed request and no lost context. `ready` passed
  with plate warnings only: five "cut off unsettled" (expected at --max 30) and "stale" (the fingerprint moved with
  this file's notes and main's new components/, nothing the plates show). Release assets no longer used then
  (04-, 05-, 18-plate.mp4, lis_flag_50.mp4) were deleted by Home on 13 Dec.
  Rehearse: slide 12's click (SciFi white) and slide 13's entry through black (it came from the flag clip's black
  before); slide 14's honeycomb entry from the LIS world.
- 13 Dec 2026, the owner via Home: the cover gets the full title as a subtitle ("A stepping stone to active involvement
  in FCC experiments and detector development"; headmatter `title:` the full title); slide 12's click shows three lines
  beside "SciFi": over 11,000 km of fibre, 12 layers in 3 stations, 256 cold boxes (the owner: "how many km of fibers,
  how many individual planes and how many cold boxes"; facts lhcb-scifi, lhcb-scifi-layout, new lhcb-scifi-cold-boxes:
  one cold box per readout end, 128 modules × 2, read in arXiv:2305.10515 and a 2017 SciFi talk). The world is
  unchanged, so stills and plates were not re-made. Next: slide 13 more resolved with a moving camera; the students
  slide moved after slide 7.
- 13 Dec 2026: the students slide moved to 8, after the group's honeycomb (the owner: "slide 14 belongs with overall
  group picture"); it takes the honeycomb's pose and black world, so nothing moves between 7 and 8; "Thank you" now
  follows LIS (the same LIS-to-black change the students slide had). Stills 8-15 and plates 8-15 re-made (--max 30).
  Slide 13 is now 14 (LIS): its rework (more resolved, a moving camera) waits for Fable (the owner, 13 Dec).
- 13 Dec 2026, the owner's three requests via Home (A, B, C) and two follow-ups:
  - A, slide 6: on its click, top left, "52 media reports, 10–17 Sep", "~12 million combined audience", "CERN's Research
    Director on LRT.lt", "International: Quantum Zeitgeist" (facts lhcb-week-vilnius-media-reach, lhcb-week-vilnius-media,
    lhcb-week-vilnius-quantum-zeitgeist). The owner's "~12 million views" is VU's communication report's 11.9 M potential
    audience: a sum over mentions, not views or people; the slide says "combined audience".
  - B, slide 6's globe: the UK had no coastline drawn at the camera's distance (Natural Earth 1:50m in tenths of a degree,
    each grain jittered 0.14°, the land haze jittered 1.6° off the coasts). `bake/globe_hires.py` re-bakes globe.json:
    1:10m coastlines inside lon -26..50, lat 34..72 (simplified to 0.012°), 1:50m elsewhere, hundredths of a degree;
    land points on an equal-area grid kept on 1:50m land. space.json: coastJitter 0.0006, landJitter 0.12, landPer 1,
    spacing 0.1, coast 0.55, land 0.22 (the denser coast bloomed into a haze at full strength). Shots: /tmp/lppm-before/06.png,
    /tmp/lppm-after2/06.png and their UK-Baltic crops. No shader change.
  - C: the directions slide is now clicks 4-6 of the honeycomb (one HexTeam, year 2027 throughout, so no tile moves but the
    focus); the students slide shows VU's photos (vu.lt, 3 Sep 2026, "Photo from the students' personal archive", no licence
    stated: credited on the credits slide; the owner may want VU's OK). 7 ↔ 8 and 8 ↔ 9 are page crossfades (`transition:
    fade` on slides 7 and 8: Slidev takes the forward step's transition from the slide it leaves).
  - The owner, 13 Dec: "guste with spectroscopy": Gustė comes forward on slide 7's Spectroscopy click (click 4).
  - The owner, 13 Dec (via Home, item 1): the outlook slide (14) pays off the title: 4 s before the clip ends, top left,
    "LHCb Upgrade II, planned from 2036", "Lithuania in detector R&D: DRD1, DRD3, DRD6", "FCC decision: possibly 2028"
    (lhcb-upgrade2-scope, lhcb-upgrade2-uk-funding, lt-greybook-teams, cern-fcc-council-2025); the rings' names at 1.5 s,
    "Thank you" 2.5 s after them. No group role in Upgrade II or the FCC is claimed.
  - Item 4 (a single outlet's audience for slide 6): none in anything readable here (LDFK recorded only 52, 11.9 M, 35,
    LRT 16 and Delfi 7 mentions); slide 6 unchanged.
  - `ready`'s "stale" plate warning: the plates' fingerprint hashes every file of the talk (deck.md and this file too),
    so any edit marks the plates stale even when the world they show is unchanged.
  Stills for all 15 and plates at --max 30 (11 plates, 51 MB) re-made, the changed ones published. `ready` passed on
  fff20fd (plate warnings only: five "cut off unsettled"). Deployed fff20fd: Pages run 49138624425 green, the URL 200,
  the live walk clean. Home deleted the unused release assets (04-, 05-, 14-, 16-, 18-plate.mp4, lis_flag_50.mp4)
  the same day. Rehearse: slide 6's click, slide 7's six clicks, the crossfades 7 → 8 → 9.
- 14 Dec 2026, the 3D slides on Fable (the owner, 14 Dec: "For LPPM whatever needed to be done on fable can be done now"),
  through the visual library (`slidev-addon-visuals`, tag visuals-v0.3.0 then, pinned beside the stage's rc.8):
  - Slide 13 (the owner, 13 Dec: "could be more resolved and dynamic, some panning, orbitting"): `lis-module` 1.1.0, 296 000
    grains lit by their faces (refined from the published 152 665: the STEP file was not on the machine), a packet of light
    with a head and a tail that lights the mats beside the fibre, and a camera that moves for 137 s (closer on the block, up
    toward the read-out end, low along the mats, back) and then a slow turn of the form for as long as the slide is up.
    "LIS" follows the block (`<VisualPin>`).
  - Slide 14 (the owner: "last one shouldn't be static as well"): the clip is unchanged; under it the world stands at the
    clip's last view of the rings (`lhc-fcc-rings`, Karjera's close, which the clip was recorded from) and takes the picture
    over as the clip ends (`<VisualAfterClip>`): the camera goes on along the clip's own path and slows to rest over 24 s,
    the LHC's beams go round, the whole turns ±7° through the questions. "LHC" and "FCC" follow the rings. Measured on the
    RTX 5080: no frame over 17 ms across the hand-off. Without WebGL the clip holds its last frame, as before.
  - Slide 15: the credits over the same rings, dimmed (0.76), still turning; a credit line for the rings' map (OpenStreetMap).
  - Slide 12's click: the SciFi as three stations, not a white glow (`lhcb-shaded` 1.1.0).
  - The talk's own `idetector`, `lis-pulse` and their data (lhcb-grains.bin, .shape.bin, lis-module.bin) went: the library
    draws them. The globe (slide 6) and the pentaquarks stay the talk's own copies, untouched.
  - Before and after: /tmp/lppm-fable/ (before/, after/, handoff/, s13/), copied to Downloads/LPPM_fable.
  Rehearse on the Mac (it starts at tier 1: every second grain of the module): slide 13 through its two minutes, the click;
  slide 14's clip to its end and a minute beyond; 14 → 15 → 14.
  Stills 12-15 re-made (14's is the rings at rest, taken after the hand-off: the stills tool photographs that slide under
  its clip, black); all 11 plates re-recorded at --max 30 (68 MB; the largest, slide 13's, 14.9 MB), the six that changed
  published. `ready` passed with nothing skipped (plate warnings only: six "cut off unsettled", and "stale", which any
  edit of the talk's files raises). The deck walked in a GPU headless browser (RTX 5080, d3d12), all 15 slides with their
  clicks: no console error, no lost context; worst frame on slides 12-15: 33, 17, 17, 17 ms; opened directly on 14, and
  14 → 15 → 14, hand over as they should. Seen there and not this change's: one 267 ms frame entering slide 10 (AUGUSTAS).
  The library's review found that LPPM's own `lis-pulse` shader took pow() of a negative number (undefined in GLSL; NaN,
  a black pixel, on some drivers): the library's does not. Not deployed by this session: Home deploys.
  Deployed by Home the same evening: c14dfd6, Pages run 49348710493 green, the URL 200.
- 14 Dec 2026, late: slide 13 from the CAD itself. The owner gave the module's STEP file in the session; `lis-module`
  1.2.0 (visuals-v0.4.0) samples its surfaces and its parts' real edges (296 000 grains, each with its face's normal):
  the mats' outlines, the cold box, the pipes and the injection block read as drawn parts, and the sheets are even. The
  published grains hold positions in whole millimetres, as LDFK's have since 2 Dec (Home for the owner: the CAD is the
  LHCb SciFi project's; anything finer waits for the owner's and the group's word); the builder dithers them as it
  draws. The STEP file is in no repository and on no release. Slide 13's still and the plates re-made. Before and
  after: Downloads/LPPM_fable/slide13_click_v0.3.0_live_vs_v0.4.0_CAD.png.
- 14 Dec 2026, late, the owner via Home: "lppm slide 3 is too static after a nice dynamic movie", "same for slide 8".
  - Slide 3: each of the four tiles shows its still at once and, over it, a muted slow-motion loop of the same shot of the
    aftermovie (`<LoopTile>`; lw_president_loop, lw_panel_loop, lw_mapping_loop, lw_gala_loop.mp4 on the talk's release,
    640×360, 0.14-0.40 MB each, 4-5 s, read forward and back with the speed easing to zero at each end, so the loop point
    has no jump). The aftermovie cuts every 0.5-1 s, so a real-time loop of a moment was not to be had: each loop is one
    shot interpolated to slow motion (ffmpeg minterpolate). The loops load while slide 2 plays, once the aftermovie has its
    buffer; in a GPU headless browser all four were ready during slide 2 and playing 1.2 s after the step. They are plain
    <video> elements, so the stage does not rest under them and the bed is not held. Stills only in print, the overview,
    the presenter window and when the stage's layer is not the live world.
  - Slide 8: the two photos push in by 6 % over 30 s with an ease that comes to rest, each toward its group, the second
    0.6 s later, then drift by about 1 % on two slow alternating eases (`<SlowDrift>`, CSS). The text does not move. The
    motion starts two frames after the photos are painted: started with the slide it put one black frame into the 7 → 8
    crossfade (measured: luma 19, 3, 21 …; now 19, 29, 35 … 56, as on the live deck).
  - Recordings: Downloads/LPPM_fable/slide2_end_to_slide3.mp4, slide7_to_slide8.mp4.
- 14 Dec 2026, night, the owner via Home: "slide 10 show like a heatmap with possible pentaquark channels in 3d where the
  output is". Slide 10 has one click. Before it: the AUGUSTAS schematic, as it was. On it: the schematic draws back to
  the top right corner (30 % of its size) and the field of channels comes up live over the whole frame: the library's
  `pentaquark-channels` 1.0.0 (visuals-v0.5.0), 27 b-hadron decay channels in five rows by the system a state would
  show in, a tile each; a tower's height and colour are the channel's status and nothing else (2 state observed,
  3 evidence, 4 searched without a signal, 10 decay seen with no search published, 8 proposed in print with the decay
  not yet published; no sensitivities, no yields). The towers rise in that order over about 8 s; the camera sweeps a few
  degrees to and fro and comes to rest at 230 s. Names beside the towers and the rows, the legend bottom right
  (`<PentaquarkChannelLabels>`: they follow the towers; without WebGL they stand where the rest pose puts them, over
  the plate). The table with a source per channel is the library's `pentaquark-channels/input/channels.json`; the
  research that made it is in the facts bank (ids on the slide).
  - The owner's line, via Home, top left, 10 s after the click (at once in print and on a back-step): "At today's pace
    (9 channels in 11 years), the 18 open channels take about 23 years." Fact `lhcb-pentaquark-channel-pace`: 9
    channels with a published analysis between arXiv:1507.03414 (13 July 2015) and December 2026, 11.4 years, 0.79 a
    year; 18 open; 18 / 0.79 = 23. It counts channels, not papers; with only the 5 channels that gave a signal it is 41.
    The owner's line as Home sent it had 8, 17 and 24: the review before the library's tag found two published
    decays the table lacked (Λb⁰ → χc1 p π⁻, searched without a signal, 2021; B⁰ → J/ψ p p̄, seen, 2019), and the
    line's numbers follow the table.
  - Public sources name 18 open channels (10 + 8), not the "20+" of the proposal, whose own list is not public: the field
    shows what is in print.
  - Without WebGL the plate of a slide is the slide before its click (plates are per slide), so the click would show
    the names over black: there the field at rest stands as a picture (`public/figures/channels_field.jpg`, the
    library's golden shot of the preset `look`, which is also the labels' pose), and the names come up by the clock.
    The same in print. Seen under `?stage-force=no-webgl2`.
  - The library's review before the tag (Opus, two passes) changed what is seen: the open tiles' grains no longer rise
    as high as a tower; the legend's words ("no search published", "decay not yet published", the date, the sources);
    Λb⁰ → Λc⁺ D⁻ K̄*⁰ has its bar; rows with tall towers stand further back, so no tower covers a name; the same
    light on a weak GPU.
  - Recording and still: Downloads/LPPM_fable/slide10_click_channel_field.mp4, slide10_channel_field.png. In a GPU
    headless browser the worst frame of the click was 50 ms; no console error.
- 15 Dec 2026, the globe on Fable (the owner picked it, 15 Dec; before: 8 Dec "focus on europe - earth spanning the frame",
  "sharper globe points"; 13 Dec "Make UK better resolved and the earth less blurry overall"). Slides 6 and 9 now draw the
  library's `globe` 2.0.0 (visuals-v0.7.0); the talk's own `collab-globe` (setup/globe.js, view.js, bake/, its two data
  files) is gone.
  - The Earth: grains placed by the library's bake and drawn as crisp 2 px discs: coasts as lines (Natural Earth 1:10m over
    Europe and Japan), the land as an even field lit by its height and its slopes (NOAA ETOPO5: the Alps, Norway, the
    Caucasus read), lake shores, a faint graticule over the sea, a thin lit limb. No border but Lithuania's.
  - Slide 6: the Earth appears outward from Europe; the institutes light from CERN outward over about 4 s, a spark from CERN
    to each, a ring as each lights; Vilnius last, larger, and with it Lithuania's outline turns white and a slow beacon
    starts. The camera pushes in for a minute (dist 7.1 to 6.5: the Earth spans the frame); the globe turns 14° and then
    creeps at 0.03°/s, so Europe stays in the frame however long the slide is up. The click's four lines stand in the sky,
    top left (read at 1280×720 after a Zoom-like encode).
  - Slide 9, one movement: through black (<BlackDip>) to Europe close; a packet of light leaves Vilnius for Japan
    (Penta-Charm), one for Brussels (MSCA), two dashed arcs to Brussels draw with no packet (the ERC proposals); from 3.4 s the
    globe turns and the camera draws back after the long packet, to Vilnius and Japan in one view at 10 s. There a packet
    leaves for Japan every 7.5 s and for Brussels every 3.4 s, the far end pulsing as each lands. The three names follow
    their arcs (<VisualPin>) and come up as the camera draws back (5.6, 6.4, 7.4 s; CSS, at once in print).
  - Slide 9's first path key (0.7 s) is the pose of the slide before it, held while the page goes to black: when slide 8's
    pose changes, that key changes with it.
  - On the Mac (tier 1) every grain is drawn: 154 100, within the stage's 160 000. 60 fps on the RTX 5080 (d3d12) at tier 0
    and tier 2; not measured on the Mac.
  - Before and after: Downloads/LPPM_fable/globe/.
- 15-16 Dec 2026, four more slides on Fable (the owner via Home, 15 Dec: "Yes to all for fable visuals"), through the
  visual library at visuals-v0.8.1 (the globe session did slides 6 and 9 on visuals-v0.7.0 at the same time):
  - Slide 1, the cover: `pentaquark` 1.1.0. A cloud stands first; five quarks condense in it and light in turn, the
    gluons draw them together, the cloud's rim closes into the skin (7.6 s) as the camera comes in through the cloud;
    then a slow drift for five minutes, the form turning on. The quarks are lit bodies of even grains, not soft
    discs. The preset keeps every quark in the frame and off the title for as long as the slide is up, so the
    particle ends about 22 % smaller on screen than before (dist 13.9, was 10.8, where a quark crossed the title and
    left the frame). 97 600 grains at tier 0, 73 200 on the Mac's tier 1.
  - Slide 7, the group: the library's `hex-board`. The same portraits and names (setup/team.ts, public/team/) as
    solid hexagonal tiles in the world, drawn after the stage's post-processing: a flat colour is 0 levels off the
    photograph (the library's fidelity check, with this deck's stage options). The same seven states and six clicks:
    a year's people fly in from behind the board, turning; on a direction's click its people come forward together
    on the left and the rest of the board steps back to the right. The board has its own station (`team`, 20 units
    to the globe's right): from slide 6 the camera pans across in 2.2 s, the globe leaving the frame on the left,
    and the first year's tiles fly in as it arrives (`arrive: 1.1`). The globe keeps its step until slide 7's first
    click, so it is seen to leave; from the board's place it is out of the frame.
  - Slide 8, the students: the two photographs stand in the world 16 units behind the board (`photo-panel`); the
    camera flies to them through the board as its tiles draw apart (3.2 s), the number and the route come once it is
    there, and the photographs push in and drift as `<SlowDrift>` did. Back to 7 is the same flight reversed.
  - Without WebGL, in print and in the overview, slides 7 and 8 show the DOM honeycomb (its clicks work) and the DOM
    photos as before, on a black ground (`.dom-only`): the plates and stills of these slides hold the world's board.
  - Slide 10, AUGUSTAS: the library's `augustas-flow` in place of the SVG schematic. Three terraces in grains (the
    physics tools, the agent's loop, the physicists' four gates), the data streaming in, calls and answers as runs
    of grains, a gate releasing a result or routing it back, the provenance log as a row that fills, a schematic
    spectrum. The words are the SVG's, each beside its part (`<AugustasLabels>`). The click is one movement with no
    camera move: AUGUSTAS draws back behind the field's far right corner and its output runs as one stream along the
    ground into the field of channels, which is unchanged (`pentaquark-channels` 1.0.0, its labels, the legend, the
    owner's line). The slide now enters through a black dip, as slides 11 and 12 do (it keeps `globe: 2` in its
    `steps:`, so slide 9's globe darkens with the dip; from the channels' station the globe is not drawn).
  - Slide 11, the three pictures: `pentaquark-interiors` 2.0.0. The molecule is two bodies apart, circling, bunches
    of grains crossing between them; the compact state five quarks in one tight skin with gluon curls; the
    hadroquarkonium a c c̄ core in a small skin inside a wide faint cloud with the light quarks far out. The camera
    stands closer (the three across two thirds of the frame). Facts and notes unchanged.
  - The fades through black of slides 10, 11 and 12 hold the camera still while the page darkens (three hold keys:
    with one, the path's curve swung back before leaving), and the words of slides 10 and 11 come as the black opens.
    Slide 12's hold key follows slide 11's new pose.
  - The talk's own `pentaquark-cc`, `interior` and `<AugustasFlow>` went (setup/pentaquarkcc.js, setup/interiors.js,
    setup/AugustasFlow.vue): the library draws them.
  - Measured in a GPU headless browser (RTX 5080, d3d12, 1920×1080, built deck, both sessions' slides together), all
    15 slides with every click, the worst frame of each step: 16.8 ms on every slide change and click of slides 5 to
    9 and on slide 10's click (entering slide 10: 33 ms once, was 267 ms); 33 ms entering slides 4 and 12; 50 ms
    leaving slides 1 and 2. No console error, no lost context, the pixel ratio 1 throughout.
  - Slide 3 (Home's finding, 16 Dec): with the world drawing under the four looping tiles the stage's frame-rate
    guard stepped the pixel ratio to 0.5 within about 5 s and kept it for the rest of the deck (the deck before this
    change did the same in a headless walk). `<RestWorld>` (setup/RestWorld.vue) rests the world under slide 3 as a
    covering clip does; in the walk from slide 1 the pixel ratio is 1 and the guard 0 on every slide to the end. A
    guard that recovers is the engine's plan after the talk. On the Mac: `window.__stage.state().dpr` on slide 6.
  - Stills 01, 07, 08, 10 and 11 re-made (`shots --stills`), and all ten plates re-recorded at --max 30 (115.7 MB in all,
    the largest 14.9 MB; slides 8 and 10 now have a world to record, they were black). Without WebGL
    (`shots --force no-webgl2`, every click): slide 7 shows the DOM honeycomb and its six clicks work, slide 8 the DOM
    photos, slide 10 its plate with the words at their parts and, on the click, the field as a picture (this deck's
    own still of the click) with the channels' names.
  - The library's 0.8.0 drew slide 7's names in a fallback typeface where the deck's font arrives after the stage
    boots (seen against the DOM honeycomb in the comparison stills); 0.8.1 (`hex-board` 1.0.1) draws them again once
    the font is in.
  - Before and after (stills, recordings, side-by-side comparisons): Downloads/LPPM_fable/slides_1_7_10_11/.
  Rehearse on the Mac (tier 1): the cover from a cold load; 6 → 7 and the six clicks; 7 → 8 → 7 → 8 → 9; slide 10's
  entry, its click and a back-step; 10 → 11 → 12.
- 16 Dec 2026, the owner (via Home, then in the session), in order: "time the LHCb detector slide with a culmination in
  the audio (something like uzsikrauk karjerai) and a collision sound (clean, low-tone boom, but substantial)"; on the
  first version (on the detector slide, deployed 7a8b287) "for audio has to be slide 14, boom is too short and not
  substantial, no suspence, and not slide 12 or 11"; "Also need a slide on veritasium paper" (e390c4a); "Also can use
  that blender rendered scifi" (9e081e1); "there was a slomo effect both in sound and collision then clean low tone bang
  impressive" (the Tokyo talk's finale, 13-14 Nov); "See if overall flow and quality is pristine"; "We can show scifi
  module directly and only at the very end the full detector. Will be bigger impact. With this zoomout from close up".
  Now (15 slides, 15.5 min timed):
  - Slide 12, new: the Veritasium frame (LDFK's figures/veritasium.jpg: the review's first page as the video shows it),
    pushing in slowly (<SlowDrift>), "Veritasium / over 5.5 million views" top left (the owner's count of 1 Dec; it only
    grows), slide 11's three interiors dimmed behind it, at slide 11's last pose. The video: youtube.com/watch?v=uXuQF_PPg5U;
    the paper: physics-open-mc-overview-2026. The count is not in the facts bank: `facts add` refuses while
    `lhcb-week-vilnius-media-reach` has no public source (VU's report is the owner's file).
  - The detector slide is gone (the full detector is first seen in slide 14's clip, drawing back from a SciFi module).
    Its "SciFi" and three numbers (over 11,000 km of fibre, 12 layers in 3 stations, 256 cold boxes) are on the module
    slide (13), top left, as the black opens; that slide's path starts from slide 12's pose (three hold keys).
    The detector slide as it was: /tmp only (git history: e390c4a).
  - Slide 14, the outlook: `lhcb_to_fcc6.mp4` (49.4 s): Licėjus' recorded close taken again with the collision in slow
    motion, as Tokyo's finale was (a Fable subagent; the patches to Užsikrauk karjerai's deck and the takes' reports in
    videos/recipes/): the Blender-rendered SciFi module with the flag turning to grains, the camera drawing back to the
    whole of LHCb (10.8 s), then in on the interaction point (12.2-17.1 s); the world falls to a twelfth of its speed
    from 17.1 s, the bunches (brighter: white needles) meet at 18.08 s (frame 904) with the camera 8 units away and
    arcing round, held to 20.3 s, back to full speed by 24.4 s; the debris' first light on the detector at 22.22 s, as
    the camera pulls back with it; the same end frame (SSIM 0.995). A first take (lhcb_to_fcc5, the wide camera)
    read as a stall. In the earlier cuts the crossing was at 17.42 s (lhcb_to_fcc4): the hit had been on the bloom.
  - The music (`public/audio/starfire_lhcb.m4a`, scripts/starfire_lhcb.py): the bed plays through the clip's opening
    and fades out from 5.5 s as the file comes in by a 5 s cross-fade from 6.2 s: Starfire's crescendo (Karjera's
    starfire_finale.m4a, the master's cut; the bed leaves this part out), the music pulling back under the riser, 0.14 s
    of silence, the boom on the crossing (the file's 11.86 s), then the music rising from silence through the slowed
    debris into Starfire's 1:37.4 arrival as the debris reaches the detector (the file's 16.0 s on the clip's 22.2 s);
    about 12 s down to the bed's loudness, then the bed itself, sample for sample (12.5 min). Played at 0.85 on slides
    14-15, where it sounds as the bed at 0.15. The drop counts on the clip's clock (`at` 18.05, `hit` 11.86; the stage
    nudges the clip's rate to the music). A second tag on slide 14 holds the bed at 0.15 (the review: the first tag's
    arrive raised it toward 0.85 until the clip started).
  - The boom and the riser (audio/, scripts/lhcb_boom.py, synthesised): 9e081e1's, which the owner called nice: an
    85 → 31 Hz body over ~2 s, its saturated partials, an octave and a 210 → 90 Hz knock for laptops and Zoom, a thud,
    a thunder-like roll, a 4 s dark room; the riser noise swept 70 → 700 Hz with a sine rising 30 → 62 Hz.
  - 17 Dec, the owner after the deploy of 7a50874: "a slightly longer boom sound, and don't quiet the soundtrack that
    much, it's a bit of a junp"; "timing and animation is all good, zooming in is really good, boom can continue a bit
    with the music". The boom 12 s (its body decaying over 0.8 and 3.4 s, the roll over ~5.5 s, a 7 s room; it was
    6.5 s): as played it stands clear of the music for about 2 s, is level with the rising music at 3 s and stays 4-8 dB
    under it to 9 s. The music no longer falls away: 4 dB down under the riser (was 10), -9 dB in the breath before
    the hit (was silence), back from -6 dB after it (was from silence).
  - 17 Dec, the owner: "Don't need the text \"lithuanian teams in drd...\" that line, Just \"LHCb Vilnius is a stepping stone
    to Lithuania's long term future in particle physics\" something like that". Slide 14's three lines at the clip's end:
    "LHCb Upgrade II, planned from 2036", "FCC decision possibly in 2028", "LHCb Vilnius is a stepping stone to
    Lithuania's long-term future in particle physics" (his words; the DRD teams are in the notes, to say if asked).
  - Levels as played (BS.1770 momentary, 400 ms): the bed about -33 LUFS; round the crossing the riser and the music
    about -28.5; the boom -13.6 (+14.9 LU; the aftermovie's loudest moment is -10.5); through a 150 Hz high-pass (a
    laptop) -23.1 (+8.6 LU); through Opus 32 kb/s 16 kHz mono (a Zoom-like path) -13.8 (+14.9 LU), with the high-pass
    as well +9.0 LU; the file's true peak -2.0 dBFS.
  - Measured in a GPU headless walk with the sound captured (13 → click → 14, back, → 14 again): the boom +17.8 and
    +22.5 ms after the crossing frame, the clip's rate 0.968-1.009 during the build, no frame over 27 ms, no console
    error, the captured sound matching the file (r 1.0000).
  - The review (saved workflow `talk-review`, lenses copy, unslop, visual, state; 15 findings verified, 3 rejected) and its
    fixes: type to the 18 px floor (slides 3, 4, 5, 6, 8, 9, 11, 12; slide 6's reach lines on a soft dark ground over the
    globe's rim); slide 10's AUGUSTAS labels (part names and "observed/predicted" hidden, the terraces' names larger);
    "~12 million potential audience" (was "combined": the source's is a potential audience), "CERN's Director for Research
    and Computing", "Quantum Zeitgeist (international)"; slide 10's line "9 channels searched … the 18 channels with no
    search" (the legend's words); slide 14's lines without colon glosses ("Lithuanian teams in DRD1, DRD3 and DRD6", "FCC
    decision possibly in 2028"); LRT's programme names quoted; slide 15 without `start` (a reload there replayed the hit);
    stale notes and headmatter comments. Slide 11's three names were the stage's canvas labels, drawn at weight 600
    before any Space Grotesk face had loaded (the deck bundles 400, 500, 700): now words on the page pinned to the forms
    (`lppm-pins`, setup/pins.js, and the library's <VisualPin>), in the deck's face. A toolkit fix (labels drawn again
    once the font is in) is the lasting one.
  - Slide 10's click (the owner: "Yes for slide 10"): of the 27 channel names (7-12 px) only the observed and evidence
    channels keep theirs, as their final states (J/ψ p K⁻, J/ψ p π⁻, J/ψ p p̄, J/ψ Λ p̄, J/ψ Λ K⁻; the b hadron is in the
    notes), with three rows' names and the legend, all at 18 px or more, none overlapping (styles/index.css: the block
    "slide 10's click"; its :nth-child selectors follow the library's child order, rows 1-5 then the 27 channels in
    channels.json's order: revisit after a pin move). The legend's note on dates and sources is in the speaker notes.
  - The owner on 9e081e1, via Home (16 Dec): "Boom is nice but it was not on bunch crossing but on first interaction
    with detector. I want slowmo effect and the sound on bunch crossing". So the boom is 9e081e1's again (audio/
    lhcb_boom.wav and lhcb_riser.wav, scripts/lhcb_boom.py from 9e081e1; the Tokyo-style glide tried in between is gone),
    and the sound follows the picture: the riser and 0.14 s of silence end on the crossing, the boom hits there, and the
    music rises from silence through the slowed debris into Starfire's arrival as the debris reaches the detector
    (scripts/starfire_lhcb.py: CROSS, DEBRIS). The bed plays through the clip's opening and cross-fades into the
    crescendo from about 7 s.
  - Recording: Downloads/LPPM_fable/audio/slide13to14_slomo_crossing.mp4 (the screen and the sound Chromium played),
    preview_slide14_crossing_30s.mp4, and the crossing frames of lhcb_to_fcc6 (18.08 s) and lhcb_to_fcc4 (17.42 s).
  Rehearse on the Mac with Zoom sharing on: 13 → 14 (the build, the breath, the hit on the crossing, the slow debris);
  the hit's level in the room against the aftermovie.
- 17 Dec 2026, the owner: "In lppm i want text showing different parts of Augustas". Slide 10 before the click now names
  every part of AUGUSTAS, at 18 px or more, none overlapping another word or a part: the three layers, the four tools
  (Datasets, Calibration, "Amplitude fit / on GPU", "Anomaly / statistics"), the agent's four steps (Plan, Call tools,
  Verify, Document), the four gates ("Analysis / strategy", Blind results, Unblinding, Publication), LHCb data, Pentaquark
  spectrum, Provenance log; the spelt-out name at 18 px (it was 16.8). The review of 16 Dec had hidden the part names
  (the library sets them at 12 px on the terraces, where at 18 px they ran into each other: the columns are ~122 px
  apart). Now a gate's and an agent step's name hangs under its terrace's front edge, a tool's stands in front of it,
  the three long ones on two lines; the tools' second lines cross their terrace's front edge (no deeper band there),
  under a dark halo. The names come up with their terraces, stand at 0.8, and turn full white with a glow while their
  part is lit: a tool while it works, the agent's steps as its light goes round, a gate as the result reaches it
  (flickering when it routes back); "Pentaquark spectrum" as a result lands. They go out in the first part of the
  click's draw-back; the click, the field and the pace line are unchanged. The form is unchanged (same grains and
  places), so plates and stills stand. Without WebGL the words stand at the plate's held last frame (the path at 30 s),
  before the click; at the rest pose after it. Talk-side only (no pin moved): setup/AugustasWords.vue,
  setup/augustasWords.js; the library follow-up is noted under Talk-owned code. GPU walk 9 → 10 → click → 11 and back
  (RTX 5080, d3d12, 1920×1080, dpr 1): worst frame 16.8 ms on every step, the guard 0, no console error but headless
  Chromium's Wake Lock refusal. Read at 1280×720 after a 1.5 Mbps zero-latency encode: every name. Before and after:
  Downloads/LPPM_fable/augustas/.
- 21 Dec 2026, given at LPPM2026 on the owner's MacBook Pro (M2), HDMI to the room, shared to Zoom; the Zoom share was
  stopped and started again during the talk. The owner: "visuals and all were smooth. The sound I checked before, it
  was ok, then only the video sound worked and no proper soundtrack." Investigation, branch `talk/lppm-sound-diagnosis`
  (no deploy, no engine change). Still unknown: web link or zip; Chrome or Safari; one window or the presenter view;
  whether the bed was heard on slide 3 and the hit on slide 14.
  - What the deck ran: slidev-addon-stage v1.0.0-rc.8 (commit 6bd8ca6). The music is a plain `<audio>` element per
    track (packages/stage/stage/soundtrack.js:395, `new Audio(u)`); the AudioContext is read only as a clock. The built
    index.html has no createMediaElementSource. So Licėjus' cause (2 Dec: music through Web Audio, a context that stays
    on the output it opened on) does not apply as it stood: in Chrome and Safari the music and the clips are the same
    kind of element and follow the default output the same way.
  - The asymmetries in the engine that can give "clips with sound, music silent":
    1. The music plays only in the audience window (components/StageSoundtrack.vue:57, `live()`); the clips play with
       sound in the presenter window as well (slidev-addon-videos VideoPlayer.vue:656, `isLive` takes `presenter`). In
       the presenter view each clip sounds twice and the music once.
    2. The music's play() needs a press in the audience window. When Chrome refuses it, the engine logs a console
       warning and waits for the next press in that window (soundtrack.js:226, `m.pending`); presses in the presenter
       window never reach it. Nothing on screen says so.
    3. The clips start muted and unmute (VideoPlayer.vue:412). Without a press, Chrome pauses a clip on the unmute
       ("Unmuting failed and the element was paused instead"), but slide 14's clip is `muted` and plays without one.
       Slides 6-15 have no unmuted clip, so from slide 6 on a window without a press looks right and is silent.
    4. The bed is one long-lived element (started on slide 3, paused on 4-5, started again on 6, playing to 14); a clip's
       element is detached and loaded again for its slide, and starfire_lhcb.m4a is loaded fresh on slide 13. If an
       output change (the Zoom reshare) left an element that was already playing on the old output, only the bed would
       be lost; the clips and the finale (made later) would sound. Not reproducible on this machine.
    5. Levels: the bed at 0.15 is -33.3 LUFS, the clips -16.0 to -16.3, the finale's first minute at 0.85 -27.0 (BS.1770
       integrated, ffmpeg ebur128). The bed is 17 LU under the clips: anything that turns the whole browser down (macOS
       lowering other apps' sound during a Zoom call, as users report; the room's volume set for the clips) loses the
       bed first while the clips stay audible.
  - Reproduced (scripts/sound_probe.mjs; Chromium 1217 on d3d12, Chrome's own autoplay rule; reading the page through
    CDP with userGesture false, since Playwright's page.evaluate is itself a gesture; the stage's tools launch with
    `--autoplay-policy=no-user-gesture-required`, packages/stage/bin/lib/chromium.mjs:40, so no earlier walk could
    have met a refusal):
    - one window with one click, on the live site and on the zip opened as file://: the bed plays on 3 and 6-13 at
      0.15; on 14 the finale's file takes over at 0.85 and plays on into 15. The engine's logic is sound.
    - presenter window driving, one click in the audience window: the same, and each clip also plays with sound in the
      presenter window.
    - presenter window driving, no press in the audience window: every music play() refused (NotAllowedError) on 3, 6,
      14; the audience window's aftermovie and LRT clips paused at their first frame; the presenter window's clips play
      with sound. Fits the sound, not "visuals smooth" (unless the audience window got its press after slide 5).
    - the audience window reloaded on leaving slide 5, driven from the presenter window afterwards: from slide 6 to the
      end every music play() refused, the picture right (slide 14's clip plays, muted), no sound but clips' from before.
      (Real Chrome may carry a page's activation over a reload and may allow sound on a site the browser has often
      played sound on (its media engagement score, likely high for the github.io site, not for file://): so on the web
      link a reload is less likely to silence it than here.)
  - Ranked, by what the owner answers:
    - Bed heard early (slide 3 or 6), gone after the Zoom reshare, the hit on 14 heard: 4 (an output change left the bed's
      element on the old output), then 5 (Zoom's ducking from the reshare on).
    - Bed heard early, gone after the reshare, the hit on 14 also missing: the audience window lost its press (reloaded
      or reopened during the reshare) with the presenter window driving (2, 3); then 5.
    - Never heard any music, one window: 5 (levels; the check before was without Zoom in the call), or Safari's gesture
      rule (not testable here: Playwright's WebKit on Linux does not enforce Safari's policy).
    - Never heard any music, presenter view: 1-3 (no press in the audience window); with the zip the projector's clips
      would have frozen, with the web link Chrome's media engagement may have let them play.
  - Proposed for the toolkit (a tools session builds it; Home decides):
    1. A sound status the presenter can see: the audience window reports over a BroadcastChannel whether the music is
       playing, refused (waiting for a press), paused or silent, its track and level and the output's name; the presenter
       view shows it as one line, and the audience window shows "Click once to enable sound" when a play is refused (not
       under the recorder).
    2. One window owns the sound: the window that has had a press plays the music and the clips with sound, the other
       plays the clips muted (ends the doubled clips; a presenter-only setup still works).
    3. On an output change (stage/sound.js watchOutputs already sees it and badges it): the playing music element is
       restarted on the new default output (its source set again, seeked to where it was, played); the same for a
       clip that is playing.
    4. A gesture-honest test: the walk with Chrome's own autoplay rule and CDP reads without a gesture, in two windows.
    Built the same evening (the owner: "Go ahead"): 1, 3 and 4 in presentation_tools' release/v1.0.0-rc.10 (3ea5061,
    a1f5fed: the presenter's sound line, the audience's "Click once to enable sound" while the music is refused, the
    music and clips moved on an output change, `SLIDEV_STAGE_AUTOPLAY=gesture`); 2 on `fix/sound-armed` (e2e6450): the
    audience's report says whether it has had a press, the presenter's line says "No press in the audience window
    yet" from the cover on, the audience's hint shows while a presenter's window is open, and the presenter's window
    plays its clips muted once an armed audience window reports (venue scenario `clips-heard-once`). Not tagged; LPPM
    stays on rc.8 (given).
  - For the talk and the next ones: the bed at 0.15 is quiet for a room; with Zoom in a call, listen to slide 3 and to
    slide 14's hit before the session. After any reload or reshare, one click in the projected window.
- Known engine note: plate 09 is "cut off unsettled at the recorder's --max" (also at --max 180).
  Slide 9's world is dimmed to black under the honeycomb, so the plate is black either way; the
  warning does not fail `ready`.
- Deferred minors (lis-pulse ramp and back-step details) are listed in the hand-off of 7 Dec.
- `pnpm talk deploy` records each deploy in `.git/talk-status/lppm.json`; `pnpm talk status` shows it.

## Arc

Run sheet A (the owner, 10 Dec 2026), reordered 13 Dec (the students after the honeycomb; "11 should be after 7": the
directions merged into the honeycomb as clicks 4-6): 15 slides (16 Dec: the Veritasium slide in, the detector slide out). A quiet Starfire bed from the globe on; the
aftermovie and the LRT clips have their own sound.

1. Cover: Tokyo's pentaquark gathering out of a cloud as the camera comes in (the library's `pentaquark` 1.1.0); title and name. 0.3 min.
2. The LHCb Week aftermovie, whole (2:28). 2.5 min.
3. The week beyond the sessions: four stills and the social programme as names. 0.5 min.
4. LRT Labas rytas, Lietuva (with sound). 1.0 min.
5. LRT Panorama (with sound). 0.8 min.
6. The globe, close on Europe, Vilnius last; the click: four lines on LHCb Week's media reach. 1.2 min.
7. The group's honeycomb live in the world (`hex-board`, after LDFK's), a click a year (clicks 1-3), then the three
   directions on the same board (clicks 4-6: Spectroscopy, Detectors, Data). The camera pans to it from the globe. 2.7 min.
8. Students: two of VU's photos of the 2026 summer students at CERN, standing in the world behind the board (the
   camera flies to them through its tiles); "13 VU students at CERN, summer 2026"; "course · CERN · thesis". 0.8 min.
9. Projects as arcs from Vilnius: Penta-Charm, MSCA (PHANTOM), ERC (two proposals). 1.2 min.
10. AUGUSTAS at work, in grains (`augustas-flow`); the click: it draws back and its output runs into the field of 27
    pentaquark search channels by status, then one line on the pace. 1.3 min.
11. Results: the three pictures of a pentaquark's inside; "Penta-Charm / Lithuania · Japan". 1.0 min.
12. The review with VU's Faculty of Mathematics and Informatics as Veritasium showed it; "Veritasium / over 5.5 million views". 0.4 min.
13. The module's end through black (the first sight of the SciFi: "SciFi" and three numbers), the camera moving slowly round it, the light injection pulse; "LIS" beside the block. 1.2 min.
14. A look to the future: the clip from a SciFi module out to the whole of LHCb (first seen here), its collision in slow motion on the music's arrival and the hit, then the LHC and FCC rings, then the same rings live, turning slowly; "Thank you". 0.8 min.
15. Credits, over the rings dimmed.

Slide 14's clip ends on three lines (Upgrade II, detector R&D, the FCC decision), the rings' names, then "Thank you".

## Figures

Every number on a slide, with its source. Search the facts bank first
(`pnpm talk facts search <words>`); cite its ids in the slide notes as
`<!-- facts: id1, id2 -->`.

| Value | Claim | Source (URL) | Accessed | Fact id | OK / CHECK |
| ----- | ----- | ------------ | -------- | ------- | ---------- |

## Talk-owned code

Files of this talk's own (setup/, styles/, vite.config.ts) and what each does.
A piece a second talk needs moves to the shared kit instead of being copied.

- From the library since 15-16 Dec (visuals-v0.8.1): `pentaquark-colour` (the cover; was `setup/pentaquarkcc.js`),
  `hex-board` and `photo-panel` (slides 7 and 8; the people handed in from `setup/team.ts` in `setup/main.ts`, where the
  seven states of slide 7's clicks and the parted board of slide 8 are listed), `augustas-flow` (slide 10; was
  `setup/AugustasFlow.vue`), `pentaquark-interior` (slide 11; was `setup/interiors.js`). Slide 10's words are the talk's
  own since 17 Dec: `setup/AugustasWords.vue` (the library's `<AugustasLabels>` with the twelve parts' names, lit with
  their parts) and `setup/augustasWords.js` (`augustas-flow` registered again, wrapped: it sends where those names stand
  and the parts' lights). Library follow-up: both into `<AugustasLabels>` and the builder's pins, then these two go.
- From the library since 14 Dec (`slidev-addon-visuals`, visuals-v0.7.0 since 15 Dec; `stage:check --types` lists them): `globe`
  (slides 6 and 9, since 15 Dec; was `setup/globe.js`, `collab-globe`), `lhcb-shaded`
  (slide 12; was `setup/idetector.js`), `lis-module` and `lis-module-pulse` (slide 13; were the kit's `detector` on
  `public/data/lis-module.bin` and `setup/lispulse.js`), `lhc-fcc-rings` (slides 14 and 15), `pentaquark-channels`
  (slide 10's click). Their data come with the addon at `visual-data/`. `<VisualPin>`, `<VisualAfterClip>` and
  `<PentaquarkChannelLabels>` are the addon's components. To take a newer look: move
  the tag in package.json, `pnpm install`, check `git diff pnpm-lock.yaml` keeps every `path: /packages/stage`, review.
- Lifted from MasterTalk (rc.7), unchanged, a provenance line each: `setup/kgrains.js`,
  `setup/pentaquark.js` (`kpentaquark`, on no slide since 8 Dec), `setup/BlackDip.vue`; `public/figures/person_grains.png`.
  (`setup/globe.js`, `setup/view.js` and `public/data/globe.json` went on 15 Dec: the library's `globe`.)
- Lifted from LDFK, unchanged: `setup/HexTeam.vue`, `setup/HexTile.vue` (since 15 Dec only where the world does not
  run: slide 7's `.dom-only`), `setup/team.ts` (who, the year each joined, the alumni; also the live board's
  people), `public/team/*.jpg`;
  `public/figures/scifi.jpg`, `public/figures/lw_hall.jpg`.
- `styles/index.css`: the cover's title, `.world-name` (one word beside a thing in the world),
  `.full-photo`, `.team-lppm`, `.credits`; `.dom-only` (slides 7 and 8: the DOM board and photos where the world does
  not run), `.after-dip`, `.after-dip-text` (words that come as a black dip opens), `stud-in` (slide 8's words after the
  flight), `.pace-line` (slide 10's one line) and `.field-still` (slide 10's field as a picture where the world does not run).
- `public/data/space.json`: stations `cover`, `globe`, `lhcb` (`det`, the library's `lhcb-shaded`; cradles, floor),
  `lis` (the module's end `lis` and `pulse`), `results`, `rings` (the LHC and FCC rings, at [1000, 0, 0]), `channels` (slide 10's AUGUSTAS `aug` and the field, at [1200, 0, 0]), `team` (the board `team` and the two photographs `students`, at [220, 0, 0]).

- `setup/LoopTile.vue`, `setup/SlowDrift.vue`, `setup/motion.js` (LPPM's own, 14 Dec): slide 3's looping tiles and
  slide 8's moving photos; `motion.js` reads the stage's layer and Slidev's render context for both. The four
  `lw_*_loop.mp4` are in `videos/manifest.toml` as `generated` (no raw: made from the aftermovie's web copy).
- `setup/AtClipEnd.vue` (lifted from LDFK): the last slide's words at its clip's end.
- The globe's station in `public/data/space.json` holds one object, `{ type: globe, name: globe, arcsDelay: 1.3 }` (the
  forming on slide 9 waits for the black dip); everything else is the library's default. `.proj-pin` in `styles/index.css`:
  when slide 9's names come up.
- `public/figures/students_cern.jpg`, `students_alice.jpg`: VU's article of 3 Sep 2026 (fact vu-students-cern-2026-photos).
- `public/figures/channels_field.jpg`: this deck's own still of slide 10 at its click (`public/stills/10.jpg`: the field
  at rest with AUGUSTAS small behind it, at the labels' pose); copy it again when that still is re-made.
- `public/audio/starfire_bed.m4a` (MasterTalk's cut of Scott Buckley's "Starfire", CC BY 4.0).
- `public/audio/starfire_lhcb.m4a` (16 Dec): slide 14's culmination and the rest of the talk's music, the same track
  (scripts/starfire_lhcb.py, from Karjera's starfire_finale.m4a, this talk's bed and `audio/`); `audio/lhcb_boom.wav`
  (scripts/lhcb_boom.py, synthesised: the Tokyo finale's hit; not served). `lhcb_to_fcc6.mp4` (videos/manifest.toml; videos/recipes/):
  slide 14's clip. `setup/pins.js` (`lppm-pins`): slide 11's names. `public/figures/veritasium.jpg` (LDFK's): slide 12. `.vt-frame` in styles/index.css.

- 8 Dec 2026: redeployed 7cd603c (Pages run 48167118378 green, URL 200) with 18 stills and plates capped at 30 s
  (55 MB in all). iPhone 15 emulation, fallback forced (`?stage-force=no-webgl2`): slide 8 shows its still, then its
  plate. After one tap on slide 1, the aftermovie and both LRT clips (slides 2, 5, 6) start on arrival with sound.
  Opened straight on a clip slide with no earlier tap, a clip stays stopped, and a tap on it does not start it (no
  tap-to-play in the player; a toolkit item). On the day: tap the cover once before the aftermovie.

## Decisions

The owner's decisions, dated, newest last.

- 2026-12-07 (session): toolkit v1.0.0-rc.7, the new engine, as MasterTalk; rc.8 (clip-first
  loading, a Safari audio unlock) when Home releases it. Undo: `pnpm talk pin lppm <ref>`.
- 2026-12-07 (session): palette `classic` for the scaffold; open to change in the brainstorm.
- 2026-12-07, the owner's answers to the Brief questions:
  1. 15 min with questions (so about 12 min of talk).
  2. Run on the room machine, shared to Zoom, "optimized for video sharing" (Zoom's
     "Optimize for video clip": motion over sharpness). The deck must hold up as a video stream.
  3. Pictures: the LHCb Week aftermovie and photos. (Consent per person: assumed as for LDFK's
     portraits; confirm when the people are chosen.)
  4. The CERN membership bid: no.
  5. Takeaway: not answered; the default stands (Vilnius is an LHCb institute since 2024, a
     young group, hosted LHCb Week; students can join).
  6. No number on screen, at all.
  7. No music; the aftermovie's own soundtrack is the only sound.
  8. Reuse the point cloud, the globe, Karjera's road and the SciFi/LIS clip: yes.
- 2026-12-07, the owner: the purpose, "just be very excited about lhcb in lithuania"; the story
  is approach A, the film first (`docs/superpowers/specs/2026-12-07-lppm-design.md`); the
  presenting machine is his Mac ("It will be my mac").
- 2026-12-07, the owner: no road round Europe, no dive into Vilnius (7 slides, about 10 min).
- 2026-12-07, the owner: "need more on scifi lis" (four slides: SciFi in LHCb, CERN's photo, the
  flag clip, the module's end with the light injection parts and a pulse); "need a group
  picture", "I mean the hex interactive one from ldfk" (LDFK's slide 6, the honeycomb by year).
- 2026-12-07, the owner: "run and deploy"; Home gave main on rc.7. Deployed b7f3d73.
- 2026-12-08, the owner: the new order (globe, group, projects, AUGUSTAS, directions, LIS, outlook and thank you);
  "point where LHCb institutes are more resolved"; slide 8 "magnet is not visible, person looks a bit funny, the previous
  version was better in innoday, please reimagine this"; "Last slide should be something like lookout to the future";
  "some soundtrack (quiet) for the entire slide deck (after the coldstarter video)". Session's calls: Starfire (CC BY 4.0,
  already cleared in MasterTalk) at 0.15; the hall still dropped, its credits on the last slide.
- 2026-12-07, the owner: the cover is "some generic title with my name, maybe a pentaquark". The
  session's wording: "LHCb in Lithuania", "Mindaugas Šarpis, Vilnius University", over
  MasterTalk's pentaquark in grains. Undo: the cover's text in `deck.md`.
- 2026-12-08, the owner: "Need more info about LHCb week. Cultural programme, media coverage", then
  "Can take fron ldfk". Two slides after the aftermovie on a black world: LDFK's stills (President's
  greeting, AI Factory panel, Old Campus reception, gala dinner) with the rest of the social programme
  as names (skrabalai, Vilnius tour, Trakai, Molėtai Observatory); the trolleybus and the outlets'
  names. LDFK's counts (52 mentions, 11.9 M) left off: no number on screen. LDFK's two LRT clips
  (Labas rytas, Panorama; Lithuanian audio) not added: offered. Facts lhcb-week-vilnius-social,
  lhcb-week-vilnius-media. About +0.9 min (now about 14.7 min timed against 15 with questions).

- 2026-12-08, the owner, on the two slides: timing "No problem"; "Can have numbers" (the media slide
  shows LDFK's 52 mentions and 11.9 M summed audience; decision 6 lifted for this slide); "Can have
  with sound" (LDFK's two LRT clips after the media slide, Labas rytas then Panorama, published on this
  talk's release; the bed pauses under them as under the aftermovie); the gala still's caption stays;
  "Deploy".

- 2026-12-10, the owner via Home: run sheet A. The media slide (trolleybus, 52 mentions, 11.9 M) and the flag clip
  cut; the SciFi slide merged into LHCb as a click; a students slide before "Thank you" (the number 13 and the route).
  "Xicc not ours": no Ξcc⁺ anywhere in the deck. No membership or other-groups line (no facts given).
  Fact lhcb-vilnius-students corrected: VU says "the largest number of VU students", not "a record".

- 2026-12-13, the owner via Home: the full title ("LHCb in Lithuania - a stepping stone to active involvement in FCC
  experiments and detector development") as the cover's subtitle; on the SciFi click "how many km of fibers, how many
  individual planes and how many cold boxes"; "slide 14 belongs with overall group picture" (the students slide after
  the honeycomb); "slide 13 could be more resolved and dynamic, some panning, orbitting" held: "When I have fable
  tokens I will want to do the 3d renderings on fable, and everything else on opus".
- 2026-12-13, the owner via Home: slide 6 "a few numbers about national and international reach, ~12 million views,
  quantumzeitgeist report and so on"; "Make UK better resolved and the earth less blurry overall"; "7 -> 8 shouldn't be a
  strong jump like this"; "maybe we want something else like photos about these 13 students, not the hexes"; "11 should
  be after 7". Session's calls: the reach lines on a click; "combined audience", not "views"; the directions as clicks of
  the honeycomb (15 slides); two public VU photos.

- 2026-12-14, the owner via Home: "For LPPM whatever needed to be done on fable can be done now": slide 13 finer and
  moving, the last slide not static, slide 12's SciFi highlight as structure. Session's calls (the owner may undo each):
  the FCC ring stays orange, as in the clip it takes over from; the camera on slide 13 moves for 137 s, then the form
  turns ±4°; on slide 14 the rest pose stands a little right of the middle so "Thank you" and the three lines are clear
  of the rings; the credits slide shows the rings dimmed to 0.76; a credit line for OpenStreetMap (the rings' map is
  derived from it: its licence asks for it). Undo for all of it: `git revert` the adoption commit (the talk's own
  copies come back with it).
- 2026-12-14, the owner via Home: slide 10 shows the possible pentaquark channels "like a heatmap … in 3d where the
  output is", and the line on the pace (wording the owner's). Session's calls (the owner may undo each): height and
  colour carry the status only, since no public source gives a sensitivity per channel; the field takes the whole
  frame and the schematic stays, small, top right; the line comes 10 s after the click, when the open tiles are lit;
  18 open channels, as in print (the line's numbers follow the table). Undo: `git revert` the slide-10 commit.

- 2026-12-15, the owner via Home: the globe on slides 6 and 9 is the next visual on Fable. Session's calls (the owner may
  undo each): no country borders but Lithuania's (the relief gives the land its texture; borders bring disputed lines);
  no night-side city lights (they would compete with the institutes); the institutes light outward from CERN by distance,
  not in a random order, each with a spark from CERN (`sparks: 0` on the object turns the sparks off); slide 9 starts close
  on Europe and ends wide, so the Brussels arcs are seen large before the long one is followed (in one wide view Europe is
  small at the limb: Vilnius and Japan are 73° apart); Penta-Charm's arc still ends at Nagoya. Undo for all of it: `git
  revert` the globe commits (the talk's own copy and the v0.5.0 pin come back with them).
- 2026-12-15, the owner via Home: "Yes to all for fable visuals": slide 10 as a live world whose click grows into the
  channel field, slide 7 as a live 3D board flying on into slide 8's photos, slide 11's three interiors rebuilt so
  they differ at a glance, a stronger cover. Session's calls (the owner may undo each): the cover's particle about
  22 % smaller, so that no quark leaves the frame or crosses the title (larger: the `dist` of the cover's path keys);
  the board on a station of its own beside the globe, reached by a pan; faint dust round the board and the
  photographs (`ambient: 0.35`; black: 0); slide 8's words after the camera arrives; slide 10 entered through a
  black dip; the interiors keep Tokyo's tints (u light blue, d cyan, c rose, c̄ violet) and soft cores, the cover its
  colour charges and solid quarks. Undo for all of it: `git revert` the adoption commit (the talk's own copies and
  the SVG come back with it).
- 2026-12-16, the owner: the culmination and the hit on the outlook clip (slide 14), "a slomo effect both in sound and
  collision then clean low tone bang" (Tokyo's finale), a slide on the Veritasium paper, the SciFi module shown directly
  and the full detector only at the very end. Session's calls (the owner may undo each): the Veritasium slide after the
  three pictures (slide 12), over them dimmed, "over 5.5 million views"; the detector slide removed and its "SciFi" and
  three numbers moved to the module slide; the outlook clip taken again with the collision in slow motion (1/12 for
  3 s from just before the crossing, back over 4.2 s as Tokyo's `freeze`; the 2 s return is in /tmp only); the hit on
  the crossing (not the debris' bloom 4 s later), Tokyo's smooth gliding tone, at the aftermovie's loudest; a breath in
  the music before it; Starfire up from nothing over 6.5 s as the bed fades out (Tokyo's entry); the review's wording
  fixes, slide 10's line in the legend's words. Undo: `git revert` the commits of 16 Dec.

## Verify

```bash
pnpm talk check lppm     # videos:check, stage:check, a build into /tmp/talk-lppm/site
pnpm talk review lppm    # check, then shots of the changed slides and a contact sheet
pnpm talk ready lppm     # before the venue: lint --release, check, shots, preflight, venue --dry-run
```
