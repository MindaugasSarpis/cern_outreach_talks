---
theme: ../../theme
colorSchema: dark
transition: drift
routerMode: hash
aspectRatio: 16/9
addons:
  - slidev-addon-videos
videos:
  repo: MindaugasSarpis/cern_outreach_talks
  release: videos-2026-12-10-smarttechcern
  fit: cover
title: Smart technologies from CERN
info: |
  World of Particles open course, 10 December 2026, VU Faculty of Physics,
  Saulėtekis. A general-audience lecture of about 1.5 h in three parts:
  seeing particles, computing and the Web, machines out of the lab.
  Photographs and CERN clips; the speaker narrates. Keys on a video slide:
  p play/pause, + / - volume. Live slides (landing, part cards, finale):
  click or press c to fire a collision.
lang: en
htmlAttrs:
  lang: en
duration: 90min
layout: default
---

<!-- Landing: the series' ParticleHero, as Lecture 1 (10 Sep). -->
<ParticleHero
  kicker="Dr. Mindaugas Šarpis"
  title="Smart technologies|from CERN"
  sub="World of Particles · VU Faculty of Physics, Saulėtekis|10 December 2026"
  corner-tr="Autumn 2026"
  corner-br="World of Particles"
/>

<!--
(~2 min) Welcome; what CERN is for, and what it gave away on the way.
-->

---

<!-- CERN from 1949 to the Higgs: CERN history animation (3:36), from the 2025 deck -->
<VideoPlayer src="cern_history_animation.mp4" />

<!--
(~1 min) The clip runs 3:36.
-->

---

<!-- Part I card -->
<ParticleHero
  mode="galaxy"
  kicker="Part I"
  title="Seeing|particles"
  corner-tr="Smart technologies from CERN"
  corner-br="I / III"
/>

<!--
(~1 min) Part I: how physicists learned to see single particles, and where those detectors went.
-->

---

<!-- A glory around a shadow on cloud: what Wilson saw on Ben Nevis -->
<PhotoSlide src="/figures/glory-brocken-spectre.jpg" />

<!--
(~2 min) Glories and coronae: light on cloud droplets.
-->

---

<!-- The Ben Nevis summit observatory, where Wilson spent September 1894 -->
<PhotoSlide src="/figures/ben-nevis-observatory.jpg" />
<BigNumber value="1894" unit="Ben Nevis" at="tr" />

<!-- facts: wilson-ben-nevis-1894 -->

<!--
(~2 min) Wilson on the summit for a few weeks; he wanted to make clouds in the lab.
Sources: https://www.nobelprize.org/uploads/2018/06/wilson-lecture.pdf
-->

---

<!-- One of Wilson's first track photographs -->
<PhotoSlide src="/figures/wilson-alpha-tracks-1912.png" fit="contain" tone="neg" />
<BigNumber value="1911" unit="first tracks" at="side" />

<!-- facts: wilson-cloud-chamber-1911 -->

<!--
(~2 min) Spring 1911, alpha tracks; the good photographs in winter 1911–12.
Sources: https://www.nobelprize.org/uploads/2018/06/wilson-lecture.pdf
-->

---

<!-- C.T.R. Wilson's cloud chamber (Cavendish Laboratory); the free portraits are too small -->
<PhotoSlide src="/figures/wilson-cloud-chamber-apparatus.jpg" />
<BigNumber value="1927" unit="Nobel Prize" at="br" />

<!-- facts: wilson-nobel-1927 -->

<!--
(~3 min) The apparatus: a sudden expansion cools saturated air; droplets form on the ions a particle leaves. The prize was shared with Compton. The citation: "for his method of making the paths of electrically charged particles visible by condensation of vapour".
Sources: https://www.nobelprize.org/prizes/physics/1927/summary/
-->

---

<!-- A cloud chamber today, with audio (library, 2:29) -->
<VideoPlayer src="cloud_chamber_audio.mp4" />

<!--
(~1 min) The clip runs 2:29: alphas (short, thick), electrons (thin, curly), muons (long, straight).
-->

---

