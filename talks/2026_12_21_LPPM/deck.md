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
onscreen: words          # the cover: a plain title and the owner's name (the owner, 7 Dec: "some generic title with my name"); the theme's `cover` layout would add its photograph
steps: { pq: 1, globe: 0, det: 0, lis: 0 }   # headmatter = slide 1: the cover's pentaquark gathers
space: { at: [-3.4, 0, 0], dist: 11, yaw: 0, pitch: 2, sway: 0.6, dim: 0, ambient: 0, hum: false }   # the pentaquark (station cover, at the origin) in the right half
---

<div class="cover-lppm">
  <h1>LHCb in Lithuania</h1>
  <div class="mt-md">Mindaugas Šarpis, Vilnius University</div>
</div>

<!--
Picture: LHCb's 2015 pentaquark (uudcc̄) in the colour-charge picture, in grains, turning slowly (MasterTalk's `kpentaquark`, after Užsikrauk karjerai's cover). The first press starts the aftermovie.

(~0.3 min)
-->

---
space: { at: cover, dist: 11, yaw: 0, pitch: 2, sway: 0, dim: 1, ambient: 0 }   # the world black under the clip
steps: { pq: 0 }
---

<VideoPlayer src="lhcb_week_aftermovie.mp4" :controls="false" transition="fade" />

<!-- facts: lhcb-week-vilnius, lhcb-week-vilnius-attendance-sources -->

<!--
Clip: the LHCb Week Vilnius aftermovie, whole, 2:28, its own music (film: Nebula Moments, Rimantas Unkevičius). It ends on its last frame and waits for the press. The 121st LHCb Week, Vilnius University, 14–18 September 2026; the attendance forecasts disagree (VU about 200 in person, the group's page 300 plus 300 remote): no figure on screen.
Sources: lhcb-week-vilnius, lhcb-week-vilnius-attendance-sources.

(~2.5 min)
-->
