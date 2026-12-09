---
theme: ../../theme
colorSchema: dark
transition: fade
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
<div class="ph"><img src="/figures/glory-brocken-spectre.jpg" alt="" /></div>

<!--
(~2 min) Glories and coronae: light on cloud droplets.
-->

---

<!-- The Ben Nevis summit observatory, where Wilson spent September 1894 -->
<div class="ph"><img src="/figures/ben-nevis-observatory.jpg" alt="" /></div>
<div class="veil tr"></div>
<div class="num tr">1894<span>Ben Nevis</span></div>

<!-- facts: wilson-ben-nevis-1894 -->

<!--
(~2 min) Wilson on the summit for a few weeks; he wanted to make clouds in the lab.
Sources: https://www.nobelprize.org/uploads/2018/06/wilson-lecture.pdf
-->

---

<!-- C.T.R. Wilson's cloud chamber (Cavendish Laboratory); the free portraits are too small -->
<div class="ph"><img src="/figures/wilson-cloud-chamber-apparatus.jpg" alt="Wilson's cloud chamber" /></div>
<div class="veil br"></div>
<div class="num br">1927<span>Nobel Prize</span></div>

<!-- facts: wilson-nobel-1927 -->

<!--
(~3 min) The apparatus: a sudden expansion cools saturated air; droplets form on the ions a particle leaves. The prize was shared with Compton. The citation: "for his method of making the paths of electrically charged particles visible by condensation of vapour".
Sources: https://www.nobelprize.org/prizes/physics/1927/summary/
-->

---

<!-- One of Wilson's first track photographs -->
<div class="ph contain neg"><img src="/figures/wilson-alpha-tracks-1912.png" alt="" /></div>
<div class="num tr side">1911<span>first tracks</span></div>

<!-- facts: wilson-cloud-chamber-1911 -->

<!--
(~2 min) Spring 1911, alpha tracks; the good photographs in winter 1911–12.
Sources: https://www.nobelprize.org/uploads/2018/06/wilson-lecture.pdf
-->

---

<!-- A cloud chamber today, with audio (library, 2:29) -->
<VideoPlayer src="cloud_chamber_audio.mp4" />

<!--
(~1 min) The clip runs 2:29: alphas (short, thick), electrons (thin, curly), muons (long, straight).
-->

---

<!-- Anderson's positron track, 1932 -->
<div class="ph contain soft"><img src="/figures/anderson-positron-1932.jpg" alt="" /></div>
<div class="num tr side">1932<span>antimatter</span></div>

<!-- facts: anderson-positron-1932 -->

<!--
(~2 min) The positron: the curvature through the lead plate gives the direction and the sign. Antimatter comes back in Part I's end: PET.
Sources: https://www.nobelprize.org/prizes/physics/1936/anderson/facts/
-->

---

<!-- Gargamelle at CERN -->
<div class="ph"><img src="/figures/gargamelle.jpg" alt="Gargamelle" /></div>

<!--
(~2 min) Bubble chambers replaced cloud chambers: a superheated liquid boils along the track.
-->

---

<!-- Gargamelle: a neutral-current event -->
<div class="ph contain"><img src="/figures/gargamelle-neutral-current-event.jpg" alt="" /></div>
<div class="num tr">1973<span>neutral currents</span></div>

<!-- facts: gargamelle-neutral-currents-1973 -->

<!--
(~2 min) The discovery that made the electroweak theory, and CERN's first big one.
Sources: https://home.cern/science/experiments/gargamelle
-->

---

<!-- The Big European Bubble Chamber -->
<div class="ph"><img src="/figures/bebc.jpg" alt="BEBC" /></div>
<div class="veil tr strong"></div>
<div class="num tr">6.3 million<span>photographs</span></div>

<!-- facts: bebc-cern -->

<!--
(~2 min) BEBC, 1973–1984: 3.7 m across, 6.3 million photographs, 3000 km of film, each picture looked at by people.
Sources: https://archives.web.cern.ch/CERN_archive/guide/experimental_physics/SPS/isabebc/
-->

