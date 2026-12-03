# CERN ir LHCb · Vilniaus licėjus (talks/2026_12_02_Licejus)

The notes for this talk. Sessions read this file first, then the root
CLAUDE.md. Keep it current: Status after each deploy, Decisions as the owner
makes them, Figures as they are checked. The repo is public: private context
goes to ~/.local/share/outreach_talks/briefs/licejus.md, never here.

## Brief

Private context: `~/.local/share/outreach_talks/briefs/licejus.md`.

- Event: the career day at Vilnius Lyceum, the owner's own school, as an alumnus (owner, 1 Dec 2026).
- Date and slot: 2026-12-02, 12:00–12:50; **about 45 min with questions**, so a talk of about 30 min.
- Audience: grades 9–12, choosing whether to take physics.
- Language: Lithuanian slides and notes (`lang: lt`); spoken Lithuanian.
- Screen: not known; 16:9 assumed (a school projector), the owner's MacBook.
- Ask (owner, 1 Dec): "Just a generic CERN / LHCb introduction. With the soundtrack, resembling uzsikrauk karjerai
  and tokyo embassy talks"; "can have elements of my life story"; "like the map we did in uzsikrauk karjerai"; "Do the
  entire talk to completion … don't have too many iterations".
- Look: the Tokyo talk's (v0.11.0, classic palette on near black, one caption a slide, bottom left).
- Banned (house rules): marketing lines, unsourced numbers, "CERN invented the touchscreen", "we built the SciFi".

## Status