<!-- Anderson's positron track, 1932 -->
<PhotoSlide src="/figures/anderson-positron-1932.jpg" fit="contain" tone="soft" />
<BigNumber value="1932" unit="antimatter" at="side" />

<!-- facts: anderson-positron-1932 -->

<!--
(~2 min) The positron: the curvature through the lead plate gives the direction and the sign. Antimatter comes back in Part I's end: PET.
Sources: https://www.nobelprize.org/prizes/physics/1936/anderson/facts/
-->

---

<!-- Gargamelle at CERN -->
<PhotoSlide src="/figures/gargamelle.jpg" />

<!--
(~2 min) Bubble chambers replaced cloud chambers: a superheated liquid boils along the track.
-->

---

<!-- Gargamelle: a neutral-current event -->
<PhotoSlide src="/figures/gargamelle-neutral-current-event.jpg" fit="contain" />
<BigNumber value="1973" unit="neutral currents" at="tr" />

<!-- facts: gargamelle-neutral-currents-1973 -->

<!--
(~2 min) The discovery that made the electroweak theory, and CERN's first big one.
Sources: https://home.cern/science/experiments/gargamelle
-->

---

<!-- The Big European Bubble Chamber -->
<PhotoSlide src="/figures/bebc.jpg" />
<BigNumber value="6.3 million" unit="photographs" at="tr" count />

<!-- facts: bebc-cern -->

<!--
(~2 min) BEBC, 1973–1984: 3.7 m across, 6.3 million photographs, 3000 km of film, each picture looked at by people.
Sources: https://archives.web.cern.ch/CERN_archive/guide/experimental_physics/SPS/isabebc/
-->

---

<!-- Scanners at projection tables, CERN 1962 -->
<PhotoSlide src="/figures/bubble-chamber-scanning.jpg" />

<!--
(~1 min) Scanning shifts of four hours in the dark; the record, 750 pictures in a shift.
-->

---

<!-- Scanning bubble-chamber film, 1970 (CDS 2299808, 1:30) -->
<VideoPlayer src="scanning_tracks_1970.mp4" fit="contain" />

<!-- facts: bubble-chamber-scanning -->

<!--
(~1 min) The clip runs 1:30: the scanners at their projection tables.
Sources: https://web.archive.org/web/20251212003555/https://home.cern/news/series/cern70/cern70-tracing-particles
-->

---

<!-- Today: silicon pixels. The new LHCb VELO going in, May 2022 -->
<PhotoSlide src="/figures/lhcb-velo-install-2022.jpg" />

<!--
(~2 min) From film to silicon: pixel detectors read every particle electronically, millions of times a second.
-->

---

<!-- 3D: a Timepix chip, 256 x 256 pixels, lighting up as an alpha, an electron and a muon cross it: the cloud chamber's tracks, now in silicon -->
<script setup>
import TimepixFrame from './scenes/TimepixFrame.vue'
</script>

<TimepixFrame fallback="/figures/lhcb-velo-install-2022-b.jpg" />
<BigNumber value="2006" unit="Timepix" at="tl" />
<BigNumber value="30" unit="licences" at="br" count />

<!-- facts: gave-timepix-2006, ktbest-medipix-licences, gave-timepix-iss-orion -->

<!--
(~2 min) The Medipix collaborations; a chip that counts and measures each X-ray photon. Timepix monitors on the ISS since 2012 and on Orion.
Sources: https://medipix.web.cern.ch/medipix2, https://kt-report-2025.web.cern.ch/wp-content/uploads/2026/04/CERN-socio-economic-final.pdf, https://kt.cern/?p=1312
-->

---

<!-- The MARS spectral CT scanner (Medipix3) at Geneva University Hospitals -->
<PhotoSlide src="/figures/mars-scanner-hug-geneva.jpg" />
<BigNumber value="2018" unit="Medipix3" at="tr" />

<!-- facts: gave-medipix-mars-2018 -->

<!--
(~2 min) The first 3D colour X-ray of a human, with Medipix3.
Sources: https://kt.cern/?p=1333
-->

---

<!-- CERN's PET detector demonstrator, 2012 -->
<PhotoSlide src="/figures/cern-pet-demonstrator-2012.jpg" />
<BigNumber value="1977" unit="PET at CERN" at="tr" />