---

<!-- Scanners at projection tables, CERN 1962 -->
<div class="ph"><img src="/figures/bubble-chamber-scanning.jpg" alt="" /></div>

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
<div class="ph"><img src="/figures/lhcb-velo-install-2022.jpg" alt="LHCb VELO" /></div>

<!--
(~2 min) From film to silicon: pixel detectors read every particle electronically, millions of times a second.
-->

---

<!-- Medipix and Timepix: pixel chips from the LHC detectors, counting single photons (over the VELO, dimmed) -->
<div class="ph dim still"><img src="/figures/lhcb-velo-install-2022-b.jpg" alt="" /></div>
<div class="nums"><div class="num">2006<span>Timepix</span></div><div class="num">30<span>licences</span></div></div>

<!-- facts: gave-timepix-2006, ktbest-medipix-licences, gave-timepix-iss-orion -->

<!--
(~2 min) The Medipix collaborations; a chip that counts and measures each X-ray photon. Timepix monitors on the ISS since 2012 and on Orion.
Sources: https://medipix.web.cern.ch/medipix2, https://kt-report-2025.web.cern.ch/wp-content/uploads/2026/04/CERN-socio-economic-final.pdf, https://kt.cern/?p=1312
-->

---

<!-- The MARS spectral CT scanner (Medipix3) at Geneva University Hospitals -->
<div class="ph"><img src="/figures/mars-scanner-hug-geneva.jpg" alt="MARS scanner" /></div>
<div class="veil tr"></div>
<div class="num tr">2018<span>Medipix3</span></div>

<!-- facts: gave-medipix-mars-2018 -->

<!--
(~2 min) The first 3D colour X-ray of a human, with Medipix3.
Sources: https://kt.cern/?p=1333
-->

---

<!-- CERN's PET detector demonstrator, 2012 -->
<div class="ph"><img src="/figures/cern-pet-demonstrator-2012.jpg" alt="" /></div>
<div class="veil tr"></div>
<div class="num tr">1977<span>PET at CERN</span></div>

<!-- facts: ktbest-pet-1977 -->

<!--
(~2 min) Positron emission tomography: the antimatter of 1932, now in hospitals. Townsend and Jeavons at CERN, 1977.
Sources: https://kt.cern/?p=1341
-->

---

<!-- A PET-CT scanner (CERMEP, Lyon) -->
<div class="ph"><img src="/figures/pet-ct-scanner-cermep.jpg" alt="PET-CT" /></div>
<div class="veil tr"></div>
<div class="num tr">2000<span>PET/CT</span></div>

<!-- facts: gave-petct-2000 -->

<!--
(~2 min) PET/CT, by former CERN physicist David Townsend with Ronald Nutt.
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
<div class="ph"><img src="/figures/cern-1954-founding.jpg" alt="" /></div>
<div class="veil tr"></div>
<div class="num tr">1954<span>CERN</span></div>

<!-- facts: cern-founding -->

<!--
(~2 min) Twelve founding states; CERN came into being on 29 September 1954.
Sources: https://council.web.cern.ch/en/content/convention-establishment-european-organization-nuclear-research
-->

---

<!-- The computer market, as some saw it (see the facts note) -->
<div class="quote">“I think there is a world market for maybe five computers.”<div class="who">attributed to Thomas Watson, IBM, 1943</div></div>

<!-- facts: watson-five-computers-attribution -->

<!--
(~1 min) No record shows Watson said it; the earliest print is a 1981 book. IBM traces it to 1953: it expected orders for five IBM 701s and got 18.
Sources: https://quoteinvestigator.com/2026/08/29/market-five/
-->

---

<!-- CERN's first computer, the Ferranti Mercury -->
<div class="ph"><img src="/figures/cern-ferranti-mercury.jpg" alt="Ferranti Mercury" /></div>
<div class="veil tr"></div>
<div class="num tr">1958<span>Ferranti Mercury</span></div>

