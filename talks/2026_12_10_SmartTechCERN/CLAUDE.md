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
- Clips: six talk-owned CERN clips on release `videos-2026-12-10-smarttechcern` (raws copied from the pptx into `videos/raw/`, not on gdrive), the rest library clips.

## Arc

Landing → CERN history clip → I. Seeing particles: glory, Ben Nevis 1894, Wilson 1927, his chamber, first tracks 1911, cloud chamber clip, positron 1932, Gargamelle, neutral currents 1973, BEBC, scanning film 1970, LHCb VELO pixels, Medipix/Timepix 2006, Timepix on the ISS, MARS 3D colour X-ray 2018, PET at CERN 1977, PET/CT → II. Computers and the Web: CERN 1954, the "five computers" quote (attributed), Ferranti Mercury 1958, CDC film, punch cards, Olsen 1977, touchscreens 1972, Stumpe, the 1989 proposal, the first web server 1990, public domain 1993, data centre clip, grid numbers, one exabyte, 40 million collisions a second, ML on FPGAs clip → III. Machines out of the lab: LHC magnets 1.9 K, superconducting links (Airbus), accelerators in the world, hadron therapy (MedAustron, CNAO), GaToroid clip, White Rabbit, HEV clip, Zenodo → LHCb B-decay clip → finale.

## Figures

Every number on a slide, with its source. Search the facts bank first
(`pnpm talk facts search <words>`); cite its ids in the slide notes as
`<!-- facts: id1, id2 -->`.

| Value | Claim | Source (URL) | Accessed | Fact id | OK / CHECK |
| ----- | ----- | ------------ | -------- | ------- | ---------- |

## Talk-owned code

Files of this talk's own (setup/, styles/, vite.config.ts) and what each does.
A piece a second talk needs moves to the shared kit instead of being copied.

## Decisions

The owner's decisions, dated, newest last.

- 2026-12-09 (Home's brief, owner AFK "go to completion"): English; series format of Lecture 1; deploy tonight, iterate tomorrow.
- 2026-12-09: the old deck's space and aircraft clips (Perseverance, Cassini, Eviation Alice) and Café au CERN are left out: no CERN link or no licence found. Superconducting power lines with Airbus stand in for the electric aircraft. Ask the owner what those slides were for.
- 2026-12-09: the two quote slides stay as quotes (the old deck's text); the Watson line is shown as attributed only, see its fact.
- 2026-12-09: no dust transitions (owner, 4 Dec); `fade` between slides.

## Verify

```bash
pnpm talk check smarttechcern     # videos:check, stage:check, a build into /tmp/talk-smarttechcern/site
pnpm talk review smarttechcern    # check, then shots of the changed slides and a contact sheet
pnpm talk ready smarttechcern     # before the venue: lint --release, check, shots, preflight, venue --dry-run
```
