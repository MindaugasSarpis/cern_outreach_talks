# Smart technologies from CERN (talks/2026_12_10_SmartTechCERN)

The notes for this talk. Sessions read this file first, then the root
CLAUDE.md. Keep it current: Status after each deploy, Decisions as the owner
makes them, Figures as they are checked. The repo is public: private context
(mail, contacts, drafts the owner shared) goes to
~/.local/share/outreach_talks/briefs/2026-12-10-smarttechcern.md, never here.

## Brief

- Event: World of Particles open course (VU Faculty of Physics, Saulėtekis), a lecture after Lecture 1 (`2026_09_10_WorldOfParticles`); the owner asked for it on 9 Dec 2026, the evening before.
- Date and slot: 2026-12-10, about 1.5 h
- Venue and screen: lecture hall projector, 16:9 (as Lecture 1)
- Audience: general public, open course
- Language: English (the 2025 deck and Lecture 1 are in English)
- Source: the owner's 2025 deck `Smart_Techologies_CERN.pptx` (44 slides, almost all pictures and clips); modernised here. Its third-party media (NatGeo, Eviation, stock, Café au CERN) are not reused; its CERN clips are.
- Look: the series' format (ParticleHero landing, three part cards, finale with the collision counter), the shared theme, no stage. Photographs full bleed on black with a slow drift; numbers the only words, apart from the two computer quotes the old deck had.

## Status

- Branch `talk/smarttech`, worktree `.claude/worktrees/smarttech` (`pnpm talk open smarttech`); addon pin v0.11.0 (Tokyo's).
- URL: https://mindaugassarpis.github.io/cern_outreach_talks/2026_12_10_SmartTechCERN/
- Deployed 2026-12-09: 838ce3f (run 48391194484), 1e11299 (run 48392775690, review fixes), 136d455 (run 48399255605, the kit, sound and the three 3D scenes); each green, URL 200, live walk clean.
- Deployed 2026-12-09/10: bf27746 (run 48414456928): flow review, LHCb fly-in and the SciFi light-injection render, ten 3D explainers; green, URL 200, live walk clean. Venue zip (480.7 MB, 13 clips local) built from bf27746, copied to the owner's Windows desktop.
- 57 slides, 91.4 min timed (lint gate 94.5); three parts.
- Clips: six talk-owned CERN clips on release `videos-2026-12-10-smarttechcern` (raws copied from the pptx into `videos/raw/`, not on gdrive), the rest library clips.
- Sound: `<SoundBed>` in `global-bottom.vue`, a low hum from the first key press, silent under clips with sound, a swell on the part cards and scenes; `m` mutes. The Timepix and PET scenes click per hit. Checked headless on the live site: no audio before a key press, running after.
- 3D scenes, ten (not timed on an iGPU or the owner's laptop): cloud chamber, magnetic tracks, Timepix, PET, colour X-ray, touch, the Web, trigger, dipole, Bragg peak. Seven were finished after the Fable limit stopped their agents; checked headless at 2/15/30 s, no page errors. Rehearse them on the show laptop.
- Open: the old deck's Mars, Cassini, electric-aircraft and Café au CERN slides are out (see Decisions); `cern_history_animation.mp4` and `kt_fpga_ml.mp4` have no CDS record found yet; the scanning film has a burned-in subtitle.

## Arc

Landing → CERN history clip → I. Seeing particles: glory, Ben Nevis 1894, Wilson 1927, his chamber, first tracks 1911, cloud chamber clip, positron 1932, Gargamelle, neutral currents 1973, BEBC, scanning film 1970, LHCb VELO pixels, Medipix/Timepix 2006, Timepix on the ISS, MARS 3D colour X-ray 2018, PET at CERN 1977, PET/CT → II. Computers and the Web: CERN 1954, the "five computers" quote (attributed), Ferranti Mercury 1958, CDC film, punch cards, Olsen 1977, touchscreens 1972, Stumpe, the 1989 proposal, the first web server 1990, public domain 1993, data centre clip, grid numbers, one exabyte, 40 million collisions a second, ML on FPGAs clip → III. Machines out of the lab: LHC magnets 1.9 K, superconducting links (Airbus), accelerators in the world, hadron therapy (MedAustron, CNAO), GaToroid clip, White Rabbit, HEV clip, Zenodo → LHCb B-decay clip → finale.

## Figures

Every number on a slide, with its source. Search the facts bank first
(`pnpm talk facts search <words>`); cite its ids in the slide notes as
`<!-- facts: id1, id2 -->`.

| Value | Claim | Source (URL) | Accessed | Fact id | OK / CHECK |
| ----- | ----- | ------------ | -------- | ------- | ---------- |

## Talk-owned code

- `global-bottom.vue`: `<SoundBed />`.
- `styles/index.css`: imports the shared kit (`components/kit/kit.css`).
- Everything else is the shared kit, made for this talk and meant for reuse (`docs/kit.md`): `PhotoSlide`, `BigNumber`, `NumberRow`, `QuoteSlide`, `SoundBed`, `TimepixScene`, `PetScene`, `BraggScene`, `components/kit/*`, `components/scenes/*`.

## Decisions

The owner's decisions, dated, newest last.

- 2026-12-09 (Home's brief, owner AFK "go to completion"): English; series format of Lecture 1; deploy tonight, iterate tomorrow.
- 2026-12-09: the old deck's space and aircraft clips (Perseverance, Cassini, Eviation Alice) and Café au CERN are left out: no CERN link or no licence found. Superconducting power lines with Airbus stand in for the electric aircraft. Ask the owner what those slides were for.
- 2026-12-09: the two quote slides stay as quotes (the old deck's text); the Watson line is shown as attributed only, see its fact.
- 2026-12-09: no dust transitions (owner, 4 Dec); the kit's `drift` (a crossfade with a slight push) between slides.
- 2026-12-09 (owner: "throw in some cool 3D graphics, overhaul"; "add some audio and visual effects … reusing it for other talks … spectacular"): three 3D scenes where they explain something no photo shows (Timepix tracks, PET lines of response, the Bragg peak), built as shared components; a talk-long hum with detector clicks; numbers that count up; the deck's markup moved to reusable components. The stage engine was not adopted the night before the lecture.

## Verify

```bash
pnpm talk check smarttechcern     # videos:check, stage:check, a build into /tmp/talk-smarttechcern/site
pnpm talk review smarttechcern    # check, then shots of the changed slides and a contact sheet
pnpm talk ready smarttechcern     # before the venue: lint --release, check, shots, preflight, venue --dry-run
```
