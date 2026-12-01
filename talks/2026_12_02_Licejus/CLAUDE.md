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
- 2026-12-01: **Deployed:** commit 79fae95, Pages run 46642563030 (success), URL 200, the live walk passed.
  `talk ready` passed on it with nothing skipped but the plates (none recorded yet) and the pptx. All ten talk clips
  on the release `videos-2026-12-02-licejus` (sizes checked); lhcb.mp4 from the library. 24 slides.
  Not heard by anyone: the music's levels and Starfire's arrival on the close's collision (set at 18.85 s by the
  frames: the flash blooms 18.8–19.0 s). Not played on the owner's MacBook.

## Arc

24 slides, about 24 min by the notes; the owner's own words on the road (17) and the questions fill the rest.

1 cover: the CMS collision, the pentaquark out of its flash, the name line · 2 vilnius_zoom.mp4 (49 s, no caption): from NFTMC out to the
cosmic web; „Age of Wonder“ from here · 3 atoms_fast.mp4: a hair down to a proton's quarks · 4 1964, Gell-Mann and Zweig ·
5 QCD's equations flying past · 6 the quark recipes, the pentaquark with heartbeats · 7 CERN clip, 2018 Lithuania an
associate member · 8 the LHC tunnel: 27 km, 13,6 TeV, −271,3 °C · 9 Stumpe's touchscreen, 1972 · 10 the first website,
1990 · 11 lhcb.mp4 · 12 the LHCb detector, 5 600 t · 13 the collaboration, 1 891 · 14 the 2019 data clip, three peaks ·
15 the Dalitz plot in 3D · 16 molecule, compact, hadroquarkonium · 17 route.mp4: the owner's road across Europe and home ·
18 the Vilnius group · 19 13 VU summer students at CERN · 20 38,3 TB: the VU bachelor's thesis on open data ·
21 a real SciFi frame going into the cavern · 22 lis_flag_50.mp4 · 23 close.mp4: LHCb's collision on Starfire's arrival, „LHC – mano greitintuvas“,
„FCC – jūsų greitintuvas“ · 24 close_thanks.mp4: „Ačiū už dėmesį“, the credits.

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

## Open (for the owner)

1. The room's screen and sound (projector? speakers for the music?). Default: 16:9, the laptop's sound into the room.
2. Which year you graduated from the Lyceum, if you want it on the cover's name line. Default: not shown.
3. The road clip does not pause at each city: fine, or seven presses?
4. Slides 19 and 20 (summer students, the BSc thesis) name no one; say the student's name aloud only if he agrees.

## Verify

```bash
pnpm talk check licejus     # videos:check, stage:check, a build into /tmp/talk-licejus/site
pnpm talk review licejus    # check, then shots of the changed slides and a contact sheet
pnpm talk ready licejus     # before the venue: lint --release, check, shots, preflight, venue --dry-run
```