<!-- facts: cern-ferranti-mercury-1958 -->

<!--
(~2 min) CERN's first computer.
Sources: https://cerncourier.com/a/computing-at-cern-the-mainframe-era/
-->

---

<!-- CERN computer room with the CDC 6600, 1969 -->
<div class="ph"><img src="/figures/cern-cdc-6600.jpg" alt="" /></div>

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
<div class="quote">“There is no reason for any individual to have a computer in their home.”<div class="who">Ken Olsen, Digital Equipment Corporation, 1977</div></div>

<!-- facts: olsen-1977-home-computer -->

<!--
(~1 min) Reported from a 1977 talk (World Future Society, Boston; one witness, David Ahl). Olsen later called the quote ridiculous; he had computers at home.
Sources: https://quoteinvestigator.com/2017/09/14/home-computer/
-->

---

<!-- CERN's touchscreens: the 1972 self-capacitance screen and the 1977 x-y prototype -->
<div class="ph soft"><img src="/figures/cern-touchscreens-1972-1977.jpg" alt="" /></div>
<div class="veil tr strong"></div>
<div class="num tr">1972<span>touchscreen</span></div>

<!-- facts: gave-touch-stumpe-1972, gave-touch-sps-1976 -->

<!--
(~2 min) Bent Stumpe's touchscreens for the SPS control room.
Sources: https://cerncourier.com/a/the-first-capacitative-touch-screens-at-cern/
-->

---

<!-- Bent Stumpe with one of his panels and a smartphone, 2016 -->
<div class="ph"><img src="/figures/bent-stumpe-touchscreen-2016.jpg" alt="Bent Stumpe" /></div>

<!--
(~1 min)
-->

---

<!-- The 1989 proposal, with Mike Sendall's note -->
<div class="ph contain"><img src="/figures/www-proposal-vague-but-exciting.jpg" alt="" /></div>
<div class="num tr">1989<span>proposal</span></div>

<!-- facts: gave-www-sendall -->

<!--
(~2 min) Tim Berners-Lee's proposal; "Vague but exciting".
Sources: https://www.w3.org/History.html
-->

---

<!-- The NeXT computer that was the first web server, 1990 -->
<div class="ph"><img src="/figures/first-web-server-1990.jpg" alt="NeXT" /></div>
<div class="veil tr"></div>
<div class="num tr">1990<span>web server</span></div>

<!-- facts: www-first-website-1991 -->

<!--
(~2 min) "This machine is a server. DO NOT POWER IT DOWN!!"
Sources: https://home.cern/science/computing/the-birth-of-the-web/short-history-web/
-->

---

<!-- Tim Berners-Lee at CERN, 1994 -->
<div class="ph"><img src="/figures/tim-berners-lee-1994.jpg" alt="Tim Berners-Lee" /></div>
<div class="veil tr"></div>
<div class="num tr">1993<span>public domain</span></div>

<!-- facts: gave-www-public-domain-1993 -->

<!--
(~2 min) 30 April 1993: CERN put the Web's software in the public domain.
Sources: https://home.cern/?p=10374
-->

---

<!-- Websites today (Netcraft, November 2026) -->
<div class="ph dim"><img src="/figures/first-web-server-1990.jpg" alt="" /></div>
<div class="nums"><div class="num">1.5 billion<span>websites</span></div></div>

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
<div class="shade"></div>
<div class="nums low"><div class="num">1.4 million<span>CPU cores</span></div><div class="num">170<span>sites, 42 countries</span></div></div>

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
<div class="ph"><img src="/figures/cern-tape-vault.jpg" alt="" /></div>
<div class="veil tr"></div>
<div class="num tr">60,000<span>tapes</span></div>

<!-- facts: cern-exabyte -->

<!--
(~1 min) Most of the exabyte sits on tape.
Sources: https://home.cern/cern-hits-one-exabyte-stored-experimental-data-lhc/
-->

---