<!-- facts: ktbest-pet-1977 -->

<!--
(~1 min) Positron emission tomography: the antimatter of 1932, now in hospitals. Townsend and Jeavons at CERN, 1977.
Sources: https://kt.cern/?p=1341
-->

---

<script setup>
import PetRing from './scenes/PetRing.vue'
</script>

<!-- 3D: PET. A positron meets an electron; two photons leave back to back and
     hit the ring of crystals; the lines between the hits cross at the source,
     and the image builds up from them -->
<PetRing fallback="/figures/pet-ct-scanner-cermep.jpg" />
<BigNumber value="511 keV" unit="two photons" at="br" />

<!-- facts: pet-511-kev -->

<!--
(~2 min) Each annihilation sends two 511 keV photons in opposite directions; the scanner draws a line between the two hits; many lines cross at the tracer.
Sources: https://en.wikipedia.org/wiki/Electron%E2%80%93positron_annihilation
-->

---

<!-- A PET-CT scanner (CERMEP, Lyon) -->
<PhotoSlide src="/figures/pet-ct-scanner-cermep.jpg" />
<BigNumber value="2000" unit="PET/CT" at="tr" />

<!-- facts: gave-petct-2000 -->

<!--
(~1 min) PET/CT, by former CERN physicist David Townsend with Ronald Nutt.
Sources: https://www.siemens-healthineers.com/en-uk/molecular-imaging/news/pet-ct-25-anniversary
-->

---

<!-- Part II card -->
<ParticleHero
  mode="proton"
  kicker="Part II"
  title="Computers|and the Web"
  corner-tr="Smart technologies from CERN"
  corner-br="II / III"
/>

<!--
(~1 min) Part II: the data.
-->

---

<!-- CERN's early years -->
<PhotoSlide src="/figures/cern-1954-founding.jpg" />
<BigNumber value="1954" unit="CERN" at="tr" />

<!-- facts: cern-founding -->

<!--
(~2 min) Twelve founding states; CERN came into being on 29 September 1954.
Sources: https://council.web.cern.ch/en/content/convention-establishment-european-organization-nuclear-research
-->

---

<!-- The computer market, as some saw it (see the facts note) -->
<QuoteSlide who="attributed to Thomas Watson, IBM, 1943">I think there is a world market for maybe five computers.</QuoteSlide>

<!-- facts: watson-five-computers-attribution -->

<!--
(~1 min) No record shows Watson said it; the earliest print is a 1981 book. IBM traces it to 1953: it expected orders for five IBM 701s and got 18.
Sources: https://quoteinvestigator.com/2026/08/29/market-five/
-->

---

<!-- CERN's first computer, the Ferranti Mercury -->
<PhotoSlide src="/figures/cern-ferranti-mercury.jpg" />
<BigNumber value="1958" unit="Ferranti Mercury" at="tr" />

<!-- facts: cern-ferranti-mercury-1958 -->

<!--
(~2 min) CERN's first computer.
Sources: https://cerncourier.com/a/computing-at-cern-the-mainframe-era/
-->

---

<!-- CERN computer room with the CDC 6600, 1969 -->
<PhotoSlide src="/figures/cern-cdc-6600.jpg" />

<!--
(~2 min) The CDC 6600 at CERN; programs and data on punch cards and tape.
-->

---

<!-- Analysing data in the 1960s with a Control Data computer (CDS 2721195, 3:43) -->
<VideoPlayer src="cdc_1960s_data.mp4" fit="contain" />

<!--
(~1 min) The clip runs 3:43.
-->

---

<!-- Ken Olsen, DEC, 1977 -->
<QuoteSlide who="Ken Olsen, Digital Equipment Corporation, 1977">There is no reason for any individual to have a computer in their home.</QuoteSlide>

<!-- facts: olsen-1977-home-computer -->

<!--
(~1 min) Reported from a 1977 talk (World Future Society, Boston; one witness, David Ahl). Olsen later called the quote ridiculous; he had computers at home.
Sources: https://quoteinvestigator.com/2017/09/14/home-computer/
-->

---