- Branch `talk/licejus`, worktree `.claude/worktrees/licejus` (`pnpm talk open licejus`)
- URL: https://mindaugassarpis.github.io/cern_outreach_talks/2026_12_02_Licejus/
- 2026-12-01, late night: **Deployed:** commit da3b7b1, Pages run 46741020811 (success), URL 200, the live walk passed;
  `talk ready` passed with the plates of the current order (22 slides). The close's clips (close6, close_thanks6) at
  -16 LUFS for preflight, played at volume 0.5 / 0.55 (the offline mix's level). Not heard by anyone: the close's new
  mix, the bed's 10 s fade on slide 21.
- 2026-12-01, night: **Deployed:** commit c382aaa, Pages run 46715256761 (success), URL 200, `ready` passed: the
  Lyceum zoom (slide 2), the English names, the group photo hidden, the low hit on both collisions, Starfire even, the
  plates of the new order. Not heard by anyone: the hits and Starfire at 0.3.
- 2026-12-01, evening: **Deployed:** commit 143b3bb, Pages run 46696317455 (success), URL 200, the live walk passed;
  `ready` passed. close2.mp4 on the release: the close recorded again with the person beside LHCb at weight 0.3 (the
  owner: "don't like the extremities and head glowing on this one"); the plates are unchanged (close is a clip slide).
- 2026-12-01, later: **Deployed:** commit d47edcb, Pages run 46653890357 (success), URL 200, the live walk passed;
  `talk ready` passed with the plates: 12 of the reordered deck on the release (sizes checked), for a machine without
  WebGL (lhcb.mp4's slide has none: a library clip, played as itself).
- 2026-12-01, afternoon: **Deployed:** commit 3baa3d2 (the owner's review, Decisions), Pages run 46650634066 (success),
  URL 200, the live walk passed; `talk ready` passed with nothing skipped but the plates (none: the old ones were of the
  first order and were dropped) and the pptx. On the release, sizes checked: vilnius_zoom, data2019e, route_0 … route_6,
  close_thanks2 (the road's and the thanks' clips at crf 18, at most 8 Mbit/s: preflight's 10 Mbit/s ceiling). The
  clickable road checked on the live deck in headless Chromium: each press plays its leg over the last, a step back
  shows the earlier leg at its end. Not heard by anyone: the new hit on 14, Starfire at 0.22.
- 2026-12-01: **Deployed:** commit 79fae95, Pages run 46642563030 (success), URL 200, the live walk passed.
  `talk ready` passed on it with nothing skipped but the plates (none recorded yet) and the pptx. All ten talk clips
  on the release `videos-2026-12-02-licejus` (sizes checked); lhcb.mp4 from the library. 24 slides.
  Not heard by anyone: the music's levels and Starfire's arrival on the close's collision (set at 18.85 s by the
  frames: the flash blooms 18.8–19.0 s). Not played on the owner's MacBook.

## Arc

22 slides shown (3 hidden), about 23 min by the notes; the owner's road (18) and the questions fill the rest.

1 cover: the CMS collision, the pentaquark out of its flash, the name line · 2 licejus_zoom.mp4 (62,9 s, no caption): from
the Lyceum out to the cosmic web, timed to the music; „Age of Wonder“ from here · 3 atoms_fast.mp4 · 4 1964, Gell-Mann and Zweig · 5 QCD's
equations flying past · 6 the quark recipes, „Kvarkai: šešios rūšys“, the pentaquark with heartbeats · 7 CERN clip,
2018 · 8 the LHC tunnel: 27 km, 13,6 TeV, −271,3 °C · 9 lhcb.mp4 · 10 the LHCb detector, 5 600 t · 11 the collaboration,
1 891 · 12 Stumpe's touchscreen, 1972 · 13 the first website, 1990 · 14 data2019e.mp4: the 2019 pentaquarks, the smooth
low hit · 15 the Dalitz plot · 16 the pentaquark full screen, heartbeats (QuarkRecipes, skip 28,4 s) · 17 molecule,
compact, hadroquarkonium · 18 the road, one press a leg (route_0 … route_6) · (hidden: the Vilnius group, 13 VU
summer students; 38,3 TB open data; the SciFi photo) · 20 lis_flag_50.mp4 · 21 close.mp4, Starfire on the collision,
„LHC – mano greitintuvas“, „FCC – jūsų greitintuvas“ · 22 close_thanks.mp4, „Ačiū už dėmesį“, no credits on screen.

## Figures

Every number on a slide is in the facts bank; the slide's notes cite the ids.

| Value | Claim | Fact id |
| ----- | ----- | ------- |
| 1964 | Gell-Mann, Zweig papers | quark-model-1964-papers |
| 2018 | Lithuania a CERN Associate Member State | cern-lithuania |
| 27 km, 13,6 TeV, −271,3 °C | the LHC | cern-lhc-size-cost, cern-lhc-energy, cern-lhc-cold |
| 1972 | Stumpe's touchscreen at CERN | gave-touch-stumpe-1972 |
| 1990 | the first website at CERN | gave-www-first-site-date |
| 5 600 t | LHCb detector | lhcb-detector-size |
| 1 891 | LHCb members, 112 institutes, 28 countries (Sep 2026) | lhcb-collaboration-sep-2026 |
| 4300–4500 MeV, Pc names | the 2019 spectrum | lhcb-pentaquark-2019 |
| 13 | VU students at CERN, summer 2026 | lhcb-vilnius-students |
| 38,3 TB | open data in a VU BSc thesis (a reproduction) | stonkus-bsc-2026 |

## Talk-owned code

Copied on 1 Dec from the Tokyo talk (its CLAUDE.md, "Talk-owned code", says what each file does): `setup/`
(the cover, the quark recipes, the Dalitz plot, the interiors, QcdStorm, AtClipEnd, ClipLoop, EndDrift, PanCanvas …),
`styles/index.css`, `public/data/space.json`, `public/audio/wonder_bed.m4a`, the figures. Translated here: the quark
names and the recipe headings (QuarkRecipes.vue), the three interiors' labels (space.json). From Užsikrauk karjerai:
`public/audio/starfire_finale.m4a`, `figures/hero_stumpe.jpg`, `figures/first_website_crt.jpg`.

The clips are copies of other talks' web encodes or recordings made here (`videos/manifest.toml` says which):
`route.mp4`, `close.mp4` and `close_thanks.mp4` were recorded on 1 Dec from Užsikrauk karjerai's deck on its own pin
(a scratch worktree of `talk/uzsikraukkarjerai`, removed afterwards; for the take the close's two `<WorldLabel>`s „100 m“ and „~200 m“ were deleted, as they crossed the ring labels; nothing committed there). To record again: build that deck with `VITE_VIDEOS_LOCAL_FIRST=1` and lis_flag_50.mp4 in its
public/videos, then `slidev-stage-record <dist> <out> --slides 13-14 --clicks all --hold 3` and
`--slides 16 --clicks all --hold 4 --max 75`, under the render lock.

## Decisions

- 2026-12-01 (owner AFK, "do the entire talk to completion"): the defaults taken. Lithuanian; 16:9; about 30 min
  of talk for the 45-min slot; the Tokyo talk's look and music (Scott Buckley's „Age of Wonder“ as the bed,
  „Starfire“ on the close); no Japan-specific slides (Sakata, Kobayashi–Maskawa, Belle, the globe, the flags); the
  owner's road as Užsikrauk karjerai's map, one recorded clip; the close is Užsikrauk karjerai's
  („LHC – mano greitintuvas“, „FCC – jūsų greitintuvas“), recorded, since a live heavy close went white on the M2
  (Užsikrauk karjerai, Lessons 2). The heavy scenes are clips; the cover, QCD, the recipes, the Dalitz plot and the
  interiors run live, as they did in Tokyo on the same Mac.
- 2026-12-01: the road is one clip that does not stop at each city (about 4 s a stop, 40 s in all); to stop at each,
  it would be seven clips on seven presses.
- 2026-12-01 (the owner, of the SciFi: "show real image of SciFi, the next slide show how this 3D rendering with
  lithuanian flag is possitioned in the LHCb geometry (like in uzsikrauk karjerai)"; said in the LDFK round, applied here
  too): slide 21 is the CERN photo of a SciFi frame, „SciFi“ / *Scintillating fiber tracker*; the flag clip and the close
  (the flag shrinking to its module's place in LHCb) follow, as in Užsikrauk karjerai.
- 2026-12-01: `stage.options.grain: 0.004`, not 0: `talk ready` reads 0 as a TV talk and fails it on the broadcast
  safe box; the grain layer is hidden in styles/index.css, so nothing changes on screen.
- 2026-12-01 (the owner: "can show the full zoomout, without the caption"): slide 2 is the library's 49 s
  vilnius_zoom.mp4 (Užsikrauk karjerai's), copied onto this release, in place of Tokyo's 18 s vilnius_out.mp4.
- 2026-12-01: captions say what is shown, in Lithuanian; QCD's caption is plain („kvarkus ir gliuonus aprašanti
  teorija“), not Tokyo's „the very frontier …“, which was the owner's own exception for that talk.

- 2026-12-01, the owner's review of the first deploy, all applied: "can show the full zoomout, without the caption"
  (slide 2); "no "šeši kvapai"" („Kvarkai: šešios rūšys“); "touchscreen, web after lhcb" (after the collaboration);
  "the low bang on 14 should be more clear, not with this jitter like sound" and "innoday had a good sound level, the
  bang just has to be substantial, low sound, high fidelity" (data2019e.mp4: the Tokyo finale's smooth hit, -16 LUFS);
  "after slide 15 show big image of tighty bound pentaquark (the good looking one with heartbeat)" (slide 16); "the map
  on 17 should be clickable" (seven clips, <ClipSteps>, `clicks: 6`); "slide 19-20 don't need", "21 no need" (hidden);
  "slide 23 way way too loud" (Starfire 0.22, quiet 0.35 before its arrival; the thanks 0.22); "no credits on the last
  slide" (in its notes now: the licences' attribution is recorded there, not shown); "the collision on last slide should
  fill up the screen" (close_thanks.mp4 recorded again: the CMS collision at 2,6× and the camera at 18 from 22).

- 2026-12-01, evening (the owner: "english quark names"): the six quark names in the recipes' frame in English (up, charm,
  top, down, strange, bottom); the headings stay Lithuanian, and the top quark's note, which was still English, is now
  „t kvarkas suyra nespėjęs sudaryti hadrono“. Then ("english names") the three pictures' labels too: molecule,
  compact, hadroquarkonium (space.json). And ("no need for lhcb vilniaus grupe slide"): the group photo hidden.

- 2026-12-01, night (the owner: "21 bad audio levels, should be even, I meant low pitch collision bang, not low audio level";
  "also on the final slide low pitch colision bang"; "in one of uzsikrauk karjerai renditions the collision was nicely timed
  and good effect"): close3.mp4 and close_thanks3.mp4 carry the data clip's smooth low hit on their collisions (18,75 s and
  0,70 s, the crossings read frame by frame), -16 LUFS, played unmuted; Starfire at one even level, 0.3 (≈ the bed's 0.36,
  the file 1,6 LU louder), no quiet entry, its arrival still on the collision. Not heard by anyone.

- 2026-12-01, night (the owner's Zoomout_Licejus.mp4: "replace the nftmc one with this", "a full length version", "With
  these warp effects", "Match the soundtrack", "can also improve on uzsikrauk karjerai one"): slide 2 is licejus_zoom.mp4,
  made by videos/clips/licejus_zoom.py (its docstring has the timing against „Age of Wonder“). The first cut (speed in
  two steps, a plain fade) was replaced by one smooth ramp and a warp into the join; the warp's first strength (0,75 from
  20,5 s) smeared the land for 4 s and was halved and shortened.

- 2026-12-01, late (the owner: "panning out to cosmic web should be slow and dramatic, then we also need the expansion
  funnel slide like uzsikrauk karjerai", "with that transition from frame to 3d rendering"; "on stransition to 11 and 10
  photo frames, photo jumps a bit"; "on map clicks the particles rerender, can just do the quick one"; "the slide 20 audio
  transition is still too sharp, could be slower fade in"; "maybe some ramping up sound for the beam"):
  licejus_zoom3.mp4 (86,3 s: from the galaxy on at 0,42 speed, the web landing on the music's phrase at 54,2 s, ending on
  the frame the next clip starts on); two new clip slides after it, web_grains.mp4 (Užsikrauk karjerai's slide 3: the web
  picture breaking into grains, the flight through the 3D web) and funnel.mp4 (its slide 4: the funnel, the CMB disk,
  „13,8 mlrd. metų“), recorded on that deck's pin; every photo pan starts at zoom 1 on the photo's own crop (the canvas
  came in at its own zoom and crop once the image loaded: the jump); the road back to the one 40 s clip (each press's
  leg was its own take, so the background grains were re-placed at every join); Starfire fades in over 12 s and the bed
  out over 9 s; close4.mp4 adds a 6,5 s riser into the collision (videos/clips/riser.py).

- 2026-12-01, late night (the owner: "transition to slide 3 3d space should be automatic and without this pixelation
  effect"; "on slide 8 don't show pentaquark yet"; "slide 20 show this quick jumping around and then on click zoom in to
  vilnius"; "fade in audio for longer to slide 22 and at the same level as other soundtrack now it blasts at first then
  quiets donwn"; "on 23 particles keep flying, some orbiting so it doesn't end up just stuck"): slide 2 is one clip,
  licejus_web.mp4 (the zoom and the web breaking into grains, 118,3 s, a fade in, no particles), the web slide gone;
  the recipes stop at the baryons (`<QuarkRecipes nopenta>`); the road is route_jumps.mp4 and, on the press,
  route_dive.mp4 (one take cut at 32,3 s); the close's riser and hit at volume 0.4 (the bed plays at about 0.3, the
  clips are -16 LUFS: the hit was some 10 dB over the music), Starfire in over 16 s and the bed out over 12 s; the last
  slide close_thanks4.mp4 (the word's grains drift, a fifth orbit, a sixth stream out as sparks) and its 23 s loop.
  The pentaquarks for the owner as a GIF and an MP4 (4K take of the LDFK cover's three forms, 2700×800, 60 fps MP4 and
  50 fps GIFs) went to his Downloads, not into the repo.

- 2026-12-01, late night: the map's route at 5,5× (route_quick.mp4, 5,9 s; "just do the quick bounding around (like 5
  seconds) and then i zoom in on click"). The close's sound redone from scratch ("slide 21 still huge jump in audio!!! and
  then the effect is silent … Needs to be tidied up"): measured, Starfire after its arrival sat 3-4 dB over the bed and the
  clip's riser and hit played at 0.4 under Starfire's loudest passage; the toolkit's drop also nudged the clip's speed to
  the music. Now no drop: close5.mp4 and close_thanks5.mp4 carry the music and the effects, mixed offline at measured
  levels (music about -24 LUFS short-term, as the bed plays; the hit about 10 dB over it), played at full volume; the bed
  fades out over 10 s on slide 21 (a drop whose file never comes: at 9999 s), and slide 22 has no toolkit music.
  Plates of the current order on the release. Not heard by anyone.

- 2026-12-02 (the owner: "the licejus map of my travels is just sped up with all the particle effects I wanted the
  previous version but just the end of it where the point travels fast all around"): the map slide plays route_end.mp4, the
  original take's last 3,9 s at its own speed, then the press dives (route_dive.mp4). The venue zips of both talks made.

- 2026-12-02, morning (the owner: "The particles shouldn't just stop in the map in licejus, and zoomin to vilnius doesn't
  work"): the press-to-dive (`<ClipSteps>`, which started the dive's video from a timer: Chromium headless played it, the
  owner's browser did not) is gone. Slide 19 plays route_map.mp4 (Užsikrauk karjerai's slide 14 recorded with the Europe
  view held 64 s: the fast legs, then the held map with the grains drifting, 32 s) and its 18 s loop; slide 20 is the
  dive, route_dive2.mp4, as a plain clip on the next press. Every slide after 19 is a clip, so the plates still match.

- 2026-12-02, after the talk (the owner: "the entire soundtrack didn't work just the way effect", "From zip using hdmi, from
  mac", "Can we somehow avoid this behavior on mac?"): the music now plays as a plain <audio> element (setup/main.ts,
  `musicFollowsTheOutput`: Web Audio refuses an <audio> element, so the toolkit falls back to the element's volume), the way
  the clips play, which follow the Mac's current output; the stage's synthesized sounds' AudioContext is resumed inside each
  press and moved to the new default output on a device change. Tested in Chromium only (the music plays at 0.30 on slides 2
  and 3); the cause on the Mac (a context opened before the HDMI, or Safari) is not confirmed.

- 2026-12-02, after the talk (the owner: "Or have some control over it", "+- also didn't work", "Even for effects"): a master
  control in setup/main.ts (`masterSound`): `+`/`=` and `-`/`_` step the toolkit's level (0–2×, tenths) for the music and the
  same factor on every clip (a <video>'s volume is what its player asks for times it, at most 1); `0` silences everything
  and brings it back; a badge („Garsas 80 %“, „Garsas išjungtas“) bottom right in the presented window. The keys did nothing
  to the clips before because every slide gave them to the music (`keys`). Tested in Chromium.

## Open (for the owner)

1. The room's screen and sound (projector? speakers for the music?). Default: 16:9, the laptop's sound into the room.
2. Which year you graduated from the Lyceum, if you want it on the cover's name line. Default: not shown.

## Verify

```bash
pnpm talk check licejus     # videos:check, stage:check, a build into /tmp/talk-licejus/site
pnpm talk review licejus    # check, then shots of the changed slides and a contact sheet
pnpm talk ready licejus     # before the venue: lint --release, check, shots, preflight, venue --dry-run
```
