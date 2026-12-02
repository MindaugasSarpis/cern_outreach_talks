---
theme: ../../theme
colorSchema: dark
transition: fade
routerMode: hash
aspectRatio: 16/9
addons:
  - slidev-addon-videos
  - slidev-addon-stage
videos:
  repo: MindaugasSarpis/cern_outreach_talks
  release: videos-2026-12-02-licejus
  fit: cover
  transition: dust          # clips arrive and leave as particles
  dust: '#7dd3fc'
stage:
  space: data/space.json
  # the Tokyo talk's look (2026-11-18), copied: a deep ground, no film grain or colour fringe, less bloom
  palette: { base: classic, bg: '#020203' }
  plugins: [hadron]
  lang: lt
  options: { maxBufferWidth: 1920, grain: 0.004, aberration: 0, bloom: 0.32, density: 0.6 }   # grain 0.004, not 0: `talk ready` reads 0 as a TV talk; the grain layer is hidden in styles/index.css   # the drawing buffer at most 1920 wide: a MacBook's Retina screen at about half its pixels
  sound: { flight: false, clip: false }
  motion: floor   # v0.11: under reduced motion the world runs, floored; without WebGL the slides' recorded plates play
title: "CERN ir LHCb · Vilniaus licėjus"
lang: lt                  # slides and notes; `pnpm talk lint` reads it
sources: notes            # sources in the speaker notes
onscreen: words           # one caption a slide, as the Tokyo talk; no titles
htmlAttrs:
  lang: lt
duration: 30min
info: |
  A CERN and LHCb introduction for the career day at Vilnius Lyceum (2 Dec 2026), grades 9–12, in Lithuanian:
  45 minutes with questions. Built in one day from the Tokyo talk (the cover, the atoms clip, the quark model,
  QCD, the quark recipes, CERN, the LHC, LHCb, the 2019 pentaquarks, the Dalitz plot, the three pictures) and
  Užsikrauk karjerai (the inventions, the speaker's road across Europe, the SciFi flag and the close:
  „LHC – mano greitintuvas“, „FCC – jūsų greitintuvas“), with „Age of Wonder“ under the talk and „Starfire“ on
  the close.
layout: cover
space: { at: [-32.2, 0.4, 0], dist: 12, yaw: -30, pitch: 14, sway: 1.5, dim: 0.12 }
---

<!-- the Tokyo cover: a slow CMS collision far behind; the colour-charge pentaquark (u u d c c̄) gathers out of its first
     crossing's flash; the name line fades in as it lands -->
<CoverCollision />

<div class="tokyo-title">
  <div class="t">Dr. Mindaugas Šarpis</div>
  <div class="who">LHCb grupė, Vilniaus universitetas</div>
</div>

<!-- facts: lhcb-vilnius-joined, lhcb-pentaquark-2015 -->

<!--
The cover: a CMS collision replays slowly far behind; out of its first crossing the pentaquark (u u d c c̄) gathers at
the right, with the collision's low sound; the name line fades in. A press on the cover starts a new round at once (its
sound needs that first press: browsers allow sound only after one).
Who is speaking, a Lyceum graduate; what the next half hour shows: CERN, the particle behind me, and the road there. (~1 min)
-->

---
space: { at: lhc, dist: 22, yaw: 15, pitch: 22 }
---

<VideoPlayer src="licejus_web.mp4" muted :controls="false" transition="fade" />
<!-- „Age of Wonder“ (Scott Buckley, CC BY 4.0), the Tokyo talk's bed, from here to the close; `+` / `-` set the level -->
<StageSoundtrack src="audio/wonder_bed.m4a" :level="0.3" start keys />

<!-- facts: lhcb-vilnius-joined, nftmc-opened-2016 -->