<!-- CERN's touchscreens: the 1972 self-capacitance screen and the 1977 x-y prototype -->
<PhotoSlide src="/figures/cern-touchscreens-1972-1977.jpg" tone="soft" />
<BigNumber value="1972" unit="touchscreen" at="tr" />

<!-- facts: gave-touch-stumpe-1972, gave-touch-sps-1976 -->

<!--
(~2 min) Bent Stumpe's touchscreens for the SPS control room.
Sources: https://cerncourier.com/a/the-first-capacitative-touch-screens-at-cern/
-->

---

<!-- Bent Stumpe with one of his panels and a smartphone, 2016 -->
<PhotoSlide src="/figures/bent-stumpe-touchscreen-2016.jpg" />

<!--
(~1 min)
-->

---

<!-- The 1989 proposal, with Mike Sendall's note -->
<PhotoSlide src="/figures/www-proposal-vague-but-exciting.jpg" fit="contain" />
<BigNumber value="1989" unit="proposal" at="tr" />

<!-- facts: gave-www-sendall -->

<!--
(~2 min) Tim Berners-Lee's proposal; "Vague but exciting".
Sources: https://www.w3.org/History.html
-->

---

<!-- The NeXT computer that was the first web server, 1990 -->
<PhotoSlide src="/figures/first-web-server-1990.jpg" />
<BigNumber value="1990" unit="web server" at="tr" />

<!-- facts: www-first-website-1991 -->

<!--
(~2 min) "This machine is a server. DO NOT POWER IT DOWN!!"
Sources: https://home.cern/science/computing/the-birth-of-the-web/short-history-web/
-->

---

<!-- Tim Berners-Lee at CERN, 1994 -->
<PhotoSlide src="/figures/tim-berners-lee-1994.jpg" />
<BigNumber value="1993" unit="public domain" at="tr" />

<!-- facts: gave-www-public-domain-1993 -->

<!--
(~2 min) 30 April 1993: CERN put the Web's software in the public domain.
Sources: https://home.cern/?p=10374
-->

---

<!-- Websites today (Netcraft, November 2026) -->
<PhotoSlide src="/figures/first-web-server-1990.jpg" tone="dim" />
<NumberRow place="middle">
  <BigNumber value="1.5 billion" unit="websites" at="row" count />
</NumberRow>

<!-- facts: web-websites-today -->

<!--
(~1 min) Netcraft's November 2026 count: 1,546,204,128.
Sources: https://www.netcraft.com/blog/november-2026-web-server-survey
-->

---

<!-- The CERN data centre and its tape robots (library, 2:04) -->
<VideoPlayer src="cern_footage_2022_013_006.mp4" />

<!--
(~1 min) The clip runs 2:04.
-->

---

<!-- The grid: WLCG globe (library, 0:23), the numbers over it -->
<VideoPlayer src="cern_footage_2025_048_001.mp4" muted loop />
<div class="kit-shade"></div>
<NumberRow place="high">
  <BigNumber value="1.4 million" unit="CPU cores" at="row" count />
  <BigNumber value="170" unit="sites, 42 countries" at="row" count />
</NumberRow>

<!-- facts: cern-wlcg -->

<!--
(~2 min) The Worldwide LHC Computing Grid.
Sources: https://home.cern/science/computing/grid
-->

---

<!-- One exabyte stored (library, 0:10) -->
<VideoPlayer src="cern_footage_2025_049_001.mp4" />

<!-- facts: cern-exabyte -->

<!--
(~2 min) December 2025: one exabyte of LHC data, mostly on about 60,000 tapes.
Sources: https://home.cern/cern-hits-one-exabyte-stored-experimental-data-lhc/
-->

---

<!-- The tape library in the CERN Computer Centre -->
<PhotoSlide src="/figures/cern-tape-vault.jpg" />
<BigNumber value="60,000" unit="tapes" at="tr" count />

<!-- facts: cern-exabyte -->

<!--
(~1 min) Most of the exabyte sits on tape.
Sources: https://home.cern/cern-hits-one-exabyte-stored-experimental-data-lhc/
-->

---

