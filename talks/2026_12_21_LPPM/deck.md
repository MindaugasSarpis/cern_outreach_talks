---
theme: ../../theme
colorSchema: dark
transition: none          # no page cross-fade: a change of place inside the world goes through <BlackDip />, a clip fades in on its own
routerMode: hash
aspectRatio: 16/9
addons:
  - slidev-addon-videos
  - slidev-addon-stage
videos:
  repo: MindaugasSarpis/cern_outreach_talks
  release: videos-2026-12-21-lppm
  fit: cover
  transition: fade          # no dust, no pixels (the owner, 4 Dec)
stage:
  space: data/space.json
  palette: { base: blue, bg: '#000206' }   # a true black ground, as MasterTalk's
  sound: { hum: false, flight: false, clip: false }   # no sound but the aftermovie's own (the owner, 7 Dec: "no music (just the aftermovie)")
  options: { reach: 30, nebula: 0.12, exposure: 1.1, vignette: 0.7, grain: 0.012, aberration: 0, bloom: 0.42, maxBufferWidth: 1920, density: 0.1 }   # MasterTalk's; maxBufferWidth 1920 for the owner's Retina Mac
  plugins: [lhcb]           # LHCb's geometry, the cavern floor and cradles, the person
  check: { lang: en }
  motion: floor             # under reduced motion the world runs, floored; without WebGL2 the recorded plates play
title: LHCb in Lithuania
info: |
  LPPM2026 (21 Dec 2026, NFTMC, hybrid): LHCb Week in Vilnius and the LHCb Vilnius group,
  about 11.5 min of a 15-min slot. Design: docs/superpowers/specs/2026-12-07-lppm-design.md.
lang: en                  # slides and notes; `pnpm talk lint` reads it
htmlAttrs:
  lang: en
duration: 15min
sources: notes
layout: default
steps: { pq: 0, globe: 0, det: 0, lis: 0 }
space: { at: cover, sway: 0, dim: 0, ambient: 0, hum: false }
---

<!--
Placeholder: the cover comes in Task 3.

(~0.3 min)
-->