<!-- 40 million crossings a second -->
<div class="ph dim strong" style="--focus: 30% 50%"><img src="/figures/lhcb-cavern-2024.jpg" alt="" /></div>
<div class="nums"><div class="num">40 million<span>bunch crossings per second</span></div><div class="num">5 TB/s<span>into LHCb’s trigger</span></div></div>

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
<div class="ph"><img src="/figures/lhc-dipole-magnet.jpg" alt="LHC dipole" /></div>

<!--
(~1 min) Two beam pipes, superconducting coils around each, an iron yoke, a cryostat.
-->

---

<!-- The LHC tunnel: superconducting dipoles -->
<div class="ph"><img src="/figures/lhc-tunnel-dipoles-2021.jpg" alt="LHC" /></div>
<div class="veil tr"></div>
<div class="num tr">1.9 K<span>−271.3 °C</span></div>

<!-- facts: cern-lhc-cold -->

<!--
(~2 min) Superconducting magnets, colder than outer space.
Sources: https://home.cern/science/accelerators/large-hadron-collider
-->

---

<!-- The HL-LHC superconducting link on its test bench, SM18 -->
<div class="ph"><img src="/figures/superconducting-link-sm18-2019.jpg" alt="" /></div>
<div class="veil tl strong"></div>
<div class="num tl">20 kA<span>MgB₂ line, 24 K</span></div>

<!-- facts: hllhc-mgb2-line-2014, ktnews-airbus-samba -->

<!--
(~2 min) Superconducting power lines; with Airbus for hydrogen aircraft (SCALE, SAMBA).
Sources: https://cerncourier.com/?p=108277, https://kt-report-2025.web.cern.ch/cern-and-airbus-upnext-expand-collaboration/
-->

---

<!-- Accelerators in the world -->
<div class="ph dim"><img src="/figures/cern-control-centre.jpg" alt="" /></div>
<div class="nums"><div class="num">45,000<span>accelerators</span></div><div class="num">&lt;0.5%<span>for research</span></div></div>

<!-- facts: accelerators-worldwide -->

<!--
(~2 min) About a third in health, over half in industry (CERN Yellow Report 2024-003).
Sources: https://e-publishing.cern.ch/index.php/CYRSP/article/view/1630
-->

---

<!-- MedAustron's synchrotron, based on CERN's PIMMS design -->
<div class="ph dim"><img src="/figures/medaustron-synchrotron.jpg" alt="MedAustron" /></div>
<div class="nums"><div class="num">120+<span>proton centres</span></div><div class="num">6,200<span>patients, CNAO</span></div></div>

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
<div class="ph"><img src="/figures/white-rabbit-switch-2024.jpg" alt="White Rabbit" /></div>
<div class="veil tr"></div>
<div class="num tr">&lt;1 ns<span>White Rabbit</span></div>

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
<div class="ph dim"><img src="/figures/cern-data-centre-racks-2019.jpg" alt="" /></div>
<div class="nums"><div class="num">7.4 million<span>records on Zenodo</span></div></div>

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
<div class="credit">Photo: Carl D. Anderson (1905–1991), public domain, via Wikimedia Commons · Photo: Photochrom Print Collection, public domain, via Wikimedia Commons · Photo: Sophia Elizabeth Bennett/CERN, CC BY 4.0 · Photo: SimonWaldherr, CC BY-SA 4.0, via Wikimedia Commons · Photo: Maximilien Brice, CC BY 2.0 · Photo: CERN, CC BY 4.0, via Wikimedia Commons · Photo: Juris Seņņikovs, CC BY-SA 4.0, via Wikimedia Commons · Photo: MaGIc2laNTern, CC BY 3.0, via Wikimedia Commons · Photo: Romainbehar, CC0, via Wikimedia Commons · Image: Popular Science Monthly vol. 87 (1915), public domain, via Wikimedia Commons · Photo: Rolf Kickuth, CC BY-SA 4.0, via Wikimedia Commons · Photo: Sailko, CC BY 3.0, via Wikimedia Commons · Photographs and clips without a credit: CERN.</div>

<!--
(~2 min) Questions.
-->