<!-- 40 million crossings a second -->
<PhotoSlide src="/figures/lhcb-cavern-2024.jpg" tone="deep" focus="30% 50%" />
<NumberRow place="middle">
  <BigNumber value="40 million" unit="bunch crossings per second" at="row" count />
  <BigNumber value="5 TB/s" unit="into LHCb’s trigger" at="row" count />
</NumberRow>

<!-- facts: lhcb-hlt1-30mhz, lhcb-trigger-5tbs-10gbs -->

<!--
(~2 min) Too much to keep. Since 2022 LHCb reads out all 30 million non-empty crossings a second into software on about 500 GPUs; 10 GB/s is kept.
Sources: https://lhcb-starterkit-run3.docs.cern.ch/first-analysis-steps/dataflow, https://arxiv.org/abs/2412.05041
-->

---

<!-- Machine learning on chips: CERN Knowledge Transfer clip (1:14, square) -->
<VideoPlayer src="kt_fpga_ml.mp4" fit="contain" />

<!-- facts: hls4ml-fpga -->

<!--
(~1 min) The clip runs 1:14: the same chips and models in cars, data centres and hospitals.
Sources: https://arxiv.org/abs/1804.06913
-->

---

<!-- Part III card -->
<ParticleHero
  mode="collider"
  kicker="Part III"
  title="Machines|out of the lab"
  corner-tr="Smart technologies from CERN"
  corner-br="III / III"
/>

<!--
(~1 min) Part III: accelerators, magnets, clocks, and a ventilator.
-->

---

<!-- An LHC dipole magnet in cross-section (on display, Belgrade 2012) -->
<PhotoSlide src="/figures/lhc-dipole-magnet.jpg" />

<!--
(~1 min) Two beam pipes, superconducting coils around each, an iron yoke, a cryostat.
-->

---

<!-- The LHC tunnel: superconducting dipoles -->
<PhotoSlide src="/figures/lhc-tunnel-dipoles-2021.jpg" />
<BigNumber value="1.9 K" unit="−271.3 °C" at="tr" />

<!-- facts: cern-lhc-cold -->

<!--
(~2 min) Superconducting magnets, colder than outer space.
Sources: https://home.cern/science/accelerators/large-hadron-collider
-->

---

<!-- The HL-LHC superconducting link on its test bench, SM18 -->
<PhotoSlide src="/figures/superconducting-link-sm18-2019.jpg" />
<BigNumber value="20 kA" unit="MgB₂ line, 24 K" at="tl" count />

<!-- facts: hllhc-mgb2-line-2014, ktnews-airbus-samba -->

<!--
(~2 min) Superconducting power lines; with Airbus for hydrogen aircraft (SCALE, SAMBA).
Sources: https://cerncourier.com/?p=108277, https://kt-report-2025.web.cern.ch/cern-and-airbus-upnext-expand-collaboration/
-->

---

<!-- Accelerators in the world -->
<PhotoSlide src="/figures/cern-control-centre.jpg" tone="dim" />
<NumberRow place="middle">
  <BigNumber value="45,000" unit="accelerators" at="row" count />
  <BigNumber value="&lt;0.5%" unit="for research" at="row" />
</NumberRow>

<!-- facts: accelerators-worldwide -->

<!--
(~2 min) About a third in health, over half in industry (CERN Yellow Report 2024-003).
Sources: https://e-publishing.cern.ch/index.php/CYRSP/article/view/1630
-->

---

<script setup>
import BraggPeak from './scenes/BraggPeak.vue'
</script>

<!-- 3D: X-rays and protons into tissue, side by side. The X-ray dose is
     highest near the skin and goes on past the tumour; the protons give most
     of their dose at the end of their range, in the tumour, and stop -->
<BraggPeak fallback="/figures/medaustron-synchrotron.jpg" />
<div class="kit-label" style="top: 22%">X-rays</div>
<div class="kit-label" style="top: 66%">protons</div>

<!--
(~2 min) The Bragg peak: protons and ions deposit most of their energy just before they stop, so the dose lands in the tumour and not behind it.
-->

---

<!-- MedAustron's synchrotron, based on CERN's PIMMS design -->
<PhotoSlide src="/figures/medaustron-synchrotron.jpg" tone="dim" />
<NumberRow place="middle">
  <BigNumber value="120+" unit="proton centres" at="row" count />
  <BigNumber value="6,200" unit="patients, CNAO" at="row" count />