<!--
licejus_zoom3.mp4 (86,3 s since 1 Dec night: "panning out to cosmic web should be slow and dramatic": from the galaxy on at 0,42 speed, the web landing at 54,2 s; no sound of its own; the owner, 1 Dec: "this is for licejus zoomout - can you replace the nftmc one
with this? and make like a full length version? With these warp effects, they look really cool. Match the soundtrack";
"can also improve on uzsikrauk karjerai one"): his Google Earth flight out from the Lyceum building over Vilnius to the
land of Lithuania (its 30 s on one smooth speed ramp, 0,85× to about 1,6×), a warp building into the join (24,9 s, on the
music's phrase turn), then Užsikrauk karjerai's zoom from its climb into the clouds: the Earth from space, the galaxy
with its warp past the stars (on the music's swell, 36–41 s), the cosmic web from about 54 s, opening slowly. It ends on the web
and, with no press and no particle transition (the owner, 1 Dec night: "transition to slide 3 3d space should be automatic and
without this pixelation effect"), Užsikrauk karjerai's web slide follows in the same clip (licejus_web.mp4 = licejus_zoom3.mp4
+ web_grains.mp4, 118,3 s): the picture breaks into grains and the camera flies through the 3D web; it waits on the web. No caption. Made by videos/clips/licejus_zoom.py. (~1 min)
-->

---
space: { at: proton, dim: 1, ambient: 0 }
---

<!-- Užsikrauk karjerai's slide 4 (Innoday's funnel) recorded as a clip: the web's grains pour into the funnel, the
     Universe's history from the Big Bang's narrow end to today; the oldest light (the CMB disk); „13,8 mlrd. metų“ -->
<VideoPlayer src="funnel.mp4" muted :controls="false" transition="fade" />
<StageSoundtrack src="audio/wonder_bed.m4a" :level="0.3" start keys />

<!-- facts: universe-age-planck-2018, cmb-oldest-light-planck-2018, cmb-formed-380000-years-esa -->

<!--
funnel.mp4 (21 s): the web's grains fly into the funnel's shape; the narrow end is the Big Bang 13,8 billion years ago,
the wide end today; the disk is the oldest light we can see, the cosmic microwave background (Planck 2018), released
when the Universe was about 380 000 years old. Then into the smallest scale: the next slide.
Sources: Planck 2018 results VI, A&A 641, A6 (13,787 ± 0,020 billion years); ESA (the CMB). CMB map: ESA and the Planck
Collaboration, CC BY-NC 3.0 IGO (reprojected, smoothed, recoloured). (~0.75 min)
-->

---
space: { at: proton, dim: 0.2 }
---

<VideoPlayer src="atoms_fast.mp4" muted :controls="false" />
<StageSoundtrack src="audio/wonder_bed.m4a" :level="0.3" start keys />

<!-- facts: proton-mass-quarks-1-percent -->

<!--
atoms_fast.mp4 (47 s): from a hair down through the atom and its nucleus to the three quarks of a proton. It ends on the
proton and waits.
Two things about quarks: nobody has seen one alone (they come in groups); the three make about 1 % of the proton's mass,
the rest is the energy of their motion and of the force that holds them.
Source: Yang et al., PRL 121 (2018) 212001. (~1 min)
-->

---
space: { at: paper, dim: 0.06 }
---

<div class="num tr">1964<span class="name">kvarkai</span></div>
<div class="cap r">Gell-Mannas ir Zweigas pasiūlo kvarkų modelį</div>
<StageSoundtrack src="audio/wonder_bed.m4a" :level="0.18" start keys />

<!-- facts: quark-model-1964-papers, pentaquark-idea-1964 -->

<!--
The world's two papers: Murray Gell-Mann (Phys. Lett. 8 (1964) 214, received 4 January) and George Zweig at CERN
(CERN-TH-401, 17 January; his "aces"). Both already allow, besides three quarks and a quark with an antiquark, four
quarks with an antiquark: what is now called a pentaquark.
Sources: M. Gell-Mann, Phys. Lett. 8 (1964) 214; G. Zweig, CERN-TH-401 (1964). (~1 min)
-->

---
space: { at: proton, dim: 0.97 }   # the world nearly dark: the flat slide carries it
---

<!-- the Tokyo talk's QCD slide: the theory's equations and diagrams flying past at different depths -->
<QcdStorm>

$$\mathcal{L}_{\mathrm{QCD}} = \sum_f \bar\psi_f\left(i\gamma^\mu D_\mu - m_f\right)\psi_f - \tfrac14\, G^a_{\mu\nu}G^{a\,\mu\nu}$$

$$D_\mu = \partial_\mu - i g_s T^a A^a_\mu$$

$$G^a_{\mu\nu} = \partial_\mu A^a_\nu - \partial_\nu A^a_\mu + g_s f^{abc} A^b_\mu A^c_\nu$$

$$\left[T^a, T^b\right] = i f^{abc}\, T^c$$

$$\mu^2 \frac{d\alpha_s}{d\mu^2} = -\frac{\alpha_s^2}{4\pi}\left(11 - \tfrac23 n_f\right) + \mathcal{O}(\alpha_s^3)$$

$$\alpha_s(Q^2) = \frac{12\pi}{(33 - 2n_f)\,\ln\!\left(Q^2/\Lambda^2\right)}$$

$$\langle O\rangle = \frac1Z\int \mathcal{D}U\; \det M[U]\; O[U]\; e^{-S_g[U]}$$

$$S_g = \beta \sum_{\square}\left(1 - \tfrac13\,\mathrm{Re}\,\mathrm{Tr}\, U_\square\right)$$

$$V(r) = -\frac43\,\frac{\alpha_s}{r} + \sigma r$$

$$\mathcal{L}_{3g} = -g_s f^{abc}\left(\partial_\mu A^a_\nu\right)A^{b\,\mu}A^{c\,\nu}$$

$$\mathcal{L}_{4g} = -\tfrac14\, g_s^2\, f^{abe}f^{cde}\, A^a_\mu A^b_\nu A^{c\,\mu}A^{d\,\nu}$$

$$\mathcal{L}_{\mathrm{gf}} = -\frac{1}{2\xi}\left(\partial^\mu A^a_\mu\right)^2 + \left(\partial^\mu \bar c^a\right) D^{ab}_\mu c^b$$

$$\frac{\partial q(x,\mu^2)}{\partial \ln\mu^2} = \frac{\alpha_s}{2\pi}\int_x^1 \frac{dz}{z}\, P_{qq}(z)\, q\!\left(\frac{x}{z},\mu^2\right)$$

$$P_{qq}(z) = \frac43\left[\frac{1+z^2}{(1-z)_+} + \frac32\,\delta(1-z)\right]$$

$$m_\pi^2 f_\pi^2 = -(m_u + m_d)\,\langle \bar q q\rangle$$

$$T^\mu_{\ \mu} = \frac{\beta(g_s)}{2 g_s}\, G^a_{\mu\nu}G^{a\,\mu\nu} + \sum_q m_q\, \bar q q$$

</QcdStorm>
<div class="cap">Kvantinė chromodinamika: kvarkus ir gliuonus aprašanti teorija</div>
<StageSoundtrack src="audio/wonder_bed.m4a" :level="0.2" start keys />

<!-- facts: asymptotic-freedom-1973, alpha-s-world-average-2024, proton-mass-quarks-1-percent -->

<!--
The theory of the strong force: its Lagrangian, the running of the coupling, the lattice path integral, the Cornell
potential and the diagrams fly past at different depths. At the scale of hadrons the coupling is not small, so the
masses and structure of hadrons come from lattice QCD and from models, not from a short calculation.
Sources: PDG, Review of Particle Physics 2024, "Quantum Chromodynamics"; Gross and Wilczek, PRL 30 (1973) 1343;
Politzer, PRL 30 (1973) 1346. (~0.75 min)
-->

---
space: { at: families, dim: 0.97 }   # the world nearly dark: the flat slide carries it
---

<QuarkRecipes nopenta />
<StageSoundtrack src="audio/wonder_bed.m4a" :level="0.22" start keys />

<!-- facts: kaon-quark-content, lambda-b-contains-b, gellmann-1964-five-quark-sentence, exotic-hadrons-particle-zoo -->

<!--
The six quarks, then the recipes: mesons (a quark and an antiquark: π⁺ u d̄, K⁺ u s̄, D⁰ c ū, J/ψ c c̄, B⁺ u b̄, Υ b b̄),
baryons (three quarks: p uud, n udd, Λ uds, Ω⁻ sss, Λc⁺ udc, Ξcc⁺⁺ ucc, Λb⁰ udb), and last five, u u d c c̄, a
pentaquark, with four slow heartbeats as it comes to the front. The top quark stays dim: it decays before it can bind.
The quark names on screen are in English (the owner, 1 Dec: "english quark names"): up, down, strange, charm, bottom, top.
Sources: PDG (quark model); LHCb, PRL 119 (2017) 112001 (Ξcc⁺⁺). (~1 min)
-->

---
space: { at: lhc, dist: 22, yaw: 15, pitch: 22 }
---

<VideoPlayer src="cern_overview_swoosh.mp4" />
<AtClipEnd :lead="0.6"><div class="veil tl"></div><div class="num tl">2018<span class="name">Lietuva – asocijuotoji narė</span></div></AtClipEnd>
<AtClipEnd :lead="8.7"><div class="cap">CERN, Ženeva: didžiausia pasaulyje dalelių fizikos laboratorija</div></AtClipEnd>
<StageSoundtrack src="audio/wonder_bed.m4a" :level="0.26" start keys />

<!-- facts: cern-largest-particle-physics-lab, lhc-geneva-27km-100m-four-experiments, cern-lithuania -->

<!--
cern_overview_swoosh.mp4 (11 s, its swoosh on the dive): from the Earth down to Geneva, the LHC ring drawn with its four
experiments. As it ends: 2018, the year Lithuania became a CERN Associate Member State (8 January, the first Baltic
state; it lets Lithuanians apply for CERN jobs, which matters for the room).
Sources: home.cern. (~0.75 min)
-->

---
space: { at: lhc, dim: 0.25 }
---

<VideoPlayer src="cern_footage_2022_013_001_tunnel_cut.mp4" muted />
<AtClipEnd :lead="15.5">
<div class="veil top"></div>
<div class="nums3">
  <div class="num">27 km<span class="name">LHC žiedas</span></div>
  <div class="num">13,6 TeV<span class="name">susidūrimo energija</span></div>
  <div class="num">−271,3 °C<span class="name">magnetai</span></div>
</div>
<div class="cap">Didysis hadronų greitintuvas, 100 m po žeme</div>
</AtClipEnd>
<StageSoundtrack src="audio/wonder_bed.m4a" :level="0.28" start keys />

<!-- facts: lhc-geneva-27km-100m-four-experiments, cern-lhc-size-cost, cern-lhc-energy, cern-lhc-cold, lhc-turns-per-second -->

<!--
The LHC tunnel (CERN-FOOTAGE-2022-013-001, 18 s, muted). A ring of 27 km about 100 m under the French–Swiss border; two
proton beams go round it in opposite directions over eleven thousand times a second and meet at four points.
13,6 TeV: Run 3's collision energy (two 6,8 TeV beams); −271,3 °C (1,9 K): the superconducting magnets when running,
colder than outer space (2,7 K). Since Long Shutdown 3 began on 29 June 2026 the LHC is warm for the HL-LHC upgrade:
say "when it runs".
Sources: home.cern (LHC facts; Long Shutdown 3). (~1 min)
-->

---
space: { at: lhc, dist: 22, yaw: 15, pitch: 22 }
---

<VideoPlayer src="lhcb.mp4" muted />
<StageSoundtrack src="audio/wonder_bed.m4a" :level="0.4" start keys />
<AtClipEnd :lead="45.5"><div class="cap">LHCb eksperimentas CERN</div></AtClipEnd>

<!--
lhcb.mp4 (0:47, the library's): the LHCb detector in 3D, muted, „Age of Wonder“ under it. The experiment the Vilnius group
works on: built to catch what comes out of the collisions, above all particles with b and c quarks. (~1 min)
-->

---
space: { at: lhc, dist: 22, yaw: 15, pitch: 22, dim: 0.6 }
---

<StagePhoto src="figures/lhcb_detector.jpg" alt="LHCb detektorius savo kaverne po LHCb vėliava, 2024 m. kovas" focus="50% 50%">
<PanCanvas src="figures/lhcb_detector.jpg" :from="1" :to="1.12" :drift="[0, 0]" :focus="[50, 50]" :delay="0.5" :seconds="40" />
<div class="shade tl strong"></div>
<div class="num tl">5&nbsp;600 t<span class="name">LHCb detektorius</span></div>
<div class="cap">21 m ilgio, 10 m aukščio, 100 m po žeme</div>
</StagePhoto>
<StageSoundtrack src="audio/wonder_bed.m4a" :level="0.3" start keys />

<!-- facts: lhcb-detector-size, lhcb-100m-below-ground, lhcb-three-storey-worked, lhcb-run3-readout-4tbs -->

<!--
The LHCb detector in its cavern, March 2024 (CERN-PHOTO-202403-050-3, M. Brice). 5 600 tonnes, 21 m long, 10 m high (about
three storeys), 100 m under ground near Ferney-Voltaire; its subdetectors one behind another; in Run 3 it reads out
4 TB a second in real time.
Sources: home.cern (LHCb); arXiv:2106.07701. (~0.75 min)
-->

---
space: { at: lhc, dist: 22, yaw: 15, pitch: 22, dim: 0.6 }
---

<StagePhoto src="figures/collaboration.jpg" alt="LHCb kolaboracijos nuotrauka prie detektoriaus, 2022 m. birželis" focus="50% 100%">
<PanCanvas src="figures/collaboration.jpg" :from="1" :to="1.1" :drift="[0, 0]" :focus="[50, 100]" :delay="0.5" :seconds="40" />
<div class="shade tl strong"></div>
<div class="num tl">1&nbsp;891<span class="name">LHCb narys</span></div>
<div class="cap">112 institutų iš 28 šalių, tarp jų Vilniaus universitetas</div>
</StagePhoto>
<StageSoundtrack src="audio/wonder_bed.m4a" :level="0.3" start keys />

<!-- facts: lhcb-collaboration-sep-2026, lhcb-vilnius-joined -->

<!--
The LHCb collaboration in front of its detector (group photo, June 2022). 1 891 members from 112 institutes in 28
countries (September 2026); Vilnius University joined in September 2024.
Sources: T. Gershon, LHCb report to the CERN SPC, 22 September 2026; Vilnius University. (~0.75 min)
-->

---
space: { at: project, dim: 0.6 }
---

<StagePhoto src="figures/hero_stumpe.jpg" alt="Bentas Stumpe laiko savo CERN jutiklinio ekrano stiklinę plokštę šalia išmaniojo telefono" focus="50% 30%">
<PanCanvas src="figures/hero_stumpe.jpg" :from="1" :to="1.1" :drift="[0, 0]" :focus="[50, 30]" :delay="0.5" :seconds="40" />
<div class="shade tr strong"></div>
<div class="num tr">1972<span class="name">jutiklinis ekranas</span></div>
<div class="cap">Bentas Stumpe su CERN valdymo pulto jutikliniu ekranu</div>
</StagePhoto>
<StageSoundtrack src="audio/wonder_bed.m4a" :level="0.26" start keys />

<!-- facts: gave-touch-stumpe-1972, gave-touch-sps-1976, gave-touch-johnson-1965 -->

<!--
Bent Stumpe in 2016 with one of his CERN touchscreen panels beside a smartphone. In 1972 the CERN engineer proposed
controlling an accelerator by touching a screen: one of the first touchscreens. Never "CERN invented the touchscreen":
E. A. Johnson described one in 1965 (UK). The SPS control room used them from its start in 1976.
Photo: Sophia Elizabeth Bennett / CERN, CC BY 4.0.
Source: cerncourier.com/a/the-first-capacitative-touch-screens-at-cern/. (~0.5 min)
-->

---
space: { at: project, dim: 0.6 }
---

<StagePhoto src="figures/first_website_crt.jpg" alt="Pirmosios svetainės puslapis „World Wide Web“ žaliomis raidėmis terminalo ekrane" focus="50% 50%">
<PanCanvas src="figures/first_website_crt.jpg" :from="1" :to="1.1" :drift="[0, 0]" :focus="[50, 50]" :delay="0.5" :seconds="40" />
<div class="shade tr strong"></div>
<div class="num tr">1990<span class="name">pirmoji svetainė</span></div>
<div class="cap">Pasaulinis žiniatinklis (WWW) gimė CERN</div>
</StagePhoto>
<StageSoundtrack src="audio/wonder_bed.m4a" :level="0.26" start keys />

<!-- facts: gave-www-proposal-lhc, gave-www-next-server, gave-www-first-site-date, gave-www-first-site-text -->

<!--
The first website's page as CERN restored it at info.cern.ch. In 1989 Tim Berners-Lee at CERN proposed a way for
physicists to share information; the first website ran at CERN by the end of 1990.
Source: home.cern (the birth of the web; info.cern.ch). (~0.5 min)
-->

---
space: { at: lhcb, dim: 1, ambient: 0, recorded: clip }   # the world dark under the clip; a back-step or a jump holds the clip's end
---

<!-- the Tokyo talk's data clip: LHCb close at eye level, the person for scale, a collision, its grains landing as the
     2019 histogram, the fit, three peaks; its own sound (the swell, the crossing's hit, the landing) over the music.
     As it ends its loop takes over and drifts. The axis and names are HTML over the clip's settled end. -->
<VideoPlayer src="data2019e.mp4" :controls="false" transition="fade" />
<!-- (for videos:check, which reads a clip's use from a player tag: <VideoPlayer src="data_loopb.mp4" muted loop />) -->
<ClipLoop src="data_loopb.mp4" />
<EndDrift :at="[50, 42]" :zoom="1.3" :sway="4.5" :period="20" :seconds="100" />
<StageSoundtrack src="audio/wonder_bed.m4a" :level="0.28" start keys />
<AtClipEnd :lead="5"><div class="spec-axis"><i style="left: 283.6px">4300</i><i style="left: 447.7px">4400</i><i style="left: 611.7px">4500</i><b>J/ψ p masė (MeV)</b></div></AtClipEnd>
<AtClipEnd :lead="4"><div class="spec-names"><i class="c" style="left: 300px; top: 112px">P<sub>c</sub>(4312)<sup>+</sup></i><i class="r" style="left: 498px; top: 44px">P<sub>c</sub>(4440)<sup>+</sup></i><i class="l" style="left: 556px; top: 22px">P<sub>c</sub>(4457)<sup>+</sup></i></div></AtClipEnd>
<AtClipEnd :lead="31.5"><div class="cap">LHCb, 2019: trys pentakvarkai Λ<sub>b</sub><sup>0</sup> → J/ψ p K<sup>−</sup> skilimuose</div></AtClipEnd>

<!-- facts: lambda-b-contains-b, lhcb-pentaquark-2015, lhcb-pentaquark-2019, pentaquark-idea-to-discovery-51-years -->

<!--
data2019e.mp4 (34 s, its own sound: since 1 Dec the Tokyo finale's smooth low hit on the crossing, 10.65 s, the owner: "the low bang on 14 should be more clear, not with this jitter like sound"; "substantial, low sound, high fidelity"): LHCb close at eye level, drawing back past a person for scale; a collision at the
middle (the hit on the crossing); its grains land as the histogram of the J/ψ p mass; the fit is drawn in white and
three narrow peaks light. Then the loop, slowly turning.
Many experiments looked for five-quark particles and several claims did not survive. In July 2015 LHCb reported the first
convincing pentaquarks, 51 years after Gell-Mann's paper; in 2019, with about nine times more data, one bump turned out to
be two, and a third appeared: Pc(4312)⁺, Pc(4440)⁺, Pc(4457)⁺. They come from the decays of the Λb⁰, a baryon with a b quark.
The plot: HEPData ins1728691, Table 3, and a fit of it made for the Tokyo talk (three Breit–Wigner peaks over a polynomial).
Sources: LHCb, PRL 115 (2015) 072001; LHCb, PRL 122 (2019) 222001; CERN press release, 14 July 2015. (~1.5 min)
-->

---
space: { at: lhcb, dim: 1, ambient: 0 }   # the world dark, so no flight shows behind the plot
---

<Dalitz3D />
<StageSoundtrack src="audio/wonder_bed.m4a" :level="0.34" start keys />
<div class="cap">LHCb, 2019</div>

<!-- facts: lhcb-pentaquark-2019 -->

<!--
The same 2019 decays, each a point placed by two masses: across, the kaon with the proton; up, the J/ψ with the proton.
The candidates fill the plot in 3D; the band across is the pentaquarks (Pc(4440)⁺ and Pc(4457)⁺, the Pc(4312)⁺ a fainter
band below); the tall ridge is a known particle, the Λ(1520). Digitised from the paper's figure (counts approximate).
Source: LHCb, PRL 122 (2019) 222001 (CC BY 4.0). (~1 min)
-->

---
space: { at: families, dim: 0.97 }   # the world nearly dark: the flat slide carries it
---

<!-- 1 Dec (the owner: "after slide 15 show big image of tighty bound pentaquark (the good looking one with heartbeat)"):
     the quark recipes' pentaquark, its scene started 28,4 s in (`skip`): at the front, full screen, turning, its four
     heartbeats from about 4 s -->
<QuarkRecipes :skip="28.4" />
<StageSoundtrack src="audio/wonder_bed.m4a" :level="0.34" start keys />

<!-- facts: lhcb-pentaquark-2019 -->

<!--
The pentaquark u u d c̄ c up close, as at the end of the recipes: five quarks in one tight form, turning, with four slow
heartbeats. The next slide asks how the five are bound. (~0.5 min)
-->

---
space:   # the camera goes once round the three in 96 s, 28° above
  at: interiors
  dim: 0.15
  sway: 0
  path:
    - [0, { at: interiors, dist: 18.5, yaw: 0, pitch: 28 }]
    - [12, { at: interiors, dist: 18.5, yaw: 45, pitch: 28 }]
    - [24, { at: interiors, dist: 18.5, yaw: 90, pitch: 28 }]
    - [36, { at: interiors, dist: 18.5, yaw: 135, pitch: 28 }]
    - [48, { at: interiors, dist: 18.5, yaw: 180, pitch: 28 }]
    - [60, { at: interiors, dist: 18.5, yaw: 225, pitch: 28 }]
    - [72, { at: interiors, dist: 18.5, yaw: 270, pitch: 28 }]
    - [84, { at: interiors, dist: 18.5, yaw: 315, pitch: 28 }]
    - [96, { at: interiors, dist: 18.5, yaw: 360, pitch: 28 }]
---

<StageSoundtrack src="audio/wonder_bed.m4a" :level="0.38" start keys />

<!-- facts: lhcb-pentaquark-2019, pc-hadrocharmonium-picture -->

<!--
How the five quarks are bound is still open; three pictures, named under them: a molecule (a three-quark baryon and a
quark–antiquark meson held loosely, exchanging particles between them), a compact five-quark ball, and hadroquarkonium
(a tight c c̄ core inside a cloud of the three light quarks). The narrow 2019 peaks point toward the molecule; settling it
needs precise data and precise theory: this is what the Vilnius group works on, with theorists in Japan.
Hadroquarkonium: Dubynskiy and Voloshin, PLB 666 (2008) 344; Eides, Petrov and Polyakov, PRD 93 (2016) 054039. (~1 min)
-->

---
space: { at: project, dim: 1, ambient: 0 }   # the world dark under the clip
# 2 Dec (the owner: "The particles shouldn't just stop in the map in licejus, and zoomin to vilnius doesn't work"): no clicks and no
# <ClipSteps> (its press started the dive from a timer, which a browser may refuse); the map holds and keeps moving, the dive is the next slide
# (clicks: 6 and <ClipSteps> until 1 Dec night; the owner: "on map clicks the particles rerender, can just do the quick one":
#  each press's leg was its own take, so the background grains stood elsewhere at every join)
---

<!-- the speaker's road (Užsikrauk karjerai's slides 13 and 14, recorded 1 Dec as one clip, its names in it): Vilnius → CERN;
     → Glasgow → CERN; → Ireland → Vilnius; → Heidelberg → CERN; → Bonn → CERN; → Vilnius; then → CERN → Manchester → CERN →
     Vilnius and the dive to Vilnius with Lithuania's outline. It ends there and waits. -->
<VideoPlayer src="route_map.mp4" muted :controls="false" transition="fade" />
<!-- route_map.mp4 (32 s): the dot races CERN → Manchester → CERN → Vilnius over the full map (4 s), then the map holds, every
     name up, Lithuania lit, the grains drifting along the trails; as it ends its 18 s loop takes over, so it never stops
     (for videos:check: <VideoPlayer src="route_map_loop.mp4" muted loop />) -->
<ClipLoop src="route_map_loop.mp4" />
<StageSoundtrack src="audio/wonder_bed.m4a" :level="0.3" start keys />

<!-- facts: sarpis-glasgow-study-and-job, sarpis-phd-heidelberg-to-bonn, sarpis-phd-bonn-2023, lhcb-run1-release-sarpis-lrt-2025, lhcb-vilnius-joined -->

<!--
The road as one clip (route.mp4, 40 s; the owner, 1 Dec night: "can just do the quick one"): Vilnius → CERN; → Glasgow → CERN; → Ireland → Vilnius; → Heidelberg → CERN; → Bonn → CERN; → Vilnius; → CERN → Manchester → CERN → Vilnius and the dive to Vilnius, about 3 s at each stop; it waits on Vilnius. Talk over it. Glasgow (study,
2011–2015); Ireland; back to Vilnius; the doctorate begun in Heidelberg (2019–2020) and finished in Bonn (2020–2023: a
pentaquark search and the preparation of LHCb's open data); back to Lithuania; Manchester; the dive home to Vilnius.
CERN is the place the road kept coming back to. Yours to tell: the Lyceum years, a first visit to CERN, what you thought
you would be. 
Sources: INSPIRE-HEP author record; M. Šarpis, PhD thesis, University of Bonn, 2023; LRT.lt, 2025-01-08. (~3 min)
-->

---
space: { at: project, dim: 1, ambient: 0 }   # the world dark under the clip
---

<!-- 2 Dec: the dive to Vilnius as its own slide (the next press): the names go, the camera dives, Lithuania's outline, „Vilnius“ -->
<VideoPlayer src="route_dive2.mp4" muted :controls="false" transition="fade" />
<StageSoundtrack src="audio/wonder_bed.m4a" :level="0.3" start keys />

<!--
route_dive2.mp4 (9 s): from the held map the names fade, the camera dives to Vilnius, Lithuania's outline lights, „Vilnius“.
(~0.3 min)
-->

---
hide: true   # 1 Dec (the owner: "no need for lhcb vilniaus grupe slide"); remove the line to bring it back
space: { at: project, dim: 0.6 }
---

<StagePhoto src="figures/vilnius_group.jpg" alt="Vilniaus universiteto LHCb grupė" focus="50% 50%">
<PanCanvas src="figures/vilnius_group.jpg" :focus="[50, 50]" />
<div class="cap">Vilniaus universiteto LHCb grupė</div>
</StagePhoto>
<StageSoundtrack src="audio/wonder_bed.m4a" :level="0.34" start keys />

<!-- facts: lhcb-vilnius-joined, lhcb-vilnius-students -->

<!--
The group (the owner's photo, 5 Nov 2026). Vilnius University has been an LHCb institute since September 2024; most of
the group are students, from first-degree students to PhD candidates.
Source: Vilnius University news. (~1 min)
-->

---
hide: true   # 1 Dec (the owner: "slide 19-20 don't need", "21 no need"); remove the line to bring it back
space: { at: proton, dim: 0.4 }
---

<div class="num tl">13<span class="name">VU studentų CERN, 2026 m. vasarą</span></div>
<div class="cap">CERN vasaros praktikos: studentai dirba eksperimentuose kartu su fizikais</div>
<StageSoundtrack src="audio/wonder_bed.m4a" :level="0.34" start keys />

<!-- facts: lhcb-vilnius-students, cern-lithuania -->

<!--
13 Vilnius University students did CERN summer placements in 2026, a record for VU. Associate membership (2018) is what
lets Lithuanians apply for CERN's student and staff programmes.
Sources: vu.lt (2026-08-20); home.cern. (~0.75 min)
-->

---
hide: true   # 1 Dec (the owner: "slide 19-20 don't need", "21 no need"); remove the line to bring it back
space: { at: families, dim: 0.4 }
---

<div class="num tl">38,3 TB<span class="name">LHCb atvirųjų duomenų</span></div>
<div class="cap">VU bakalauro darbas, 2026: 2015 m. pentakvarkų analizė pakartota su atviraisiais duomenimis</div>
<StageSoundtrack src="audio/wonder_bed.m4a" :level="0.36" start keys />

<!-- facts: stonkus-bsc-2026 -->

<!--
A VU bachelor's thesis (defended 2 June 2026) reproduced, qualitatively, LHCb's 2015 pentaquark analysis in the 2012
LHCb open data, 38,3 TB filtered on CERN computing: a reproduction, not an independent observation. The data are open
to anyone, so a student can do this from Vilnius.
Source: D. Stonkus, BSc thesis, Vilnius University (2026), epublications.vu.lt. (~0.75 min)
-->

---
hide: true   # 1 Dec (the owner: "slide 19-20 don't need", "21 no need"); remove the line to bring it back
space: { at: project, dim: 0.6 }
---

<StagePhoto src="figures/scifi.jpg" alt="SciFi detektoriaus rėmas su šviesolaidžių moduliais leidžiamas į LHCb kaverną, 2021 m. gegužė" focus="50% 50%">
<PanCanvas src="figures/scifi.jpg" :from="1" :to="1.1" :drift="[0, 0]" :focus="[50, 50]" :delay="0.5" :seconds="40" />
<div class="shade tl strong"></div>
<div class="num tl">SciFi<span class="name"><em>Scintillating fiber tracker</em></span></div>
<div class="cap">SciFi rėmas su šviesolaidžių moduliais leidžiamas į LHCb kaverną</div>
</StagePhoto>
<StageSoundtrack src="audio/wonder_bed.m4a" :level="0.36" start keys />

<!-- facts: lhcb-scifi, lhcb-vilnius-scifi-lis -->

<!--
A real SciFi frame with its fibre modules going into the LHCb cavern (CERN photo, May 2021; cropped clear of the
workers), before the rendered module with the flag. The SciFi tracker holds over 11 000 km of 250 µm scintillating
fibre and records where the particles passed; the Vilnius group's service work includes the SciFi and its light
injection system (never "we built it").
Sources: CERN photo archive; arXiv:2305.10515; CERN Indico (LHCb Vilnius, 3 October 2024). (~0.5 min)
-->

---
space: { at: project, dim: 1, ambient: 0 }
---

<!-- Užsikrauk karjerai's SciFi clip: the module, its cold box, the Lithuanian flag on it (the flag is not on the real module) -->
<VideoPlayer src="lis_flag_50.mp4" muted :controls="false" transition="fade" />
<StageSoundtrack src="audio/wonder_bed.m4a" :level="0.36" start keys />

<!-- facts: lhcb-vilnius-scifi-lis, lhcb-scifi -->

<!--
lis_flag_50.mp4 (16,5 s): a module of LHCb's SciFi tracker, its cold box, and a Lithuanian flag on it. The Vilnius group's
service work includes the SciFi and its light injection system; never "we built it". The flag is not on the real module.
If asked: the SciFi holds over 11 000 km of 250 µm fibre and records where the particles passed.
Sources: CERN Indico (LHCb Vilnius, 3 October 2024); LHCb SciFi TDR. (~0.5 min)
-->

---
space: { at: project, dim: 1, ambient: 0, recorded: clip }
---

<!-- the close (Užsikrauk karjerai's slide 16, recorded 1 Dec on its own pin, so it runs on any laptop): from the flag out
     to LHCb, its collision, the cascade, the climb to the LHC and the FCC rings, „LHC – mano greitintuvas“,
     „FCC – jūsų greitintuvas“. „Starfire“ (Scott Buckley, CC BY 4.0) comes in, its 1:37 arrival on the collision. 1 Dec (the owner, of the close: "way way
     too loud"; "innoday had a good sound level"): level 0.22 (0.4), entering at 0.35 of it and opening on the arrival, as
     Innoday's close (0.3, quiet before its peak). Then ("21 bad audio levels, should be even, I meant low pitch collision
     bang, not low audio level"): Starfire at one even level, 0.3 (≈ the bed's 0.36: the file is 1,6 LU louder), no quiet entry;
     the clip close3.mp4 carries the low hit on the collision (18,75 s), as the data clip's, and plays unmuted. Then ("the slide 20 audio
     transition is still too sharp, could be slower fade in"; "maybe some ramping up sound for the beam"): Starfire fades in over 12 s
     (6,5) and the bed out over 9 s (4,5); close4.mp4 adds a 6,5 s riser into the collision (videos/clips/riser.py). Then ("fade in audio for longer to slide 22 and
     at the same level as other soundtrack now it blasts at first then quiets donwn"): the clips' riser and hit at volume 0.4 (they
     are -16 LUFS, the bed plays at about 0.3 of that), Starfire in over 16 s and the bed out over 12 s. -->
<VideoPlayer src="close6.mp4" :controls="false" :volume="0.5" transition="fade" />
<!-- 1 Dec, late night (the owner: "slide 21 still huge jump in audio!!! and then the effect is silent. Please reevaluate this from
     scratch. The jump is on slide transition not on collision, the colision is then tuned down. Needs to be tidied up"): the
     toolkit's drop (a cross-fade into Starfire, the clip's speed nudged to the music) is gone. The clip carries the whole sound,
     mixed offline at measured levels (videos/manifest.toml): Starfire in from silence through its own quiet opening, at the bed's
     loudness after its arrival (about -24 LUFS, as the bed plays at 0.38), the riser and the low hit about 10 dB over it on the
     collision; the bed here only fades out, over 10 s, on the slide's own clock. The files are at -16 LUFS (the venue's rule) and play at
     volume 0.5 / 0.55, which is the mix's level. -->
<StageSoundtrack src="audio/wonder_bed.m4a" :level="0.38" keys :drop="{ at: 9999, file: 'audio/wonder_bed.m4a', hit: 0, duck: 0, out: 0, fade: 10000, clock: 'music' }" />

<!-- facts: lhc-geneva-27km-100m-four-experiments, cern-fcc-study, lt-fcc-unis, cern-ls3-hllhc -->

<!--
The close: the flag's frame breaks into grains, LHCb as a point cloud, a 1,83 m person beside it; a real LHCb collision
crosses on Starfire's arrival, the crossings come faster until the detector glows; the camera climbs through the
surface to the map: the LHC ring (26,7 km, about 100 m down) and the proposed FCC ring (90,7 km, about 200 m down),
„LHC – mano greitintuvas“, „FCC – jūsų greitintuvas“.
The LHC is being upgraded; it is to run until 2041, when the room will be about thirty. VU, KTU and LSMU signed a
memorandum with CERN to join the FCC feasibility study (22 September 2025); the decision to build is hoped for about 2028.
Sources: home.cern (FCC, 2025-11; LS3); ff.vu.lt (2025-09-22). (~1.5 min)
-->

---
space: { at: project, dim: 1, ambient: 0 }
---

<VideoPlayer src="close_thanks6.mp4" :controls="false" :volume="0.55" transition="fade" />
<!-- 1 Dec night (the owner: "on 23 particles keep flying, some orbiting so it doesn't end up just stuck"): the word's grains drift,
     a fifth orbit it, a sixth stream out as sparks (that deck's accel.js word shader, for this take); 43 s, then its loop
     (for videos:check: <VideoPlayer src="close_thanks4_loop.mp4" muted loop />) -->
<ClipLoop src="close_thanks4_loop.mp4" />
<!-- (no toolkit music here since 1 Dec late night: the clip carries Starfire from its downbeat, on the collision, with the hit) -->
<!-- 1 Dec (the owner: "no credits on the last slide"): the licence credits are in the notes below -->

<!--
On the press: a collision over the FCC's middle whose debris gathers into „Ačiū už dėmesį“. It ends and holds; the
licence credits (not on screen, the owner, 1 Dec):
Muzika: „Age of Wonder“ ir „Starfire“, Scott Buckley, CC BY 4.0, www.scottbuckley.com.au. Nuotraukos: B. Stumpe, S. E. Bennett / CERN, CC BY 4.0; pirmoji svetainė, CERN. LHCb modelis: © CERN LHCb kolaboracijos naudai (GPL-3.0), HSF Phoenix (Apache-2.0); žmogaus modelis: Blender Human Base Meshes (CC0); LHCb ir CMS susidūrimai: CERN atvirieji duomenys. LHC tunelis: CERN-FOOTAGE-2022-013-001. J/ψ p spektras ir Dalitz diagrama: LHCb, Phys. Rev. Lett. 122 (2019) 222001, CC BY 4.0 (HEPData ins1728691). Žemė: Google Earth (Landsat / Copernicus; Airbus, CNES / Airbus, Maxar Technologies); SpaceEngine. Žemėlapiai: Natural Earth; © OpenStreetMap bendraautoriai (ODbL).
Questions. (~0 min)
-->
