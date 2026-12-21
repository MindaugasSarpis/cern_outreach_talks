---
theme: ../../theme
colorSchema: dark
transition: none          # no page cross-fade: a change of place inside the world goes through <BlackDip />, a clip fades in on its own
routerMode: hash
aspectRatio: 16/9
addons:
  - slidev-addon-videos
  - slidev-addon-stage
  - slidev-addon-visuals      # the library's lhcb-shaded, lis-module and lhc-fcc-rings (slides 12-15)
videos:
  repo: MindaugasSarpis/cern_outreach_talks
  release: videos-2026-12-21-lppm
  fit: cover
  transition: fade          # no dust, no pixels (the owner, 4 Dec)
stage:
  space: data/space.json
  palette: { base: blue, bg: '#000206' }   # a true black ground, as MasterTalk's
  sound: { hum: false, flight: false, clip: false }   # the stage's own sounds off; the music is the talk's <StageSoundtrack>: the Starfire bed from slide 3, the crescendo and the collision's hit on slide 15 (the owner, 8 and 16 Dec)
  options: { reach: 30, nebula: 0.12, exposure: 1.1, vignette: 0.7, grain: 0.012, aberration: 0, bloom: 0.42, maxBufferWidth: 1920, density: 0.5 }   # MasterTalk's; maxBufferWidth 1920 for the owner's Retina Mac
  plugins: [lhcb]           # LHCb's geometry, the cavern floor and cradles, the person
  check: { lang: en }
  motion: floor             # under reduced motion the world runs, floored; without WebGL2 the recorded plates play