</NumberRow>

<!-- facts: gave-hadron-pimms, ktbest-cnao-6200, ktbest-medaustron-550, hadron-therapy-centres-world -->

<!--
(~2 min) Hadron therapy: protons and carbon ions stop inside the tumour.
Sources: https://cerncourier.com/a/therapeutic-particles/, https://www.adnkronos.com/cronaca/cnao-centro-di-riferimento-mondiale-in-adroterapia-trattati-oltre-6200-pazienti_6Wd0cDm9eoxI2yHQpIHsy5, https://noe.orf.at/stories/3340653/
-->

---

<!-- GaToroid: a gantry that does not rotate (CDS 2301172, 1:09) -->
<VideoPlayer src="gatoroid_compact.mp4" />

<!-- facts: ktnews-gatoroid -->

<!--
(~2 min) The clip runs 1:09; about 12 tonnes for the proton version.
Sources: https://home.cern/gatoroid-getting-closer-affordable-cancer-therapy/
-->

---

<!-- White Rabbit switches -->
<PhotoSlide src="/figures/white-rabbit-switch-2024.jpg" />
<BigNumber value="&lt;1 ns" unit="White Rabbit" at="tr" />

<!-- facts: gave-white-rabbit-2008 -->

<!--
(~2 min) Clocks synchronised over ordinary fibre.
Sources: https://white-rabbit-collaboration-website.web.cern.ch/?p=585
-->

---

<!-- HEV, the ventilator from the LHCb VELO group (1:52) -->
<VideoPlayer src="hev_at_cern.mp4" />

<!-- facts: gave-hev-ventilator -->

<!--
(~2 min) The clip runs 1:52. March 2020.
Sources: https://cerncourier.com/a/particle-physicists-propose-stripped-down-ventilator-to-help-combat-covid-19/
-->

---

<!-- Zenodo -->
<PhotoSlide src="/figures/cern-data-centre-racks-2019.jpg" tone="dim" />
<NumberRow place="middle">
  <BigNumber value="7.4 million" unit="records on Zenodo" at="row" count />
</NumberRow>

<!-- facts: ktbest-zenodo -->

<!--
(~2 min) Open science: anyone's data and papers, kept by CERN.
Sources: https://zenodo.org/api/records?size=1
-->

---

<!-- Closer: a rare B decay in LHCb (library CERN-VIDEO-2025-029-001, 2:28) -->
<VideoPlayer src="cern_video_2025_029_001.mp4" />

<!--
(~1 min) The clip runs 2:28: what all of this was built for.
-->

---

<!-- Finale: Q&A backdrop with a live collision tally -->
<ParticleHero
  mode="proton"
  sound
  counter
  kicker="World of Particles"
  title="Thanks for|your attention"
  sub="Questions?|c, or a click on the proton: one more collision"
  corner-tr="Autumn 2026"
  corner-br="10 December 2026"
/>
<div class="kit-credit">Photo: Carl D. Anderson (1905–1991), public domain, via Wikimedia Commons · Photo: Photochrom Print Collection, public domain, via Wikimedia Commons · Photo: Sophia Elizabeth Bennett/CERN, CC BY 4.0 · Photo: SimonWaldherr, CC BY-SA 4.0, via Wikimedia Commons · Photo: Maximilien Brice, CC BY 2.0 · Photo: CERN, CC BY 4.0, via Wikimedia Commons · Photo: Juris Seņņikovs, CC BY-SA 4.0, via Wikimedia Commons · Photo: MaGIc2laNTern, CC BY 3.0, via Wikimedia Commons · Photo: Romainbehar, CC0, via Wikimedia Commons · Image: Popular Science Monthly vol. 87 (1915), public domain, via Wikimedia Commons · Photo: Rolf Kickuth, CC BY-SA 4.0, via Wikimedia Commons · Photo: Sailko, CC BY 3.0, via Wikimedia Commons · Photographs and clips without a credit: CERN.</div>

<!--
(~2 min) Questions.
-->