title: "LHCb in Lithuania: a stepping stone to active involvement in FCC experiments and detector development"
info: |
  LHCb in Lithuania - a stepping stone to active involvement in FCC experiments and detector development
  (the owner's title, 13 Dec). LPPM2026 (21 Dec 2026, NFTMC, hybrid): LHCb Week in Vilnius and the LHCb Vilnius group,
  about 15.5 min timed against a 15-min slot (the overrun accepted by the owner, 8 Dec). Design: docs/superpowers/specs/2026-12-07-lppm-design.md.
lang: en                  # slides and notes; `pnpm talk lint` reads it
htmlAttrs:
  lang: en
duration: 17min          # the slot is 15 min with questions; the owner accepts the overrun with the LHCb Week slides and LRT clips (8 Dec: timing "No problem")
sources: notes
layout: default
onscreen: words          # the cover: a plain title and the owner's name (the owner, 7 Dec: "some generic title with my name"); the theme's `cover` layout would add its photograph
steps: { pq: 1, globe: 0, team: 0, students: 0, aug: 0, det: 0, lis: 0, pulse: 0, inside: 0, rings: 0, channels: 0 }   # headmatter = slide 1: the cover's pentaquark gathers
space:   # (15 Dec, the owner: "Yes to all for fable visuals") the library's `pentaquark` 1.1.0, preset `cover`: the cloud stands first, the camera comes in through it as the five quarks light and the gluons draw them together (7.6 s), then a slow drift for five minutes; no quark leaves the frame or reaches the title. The station's dust streams in and is shoved out every 6 s
  dim: 0
  ambient: 1
  hum: false
  path:
    - [0, { at: [-9, -0.3, 0], dist: 31, yaw: -34, pitch: 13 }]
    - [2.5, { at: [-7.1, -0.3, 0], dist: 24.65, yaw: -25.7, pitch: 10.4 }]
    - [5, { at: [-5.16, -0.3, 0], dist: 18.15, yaw: -17.3, pitch: 7.7 }]
    - [7.5, { at: [-4.28, -0.3, 0], dist: 15.19, yaw: -12.9, pitch: 6.4 }]
    - [10, { at: [-4.02, -0.3, 0], dist: 14.31, yaw: -11.2, pitch: 5.9 }]
    - [15, { at: [-3.95, -0.3, 0], dist: 14.08, yaw: -10, pitch: 5.6 }]
    - [25, { at: [-3.95, -0.3, 0], dist: 14.05, yaw: -8.1, pitch: 5.3 }]
    - [45, { at: [-3.95, -0.3, 0], dist: 14.02, yaw: -5.1, pitch: 4.8 }]
    - [85, { at: [-3.95, -0.3, 0], dist: 13.97, yaw: -1, pitch: 4.1 }]
    - [165, { at: [-3.95, -0.3, 0], dist: 13.92, yaw: 3.1, pitch: 3.3 }]
    - [300, { at: [-3.95, -0.3, 0], dist: 13.9, yaw: 5, pitch: 3 }]
---

<div class="cover-lppm">
  <h1>LHCb in Lithuania</h1>
  <div class="sub">A stepping stone to active involvement in FCC experiments and detector development</div>
  <div class="mt-md">Mindaugas Šarpis, Vilnius University</div>
</div>

<!--
Picture: LHCb's 2015 pentaquark (uudcc̄) in the colour-charge picture, in grains: a cloud first; five quarks condense in it and light in turn, the gluons draw them together as curls with light running along them, the sea's pairs, and the cloud's rim closes into a skin round it all, as the camera comes in; then it tumbles (Tokyo's cover pentaquark, the library's `pentaquark` 1.1.0). The first press starts the aftermovie.
Sources: the title is the owner's (13 Dec 2026); the pentaquark: LHCb 2015, Tokyo's cover.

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

---
onscreen: words          # (the owner, 8 Dec: "Need more info about LHCb week. Cultural programme, media coverage", "Can take fron ldfk") LDFK's programme slide, its stills, a name each
space: { at: cover, dist: 11, yaw: 0, pitch: 2, sway: 0, dim: 1, ambient: 0 }   # the world black, as under the aftermovie
steps: { pq: 0 }
---

<StageSoundtrack src="audio/starfire_bed.m4a" :level="0.15" start />
<StageSoundtrack src="audio/starfire_bed.m4a" :level="0.15" :clip-at="0" />
<!-- The world rests under this slide (16 Dec, Home's finding: with it drawing under the four looping tiles the stage's frame-rate guard halved the deck's resolution for every slide after this one; setup/RestWorld.vue). The world is black here, so nothing shows. -->
<RestWorld src="lw-grid" />
<!-- The week beyond the sessions: four moments from the aftermovie (as LDFK's programme slide), a name under each; the rest of the social programme as names on one line. No dates, no numbers. Each tile shows its still at once and a short muted slow-motion loop of the same shot over it once that plays (<LoopTile>, setup/LoopTile.vue; stills only in print, the overview, the presenter window and without the live world). --><div class="lw-grid">
  <figure><LoopTile src="lw_president_loop.mp4" still="figures/lw_president.jpg" alt="The President's video greeting on the screens at the opening" /><figcaption>President's greeting</figcaption></figure>
  <figure><LoopTile src="lw_panel_loop.mp4" still="figures/lw_panel.jpg" alt="The opening panel on stage" /><figcaption>AI Factory panel</figcaption></figure>
  <figure><LoopTile src="lw_mapping_loop.mp4" still="figures/lw_mapping.jpg" alt="A laser projection on Vilnius University's Old Campus at the reception" /><figcaption>Old Campus reception</figcaption></figure>
  <figure><LoopTile src="lw_gala_loop.mp4" still="figures/lw_gala.jpg" alt="On stage at the gala dinner" /><figcaption>Gala dinner</figcaption></figure>
</div>
<div class="lw-line">skrabalai · Vilnius tour · Trakai · Molėtai Observatory</div>

<!-- facts: lhcb-week-vilnius-programme, lhcb-week-vilnius-social -->

<!--
Picture: stills from the aftermovie (Nebula Moments), as LDFK's programme slide used them. Opening at the VU Life Sciences Centre on 14 Sep: President Nausėda, the patron, greeted by video; a skrabalai concert; the panel on Lithuania's AI Factory with CERN's Director for Research and Computing and LHCb's spokesperson. Reception at VU Old Campus (14 Sep), a guided walk from the Cathedral bell tower (15 Sep), excursions to Trakai castle or the Molėtai Observatory and the Museum of Ethnocosmology (16 Sep), gala dinner at Samsung Experience Center (17 Sep).
Sources: lhcb-week-vilnius-programme (Indico), lhcb-week-vilnius-social (Freiburg group's report; LRT.lt, 14 Sep 2026).

(~0.5 min)
-->

---
space: { at: cover, dist: 11, yaw: 0, pitch: 2, sway: 0, dim: 1, ambient: 0 }   # the world black under the clip
steps: { pq: 0 }
---

<!-- LDFK's cut, with sound (the owner, 8 Dec: "Can have with sound") -->
<VideoPlayer src="labas_rytas_lhcb.mp4" :controls="false" transition="fade" />
<div class="clip-cap">LRT “Labas rytas, Lietuva”, 14 Sep 2026</div>

<!--
Clip: LRT „Labas rytas, Lietuva“ on the opening morning, 14 Sep 2026: Tim Gershon (LHCb spokesperson) and Mindaugas Šarpis in the studio, 55 s with sound; Gershon, in Lithuanian voice-over, hopes LHCb Week inspires young Lithuanians to do a PhD in Vilnius. It ends and waits for the press.
Source: lrt.lt/mediateka/irasas/2000863035 (© LRT), two pieces, 0:29–0:52 and 10:40–11:13 (LDFK's cut).

(~1 min)
-->

---
space: { at: cover, dist: 11, yaw: 0, pitch: 2, sway: 0, dim: 1, ambient: 0 }
steps: { pq: 0 }
---

<VideoPlayer src="panorama_lhcb.mp4" :controls="false" transition="fade" />
<div class="clip-cap">LRT “Panorama”, 14 Sep 2026</div>

<!--
Clip: LRT „Panorama“, 14 Sep 2026, the item „Lietuviai tyrinėja visatą“, 42 s with sound: Tim Gershon on matter and antimatter; the reporter on VU among the experiment's institutes beside MIT, Oxford and Cambridge; Mindaugas Šarpis on an equal member and LHCb's data. It ends and waits for the press.
Source: lrt.lt/mediateka/irasas/2000863225 (© LRT), two pieces, 30:40–30:55 and 31:13–31:39 (LDFK's cut).

(~0.8 min)
-->

---
space:
  sway: 0
  dim: 0
  ambient: 0
  path:
    - [0.6, { at: [-3.6, 0, 0], dist: 11, yaw: 0, pitch: 4 }]   # near the cover's pose, held while the page goes to black (<BlackDip>)
    - [1.5, { at: globe, dist: 17, yaw: -14, pitch: 6 }]        # unseen, under the black: to the globe
    - [6, { at: [200, 1.85, 0], dist: 7.1, yaw: 0, pitch: 2 }]   # (the owner, 8 Dec: "focus on europe - earth spanning the frame") the target lifted to Europe's latitude on the tilted globe, close: the Earth fills the frame
    - [70, { at: [200, 1.85, 0], dist: 6.5, yaw: 0, pitch: 2 }]   # a slow push in (the library's preset `europe`, globe 2.0.0) while the globe turns
steps: { pq: 0, globe: 1 }
clicks: 1                # (13 Dec, the owner: "a few numbers about national and international reach") the reach lines on the click, after Vilnius has lit
---

<StageSoundtrack src="audio/starfire_bed.m4a" :level="0.15" start />
<StageSoundtrack src="audio/starfire_bed.m4a" :level="0.15" :clip-at="0" />
<!-- From the Panorama clip's last frame to the globe of LHCb's institutes: a fade through black (a change of place), then the Earth in grains (the library's `globe` 2.0.0, 15 Dec: crisp coasts, the land lit by its relief), appearing outward from Europe; the institutes light from CERN outward, a spark to each, Vilnius last and brightest, and with it Lithuania's outline turns bright white; the camera close on Europe, the Earth filling the frame, the globe turning slowly (the owner, 8 Dec). No numbers on screen before the click. -->
<BlackDip />
<!-- The reach of LHCb Week in the media, top left over the black: the VU communication report's two counts, the strongest national item, one international. -->
<div v-if="$clicks > 0" class="world-facts reach"><div>52 media reports, 10–17 Sep</div><div>~12 million potential audience</div><div>CERN's Director for Research and Computing on LRT.lt</div><div>Quantum Zeitgeist (international)</div></div>

<!-- facts: lhcb-collaboration-sep-2026, lhcb-vilnius-joined, lhcb-vilnius-associate-institute, lhcb-week-vilnius-media-reach, lhcb-week-vilnius-media, lhcb-week-vilnius-quantum-zeitgeist -->

<!--
Picture: the institutes' cities from CERN's Greybook (21 Oct 2026; 111 institutes at 92 places), Vilnius University's the last and brightest; coastlines, land and Lithuania's outline from Natural Earth, the land's relief from NOAA's ETOPO5 (both public domain).
Click: LHCb Week's reach: 52 mentions in the media on 10–17 Sep 2026 with a potential audience of 11.9 million, the sum of each mention's audience, not distinct people (VU's communication report); LRT.lt's interview with Gautier Hamel de Monchenault, CERN's Director for Research and Computing (17 Sep); abroad, Quantum Zeitgeist, "LHCb Week brings hundreds of scientists to Vilnius University" (15 Sep 2026).
Sources: lhcb-week-vilnius-media-reach, lhcb-week-vilnius-media, lhcb-week-vilnius-quantum-zeitgeist; T. Gershon, LHCb report to CERN's SPC, 22 Sept 2026 (1 891 members, 112 institutes, 28 countries); the LHCb Collaboration Board, 2 Sept 2024 (Vilnius University accepted); LHCb's report to the RRB, April 2025.

(~1 min)
-->

---
clicks: 6
onscreen: words          # one word per direction on clicks 4-6 (the owner, 8 Dec: "physics directions")
transition: fade         # 7 ↔ 8 (13 Dec, the owner: "maybe we want something else like photos about these 13 students, not the hexes"): the honeycomb fades out as the students' photos fade in; the world stays black under both. Slidev takes it from the slide left going forward, from the one landed on going back
space:   # the board's own station, 20 units to the globe's right: the camera pans across in 2.2 s as the globe's coasts fade, and the first year's tiles are still flying in as it arrives; a path, so the camera then stands still (the board has its own slow sway). The board is drawn over the world's finished frame, so `dim: 0` (the scrim would lie over the faces)
  sway: 0
  dim: 0
  ambient: 0.35
  path:
    - [2.2, { at: [220, 0, 0], dist: 9.6, yaw: 0, pitch: 0 }]
steps: { globe: 1, team: 1, students: 0 }   # the globe stays as the camera pans off it (it is out of the frame from the board's place; the first click puts it away, so it is not drawn unseen through the slide); the board's first state (2024); the photographs behind it wait for slide 8
---

<StageSoundtrack src="audio/starfire_bed.m4a" :level="0.15" start />
<StageSoundtrack src="audio/starfire_bed.m4a" :level="0.15" :clip-at="0" />
<!-- The group's honeycomb, live in the world (15 Dec, the owner: "Yes to all for fable visuals"; the library's `hex-board`): the same portraits (setup/team.ts, public/team/) as solid hexagonal tiles, drawn after the stage's post-processing so a face keeps its photograph's colours. A click a year (2024, 2025, 2026, 2027): the year's people fly in from behind the board, turning, alumni grey in place; the 2027 step brings Gustė and two open places. First names only; no year on screen.
     Clicks 4-6 (13 Dec, the owner: "11 should be after 7"): the three directions on the same board: the direction's people come forward together on the left, the rest of the board steps back to the right; who is in two directions stays forward.
     Where the world does not run (no WebGL, print, the overview), LDFK's DOM honeycomb with the same clicks (`.dom-only`, styles/index.css). -->
<StageSteps :set="{ team: 1, globe: 1 }" :clicks="{ 1: { team: 2, globe: 0 }, 2: { team: 3 }, 3: { team: 4 }, 4: { team: 5 }, 5: { team: 6 }, 6: { team: 7 } }" />
<div class="dom-only"><div class="team-lppm">
  <HexTeam :year="[2024, 2025, 2026, 2027, 2027, 2027, 2027][$clicks]" :until="2027" :size="130" :focus="[null, null, null, null, ['mindaugas', 'adam', 'olegas', 'ruta', 'sarunas', 'anni', 'guste', 'dominykas', 'meda', 'neilas'], ['augustas', 'ramunas', 'margarita', 'eliza'], ['mindaugas', 'olegas', 'adam', 'dominykas']][$clicks]" />
</div></div>
<div v-if="$clicks > 3" class="dir-name">{{ ['Spectroscopy', 'Detectors', 'Data'][$clicks - 4] }}</div>

<!-- facts: lhcb-vilnius-joined, lhcb-vilnius-students, lhcb-vilnius-racz, lhcb-vilnius-work -->

<!--
Picture: the LHCb Vilnius group as a honeycomb of portraits standing in the world (setup/team.ts: who, the year each joined, the alumni; the library's `hex-board`, after LDFK's honeycomb); portraits from the group's photo folder, re-cut 1 Dec 2026.
Clicks 4-6, the directions: click 4, exotic hadron spectroscopy (pentaquarks in LHCb data, the ECC method for lost neutral particles, models with the theorists in Japan); click 5, detector technologies (the SciFi's light injection system, VELO work, fibre measurements); click 6, data and software (data flow, simulation, analysis preservation and open data). Who is in which: LDFK's directions slide (the owner, 1 Dec 2026).
Sources: lhcb-vilnius-joined (accepted 2 Sept 2024), lhcb-vilnius-students (mostly students; 13 VU summer students at CERN in 2026), lhcb-vilnius-racz (the first VU doctoral student on LHCb), lhcb-vilnius-work (data flow, simulation, detector work, analysis).

(~2.7 min)
-->

---
onscreen: words          # one number and the route (run sheet A, the owner, 10 Dec)
transition: fade         # (13 Dec) Slidev takes a step's transition from the slide it leaves going forward, from the one it lands on going back: this fade is 8 ↔ 9, the words out as the projects' globe forms
space:   # the camera flies on from the board, through its tiles as they draw apart, to the two photographs standing 16 units behind it (the library's `hex-board` preset `photos`); a path, so the camera then stands still and the photographs' own slow push and drift is all that moves
  sway: 0
  dim: 0
  ambient: 0.35
  path:
    - [3.2, { at: [220, 0.025, -16], dist: 5.915, yaw: 0, pitch: 0 }]
steps: { globe: 0, team: 8, students: 1 }   # the board parted for the camera (its last state), the photographs shown
---

<StageSoundtrack src="audio/starfire_bed.m4a" :level="0.15" start />
<StageSoundtrack src="audio/starfire_bed.m4a" :level="0.15" :clip-at="0" />
<!-- How students join: two of VU's photos of the summer students at CERN in 2026 (vu.lt, 3 Sep 2026); one number and the route in three words. Live, the photographs stand in the world behind the group's board (the library's `photo-panel`, drawn with the photographs' own colours): the camera flies to them through the board, and they push in slowly over 30 s and then drift by about one per cent; the words come once the camera is there. Where the world does not run (no WebGL, print, the overview), the same two photos on the page (<SlowDrift>, setup/SlowDrift.vue; `.dom-only`). -->
<div class="dom-only"><div class="stud-photos">
  <SlowDrift src="figures/students_cern.jpg" path="a" alt="VU students at CERN, summer 2026, in front of the Globe of Science and Innovation" />
  <SlowDrift src="figures/students_alice.jpg" path="b" alt="VU students in hard hats in the ALICE cavern, summer 2026" />
</div></div>
<div class="stud-num"><b>13</b>VU students at CERN, summer 2026</div>
<div class="stud-route">course · CERN · thesis</div>

<!-- facts: lhcb-vilnius-students, vu-students-cern-2026-photos -->

<!--
Picture: VU's summer students at CERN in 2026: in front of the Globe of Science and Innovation, and in the ALICE cavern (VU, "More Lithuanian Students Than Ever Complete Summer Internships at CERN", 3 Sep 2026; photos from the students' personal archive). Programmes: the CERN Summer Student Programme, IRIS-HEP, Erasmus+.
The route: the course "CERN data-analysis methods" (Physics Faculty and Business School, 140 students over three semesters), a stay at CERN (summer placements, Erasmus+, LMT, the CERN summer student programme), a thesis in the group (MSc: Sophia, Mikas; BSc: Meda, Neilas, Eliza).
Sources: lhcb-vilnius-students (VU, 20 Aug 2026: 13 VU students on summer placements at CERN, the largest number of VU students); vu-students-cern-2026-photos; the course: VU's educational-initiative report, 28 Oct 2026 (LDFK's figures); placements and theses: the owner's words, 1 Dec 2026 (LDFK).

(~0.8 min)
-->

---
onscreen: words          # the projects' names (the owner, 8 Dec: "projects, MSCA, LMT, 2xERC proposals")
space:
  sway: 0
  dim: 0
  ambient: 0
  path:   # the library's preset `arcs` (globe 2.0.0), after a hold under the black
    - [0.25, { at: [220, 0.025, -16], dist: 5.915, yaw: 0, pitch: 0 }]   # slide 8's pose (the students' photographs), held while the page goes to black (<BlackDip>; three keys: the curve stands still)
    - [0.5, { at: [220, 0.025, -16], dist: 5.915, yaw: 0, pitch: 0 }]
    - [0.7, { at: [220, 0.025, -16], dist: 5.915, yaw: 0, pitch: 0 }]
    - [1.5, { at: [200, 1.85, 0], dist: 6.6, yaw: 0, pitch: 2 }]      # unseen, under the black: close on Europe, where the arcs leave Vilnius
    - [3.4, { at: [200, 1.85, 0], dist: 6.4, yaw: 0, pitch: 2 }]
    - [10.2, { at: [200, 1.25, 0], dist: 7.9, yaw: 4, pitch: 8 }]     # back and east after the long arc: Vilnius and Japan in one view
    - [60, { at: [200, 1.25, 0], dist: 7.7, yaw: 4, pitch: 8 }]
steps: { globe: 2, team: 0, students: 0 }   # the board and the photographs of slides 7 and 8 go (left on, they would stand in the world beside the globe)
---

<StageSoundtrack src="audio/starfire_bed.m4a" :level="0.15" start />
<StageSoundtrack src="audio/starfire_bed.m4a" :level="0.15" :clip-at="0" />
<!-- The projects on the globe (the owner, 8 Dec: "some slide (but figurative) on projects, MSCA, LMT, 2xERC proposals"), one movement (globe 2.0.0, 15 Dec): through black to Europe close, where light leaves Vilnius: a packet to Japan (Penta-Charm, LMT and JSPS, with the theorists in Japan), one to Brussels (MSCA: PHANTOM, a postdoctoral fellowship at VU), and two dashed arcs to Brussels (two ERC proposals, pending: no packet travels them); then the globe turns and the camera draws back after the long arc, to Vilnius and Japan in one view, where packets go on leaving. The names follow their arcs (<VisualPin>; `left`, `top`: where the view at rest puts them, for the plate and print). Names only; no money on screen. -->
<BlackDip />
<VisualPin of="globe" anchor="arc0" :dx="-52" :dy="-78" left="682px" top="69px" class="proj-name proj-pin p3">Penta-Charm<small>LMT · JSPS</small></VisualPin>
<VisualPin of="globe" anchor="to1" :dx="-196" :dy="-12" left="86px" top="188px" class="proj-name proj-pin p1">MSCA<small>PHANTOM</small></VisualPin>
<VisualPin of="globe" anchor="arc3" :dx="-104" :dy="-104" left="178px" top="64px" class="proj-name proj-pin p2">ERC<small>proposals</small></VisualPin>

<!-- facts: lhcb-vilnius-phantom-msca -->

<!--
Picture: the globe comes to rest with Lithuania and Japan in view; arcs from Vilnius to Japan (Penta-Charm: the LMT and JSPS bilateral project, 2026–2028, with theorists in Japan), to Brussels (PHANTOM, an MSCA Postdoctoral Fellowship at Vilnius University, 2025–2027), and two dashed arcs (two ERC proposals, submitted in 2026, decisions pending).
Sources: CORDIS, project 101244743 (PHANTOM, HORIZON-TMA-MSCA-PF-EF, host Vilniaus universitetas, 1 Aug 2025 – 31 Jul 2027); LDFK's projects slide (Penta-Charm, ERC proposals: the owner's words, 1 Dec 2026).

(~1.2 min)
-->

---
onscreen: words          # the owner, 8 Dec: "something cool schematic on AUGUSTAS erc diagram"; the layer names, the input and the output; 14 Dec: the channels' names and the legend
clicks: 1
space:   # the camera stands over the channels' station at [1200, 0, 0] from the first frame (`pentaquark-channels`' preset `drift`: a slow sweep of a few degrees to and fro): before the click AUGUSTAS fills this view, on the click it draws back and the field comes up, and the camera does not move for it
  sway: 0
  dim: 0
  ambient: 0
  path:   # the first three keys hold the globe's view while the page goes to black (<BlackDip />; three, so the curve stands still: with one, it swings back before it leaves)
    - [0.25, { at: [200, 1.25, 0], dist: 7.7, yaw: 4, pitch: 8 }]   # slide 9's last pose
    - [0.5, { at: [200, 1.25, 0], dist: 7.7, yaw: 4, pitch: 8 }]
    - [0.75, { at: [200, 1.25, 0], dist: 7.7, yaw: 4, pitch: 8 }]
    - [1.6, { at: [1199.25, 0, 1.45], dist: 13.1, yaw: 4, pitch: 54 }]   # unseen, under the black
    - [45, { at: [1199.25, 0, 1.45], dist: 12.6, yaw: 13, pitch: 50 }]
    - [100, { at: [1199.25, 0, 1.45], dist: 13.0, yaw: 4, pitch: 53 }]
    - [160, { at: [1199.25, 0, 1.45], dist: 12.7, yaw: 12, pitch: 51 }]
    - [230, { at: [1199.25, 0, 1.45], dist: 12.8, yaw: 8, pitch: 52 }]
steps: { globe: 2, aug: 1, channels: 0 }   # AUGUSTAS at work; the field waits for the click; the globe keeps slide 9's step, so it darkens with the black dip instead of going out at the page change (from here it is 1000 units off and is not drawn)
---

<StageSoundtrack src="audio/starfire_bed.m4a" :level="0.15" start />
<StageSoundtrack src="audio/starfire_bed.m4a" :level="0.15" :clip-at="0" />
<!-- AUGUSTAS live in the world (15 Dec, the owner: "Yes to all for fable visuals"; the library's `augustas-flow`, in place of the SVG schematic, whose arrival cost a 267 ms frame): three terraces in grains, the physics tools in front, the agent's loop a step up, the physicists' four gates at the back; LHCb's data streams in, the agent calls a tool, the answer rises to a gate and is released onward or routed back, every action drops an entry into the provenance log, a released result fills a predicted peak of the spectrum. The words follow their parts (<AugustasWords>, setup/AugustasWords.vue, the library's <AugustasLabels> with the twelve parts' names added, 17 Dec: the owner, "In lppm i want text showing different parts of Augustas"): the name and its spelt-out form top left, the three layers' names, the four tools', the agent's four steps, the four gates', LHCb data in, the pentaquark spectrum out, the provenance log; each part's name lights while its part works (a gate's as the result reaches it), and they all go out as the form draws back on the click.
     The click (the owner, 14 Dec: "show like a heatmap with possible pentaquark channels in 3d where the output is"): one movement, no camera move: AUGUSTAS draws back behind the field's far right corner and keeps working, and its output runs as one stream along the ground into the field of search channels, which comes up as before: one tower a b-hadron decay channel, its height and colour its status, nothing else. The channels with an observed state or with evidence rise first (Λb⁰ → J/ψ p K⁻ leading), then the ones searched without a signal, then the open field: decays seen with no pentaquark search published, and channels proposed in print whose decay is not yet published. 27 channels, each with its source (the library's pentaquark-channels/input/channels.json; the facts below). -->
<!-- Where the world does not run (no WebGL: the plate is the slide before its click; print), the field at rest as a picture with AUGUSTAS small behind it (this deck's own still of the slide at its click, public/stills/10.jpg, at the labels' pose), under the labels. Hidden over the live world (styles/index.css). -->
<BlackDip :down="0.5" :hold="1.1" />
<img class="field-still" :class="{ on: $clicks > 0 }" src="/figures/channels_field.jpg" alt="" />
<StageSteps :set="{ aug: 1, channels: 0 }" :clicks="{ 1: { aug: 2, channels: 1 } }" />
<!-- Where no frame is drawn the words stand at a pose: before the click, the camera at the plate's held last frame (the plate is cut at 30 s: the path at 30 s, computed with the stage's pathAt); after it, the rest pose, at which the field's still picture is taken. -->
<div class="after-dip"><AugustasWords of="aug" :aside="$clicks > 0" :pose="$clicks > 0 ? { at: [-0.75, 0, 1.45], dist: 12.8, yaw: 8, pitch: 52 } : { at: [-0.75, 0, 1.45], dist: 12.71, yaw: 12.2, pitch: 50.85 }" /></div>
<PentaquarkChannelLabels of="channels" :shown="$clicks > 0" :pose="{ at: [-0.75, 0, 1.45], dist: 12.8, yaw: 8, pitch: 52 }" />
<!-- One line (the owner, 14 Dec, via Home), once the open field has come up (10 s after the click; at once in print): arithmetic on the table, fact lhcb-pentaquark-channel-pace. -->
<div class="pace-line" :class="{ on: $clicks > 0 }">At today’s pace (9 channels searched in 11 years), the 18 channels with no search take about 23 years.</div>

<!-- facts: lhcb-pentaquark-2019, lhcb-pentaquark-channels-observed, lhcb-pentaquark-channels-evidence, lhcb-pentaquark-channels-searched, lhcb-pcs4338-2022, lhcb-pcs4459-evidence-2020, lhcb-pc4337-bs-evidence-2021, lhcb-jpsippi-exotic-evidence-2016, lhcb-lambdab-lcdbar0k-2023, lhcb-lambdab-sigmacdk-2024, lhcb-jpsi-xi-next-step-2025, lhcb-upgrade2-pentaquark-channels, lhcb-b0-jpsippbar-2019, lhcb-lambdab-chic1ppi-2021, cms-lambdab-jpsixik-2024, lhcb-pentaquark-channel-pace -->

<!--
Picture: the owner's ERC Starting Grant proposal AUGUSTAS (Autonomous Universal Generative Unbiased Spectroscopy Toolkit for Anomaly Searches, 60 months, Vilnius University) as a world of grains at work: deterministic physics tools at the bottom (datasets, calibration, the amplitude-model generator with GPU fits, anomaly statistics; no physics computed by a language model), the agent in the middle (plans, calls the tools, verifies, documents), physicists on top releasing or routing back at four gates (analysis strategy, blind results, unblinding, publication); every action into an append-only provenance log. The programme: rediscover the known Pc states blind, then at least 20 unexplored channels.
Click: the field of b-hadron decay channels for hidden-charm pentaquarks, 27 of them in five rows by the system a state would show in (J/ψ p; ψ(2S) p, χc p, ηc p; Σc D̄ and Λc D̄; J/ψ Λ; J/ψ Ξ and ηc Ξ). Height and colour are the channel's status only. Observed: Λb⁰ → J/ψ p K⁻ (2015, 2019) and B⁻ → J/ψ Λ p̄ (2022). Evidence: Ξb⁻ → J/ψ Λ K⁻, Bs⁰ → J/ψ p p̄, Λb⁰ → J/ψ p π⁻ (the last for exotic contributions together, not one state). Searched without a signal: Λb⁰ → ηc p K⁻, Λb⁰ → ψ(2S) p π⁻, Λb⁰ → χc1 p π⁻, Λb⁰ → Λc⁺ Ds⁻ K⁺ K⁻. Ten decays are observed with no pentaquark search published (Λc⁺ D̄⁽*⁾⁰ K⁻ and Σc⁽*⁾⁺⁺ D⁽*⁾⁻ K⁻, whose papers say they prepare such searches, among them; Λb⁰ → J/ψ Λ φ is CMS's observation, Λb⁰ → J/ψ Ξ⁻ K⁺ CMS's first, and B⁰ → J/ψ p p̄ is seen with only its Bs⁰ sister analysed). Eight channels are proposed in print and their decay is not yet published. That is 18 open channels from public sources, as of 14 Dec 2026; the proposal's own list of "at least 20" is not public and is not what is drawn. The line: 9 channels with a published analysis (2 + 3 + 4) between LHCb's first pentaquark paper (July 2015) and December 2026 is about 0.79 a year; the 18 open ones (10 + 8) at that rate take about 23 years. It counts channels, not papers; counting only the 5 channels with a signal gives about 41 years.
On screen since 16 Dec (the owner: "Yes for slide 10", to the review's finding that the 27 names were too small to read): names only on the observed and evidence channels, each as its final state (J/ψ p K⁻ from Λb⁰, J/ψ p π⁻ from Λb⁰, J/ψ p p̄ from Bs⁰, J/ψ Λ p̄ from B⁻, J/ψ Λ K⁻ from Ξb⁻), and three rows' names (the J/ψ p and J/ψ Λ rows are named by their channels), at the type floor; the other channels are their towers and the legend. The legend's note, off the screen now: height and colour give each channel's status as of December 2026; sources LHCb, CMS, PDG 2026 and proposals in print.
Sources: the owner's ERC proposal, part B1 (LDFK's AugustasDiagram, 1 Dec 2026); for the channels, each one's papers in the library's table (LHCb and CMS; the PDG's 2026 review of pentaquarks; the proposing papers), and the facts cited above.

(~1.3 min)
-->

---
onscreen: words          # the project's name (the owner, 8 Dec: "Something on the physics results, show these 3 pentaquark types with Japanese project"); the three names are labels in the world
space:
  sway: 2
  dim: 0
  ambient: 0
  path:
    - [0.25, { at: [1199.25, 0, 1.45], dist: 12.8, yaw: 8, pitch: 52 }]   # slide 10's view, held while the page goes to black (three keys: the curve stands still)
    - [0.5, { at: [1199.25, 0, 1.45], dist: 12.8, yaw: 8, pitch: 52 }]
    - [0.75, { at: [1199.25, 0, 1.45], dist: 12.8, yaw: 8, pitch: 52 }]
    - [1.6, { at: [800, -0.2, 0.6], dist: 24, yaw: -12, pitch: 34 }]   # unseen, under the black
    - [7, { at: [800, -1.1, 0.6], dist: 15.6, yaw: -4, pitch: 25 }]   # the library's `pentaquark-interiors` 2.0.0, preset `three`: closer than before, the three across two thirds of the frame
    - [80, { at: [800, -1.1, 0.6], dist: 15, yaw: 5, pitch: 23 }]
steps: { inside: 1, channels: 0, aug: 0 }
---

<StageSoundtrack src="audio/starfire_bed.m4a" :level="0.15" start />
<StageSoundtrack src="audio/starfire_bed.m4a" :level="0.15" :clip-at="0" />
<!-- The physics: what is inside LHCb's pentaquarks? Three pictures, each alive in grains (Tokyo's forms rebuilt in the cover's vocabulary, the library's `pentaquark-interiors` 2.0.0, so the three are told apart at a glance): a molecule (a charmed baryon and an anti-charmed meson, each in its own skin, well apart, circling, bunches of grains crossing between them), a compact state (five quarks in one tight skin, gluon curls between them), hadroquarkonium (the c c̄ pair in a small skin deep inside a wide faint cloud, the three light quarks far out in it). Telling them apart is the Lithuania–Japan project Penta-Charm's question: the group's measurements against the Japanese theorists' models. -->
<BlackDip :down="0.5" :hold="1.1" />
<div class="proj-name after-dip-text" style="left: 40px; top: 34px">Penta-Charm<small>Lithuania · Japan</small></div>
<!-- The three names (the review, 16 Dec): words on the page in the deck's face, each beside its form as the camera moves (`lppm-pins` in space.json sends where the three are; setup/pins.js). They were the stage's canvas labels, drawn in a fallback face. `left`, `top`: where the settled pose puts them, for the plate and print. -->
<VisualPin of="interior-names" anchor="molecule" left="294px" top="312px" class="pc-name after-dip-text"><span>molecule</span></VisualPin>
<VisualPin of="interior-names" anchor="compact" left="474px" top="401px" class="pc-name after-dip-text"><span>compact</span></VisualPin>
<VisualPin of="interior-names" anchor="hadroquarkonium" left="716px" top="315px" class="pc-name after-dip-text"><span>hadroquarkonium</span></VisualPin>

<!-- facts: pc-molecule-deuteron-like, pc-hadrocharmonium-picture, lhcb-pentaquark-2019 -->

<!--
Picture: three pictures of a pentaquark's inside, named in the world: molecule, compact, hadroquarkonium. The group's searches (pentaquarks in open-charm channels, the ECC method for lost neutral particles, two Run 2 papers, two Run 3 analyses) test them with the theorists in Japan (Penta-Charm, LMT and JSPS, 2026–2028; the workshop in Nagoya, November 2026).
Sources: pc-molecule-deuteron-like (PDG's pentaquark review), pc-hadrocharmonium-picture (Dubynskiy and Voloshin), lhcb-pentaquark-2019; LDFK's directions and projects slides (the owner, 1 Dec 2026).

(~1 min)
-->

---
onscreen: words          # (16 Dec, the owner: "Also need a slide on veritasium paper") the name and one number, as slide 11's
space: { at: [800, -1.1, 0.6], dist: 15, yaw: 5, pitch: 23, sway: 0, dim: 0.7, ambient: 0 }   # slide 11's last pose, held, the three interiors dimmed behind the frame (slide 13's path, the module, starts from this pose: change the two together)
steps: { inside: 1, channels: 0, aug: 0 }
---

<StageSoundtrack src="audio/starfire_bed.m4a" :level="0.15" start />
<StageSoundtrack src="audio/starfire_bed.m4a" :level="0.15" :clip-at="0" />
<!-- (16 Dec, the owner: "Also need a slide on veritasium paper") The group's review with VU's Faculty of Mathematics and Informatics, „Monte Carlo simulation for the LHC experiments at CERN: A comprehensive overview“ (Physics Open 29 (2026) 100478), as Veritasium showed its first page in „Randomness is a lie. Let me explain“ (Nov 2026). The frame is LDFK's (cut from the owner's screenshot, 26 Nov); it pushes in slowly as slide 8's photos did (<SlowDrift>). "over 5.5 million": the owner's count of 1 Dec; it only grows. -->
<div class="vt-frame"><SlowDrift src="figures/veritasium.jpg" path="a" alt="The first page of the review in Physics Open, as shown in Veritasium's video" /></div>
<div class="proj-name" style="left: 40px; top: 34px">Veritasium<small>over 5.5 million views</small></div>

<!-- facts: physics-open-mc-overview-2026 -->

<!--
Picture: the first page of our review „Monte Carlo simulation for the LHC experiments at CERN: A comprehensive overview“ (M. Rapševičiūtė, A. Šilalė, M. Šarpis, V. Rapševičius; Physics Open 29 (2026) 100478), with VU's Faculty of Mathematics and Informatics, as it appears in Veritasium's video „Randomness is a lie. Let me explain“ (November 2026), over 5.5 million views.
Sources: physics-open-mc-overview-2026 (Crossref); the video, youtube.com/watch?v=uXuQF_PPg5U (the frame: the owner's screenshot, 26 Nov 2026, as in LDFK); "over 5.5 million views": the owner's count of 1 Dec 2026 (not in the facts bank: the bank refuses new entries while lhcb-week-vilnius-media-reach has no public source).

(~0.4 min)
-->

---
clicks: 1
space:
  sway: 0
  dim: 0
  ambient: 0
  path:   # (16 Dec, the owner: "We can show scifi module directly and only at the very end the full detector. Will be bigger impact. With this zoomout from close up": the detector slide is gone, the full detector is first seen in slide 14's clip) from the Veritasium slide's pose (slide 11's last, held: three keys, so the curve stands still while the page goes to black), through black (<BlackDip />), to the module's end; then the library's slow move round it (lis-module's preset `orbit`, the station at [600, 0, 0]; the owner, 13 Dec: "more resolved and dynamic, some panning, orbitting")
    - [0.2, { at: [800, -1.1, 0.6], dist: 15, yaw: 5, pitch: 23 }]
    - [0.4, { at: [800, -1.1, 0.6], dist: 15, yaw: 5, pitch: 23 }]
    - [0.6, { at: [800, -1.1, 0.6], dist: 15, yaw: 5, pitch: 23 }]
    - [1.5, { at: [599.786, -0.25, 0], dist: 9, yaw: 120, pitch: 18 }]   # the approach
    - [6.5, { at: [599.786, -0.25, 0], dist: 6.9, yaw: 140, pitch: 14 }]   # the module's end: the fibre up the middle of the frame, the block at its foot
    - [33.5, { at: [599.88, -0.7, -0.02], dist: 5, yaw: 153, pitch: 9 }]   # closer on the block and the foot of the fibre
    - [65.5, { at: [599.8, 0.15, 0], dist: 5.9, yaw: 127, pitch: 17 }]   # up and round toward the read-out end
    - [101.5, { at: [599.45, -0.1, 0], dist: 7.5, yaw: 162, pitch: 7 }]   # low and wide along the mats
    - [137.5, { at: [599.786, -0.25, 0], dist: 6.6, yaw: 141, pitch: 13 }]   # back to rest; the form's own slow turn goes on
steps: { det: 0, inside: 0, lis: 1, pulse: 1 }
---

<StageSoundtrack src="audio/starfire_bed.m4a" :level="0.15" start />
<StageSoundtrack src="audio/starfire_bed.m4a" :level="0.15" :clip-at="0" />
<!-- The module's end from its CAD model as grains (the library's `lis-module` 1.2.0, 14 Dec: grains sampled from the CAD's own surfaces and edges, lit by their faces; LDFK's form until then): the fibre mats, panels, the cold box, the electronics; the light injection block and its fibre across the mats white (`lis-module-pulse`, step 1). The click (step 2): pulses of light run from the block along the injection fibre across the mats, one every 1.6 s. The camera moves slowly round the module's end for a little over two minutes, then the form turns a few degrees to and fro. The one word, LIS, stays beside the block (<VisualPin>). -->
<BlackDip />
<StageSteps :set="{ pulse: 1 }" :clicks="{ 1: { pulse: 2 } }" />
<VisualPin of="lis" anchor="block" :dx="10" :dy="16" left="490px" top="384px" class="world-name">LIS</VisualPin>
<!-- (16 Dec) SciFi and the owner's three numbers (13 Dec: "how many km of fibers, how many individual planes and how many cold boxes"), here since the detector slide went: they come as the black opens -->
<div class="world-name after-dip-text" style="left: 40px; top: 30px">SciFi</div>
<div class="world-facts after-dip-text" style="left: 40px; top: 75px"><div>over 11,000 km of fibre</div><div>12 layers in 3 stations</div><div>256 cold boxes</div></div>

<!-- facts: lhcb-scifi, lhcb-scifi-layout, lhcb-scifi-cold-boxes, lhcb-scifi-lis, lhcb-scifi-lis-vcsel, lhcb-vilnius-scifi-lis -->

<!--
Picture: the end of one SciFi module (FreeCAD from the module's STEP file; the library's `lis-module`) as grains, the first sight of the SciFi (since 16 Dec the whole detector is first seen in the next slide's clip, which draws back from a module like this one to LHCb); top left, "SciFi" and three numbers: over 11,000 km of 250 µm fibre, 12 layers in three stations of about 6 m × 5 m, 256 cold boxes (one at each readout end of the 128 modules); white: the light injection system, its block at the module's edge and the fibre that carries the light across the mats; on the click, the light runs along that fibre.
Sources: lhcb-scifi, lhcb-scifi-layout, lhcb-scifi-cold-boxes; lhcb-scifi-lis (an external light driver on GBLD chips and a scratched fibre that injects light into the scintillating fibres, for calibration and commissioning), lhcb-scifi-lis-vcsel (a 670 nm VCSEL), lhcb-vilnius-scifi-lis (the group's service task).

(~1.2 min)
-->

---
onscreen: words          # the rings' names and "Thank you" (the owner, 8 Dec: "outlook and thankyou slide")
space:   # under the clip the world stands at the clip's last view of the rings (lhc-fcc-rings' preset `clip-end`, the station at [1000, 0, 0]); as the clip ends the live rings take the picture over (<VisualAfterClip>)
  sway: 0
  dim: 0
  ambient: 0
  path:
    - [0, { at: [1010.41, -8.124, 35.181], dist: 70.114, yaw: 4.557, pitch: 47.576 }]
steps: { lis: 0, pulse: 0, rings: 1 }
---

<!-- (16 Dec, the owner: "time the LHCb detector slide with a culmination in the audio (something like uzsikrauk karjerai) and a collision sound (clean, low-tone boom, but substantial)"; "for audio has to be slide 14 … no suspence"; "Also can use that blender rendered scifi"; then "there was a slomo effect both in sound and collision then clean low tone bang impressive", which is the Tokyo talk's finale of 13-14 Nov.) The clip, lhcb_to_fcc6.mp4: Licėjus' recorded close (the Blender-rendered SciFi module with the Lithuanian flag, turning to grains, the camera drawing back to the whole of LHCb) taken again with the collision in slow motion, as Tokyo's finale was (videos/recipes/: the patch to Užsikrauk karjerai's deck and the take's report): the camera pushes in on the interaction point from 12.2 s, the world falls to a twelfth of its speed from 17.1 s, the two bunches (brighter, as white needles) meet at 18.08 s with the camera 8 units from them and arcing round, it holds to 20.3 s and is back to full speed by 24.4 s, the debris lighting the detector from 22.2 s while the camera pulls back with it; the same end frame. The music (the owner on 9e081e1, via Home: "Boom is nice but it was not on bunch crossing but on first interaction with detector. I want slowmo effect and the sound on bunch crossing"): the bed plays on through the clip's opening and fades out from 5.5 s as starfire_lhcb.m4a (scripts/starfire_lhcb.py) comes in by a 5 s cross-fade at 6.19 s: Starfire's crescendo; the music eases back 4 dB under a low riser and dips to -9 dB for 0.14 s; on the crossing the boom (audio/lhcb_boom.wav, the owner's "nice" one of 9e081e1, made longer on 17 Dec: it carries on under the music for a few seconds); then the music rises from -6 dB through the slowed debris into Starfire's 1:37 arrival as the debris reaches the detector (the file's 16.0 s on the clip's 22.2 s). Counted on the clip's clock: `at` 18.05 (the crossing, 18.08), `hit` 11.86 (the stage nudges the clip's rate to the music). After the arrival the file eases to the bed's loudness and goes on as the bed through "Thank you", the credits and the questions (at 0.85 it sounds as the bed at 0.15). -->
<StageSoundtrack src="audio/starfire_lhcb.m4a" :level="0.85" :drop="{ clock: 'clip', at: 18.05, file: 'audio/starfire_lhcb.m4a', hit: 11.86, duck: 5.5, out: 0, fade: 3000, xfade: 5000, quiet: 1 }" />
<!-- (the review, 16 Dec) arrive() of the tag above raises whatever plays to 0.85 at once, and the drop's duck counts on the clip's clock, which starts only when the clip plays (up to ~1.5 s): this second tag's arrive comes after it and holds the bed at its own 0.15 through the clip's opening, and the drop's duck fades it out from 6 s as Starfire's crescendo comes in. -->
<StageSoundtrack src="audio/starfire_bed.m4a" :level="0.15" />
<!-- The last slide, a look to the future (the owner, 8 Dec: "then outlook and thankyou slide", "Last slide should be something like lookout to the future"); it stays up through the questions: LDFK's silent clip, LHCb, a collision, the climb to the LHC and FCC rings; the rings' names come with its last frame, then "Thank you". -->
<!-- 14 Dec (the owner: "last one shouldn't be static as well"): the clip ends mid-move on the two rings; from its last frame the same scene goes on live (the library's `lhc-fcc-rings`, Karjera's close, which the clip was recorded from): the camera keeps the clip's path and slows to rest over 24 s, the LHC's beams go round, and the whole turns a few degrees to and fro through the questions. The rings' names follow the rings (<VisualPin>). Without WebGL the clip holds its last frame, as before. -->
<VisualAfterClip visual="lhc-fcc-rings" preset="after" :origin="[1000, 0, 0]" :steps="{ rings: 2 }" />
<VideoPlayer src="lhcb_to_fcc6.mp4" muted :controls="false" transition="fade" />
<!-- What comes next (13 Dec, the owner via Home: the title's "FCC experiments and detector development" paid off): three lines (since 17 Dec: Upgrade II, the FCC decision and the owner's own line on LHCb Vilnius), top left, over the dark corner of the clip's end, 4 s before it ends; then the rings' names; "Thank you" last, 2.5 s after them. No group roles claimed in Upgrade II or the FCC. -->
<AtClipEnd :lead="4">
  <!-- 17 Dec, the owner: "Don't need the text \"lithuanian teams in drd...\" that line, Just \"LHCb Vilnius is a stepping stone to Lithuania's long term future in particle physics\" something like that": his sentence, last, in place of the DRD line -->
  <div class="world-facts next-lines"><div>LHCb Upgrade II, planned from 2036</div><div>FCC decision possibly in 2028</div><div>LHCb Vilnius is a stepping stone to Lithuania's long-term future in particle physics</div></div>
</AtClipEnd>
<AtClipEnd :lead="1.5">
  <VisualPin of="rings" anchor="lhcEast" :dx="14" :dy="-12" left="57.5%" top="20%" class="ring-lbl">LHC</VisualPin>
  <VisualPin of="rings" anchor="fcc" :dx="22" :dy="-8" left="82.5%" top="59%" class="ring-lbl">FCC</VisualPin>
</AtClipEnd>
<AtClipEnd :lead="1.5" style="transition-delay: 2.5s">
  <div class="thanks">Thank you</div>
</AtClipEnd>


<!-- facts: cern-ls3-hllhc, cern-fcc-council-2025, lhcb-upgrade2-scope -->

<!--
Clip: the SciFi module rendered in Blender with the Lithuanian flag, turning to grains, LHCb whole, then the camera in on the interaction point, the two bunches meeting at 18 s in slow motion (the world at a twelfth of its speed for 2.6 s, back to full speed by 24 s; the debris lights the detector at 22 s), the climb out to the LHC's ring and the FCC's (49 s, no sound of its own; Licėjus' recorded close, taken again with the slow motion). Starfire's crescendo, a breath, and the collision's long low hit on the crossing play over it. The words come with its last frame: the two rings' names and "Thank you".
Credits (not on the slide: the owner, 8 Dec, "No credits on last slide"): Music: Scott Buckley, "Starfire" (scottbuckley.com.au), CC BY 4.0 · Film and stills: Nebula Moments (Rimantas Unkevičius) · LHCb geometry: LHCb collaboration (GPL-3.0), via HSF Phoenix (Apache-2.0) · SciFi module: LHCb SciFi project.
Next, before "Thank you": LHCb Upgrade II (the Middle scenario endorsed by CERN's Research Board in 2025; installation in LS4, 2034–35, data from Run 5 in 2036; the UK's funding was withdrawn in 2026, so "planned"); the CERN Council's FCC decision, possibly in 2028; then, the owner's own line (17 Dec), LHCb Vilnius as a stepping stone to Lithuania's long-term future in particle physics (to say if asked: Lithuania's teams in CERN's detector R&D collaborations, DRD1 at Kaunas University of Technology, DRD3 and DRD6 at VU, fact lt-greybook-teams; off the screen since 17 Dec).
Sources: cern-ls3-hllhc (the LHC stopped until 2030, HL-LHC physics from June 2030), cern-fcc-council-2025 (the CERN Council's FCC decision, possibly in 2028), lhcb-upgrade2-scope, lhcb-upgrade2-uk-funding, lt-greybook-teams (CERN's Grey Book, 7 Oct 2026).

(~0.8 min)
-->

---
space: { at: [1010.56, -10.024, 44.912], dist: 61.317, yaw: 20.478, pitch: 31.384, sway: 0, dim: 0.76, ambient: 0 }   # the rings at rest behind the credits, dimmed (lhc-fcc-rings' preset `drift`), still turning slowly
steps: { rings: 2 }
---

<!-- No `start` here (the review, 16 Dec): the credits carry on what plays; opened here or after the file ends, they are silent rather than replaying the crescendo and the hit. -->
<StageSoundtrack src="audio/starfire_lhcb.m4a" :level="0.85" />
<!-- The credits, on their own slide after "Thank you" (the owner, 8 Dec: "No credits on last slide", then "So slide after the last with credits"). -->
<div class="credits-page">
  <p>Music: Scott Buckley, “Starfire” (scottbuckley.com.au), CC BY 4.0, cut</p>
  <p>LHCb Week film: Nebula Moments (Rimantas Unkevičius)</p>
  <p>TV clips: LRT</p>
  <p>LHCb geometry: LHCb collaboration (GPL-3.0), via HSF Phoenix (Apache-2.0)</p>
  <p>SciFi module model: LHCb SciFi project</p>
  <p>Coastlines and borders: Natural Earth; relief: NOAA ETOPO5</p>
  <p>Map of the LHC and FCC rings: © OpenStreetMap contributors; Natural Earth</p>
  <p>Students at CERN, 2026: the students' personal archive, via Vilnius University (vu.lt)</p>
  <p>Video frame: Veritasium, “Randomness is a lie. Let me explain” (YouTube)</p>
</div>

<!--
Credits as the licences ask. CERN's own material carries none.
Sources: assets/photos/photos.toml; the manifests' notes.

(~0 min)
-->
