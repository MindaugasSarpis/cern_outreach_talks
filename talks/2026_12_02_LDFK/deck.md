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
  release: videos-2026-12-00-ldfk
  fit: contain
stage:
  # the owner, 27 Nov: "some dynamic background like in tokyo embassy talk, but should also look good on pdf";
  # "just no soundtrack". The world is the background of a report: no sound, no halo, no colour fringes.
  # Print and the PDF take public/stills/NN.jpg (slidev-stage-shots --stills), one per slide.
  space: data/space.json
  palette: blue
  plugins: [lhcb]           # LHCb's Run 3 geometry as grains, behind the SciFi slides
  sound: false
  halo: false
  motion: floor             # a venue PC's reduced-motion setting is the venue's, not the audience's choice
  # a faint film grain, not none: `grain: 0` is how `pnpm talk ready` tells a broadcast talk, and it then holds the
  # deck to the TV safe box; this is a projector report
  options: { maxBufferWidth: 1920, grain: 0.006, aberration: 0, bloom: 0.36, density: 0.7 }
title: LHCb Vilnius 2026 m. ataskaita
fonts: { sans: 'PT Serif', serif: 'PT Serif', mono: 'PT Mono', provider: none }   # the faces are in the build (@fontsource, setup/main.ts): a venue PC without a network keeps them
lang: lt                  # slides and notes; `pnpm talk lint` reads it
sources: notes            # each content slide's sources are in its notes
onscreen: words           # a report read as a PDF too: titles and lists on the slides (the owner, 25 Nov 2026)
htmlAttrs:
  lang: lt
duration: 15min           # the council: up to 10 min, "a little more" for LHCb; the notes' minutes and the 2:28 film: `pnpm talk map`
exportFilename: LHCb_Vilnius_2026_ataskaita
layout: default
space: { at: [-34, -1, 0], dist: 22.5, yaw: 10, pitch: 4, sway: 2, dim: 0.12 }
---

<div class="cover-rep">
  <div class="kick">Lietuvos dalelių fizikos konsorciumui</div>
  <div class="t">LHCb Vilnius</div>
  <div class="s">2026&nbsp;m. ataskaita</div>
  <div class="d">Vilniaus universiteto grupė CERN LHCb eksperimente: pentakvarkų paieškos, analizių išsaugojimas ir atvirieji duomenys, SciFi (<em>Scintillating fiber tracker</em>) šviesos įvedimo sistema.</div>
  <div class="w">Dr. Mindaugas Šarpis, LHCb Vilnius vadovas<br>Vilniaus universitetas, Fizikos fakultetas</div>
</div>

<!--
Kalbėtojui. Titulinė skaidrė; joje ir pirmas plano punktas: grupės pavadinimas, vadovas, veiklos kryptis. Ataskaita sudėta pagal šešis konsorciumo plano punktus: grupė ir jos kryptys, organizacinė veikla, dalyvavimas eksperimente, projektai, mokslinė veikla, jaunieji tyrėjai ir studentai. Punkto numeris – virš kiekvienos skaidrės pavadinimo.
Titulinė skaidrė rodoma, kol renkamasi; pirmu paspaudimu paleidžiamas LHCb savaitės filmas, kalbėti pradedama po jo.
Dešinėje – trys galimos pentakvarko sandaros, kurias grupė tiria: bariono ir mezono molekulė (du apvalkalai, besisukantys vienas apie kitą), kompaktiškas penkių kvarkų darinys (vienas apvalkalas) ir „hadroquarkonium“ – c ir anti-c kvarkų pora viduje, trys lengvieji kvarkai aplink ją.
Šaltiniai: nėra, titulinė skaidrė.
(~0,2 min)
-->

---
bare: true
class: p-0
space: { at: [-34, -1, 0], dist: 22.5, yaw: 10, pitch: 4, sway: 2 }
---

<VideoPlayer src="lhcb_week_aftermovie.mp4" />

<!--
Kalbėtojui. Pradžia be įžangos: po titulinės skaidrės – visas LHCb savaitės Vilniuje filmas su savo muzika, 2:28. Jis prasideda skaidrei atsivėrus ir pasibaigęs laukia paspaudimo. Per filmą nekalbėti; pirmieji žodžiai – jam pasibaigus, prie LHCb savaitės skaidrės. Jei laiko mažai, skaidrę galima praleisti paspaudimu.
Filme: 0:16 Saulėtekio miestelis iš oro, 0:25 pilna salė atidaryme, 0:26 Prezidento sveikinimas, 0:30 atidarymo diskusija, 0:55 priėmimas Universiteto kieme, 1:15 ugnies šou, 1:27 vakarienė.
PDF versijoje vietoj filmo – jo kadras.
Vaizdas: LHCb savaitės filmas, Nebula Moments (Rimantas Unkevičius).
(~0,1 min)
-->

---
class: full
space: { at: lhc, dim: 0.55 }
---

<div class="kick"><b>2026</b><span class="nc">LHCb</span> savaitė (2 punktas)</div>

# 121-oji LHCb savaitė: pirmą kartą Lietuvoje

<div class="g3 stretch" style="margin-bottom: 0.75em">
  <div class="panel kpi"><div class="n">~200</div><div class="l">fizikų Vilniuje (VU prognozė)</div></div>
  <div class="panel kpi"><div class="n">~300</div><div class="l">dalyvių kartu su nuotoliniais</div></div>
  <div class="panel kpi"><div class="n">5</div><div class="l">dienos, rugsėjo 14–18&nbsp;d.</div></div>
</div>

<div class="split stretch">
  <div class="panel">
    <ul>
      <li>Visos LHCb kolaboracijos susitikimas: 1&nbsp;891&nbsp;narys, 112&nbsp;institutų, 28&nbsp;šalys</li>
      <li>Kartą per metus vyksta ne CERN; Vilniaus paraiška pateikta 2024&nbsp;m. lapkritį</li>
      <li>VU Gyvybės mokslų centras, Verslo mokykla ir Senieji rūmai</li>
      <li>Atidaryme – Prezidento ir VU rektoriaus sveikinimai, diskusija su CERN tyrimų direktoriumi, LHCb vadovu, ŠMSM ir EIMIN atstovais</li>
      <li>Kultūrinė programa „Threads of Lithuania“</li>
    </ul>
  </div>
  <div>
    <img class="ph" src="/figures/lw_hall.jpg" alt="Pilna salė LHCb savaitės atidaryme" style="aspect-ratio: 3 / 2">
    <div class="cap">Atidarymas VU Gyvybės mokslų centre, rugsėjo 14&nbsp;d.</div>
  </div>
</div>

<!-- facts: lhcb-week-vilnius, lhcb-week-vilnius-attendance-sources, lhcb-collaboration-sep-2026, lhcb-week-vilnius-programme -->

<!--
Kalbėtojui. Pirmieji žodžiai po filmo: tai, ką matėte, – 121-oji LHCb savaitė, rugsėjį vykusi Vilniuje. Ji priklauso antram plano punktui, bendradarbiavimo su CERN dariniais plėtrai, bet rodoma pirma, iš karto po filmo; grupė ir kiti punktai – po jos. Svarbiausias metų įvykis: eilinis visos kolaboracijos susitikimas, kuris kartą per metus vyksta ne CERN. Vilniaus paraiška pateikta 2024 m. lapkritį, praėjus dviem mėnesiams po priėmimo į LHCb. Savaitė vyko trijose VU vietose: Gyvybės mokslų centre, Verslo mokykloje ir Senuosiuose rūmuose.
Atidaryme: Prezidento sveikinimas (vaizdo įrašu), rektoriaus kalba, diskusija „Lithuania's AI Factory: Connecting Science, Industry and Global Research Infrastructures“ (moderatorė prof. S. Mačiukaitė-Žvinienė; G. Hamel de Monchenault, CERN; T. Gershon, LHCb; prof. P. Treigys; viceministrė R. Valutytė; B. Girdvainis, EIMIN).
Dalyvių: apie 300 kartu su nuotoliniais (grupės vadovo duomenys, 2026 12 01). Apie 200 Vilniuje – VU pranešimo prognozė; tame pranešime iš viso buvo prognozuota apie 600, grupės puslapyje 300 gyvai ir 300 nuotoliu.
Šaltiniai: lrt.lt/naujienos/mokslas-ir-it/11/3052140; vu.lt (2026 09 08 ir 09 14); indico.cern.ch/event/1696594; grupės vadovo žodžiai (2026 12 01); T. Gershon ataskaita CERN SPC (2026 09 22); LHCb savaitės atidarymo programa (2026 09).
Vaizdas: kadras iš LHCb savaitės filmo (Nebula Moments).
(~0,7 min)
-->

---
class: roomy
space: { at: lhc, dist: 22, yaw: -10, pitch: 22, dim: 0.6 }
---

<div class="kick"><b>2026</b><span class="nc">LHCb</span> savaitė (2 punktas)</div>

# LHCb savaitės programa

<div class="ph-row">
  <div><img class="ph" src="/figures/lw_president.jpg" alt="Prezidento sveikinimas ekranuose"><div class="cap">Prezidento sveikinimas atidaryme</div></div>
  <div><img class="ph" src="/figures/lw_panel.jpg" alt="Atidarymo diskusija scenoje"><div class="cap">Diskusija „Lithuania’s AI Factory“</div></div>
  <div><img class="ph" src="/figures/lw_mapping.jpg" alt="Lazerių projekcija VU Didžiajame kieme"><div class="cap">Priėmimas VU Didžiajame kieme</div></div>
</div>

<div class="panel" style="margin-top: 0.7rem">
  <div class="tl">
    <div class="d">09 14</div><div><strong>Atidarymas</strong> · 8 lygiagrečios detektorių ir programinės įrangos sesijos · priėmimas</div>
    <div class="d">09 15</div><div>Programinė įranga ir skaičiavimai · fizikos analizės · 21 stendinis pranešimas<br><strong>Kolaboracijos tarybos posėdis VU&nbsp;Auloje</strong></div>
    <div class="d">09 16</div><div>Detektorių projektai · ekskursijos į Trakus ir Molėtų observatoriją</div>
    <div class="d">09 17</div><div>Fizikos analizės · LHCb „Upgrade II“ · iškilminga vakarienė</div>
    <div class="d">09 18</div><div>Santraukos ir uždarymas</div>
  </div>
</div>

<!-- facts: lhcb-week-vilnius-programme -->

<!--
Kalbėtojui. Savaitės programa diena po dienos. Pirmadienį – atidarymas Gyvybės mokslų centre, po pietų aštuonios lygiagrečios detektorių ir programinės įrangos sesijos Verslo mokykloje, vakare – priėmimas Universiteto Didžiajame kieme. Antradienį – programinė įranga, skaičiavimai ir fizikos analizės, stendinių pranešimų sesija ir kolaboracijos tarybos („Collaboration Board“) posėdis. Trečiadienį – detektorių projektai, po pietų ekskursijos į Trakus ir Molėtus. Ketvirtadienį – fizika ir LHCb antrasis atnaujinimas („Upgrade II“), vakare – iškilminga vakarienė. Penktadienį – visų sričių santraukos ir uždarymas.
Ministerijos svečiams: kolaboracijos taryba – institutų atstovų susirinkimas, priimantis kolaboracijos sprendimus.
Šaltiniai: indico.cern.ch/event/1696594 (laikai nurodyti Ženevos laiku); LHCb savaitės atidarymo ir vakarų programos (2026 09); stendinių pranešimų registracijos sąrašas.
Vaizdas: kadrai iš LHCb savaitės filmo (Nebula Moments).
(~0,5 min)
-->

---
class: snug
space: { at: lhc, dist: 22, yaw: 12, pitch: 38, dim: 0.6 }
---

<div class="kick"><b>2026</b><span class="nc">LHCb</span> savaitė (2 punktas)</div>

# LHCb savaitė: partneriai ir žiniasklaida

<div class="g2 stretch">
  <div class="stack">
    <div class="panel">
      <h3>Globėjas</h3>
      <p>Lietuvos Respublikos Prezidentas Gitanas Nausėda</p>
    </div>
    <div class="panel">
      <h3>Organizatoriai ir partneriai</h3>
      <p>Vilniaus universitetas<br>Švietimo, mokslo ir sporto ministerija<br>Lietuvos mokslo taryba · „Go Vilnius“<br>Lietuvos dalelių fizikos konsorciumas</p>
    </div>
    <div class="panel">
      <h3>Rėmėjai</h3>
      <span class="tag">Light Conversion</span><span class="tag">EKSPLA</span><span class="tag">Standa</span><span class="tag">Brolis</span><span class="tag">Akoneer</span><span class="tag">Mono Spektra</span><span class="tag">Direct Machining Control</span><span class="tag">Humbility</span><span class="tag">Klaipėdos LEZ</span><span class="tag">VVT</span><span class="tag">Konica Minolta</span><span class="tag">Scienced</span>
    </div>
  </div>
  <div class="stack" style="grid-template-rows: auto 1fr">
    <div class="panel">
      <div class="g2">
        <div class="kpi"><div class="n">52</div><div class="l">paminėjimai žiniasklaidoje rugsėjo 10–17&nbsp;d.</div></div>
        <div class="kpi"><div class="n">11,9<small>mln.</small></div><div class="l">paminėjimų auditorijų suma</div></div>
      </div>
      <div style="margin-top: 0.45rem">
        <span class="tag">LRT „Panorama“</span><span class="tag">LRT „Labas rytas, Lietuva“</span><span class="tag">LRT radijas</span><span class="tag">LRT.lt</span><span class="tag">„Delfi diena“</span><span class="tag">„15min“</span><span class="tag">„Lrytas“</span><span class="tag">TV3</span><span class="tag">BNS</span>
      </div>
    </div>
    <div class="panel" style="display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); column-gap: 0.8rem; align-items: center">
      <ul>
        <li>Atidarymo dieną, rugsėjo 14-ąją, – 35 paminėjimai</li>
        <li>Daugiausia: LRT (16 kartų) ir „Delfi“ (7 kartai)</li>
        <li>VVT troleibusas su LHCb savaitės apipavidalinimu nuo rugsėjo 7&nbsp;d.; ekranai ir stendas oro uoste</li>
      </ul>
      <div>
        <img class="ph" src="/figures/lw_trolleybus.jpg" alt="Vilniaus troleibusas su užrašu „LHCb savaitė Vilnius“ ir CERN ženklu" style="aspect-ratio: 2 / 1; object-position: 50% 30%">
        <div class="cap">VVT troleibusas, 2026&nbsp;m. rugsėjis</div>
      </div>
    </div>
  </div>
</div>

<!--
Kalbėtojui. Padėka ministerijai ir konsorciumui: ŠMSM kartu su VU buvo savaitės organizatorė, LDFK – partneris. Rėmėjai – daugiausia Lietuvos lazerių ir fotonikos įmonės.
Žiniasklaida, pagal renginio komunikacijos ataskaitą: rugsėjo 10–17 d. LHCb savaitė žiniasklaidoje paminėta 52 kartus, potenciali tos savaitės auditorija – 11,9 mln. (tai paminėjimų auditorijų suma, ne skirtingų žmonių skaičius). Daugiausia pranešimų – atidarymo dieną, rugsėjo 14-ąją: 35. Pokalbiai su VU ir CERN atstovais – LRT „Panoramoje“, „Labas rytas, Lietuva“, LRT portale (du interviu), LRT radijo žiniose ir „Delfi dienoje“. Dažniausiai rašė ir kalbėjo LRT (16 kartų) ir „Delfi“ (7 kartai).
Fizikos fakulteto suvestinėje (rugsėjo 8–20 d.) – 37 įrašai; ji skaičiuoja straipsnius ir laidas, stebėsenos ataskaita – kiekvieną paminėjimą, todėl skaičiai skiriasi. Sklaidos skaidrės diagrama sudaryta iš fakulteto suvestinės.
Troleibusas: VVT (Vilniaus viešasis transportas) troleibusas su LHCb savaitės apipavidalinimu („Kita stotelė – čia prasideda didieji atradimai“), gatvėse nuo rugsėjo 7 d.; nuotrauka – kadras iš VU komunikacijos vaizdo įrašo (2026 09 17). VVT – ir tarp rėmėjų logotipų.
Šaltiniai: „CERN „LHCb Week Vilnius“ renginio komunikacijos ataskaita“ (VU, 2026); LHCb savaitės troleibuso gairės ir vaizdo įrašas (organizatorių aplankas, 2026 08–09); LHCb savaitės logotipų tinklelis (2026 08 25); Fizikos fakulteto žiniasklaidos suvestinė (2026 10 28); lrt.lt/naujienos/mokslas-ir-it/11/3052140; lrt.lt/en (2026 09 20); LHCb savaitės viešinimo planas.
(~0,6 min)
-->

---
bare: true
class: p-0
space: { at: lhc, dist: 22, yaw: 12, pitch: 38, dim: 0.6 }
---

<!-- 1 Dec 2026, the owner: "for ldfk can we have a cut from labas rytas of me and Tim?" -->
<VideoPlayer src="labas_rytas_lhcb.mp4" :controls="false" />
<div class="clip-cap">LRT „Labas rytas, Lietuva“, 2026&nbsp;m. rugsėjo 14&nbsp;d.</div>

<!--
Kalbėtojui. LRT „Labas rytas, Lietuva“, atidarymo rytą, rugsėjo 14 d.: studijoje LHCb atstovas spaudai prof. Timas Gershonas ir grupės vadovas. 55 s, su garsu. Pirmoje dalyje laidos vedėjas mus pristato; antroje T. Gershonas (lietuvišku įgarsinimu) linki, kad LHCb savaitė įkvėptų jaunus Lietuvos žmones studijuoti doktorantūroje „su mano nuostabiu kolega Mindaugu ir jo kolegomis“. Filmukas pasibaigęs laukia paspaudimo.
Šaltiniai: lrt.lt/mediateka/irasas/2000863035 (2026 09 14).
Vaizdas: LRT, „Labas rytas, Lietuva“ (© LRT), dvi ištraukos: 0:29–0:52 ir 10:40–11:13.
(~0,05 min; 55 s filmukas skaičiuojamas atskirai)
-->

---
bare: true
class: p-0
space: { at: lhc, dist: 22, yaw: 12, pitch: 38, dim: 0.6 }
---

<!-- 1 Dec 2026, the owner: "and from panorama" -->
<VideoPlayer src="panorama_lhcb.mp4" :controls="false" transition="fade" />
<div class="clip-cap">LRT „Panorama“, 2026&nbsp;m. rugsėjo 14&nbsp;d.</div>

<!--
Kalbėtojui. Tos pačios dienos LRT „Panorama“, reportažas „Lietuviai tyrinėja visatą“, 42 s, su garsu. T. Gershonas: Visatos pradžioje materijos ir antimaterijos buvo po lygiai, o dabar ji sudaryta tik iš materijos, ir kaip tai nutiko, vis dar nesuprantame. Žurnalistė: VU – vienas iš eksperimento institutų greta MIT, Oksfordo ir Kembridžo. Grupės vadovas: VU – lygiavertis narys; LHCb surinkti duomenys – 55 petabaitai, kvadrilijonai susidūrimų. Filmukas pasibaigęs laukia paspaudimo.
Šaltiniai: lrt.lt/mediateka/irasas/2000863225 (2026 09 14).
Vaizdas: LRT, „Panorama“ (© LRT), dvi ištraukos: 30:40–30:55 ir 31:13–31:39.
(~0,05 min; 42 s filmukas skaičiuojamas atskirai)
-->

---
clicks: 3
class: roomy
space: { at: group, dim: 0.5 }
---

<div class="kick"><b>1</b>Grupė</div>

# LHCb Vilnius {{ [2024, 2025, 2026, 2027][$clicks] }} m.

<div class="team">
  <HexTeam :year="[2024, 2025, 2026, 2027][$clicks]" :until="2027" :size="108" />
  <div class="team-side">
    <div v-if="$clicks === 0">
      <div class="n">12<small>narių</small></div>
      <ul>
        <li>Grupė įkurta 2024&nbsp;m. sausį</li>
        <li>Rugsėjo 2 d. VU vienbalsiai priimtas į LHCb kolaboraciją</li>
      </ul>
    </div>
    <div v-else-if="$clicks === 1">
      <div class="n">17<small>narių</small></div>
      <ul>
        <li>Adam: pirmasis užsienio tyrėjas grupėje</li>
        <li>Šarūnas: antrasis doktorantas</li>
        <li>Magistrantai Mikas, Dominykas ir Margarita</li>
      </ul>
    </div>
    <div v-else-if="$clicks === 2">
      <div class="n">13<small>narių</small></div>
      <ul>
        <li>Prisijungė podoktorantė Anni Kauniskangas (daktaro laipsnis iš&nbsp;EPFL)</li>
        <li>Sophia ir Mikas apgynė magistro darbus</li>
        <li>Sophia – doktorantė Groningeno LHCb grupėje</li>
      </ul>
    </div>
    <div v-else>
      <div class="n">14+<small>narių</small></div>
      <ul>
        <li>Gustė: trečioji doktorantė, nuo 2027&nbsp;m. spalio</li>
        <li>Naujos vietos: ERC paraiškos, doktorantūros konkursas, magistrantai</li>
      </ul>
    </div>
  </div>
</div>

<!-- facts: lhcb-vilnius-joined -->

<!--
Kalbėtojui. Po LHCb savaitės – pirmas plano punktas: grupė. Trys paspaudimai: 2024, 2025, 2026 ir 2027 m. Kiekvienu atskrenda tų metų nariai; 2026 m. išvykusieji papilkėja, 2027 m. atsiranda Gustė ir dvi tuščios vietos.
Ministerijos svečiams: LHCb – vienas iš keturių didžiųjų CERN Didžiojo hadronų greitintuvo eksperimentų; VU jo narys nuo 2024 m. rugsėjo.
2024 m. (12): Mindaugas, Ramūnas, Olegas, Augustas, Dainius, Rūta, Sophia, Karolina, Venera, Meda, Eliza, Neilas. 2025 m. prisijungė Adam, Šarūnas, Mikas, Dominykas, Margarita.
2026 m. (13): Mindaugas, Ramūnas, Adam, Olegas, Augustas, Anni, Rūta, Šarūnas, Margarita, Dominykas, Meda, Neilas, Eliza. Sophia ir Mikas šiemet apgynė magistro darbus.
2027 m.: nuo spalio – trečioji doktorantė Gustė; kitos vietos priklauso nuo ERC paraiškų ir doktorantūros konkurso.
Šaltiniai: 2025 m. ataskaita LDFK (2026 01 06); grupės pasitarimo skaidrės (2026 10 14); ff.vu.lt (2024 09); indico.cern.ch/event/1461467; grupės vadovo žodžiai (2026 11 26).
(~1 min)
-->

---
clicks: 3
class: roomy
space: { at: group, yaw: 14, pitch: 10, dim: 0.5 }
---

<div class="kick"><b>1</b>Grupė</div>

# Mokslinės kryptys

<div class="team">
  <HexTeam :year="2026" :until="2027" :size="108" settled :focus="[null, ['mindaugas', 'adam', 'olegas', 'ruta', 'sarunas', 'anni', 'dominykas', 'meda', 'neilas'], ['augustas', 'ramunas', 'margarita', 'eliza'], ['mindaugas', 'olegas', 'adam', 'dominykas']][$clicks]" />
  <div class="team-side">
    <div v-if="$clicks === 0">
      <div class="n">3<small>kryptys</small></div>
      <ul>
        <li>Egzotinių hadronų spektroskopija</li>
        <li>Detektoriaus technologijos</li>
        <li>Duomenys ir programinė įranga</li>
      </ul>
    </div>
    <div v-else-if="$clicks === 1">
      <h3>Egzotinių hadronų spektroskopija</h3>
      <p>Pentakvarkų, dalelių iš penkių kvarkų, paieškos LHCb duomenyse.</p>
      <ul>
        <li>ECC metodas prarastoms neutralioms dalelėms atkurti</li>
        <li>Du Run&nbsp;2 straipsniai, dvi Run&nbsp;3 analizės</li>
        <li>Teoriniai modeliai su Japonijos teoretikais („Penta-Charm“)</li>
      </ul>
    </div>
    <div v-else-if="$clicks === 2">
      <h3>Detektoriaus technologijos</h3>
      <p>Darbas su LHCb detektoriaus sistemomis.</p>
      <ul>
        <li>SciFi (<em>Scintillating fiber tracker</em>) šviesos įvedimo sistema</li>
        <li>Scintiliacinių šviesolaidžių charakterizavimas</li>
        <li>VELO detektorius</li>
      </ul>
    </div>
    <div v-else>
      <h3>Duomenys ir programinė įranga</h3>
      <p>Kaip LHCb analizės atliekamos, išsaugomos ir atveriamos.</p>
      <ul>
        <li>Analizių išsaugojimas ir atvirieji duomenys</li>
        <li>Analizių automatizavimas</li>
        <li>Simuliacijos</li>
      </ul>
    </div>
  </div>
</div>

<!-- facts: lhcb-vilnius-work, lhcb-vilnius-scifi-lis, lhcb-vilnius-racz -->

<!--
Kalbėtojui. Vis dar pirmas punktas: veiklos kryptys. Grupė dirba trimis kryptimis; trys paspaudimai, kiekvienu išryškėja tos krypties žmonės. Pirmoji – fizikos analizė: pentakvarkų paieškos; jos rezultatai – penktame punkte. Antroji – detektorius: SciFi šviesos įvedimo sistema, šviesolaidžių tyrimai, VELO. Trečioji – duomenys ir programinė įranga: analizių išsaugojimas, automatizavimas, simuliacijos, atvirieji duomenys. Bakalaurantai ir magistrantai dirba kartu su tyrėjais: Meda, Neilas ir Dominykas – prie spektroskopijos, Dominykas – ir prie programinės įrangos, Eliza ir Ramūnas – prie detektoriaus technologijų. Detektorių ir duomenų kryptis, ta pačia tvarka, išsamiau rodysiu trečiame punkte, kaip grupės indėlį į eksperimentą.
Tos pačios trys kryptys buvo ir 2025 m. ataskaitoje: analizė, programiniai įrankiai, instrumentuotė.
Doktorantai ir podoktorantė – čia, prie pirmosios krypties (atskiros skaidrės apie juos nebėra). Rūta Racz, pirmoji grupės doktorantė: Run 3 analizė Λb0 → Λc+ D̄*0 K−, atranka ir fono tyrimai; ECC straipsnio bendraautorė; budi LHCb valdymo centre; vasarį išlaikė teorijos egzaminą. Šarūnas Jacevičius, antrasis doktorantas: Run 3 analizė Λb0 → Σc+ D̄0 K−; lapkričio 25 d. skaitė pranešimą darbo seminare Nagojoje; analizių dokumentacija ir stebėsena „GitLab“; LHCb savaitės ir meistriškumo pamokos organizavimas. Anni Kauniskangas, podoktorantė: disertacija EPFL apie reto B mezono skilimo matavimą LHCb duomenyse; Vilniuje – pentakvarkų paieškos kanaluose su dviem prarastomis neutraliomis dalelėmis.
Šaltiniai: vu.lt (2026 04 03); vu.lt (R. Racz, 2026 02); 2025 m. ataskaita LDFK (2026 01 06); grupės pasitarimų skaidrės (2026 02 03, 2026 05 05) ir komandos lenta (2026 10 14); grupės vadovo žodžiai (studentai kryptyse, 2026 12 01); Nagojos darbo seminaro programa (indico.rcnp.osaka-u.ac.jp/event/2981).
(~1,1 min)
-->

---
space: { at: [173.24, -0.1, 0], dist: 11.5, yaw: 5.4, pitch: 8, sway: 0.5, dim: 0.6 }
steps: { det: 1 }
---

<div class="kick"><b>3</b>Dalyvavimas <span class="nc">LHCb</span> eksperimente</div>

# SciFi: <em>Scintillating fiber tracker</em>

<div class="split stretch">
  <div>
    <img class="ph" src="/figures/scifi.jpg" alt="SciFi detektoriaus rėmas su šviesolaidžių moduliais leidžiamas į LHCb šachtą" style="aspect-ratio: 16 / 10; object-position: center">
    <div class="cap">SciFi rėmas su šviesolaidžių moduliais leidžiamas į LHCb šachtą, 2021&nbsp;m.</div>
  </div>
  <div class="stack" style="grid-template-rows: 1fr 1fr 1fr; margin-bottom: 2.2rem">
    <div class="panel kpi"><div class="n">11&nbsp;000&nbsp;km</div><div class="l">scintiliacinių šviesolaidžių</div></div>
    <div class="panel kpi"><div class="n">524&nbsp;288</div><div class="l">šviesos jutiklių kanalai</div></div>
    <div class="panel kpi"><div class="n">12</div><div class="l">sluoksnių trijose stotyse, maždaug 6&nbsp;×&nbsp;5&nbsp;m</div></div>
  </div>
</div>

<!-- facts: lhcb-scifi, lhcb-scifi-channels, lhcb-scifi-layout, lhcb-vilnius-scifi-lis -->

<!--
Kalbėtojui. Trečias punktas: tiesioginis dalyvavimas eksperimento darbe ir atnaujinime. Grupės techninis indėlis – SciFi („Scintillating fiber tracker“), scintiliacinių šviesolaidžių pėdsakų detektorius, ir jo šviesos įvedimo sistema. Nuotraukoje – vienas SciFi rėmas su šviesolaidžių moduliais, 2021 m. gegužę leidžiamas į LHCb šachtą. Detektorius stovi už magneto: 12 sluoksnių trijose stotyse, maždaug 6 × 5 m. Jame – daugiau kaip 11 000 km plonų plastikinių šviesolaidžių; dalelei pralėkus jie sužimba, o šviesą renka apie pusė milijono silicio fotodaugintuvų kanalų. Kitos dvi skaidrės rodo vieną modulį ir jo vietą detektoriuje.
Ministerijos svečiams: pėdsakų detektorius užrašo, kur pralėkė dalelės; iš tų taškų atkuriamos jų trajektorijos.
Šaltiniai: LHCb „Upgrade I“ straipsnis, JINST 19 (2024) P05065, arXiv:2305.10515; indico.cern.ch/event/1461467.
Vaizdas: CERN nuotrauka CERN-PHOTO-202105-062-12; fone – LHCb detektoriaus geometrija (LHCb kolaboracija, „HSF Phoenix“), taškais.
(~0,5 min)
-->

---
bare: true
class: p-0
space: { at: [173.24, -0.1, 0], dist: 7, yaw: 5.4, pitch: 8, sway: 0.5 }
steps: { det: 1 }
---

<VideoPlayer src="lis_flag_50.mp4" muted :controls="false" />

<!-- facts: lhcb-scifi-layout, lhcb-scifi-lis -->

<!--
Kalbėtojui. Vienas SciFi modulis – kompiuteriu sukurtas vaizdas, 16 s, be garso. Kamera slenka žemyn išilgai modulio: du šviesolaidžių kilimėliai po 2,4 m. Modulio gale – šaltoji dėžė su šviesos jutikliais; joje ir šviesos įvedimo sistema. Pabaigoje ant dėžės lazeriu nupiešiama Lietuvos vėliava: ją į vaizdą įpiešėme patys, tikrajame modulyje jos nėra.
Filmukas prasideda skaidrei atsivėrus ir pasibaigęs laukia paspaudimo; kitas paspaudimas rodo, kur šis modulis yra LHCb detektoriuje. PDF versijoje vietoj jo – kadras.
Šaltiniai: LHCb „Upgrade I“ straipsnis, JINST 19 (2024) P05065, 6.5.7 sk.
Vaizdas: grupės „Blender“ vizualizacija.
(~0,1 min)
-->

---
bare: true
class: p-0
space: { at: [173.24, -0.1, 0], dist: 7, yaw: 5.4, pitch: 8, sway: 0.5 }
steps: { det: 1 }
---

<VideoPlayer src="lis_in_lhcb2.mp4" muted :controls="false" transition="fade" />

<!-- facts: lhcb-scifi-layout -->

<!--
Kalbėtojui. Kur tas modulis su vėliava yra LHCb detektoriuje, 16 s, be garso. Vėliavos rėmas subyra į taškus, ir kamera atsitraukia per visą LHCb, sudėtą iš taškų pagal tikrąją jo geometriją; vėliava sumažėja iki savo modulio vietos SciFi stotyje. Žmogaus figūra – 1,83 m, mastui. Pradžia sutampa su ankstesnio filmuko pabaiga.
Filmukas prasideda skaidrei atsivėrus ir pasibaigęs laukia paspaudimo. PDF versijoje vietoj jo – kadras.
Šaltiniai: LHCb „Upgrade I“ straipsnis, JINST 19 (2024) P05065; LHCb Run 3 geometrija („HSF Phoenix“).
Vaizdas: „Užsikrauk karjerai“ pabaigos įrašas (grupės vizualizacija).
(~0,3 min)
-->

---
space: { at: [171.14, 0.03, 80.95], dist: 6.9, yaw: 140, pitch: 14, sway: 1, dim: 0.12 }
steps: { det: 0, lis: 1 }
---

<div class="kick"><b>3</b>Dalyvavimas <span class="nc">LHCb</span> eksperimente</div>

# Šviesos įvedimo sistema modulio gale

<div class="world-legend">
  <div><i class="k1"></i>Šviesos įvedimo sistema</div>
  <div><i class="k2"></i>Šviesolaidžių kilimėliai</div>
  <div><i class="k3"></i>Šaltoji dėžė ir elektronika</div>
</div>

<div class="world-cap">SciFi modulio prototipo galas pagal konstrukcinį (CAD) modelį</div>

<!-- facts: lhcb-scifi-lis, lhcb-scifi-lis-vcsel, lhcb-scifi-layout -->

<!--
Kalbėtojui. Tas pats modulio galas iš arti, sudėtas iš taškų pagal konstrukcinį (CAD) modelį; tai SciFi modulio prototipas. Šviesiai mėlynos juostos – keturi šviesolaidžių kilimėliai. Jų galuose, šaltojoje dėžėje, – šviesos jutikliai ir elektronika. Balta – šviesos įvedimo sistema: šviesos šaltinių blokas dėžės šone ir nuo jo skersai kilimėlių galų einantys šviesos įvedimo šviesolaidžiai. Dabartiniame detektoriuje kiekvienas iš keturių modulio galo kilimėlių turi savo šviesos įvedimo juostelę.
Šaltiniai: SciFi modulio prototipo CAD modelis (LHCb SciFi projektas, 2026 10); LHCb „Upgrade I“ straipsnis, JINST 19 (2024) P05065, 6.5.7 sk.
Vaizdas: taškai, išdėlioti pagal CAD modelio paviršius.
(~0,4 min)
-->

---
class: snug
space: { at: [168.07, 0.65, 80.30], dist: 9, yaw: 35, pitch: 16, sway: 1, dim: 0.75 }
steps: { det: 0, lis: 1 }
---

<div class="kick"><b>3</b>Dalyvavimas <span class="nc">LHCb</span> eksperimente</div>

# Šviesos įvedimo sistema (LIS)

<div class="chain">
  <div class="st"><b>Lazeris</b><span>670&nbsp;nm VCSEL, trumpi impulsai</span></div>
  <div class="st"><b>Šviesos įvedimo juostelė</b><span>subraižytas optinis šviesolaidis, 13&nbsp;cm&nbsp;– kilimėlio plotis</span></div>
  <div class="st"><b>Scintiliaciniai šviesolaidžiai</b><span>šviesa patenka pro skaidrų kilimėlio galą</span></div>
  <div class="st"><b>SiPM kanalai</b><span>1–5 fotoelektronai kiekvienam kanalui</span></div>
  <div class="st"><b>Slenksčiai</b><span>trys kiekvienam kanalui: 1,5; 2,5 ir 4,5 fotoelektrono</span></div>
</div>

<div class="g2 stretch" style="margin-top: 0.75em">
  <div class="panel">
    <h3>Kam ji reikalinga</h3>
    <ul>
      <li>Detektoriui paleisti ir kalibruoti: slenksčiai nustatomi kiekvienam iš 524 288 kanalų</li>
      <li>Įrengta kiekvieno SciFi modulio galuose, prie šviesos jutiklių</li>
    </ul>
  </div>
  <div class="panel">
    <h3>Ką daro Vilnius</h3>
    <ul>
      <li><strong>Augustas</strong>: LIS priežiūra ir tobulinimas – grupės bendrasis darbas LHCb kolaboracijai</li>
      <li>Apšvitinti SciFi šviesolaidžiai nuo 2026&nbsp;m. sausio tiriami Vilniuje</li>
    </ul>
  </div>
</div>

<!-- facts: lhcb-scifi-lis, lhcb-scifi-lis-vcsel, lhcb-scifi-channels, lhcb-vilnius-scifi-lis -->

<!--
Kalbėtojui. Kaip sistema veikia, iš kairės į dešinę. Šviesos šaltinis – 670 nm puslaidininkinis lazeris (VCSEL), valdomas tokiu pat lustu kaip LHCb optinio ryšio siųstuvai. Plastikinis optinis šviesolaidis atveda šviesą į modulio galą; paskutiniai jo 13 cm – tiek, koks šviesolaidžių kilimėlio plotis – subraižyti ir įtaisyti aliuminio juostelėje, todėl šviesa išeina pro šviesolaidžio šoną ir pro skaidrų kilimėlio galą patenka į scintiliacinius šviesolaidžius, o jomis – į silicio fotodaugintuvus (SiPM). Impulsai parenkami tokie, kad kiekvienas kanalas gautų nuo vieno iki penkių fotoelektronų; pagal juos nustatomi trys kiekvieno kanalo slenksčiai. Taip detektorius paleidžiamas ir kalibruojamas.
Vilnius: šią sistemą prižiūri ir tobulina Augustas; tai grupės bendrasis darbas kolaboracijai. Antras darbas – šviesolaidžių senėjimas: apšvitinti SciFi šviesolaidžiai sausį atvežti į Vilnių ir čia charakterizuojami.
Šaltiniai: LHCb „Upgrade I“ straipsnis, JINST 19 (2024) P05065, arXiv:2305.10515; L. Berninghoff, Heidelbergo universiteto disertacija (2022); indico.cern.ch/event/1461467; grupės pasitarimo skaidrės (2026 01 13); 2025 m. ataskaita LDFK (2026 01 06).
(~0,8 min)
-->

---
space: { at: [173.48, 3.9, 0], dist: 16, yaw: 3, pitch: 0, sway: 0.5, dim: 0.5 }
steps: { det: 1, lis: 0 }
---

<div class="kick"><b>3</b>Dalyvavimas <span class="nc">LHCb</span> eksperimente</div>

# Duomenys, programinė įranga ir eksperimento darbas

<div class="chain chain-who" style="grid-template-columns: 1fr 1.25fr 0.8fr 1fr 1.1fr">
  <div class="st"><b>Eksperimentas</b><span>budėjimai valdymo centre; darbas VELO grupėje CERN</span><i>Rūta, Margarita</i></div>
  <div class="st"><b>Programinė įranga</b><span>FSR („File Summary Record“) – LHCb programinėje įrangoje; „Snakemake“</span><i>Olegas, Adam, Dominykas</i></div>
  <div class="st"><b>Simuliacijos</b><span>analizių atkuriamumas</span><i>Adam</i></div>
  <div class="st"><b>Analizių išsaugojimas</b><span>visos kolaboracijos koordinatorius nuo 2026&nbsp;m. rugpjūčio</span><i>Mindaugas</i></div>
  <div class="st"><b>Atvirieji duomenys</b><span>„LHCb Ntupling Service“ (arXiv:2610.28296)</span><i>Mindaugas, Adam</i></div>
</div>

<!-- facts: lhcb-open-data-coordinator-2026, lhcb-ntupling-service-arxiv-2026 -->

<!--
Kalbėtojui. Kiti grupės darbai eksperimentui, kaip duomenų kelias iš kairės į dešinę: eksperimento darbas, programinė įranga, simuliacijos, analizių išsaugojimas ir atvirieji duomenys. Rūta budi LHCb valdymo centre; Margarita dirba prie VELO detektoriaus CERN. Olegas, Adam ir Dominykas – programinė įranga; Adam – ir simuliacijos bei analizių atkuriamumas. Grupės vadovas nuo rugpjūčio 1 d. koordinuoja visos kolaboracijos analizių išsaugojimą ir duomenų atvėrimą; anksčiau vadovavo LHCb Run 1 duomenų atvėrimui. Pirma, duomenų apdorojimas ir analizė (DPA projektas): analizių išsaugojimas reiškia, kad paskelbtą rezultatą po daugelio metų galima pakartoti iš tų pačių duomenų ir programų; atvirieji duomenys – kad LHCb duomenis gali naudoti ir ne kolaboracijos nariai. Olegas vasarį pristatė grupės darbus DPA ir RTA posėdyje; jo FSR („File Summary Record“) darbas įtrauktas į bendrą programinę įrangą. Antra, eksperimento priežiūra: budėjimai valdymo centre, VELO, vidinis straipsnių recenzavimas.
Šaltiniai: vu.lt (2026 07 30); indico.cern.ch/event/1635603; grupės vadovo žodžiai (Dominykas – programinė įranga, 2026 12 01); grupės pasitarimų skaidrės (2026 01 13, 2026 02 03, 2026 02 17, 2026 10 14); DPA ataskaita LHCb savaitėje (2026 09).
(~0,8 min)
-->

---
class: dense
space: { at: projects, dim: 0.45 }
steps: { det: 0, lis: 0 }
---

<div class="kick"><b>4</b>Projektinė veikla</div>

# Lietuvos ir Japonijos projektas „Penta-Charm“

<div class="split stretch" style="grid-template-columns: minmax(0, 1.45fr) minmax(0, 1fr)">
  <div class="stack" style="grid-template-rows: 1fr auto">
    <div class="panel">
      <h3>Projektas</h3>
      <ul>
        <li>LMT ir JSPS dvišalė programa, 2026 04 – 2028 03</li>
        <li>Analizė Vilniuje, teoriniai modeliai Japonijoje (Nagoja, RIKEN, „HAL QCD“)</li>
        <li>Tikslas: nustatyti <Tex v="P_c" /> pentakvarkų sandarą</li>
        <li>Iš Vilniaus: Mindaugas, Adam, Olegas, Rūta, Šarūnas ir magistrantas Dominykas</li>
      </ul>
      <div class="pc3">
        <figure><img src="/figures/pc_molecule.jpg" alt="Bariono ir mezono molekulė"><figcaption>molekulė</figcaption></figure>
        <figure><img src="/figures/pc_compact.jpg" alt="Kompaktiškas penkių kvarkų darinys"><figcaption>kompaktiškas</figcaption></figure>
        <figure><img src="/figures/pc_hadroquarkonium.jpg" alt="Hadroquarkonium: c ir anti-c pora viduje"><figcaption><em>hadroquarkonium</em></figcaption></figure>
      </div>
    </div>
    <div class="panel">
      <h3>Pristatymas ambasadoje, lapkričio 18&nbsp;d.</h3>
      <ul>
        <li>Ambasadoriaus sveikinimas; pranešimai: projekto vadovai M.&nbsp;Šarpis ir Y.&nbsp;Yamaguchi, RIKEN tyrėjai; klausytojai – abiejų šalių mokslininkai ir ambasados svečiai</li>
      </ul>
    </div>
  </div>
  <div class="stack">
    <div>
      <img class="ph" src="/figures/embassy_tokyo.jpg" alt="Renginio dalyviai Lietuvos ambasadoje Japonijoje prie Lietuvos, Japonijos ir ES vėliavų" style="aspect-ratio: 2000 / 970">
      <div class="cap">Ambasada Tokijuje, 2026&nbsp;m. lapkričio 18&nbsp;d.</div>
    </div>
    <div>
      <img class="ph" src="/figures/nagoya_workshop.jpg" alt="Nagojos darbo seminaro dalyviai" style="aspect-ratio: 2 / 1; object-position: 50% 100%">
      <div class="cap">„Exotic Hadrons“, Nagoja, lapkričio 24–27&nbsp;d.</div>
    </div>
  </div>
</div>

<!--
Kalbėtojui. Ketvirtas punktas: projektai. Šiemet prasidėjo dvišalis projektas su Japonijos teoretikais; jo klausimas – kuri iš trijų sandarų teisinga: bariono ir mezono molekulė, kompaktiškas penkių kvarkų darinys ar „hadroquarkonium“ (c ir anti-c kvarkų pora viduje, trys lengvieji kvarkai aplink); paveikslėliai – tie patys kaip titulinėje skaidrėje. jo vadovas Japonijoje – Yasuhiro Yamaguchi iš Nagojos universiteto. Mes teikiame LHCb matavimus, jie – sąveikų modelius (Nagojos universitetas, RIKEN, „HAL QCD“ kolaboracija); kartu tikrinama, kaip sudaryti pentakvarkai.
Lapkritį projektas du kartus pristatytas Japonijoje. Lapkričio 18 d. – Lietuvos ambasadoje Tokijuje: po ambasadoriaus sveikinimo kalbėjo abu projekto vadovai, po 15 minučių, paskui RIKEN tyrėjai; klausėsi Japonijos ir Lietuvos mokslininkai iš Nagojos, Tokijo ir RIKEN bei ambasados svečiai. Lapkričio 24–27 d. Nagojoje vyko bendras darbo seminaras. Kitas darbo seminaras su Japonijos kolegomis numatytas spalį.
Šaltiniai: grupės pasitarimo skaidrės (2026 04 14); pranešimas Lietuvos ambasadoje Tokijuje ir renginio programa (2026 11 18); indico.rcnp.osaka-u.ac.jp/event/2981.
Vaizdas: renginio Lietuvos ambasadoje Japonijoje nuotrauka (grupės vadovo, 2026 12 01); darbo seminaro dalyvių nuotrauka (organizatorių).
(~0,7 min)
-->

---
class: dense
space: { at: projects, yaw: 40, pitch: 14, dim: 0.45 }
---

<div class="kick"><b>4</b>Projektinė veikla</div>

# Projektai ir pritrauktos lėšos

<div class="panel">
  <table class="money">
    <tbody>
    <tr><th>Šaltinis</th><th>Kam</th><th>Suma, tūkst. EUR</th><th>Laikotarpis</th></tr>
    <tr><td>Europos Komisija, „Europos horizontas“</td><td>PHANTOM</td><td class="n">197,0</td><td>2025 08 – 2027 07</td></tr>
    <tr><td>LMT ir JSPS</td><td>„Penta-Charm“</td><td class="n">100,0</td><td>2026 04 – 2028 03</td></tr>
    <tr><td>ŠMSM</td><td>LHCb savaitė</td><td class="n">100,0</td><td>2026</td></tr>
    <tr><td>Vilniaus universitetas</td><td>LHCb savaitė</td><td class="n">55,0</td><td>2026</td></tr>
    <tr><td>Privatus sektorius</td><td>LHCb savaitė</td><td class="n">65,0</td><td>2026</td></tr>
    <tr><td>„Erasmus+“</td><td>3 studentų stažuotės CERN</td><td class="n">6,6</td><td>2026</td></tr>
    <tr><td>LMT</td><td>studentės vasaros praktika</td><td class="n">3,8</td><td>2026</td></tr>
    <tr class="sum"><td colspan="2">Iš viso per projektų laikotarpį</td><td class="n">527,4</td><td></td></tr>
    </tbody>
  </table>
</div>

<div class="g2 stretch" style="margin-top: 0.75em; grid-template-columns: minmax(0, 1.3fr) minmax(0, 1fr)">
  <div class="panel">
    <h3>Į lentelę neįtraukta</h3>
    <ul>
      <li>LHCb savaitės dalyvių mokesčiai; VU edukacinių iniciatyvų lėšos dalykui atnaujinti</li>
      <li>LHCb: 3&nbsp;441&nbsp;CHF studentės stažuotei prie VELO</li>
    </ul>
  </div>
  <div class="panel">
    <h3>Pateiktos paraiškos</h3>
    <div class="kpi"><div class="n">4<small>mln. EUR</small></div><div class="l">dvi ERC paraiškos</div></div>
    <p style="margin-top: 0.4rem">DAINA&nbsp;4 (LT–PL, su NCBJ): Adam – bendravadovis</p>
  </div>
</div>

<!--
Kalbėtojui. Visos lėšos vienoje skaidrėje: kas pritraukta ir kas pateikta. PHANTOM – Europos Komisijos finansuojamas projektas, tęsiasi iki 2027 m. liepos; Japonijos projektas prasidėjo šiemet; LHCb savaitę finansavo ministerija, Vilniaus universitetas, privatus sektorius ir dalyviai. Šiemet pateiktos dvi ERC paraiškos. Adam – bendravadovis DAINA 4 (Lietuva–Lenkija) paraiškos su NCBJ Varšuvoje „Fast Simulation and Efficient Monte Carlo Integration for Amplitude Analysis in Hadron Spectroscopy at LHCb“; sprendimo dar nėra.
Adam dalyvauja dar dviejuose projektuose (jie – ir skaidrėje apie Adamą ir Šarūną): „Lithuanian Chips Competence Centre (ChipsC²-LT)“ (programa „Skaitmeninė Europa“, Nr. 101217991, 2025 06 02 – 2029 06 01; koordinatorius FTMC, partneriai – VU, KTU, VILNIUS TECH) ir HIγS (High Intensity Gamma-Ray Source, Duke universitetas / TUNL) eksperimento pasiūlyme HIgS-P-18-26 „Constraining the axial-vector X17 interpretation with precision photo-dissociation measurements of the 17.23 MeV 1− state in 12C“.
527,4 tūkst. EUR – lentelės eilučių suma (197 + 100 + 100 + 55 + 65 + 6,612 + 3,8); VU įnašas LHCb savaitei – 55 tūkst. EUR (grupės vadovo žodžiai, 2026 12 01), kitose eilutėse jis neįskaičiuotas; „Erasmus+“ – trys stažuotės CERN po 2 204 EUR (Meda, Eliza, Dominykas), LMT – Medos vasaros praktika (2 000 EUR stipendija ir 1 800 EUR praktikos išlaidoms); LHCb Margaritos stažuotei prie VELO skyrė 3 441 CHF – frankais, todėl į sumą neįtraukta; PHANTOM ir „Penta-Charm“ sumos skirtos visam projekto laikotarpiui, ne vieniems metams. 65 tūkst. EUR iš privataus sektoriaus – LHCb savaitės rėmėjų lėšos; į šią eilutę įtrauktas ir „Go Vilnius“ įnašas. Dalyvio mokesčių ir VU edukacinių iniciatyvų lėšų sumos į lentelę neįtrauktos.
Šaltiniai: PHANTOM dotacijos sutartis (projektas 101244743); en.ktu.edu/projects/lithuanian-chips-competence-centre-chipsc2-lt; grupės vadovo žodžiai (Adamo projektai ir DAINA 4 paraiška, 2026 12 01); grupės pasitarimų skaidrės (2026 01 13, 2026 04 14, 2026 10 14); pranešimas Lietuvos ambasadoje Tokijuje (2026 11 18); VU edukacinės iniciatyvos ataskaita (2026 10 28).
(~0,6 min)
-->

---
space: { at: [-25.59, 1.85, 0.41], dist: 30, yaw: -24, pitch: 6, dim: 0.75 }
---

<div class="kick"><b>5</b>Mokslinė veikla</div>

# Pentakvarkų paieškos <em>open charm</em> kanaluose

<div class="panel" style="margin-bottom: 0.75em">
  <p>LHCb pentakvarkus atrado 2015&nbsp;m. Ar <Tex v="P_c" /> pentakvarkai yra kompaktiški penkių kvarkų dariniai, ar bariono ir mezono molekulės? <em>Open charm</em> kanalai <Tex v="\Lambda_c^+ \bar{D}^{(*)0}" /> ir <Tex v="\Sigma_c^+ \bar{D}^{0}" /> leidžia šias hipotezes atskirti.</p>
</div>

<div class="g3 stretch">
  <div class="panel">
    <h3>ECC (<em>Extended Cone Closure</em>) metodo straipsnis</h3>
    <div class="who">Mindaugas, Adam, Rūta</div>
    <ul>
      <li>Prarastos neutralios dalelės <span style="white-space: nowrap">(<Tex v="\pi^0" />, <Tex v="\gamma" />)</span> judesio kiekio atkūrimas</li>
      <li>Rankraštis baigiamas</li>
      <li>Taikomas Run&nbsp;2 ir Run&nbsp;3 analizėse</li>
    </ul>
  </div>
  <div class="panel">
    <h3>Run 2: du straipsniai</h3>
    <div class="who">Mindaugas, Olegas, Adam</div>
    <ul>
      <li><Tex v="\Lambda_b^0 \to \Lambda_c^+ \bar{D}^{*0} K^-" /></li>
      <li>I straipsnis – pirmas, LHCb fizikos koordinatoriaus prašymu</li>
      <li>II straipsnis – 2027&nbsp;m. pradžioje</li>
    </ul>
  </div>
  <div class="panel">
    <h3>Run 3: dvi analizės</h3>
    <div class="who">Rūta, Šarūnas</div>
    <ul>
      <li><Tex v="\Lambda_b^0 \to \Lambda_c^+ \bar{D}^{*0} K^-" /> ir <Tex v="\Lambda_b^0 \to \Sigma_c^+ \bar{D}^{0} K^-" /></li>
      <li>2024&nbsp;m. duomenys paruošti, atranka vyksta</li>
      <li>Pirmieji rezultatai: metų pabaigoje</li>
    </ul>
  </div>
</div>

<div class="panel" style="margin-top: 0.75em">
  <strong>Naujos temos.</strong> Kanalai su dviem prarastomis neutraliomis dalelėmis · linijos formos modeliai su Japonijos teoretikais · pentakvarkų femtoskopija
</div>

<!-- facts: lhcb-pentaquark-2015 -->

<!--
Kalbėtojui. Penktas punktas: mokslinė veikla; pirmoji kryptis išsamiau. Pentakvarkas – dalelė iš penkių kvarkų; LHCb pirmuosius atrado 2015 m., bet iki šiol neaišku, kaip jie sudaryti. Fone – tos pačios trys galimos sandaros kaip titulinėje skaidrėje: molekulė, kompaktiškas darinys ir „hadroquarkonium“. Mes pentakvarkų ieškome „open charm“ kanaluose: skilimuose į du hadronus, kurių kiekvienas turi po žavųjį kvarką. Juose prarandama minkšta neutrali dalelė, π0 arba γ. Tam sukurtas ECC („Extended Cone Closure“) metodas; jo straipsnio rankraštis baigiamas. Run 2 analizė virsta dviem straipsniais; pirmojo prašo LHCb fizikos koordinatorius. Run 3 analizes atlieka doktorantai.
Šaltiniai: grupės pasitarimo skaidrės (2026 10 14); pranešimas Nagojos darbo seminare (2026 11 25); lhcb-outreach.web.cern.ch (2015 07 14).
(~1 min)
-->

---
class: snug
space: { at: [-18.52, 1.74, -3.48], dist: 24, yaw: 28, pitch: 8, dim: 0.75 }
---

<div class="kick"><b>5</b>Mokslinė veikla</div>

# Straipsniai ir pranešimai

<div class="split stretch" style="grid-template-columns: minmax(0, 1.7fr) minmax(0, 1fr)">
  <div class="panel ref">
    <h3>Paskelbta 2026&nbsp;m.</h3>
    <p><span class="ttl">„Monte Carlo simulation for the LHC experiments at CERN: A&nbsp;comprehensive overview“</span></p>
    <p>„Physics Open“ 29 (2026) 100478<br>M.&nbsp;Rapševičiūtė, A.&nbsp;Šilalė, M.&nbsp;Šarpis, V.&nbsp;Rapševičius</p>
    <div class="nums-line" style="margin-top: 0.5rem">Nuo 2026&nbsp;m.: <b>66</b> LHCb kolaboracijos straipsniai su grupės autoriais, <b>28</b> publikuoti (INSPIRE)</div>
  </div>
  <div>
    <img class="ph" src="/figures/veritasium.jpg" alt="Straipsnio pirmas puslapis „Veritasium“ vaizdo įraše" style="aspect-ratio: 1500 / 574; object-position: left top">
    <div class="cap">„Veritasium“: „Randomness&nbsp;is&nbsp;a&nbsp;lie. Let&nbsp;me&nbsp;explain“,<br>2026&nbsp;m.&nbsp;lapkritis; 5,5&nbsp;mln. peržiūrų</div>
  </div>
</div>

<div class="panel ref" style="margin-top: 0.5em; font-size: 0.97em">
  <span class="ttl">„Būtini pokyčiai ir investicijų kryptys siekiant Lietuvos įsijungimo į Europos atvirojo mokslo debesį: galimybių studija“</span><br>Lietuvos mokslo taryba, 2026 · M.&nbsp;Šarpis – vienas iš 12&nbsp;studijos ekspertų<br>
  <span class="ttl">„Open Science with the LHCb Ntupling Service“</span> · arXiv:2610.28296 · Adam&nbsp;–&nbsp;bendraautoris
</div>

<div class="panel" style="margin-top: 0.5em">
  <div class="tl">
    <div class="d">04 27</div><div><strong>„Open Readings 2026“, Vilnius</strong> · Meda, Neilas, Šarūnas</div>
    <div class="d">05</div><div><strong>CHEP 2026, Bankokas</strong> · Mindaugas: „Towards fully reproducible physics analyses“</div>
    <div class="d">09 15</div><div><strong>LHCb savaitė, Vilnius</strong> · Mindaugas: „Pentaquarks at LHCb“</div>
    <div class="d">11 25</div><div><strong>„Exotic Hadrons“, Nagoja</strong> · Mindaugas: „Overview of pentaquark results in LHCb and future prospects“;<br>taip pat Rūta, Šarūnas, Meda, Neilas, Dominykas</div>
  </div>
</div>

<!-- facts: physics-open-mc-overview-2026, lt-eosc-feasibility-study-2026, lhcb-ntupling-service-arxiv-2026 -->

<!--
Kalbėtojui. Rezultatai ir jų viešinimas. Šiemet žurnale „Physics Open“ paskelbta apžvalga apie Monte Karlo simuliacijas LHC eksperimentuose, parašyta kartu su Matematikos ir informatikos fakulteto kolegomis M. Rapševičiūte, A. Šilale ir V. Rapševičiumi. Lapkritį jos pirmas puslapis parodytas „Veritasium“ vaizdo įraše apie atsitiktinumą „Randomness is a lie. Let me explain“; tai vienas didžiausių mokslo populiarinimo kanalų „YouTube“, 21,5 mln. prenumeratorių, įrašas iki gruodžio 1 d. peržiūrėtas 5,5 mln. kartų. Trys LHCb straipsniai rengiami, apie juos – ankstesnėje skaidrėje.
Antras šių metų leidinys – Lietuvos mokslo tarybos galimybių studija, kaip Lietuvai įsijungti į Europos atvirojo mokslo debesį (EOSC): 170 puslapių, dvylikos ekspertų grupė, vadovė – prof. Rūta Petrauskaitė (VDU); grupės vadovas – vienas iš jos narių. Ministerijos svečiams: EOSC – bendra Europos erdvė mokslinių tyrimų duomenims rasti ir pakartotinai naudoti. Iš trijų alternatyvų studija tinkamiausia pripažįsta nacionalinį EOSC-LT mazgą; sprendimą priims ministerija.
Kolaboracijos straipsniai: pagal INSPIRE, nuo 2026 m. – 66 LHCb kolaboracijos straipsniai su grupės autoriais, iš jų 28 publikuoti (grupės vadovo duomenys, 2026 12 01). Viešoje INSPIRE paieškoje „a Sarpis and collaboration:LHCb and de >= 2026“ 2026 12 01 rasta 69 įrašai, su „refereed:true“ – 30; skaidrėje – grupės vadovo skaičiai.
Adam – vienas iš 12 autorių straipsnio „Open Science with the LHCb Ntupling Service“ (arXiv:2610.28296, 2026 10 20), pateikto žurnalui „EPJ Research Infrastructures“; jis apie atvirųjų duomenų paslaugą LHCb.
Pranešimai: du kviestiniai tarptautiniai – CHEP 2026 Bankoke ir Nagojos darbo seminaras, kuriame Mindaugas kalbėjo LHCb vardu ir buvo mokslinio komiteto narys; Nagojoje pranešimus skaitė ir Rūta, Šarūnas, Meda, Neilas bei Dominykas. Vasarį Olegas pristatė grupės darbus DPA ir RTA posėdyje CERN.
Šaltiniai: inspirehep.net (grupės vadovo paieška, 2026 12 01); arxiv.org/abs/2610.28296; doi.org/10.1016/j.physo.2026.100478; Lietuvos mokslo taryba, ISBN 978-609-95905-7-8 (lmt.lrv.lt, 2026 04 28; lmt.lrv.lt/news, 2026 05 04); „Veritasium“, „Randomness is a lie. Let me explain“ („YouTube“, ekrano nuotrauka 2026 11 26: 4,4 mln. peržiūrų, „prieš 7 d.“; 5,5 mln. – grupės vadovo žodžiai, 2026 12 01); indico.cern.ch/event/1635603; indico.rcnp.osaka-u.ac.jp/event/2981; grupės pasitarimų skaidrės (2026 05 05, 2026 10 14); grupės vadovo žodžiai (Nagojos pranešimai, 2026 12 01).
Vaizdas: kadras iš „Veritasium“ vaizdo įrašo (grupės vadovo ekrano nuotrauka).
(~0,7 min)
-->

---
class: snug
space: { at: [-16.91, 1.85, 5.63], dist: 26, yaw: -32, pitch: 12, dim: 0.75 }
---

<div class="kick"><b>5</b>Mokslinė veikla</div>

# Sklaida

<div class="g2 stretch">
  <div class="stack">
    <div class="panel">
      <h3>Mokykloms</h3>
      <ul>
        <li>Antroji LHCb meistriškumo pamoka, vasario 26&nbsp;d.; ją rengė studentai</li>
        <li>„Užsikrauk karjerai“: tiesioginė transliacija 9–12 klasėms, ~20&nbsp;000 moksleivių („Delfi“, „Junior Achievement“)</li>
        <li>33 Kauno mokyklų vadovai CERN</li>
      </ul>
    </div>
    <div class="panel">
      <h3>Visuomenei ir verslui</h3>
      <ul>
        <li>„Innoday 2026“: CERN technologijos ir Lietuvos įmonės</li>
        <li>Paskaitos: Skeptikų draugija, „EditAI“, „Yaga“</li>
        <li>„World of Particles“: atviro kurso įvadinė paskaita</li>
        <li>„Mokslo sriuba“: apie naują LHCb dalelę <Tex v="\Xi_{cc}^+" /></li>
      </ul>
    </div>
  </div>
  <div class="stack" style="grid-template-rows: auto 1fr">
    <div class="panel">
      <h3>Grupė ir LHCb žiniasklaidoje, 2026&nbsp;m.</h3>
      <div class="bars" style="height: 14.5rem">
        <div class="bar"><b>0</b><i style="height: 0%"></i><span>01</span></div>
        <div class="bar"><b>6</b><i style="height: 16%"></i><span>02</span></div>
        <div class="bar"><b>1</b><i style="height: 3%"></i><span>03</span></div>
        <div class="bar"><b>9</b><i style="height: 24%"></i><span>04</span></div>
        <div class="bar"><b>1</b><i style="height: 3%"></i><span>05</span></div>
        <div class="bar"><b>0</b><i style="height: 0%"></i><span>06</span></div>
        <div class="bar"><b>6</b><i style="height: 16%"></i><span>07</span></div>
        <div class="bar"><b>0</b><i style="height: 0%"></i><span>08</span></div>
        <div class="bar"><b>37</b><i style="height: 100%"></i><span>09</span></div>
        <div class="bar"><b>11</b><i style="height: 30%"></i><span>10</span></div>
      </div>
      <div class="cap">71 įrašas sausio–spalio mėn. (Fizikos fakulteto suvestinė)</div>
    </div>
    <div class="panel" style="display: grid; align-content: center">
      <h3>Pripažinimas</h3>
      <p>Nominacija LRT apdovanojimams</p>
    </div>
  </div>
</div>

<!-- facts: lhcb-masterclass-vilnius-2026 -->

<!--
Kalbėtojui. Visa sklaida vienoje skaidrėje. Mokykloms – antroji LHCb meistriškumo pamoka ir „Užsikrauk karjerai“ transliacija, kurią matė apie 20 000 moksleivių (grupės vadovo duomenys, 2026 12 01). Verslui – „Innoday 2026“. Žiniasklaidoje per dešimt mėnesių – 71 įrašas: vasarį – Rūtos Racz interviu, balandį – Adamo ir Mindaugo komentarai apie naują dalelę, liepą – LHCb koordinatoriaus pareigos, rugsėjį – LHCb savaitė, spalį – „Innoday“ ir CERN Tarybos prezidento vizitas. Metų pabaigoje – nominacija LRT apdovanojimams.
Skaičiai suskaičiuoti iš suvestinės eilučių apie LHCb, grupės narius ir narystę CERN; CMS ir kitų grupių eilutės neįtrauktos. Suvestinė baigiasi 2026 10 28.
Šaltiniai: indico.cern.ch/event/1648092; Fizikos fakulteto žiniasklaidos suvestinė (2026 10 28); lrt.lt/naujienos/tavo-lrt/15/3125037.
(~0,6 min)
-->

---
class: snug
space: { at: group, dist: 20, yaw: 30, pitch: 16, dim: 0.45 }
---

<div class="kick"><b>6</b>Jaunieji tyrėjai ir studentai</div>

# Studentai ir dėstymas

<div class="g2 stretch">
  <div class="panel">
    <h3>Studijos ir baigiamieji darbai</h3>
    <ul>
      <li><strong>Sophia</strong>: apgintas magistro darbas apie pentakvarkų paieškos metodą Run 3 duomenims</li>
      <li><strong>Mikas</strong>: apgintas magistro darbas</li>
      <li><strong>Dominykas</strong>: magistrantūros pirmas kursas; projektas „Penta-Charm“</li>
      <li><strong>Meda, Neilas, Eliza</strong>: bakalauro darbai</li>
      <li>Kiekvienas studentas dirba poroje su doktorantu arba tyrėju</li>
    </ul>
  </div>
  <div class="panel">
    <h3>Stažuotės CERN</h3>
    <ul>
      <li><strong>Neilas</strong>: CERN vasaros studentų programa (ALICE); LMT finansuota 3 savaičių stažuotė meistriškumo pamokai atnaujinti</li>
      <li><strong>Margarita</strong>: VELO grupė, LHCb lėšomis (3&nbsp;441&nbsp;CHF)</li>
      <li><strong>Meda, Dominykas, Eliza</strong> (Eliza – VELO grupėje): „Erasmus+“, 3&nbsp;×&nbsp;2&nbsp;204 = 6&nbsp;612&nbsp;EUR</li>
      <li><strong>Meda</strong>: LMT vasaros praktika, 3&nbsp;800&nbsp;EUR</li>
      <li>Iš viso 2026&nbsp;m. vasarą CERN stažavosi 13&nbsp;VU studentų</li>
    </ul>
  </div>
</div>

<div class="panel" style="margin-top: 0.75em; display: grid; grid-template-columns: max-content minmax(0, 1fr); column-gap: 1.6em; align-items: center">
  <div>
    <h3>Dėstymas</h3>
    <div class="kpi"><div class="n">140<small>studentų</small></div></div>
  </div>
  <ul>
    <li>„CERN duomenų analizės metodai“: Fizikos fakultetas ir Verslo mokykla</li>
    <li>3 semestrai: 16 paskaitų, 15 seminarų; visa medžiaga atvira</li>
  </ul>
</div>

<!-- facts: lhcb-vilnius-students -->

<!--
Kalbėtojui. Studentai – didžioji grupės dalis. Jie rašo baigiamuosius darbus iš tų pačių analizių, vasarą dirba CERN ir patys rengia meistriškumo pamoką. Sophia dabar doktorantė Groningeno LHCb grupėje; jos darbas – „Development of a Kinematic Over-Constraint Method for Pentaquark Search in Λb0 decays at LHCb in Run 3“. Neilas vasarį tris savaites CERN su B. Couturier ir S. Ponce atnaujino LHCb meistriškumo pamokos programą.
Stažuotės (grupės vadovo duomenys, 2026 12 01): Margarita – LHCb VELO grupėje, LHCb lėšomis 3 441 CHF; Dominykas ir Meda – LHCb, Eliza – LHCb VELO grupėje, visi „Erasmus+“ lėšomis po 2 204 EUR (iš viso 6 612 EUR); Meda – LMT vasaros praktika: 2 000 EUR stipendija ir 1 800 EUR praktikos vykdymo išlaidoms. Neilas – CERN vasaros studentų programa. Adam vadovavo CERN vasaros studentui J. Kimminsui (skaidrė apie Adamą ir Šarūną).
Dėstymas: dalykas „CERN duomenų analizės metodai“ per metus dėstytas trijuose semestruose dviejuose padaliniuose, iš viso 140 studentų.
Šiemet magistro darbus apgynė du grupės studentai: Sophia ir Mikas. Dominykas – magistrantūros pirmame kurse.
Šaltiniai: grupės pasitarimų skaidrės (2026 02 17, 2026 03 31, 2026 05 05); vu.lt (2026 08 20); VU edukacinės iniciatyvos ataskaita (2026 10 28); grupės vadovo žodžiai (2026 11 26).
(~0,7 min)
-->

---
space: { at: group, dist: 20, yaw: 18, pitch: 12, dim: 0.75 }
---

<div class="kick"><b>2–6</b>Grupės nariai</div>

# Adam ir Šarūnas: 2026&nbsp;m.

<div class="panel">
  <table class="people">
    <tbody>
    <tr><th></th><th>Adam (tyrėjas)</th><th>Šarūnas (doktorantas)</th></tr>
    <tr><td class="pt">2</td><td>CERN ekskursijos: ekonomikos ir inovacijų ministrui (sausį), LMT ir ministerijų patarėjams (vasarį), VU kancleriui ir Senato pirmininkui (rugsėjį), VVT vadovui (lapkritį)</td><td>LHCb savaitės ir meistriškumo pamokos organizavimas</td></tr>
    <tr><td class="pt">3</td><td>LHCb simuliacijų darbo paketų koordinatorius: „Framework &amp; New Technologies“ iki birželio 30&nbsp;d., „Detailed and Fast Simulation“ nuo liepos 1&nbsp;d. · 3&nbsp;sav. budėjimų simuliacijų gamybos vadovu · PJAS sausį–vasarį</td><td><Tex v="\Lambda_b^0 \to \Sigma_c^+ \bar{D}^{0} K^-" />, Run&nbsp;3 duomenys</td></tr>
    <tr><td class="pt">4</td><td>ChipsC²-LT („Skaitmeninė Europa“, 2025–2029) · HIγS eksperimento pasiūlymas: X17 hipotezės tikrinimas · DAINA&nbsp;4 paraiška su NCBJ</td><td>„Penta-Charm“: jaunesnysis mokslo darbuotojas nuo gegužės</td></tr>
    <tr><td class="pt">5</td><td>arXiv:2610.28296 · pranešimas „Fast simulation in LHCb“ (LHC ML seminaras) · 3 CHEP santraukos · interviu Fizikos fakultetui apie <Tex v="\Xi_{cc}^+" /> (perspausdino LRT)</td><td>žodinis pranešimas (Nagoja) · 3 stendiniai („Open Readings“, LHCb savaitė, „CERN Baltic“)</td></tr>
    <tr><td class="pt">6</td><td>CERN vasaros studento vadovas: „New Decay Descriptor Parsing for LHCb“ (J.&nbsp;Kimmins)</td><td>2 doktorantų mokyklos (DESY, CERN)</td></tr>
    </tbody>
  </table>
</div>

<!-- facts: cern-summer-report-kimmins-2026, lhcb-vilnius-work -->

<!--
Kalbėtojui. Po šešių punktų – du pavyzdžiai, ką grupės nariai darė per metus, pagal tuos pačius punktus (grupės vadovo sąrašai, 2026 12 01).
Adam Morris. Antras punktas: vedė ekskursijas CERN – sausį ekonomikos ir inovacijų ministrui, vasarį LMT, Finansų ir Ekonomikos ir inovacijų ministerijų mokslo patarėjams, rugsėjį VU kancleriui ir Senato pirmininkui, lapkritį VVT (Vilniaus viešojo transporto) vadovui (LHCb savaitės rėmėjas). Trečias: LHCb simuliacijų projekto darbo paketo „Framework & New Technologies“ koordinatorius iki birželio 30 d., nuo liepos 1 d. – „Detailed and Fast Simulation“; tris savaites budėjo „MC Production Chief“ (simuliacijų gamybos vadovo) ekspertu; sausį–vasarį – CERN projekto asocijuotasis (PJAS) LHCb simuliacijų projekte. Ketvirtas: „Lithuanian Chips Competence Centre (ChipsC²-LT)“ dalyvis; HIγS (Duke universitetas / TUNL) eksperimento pasiūlymas HIgS-P-18-26 „Constraining the axial-vector X17 interpretation with precision photo-dissociation measurements of the 17.23 MeV 1− state in 12C“; DAINA 4 Lietuvos ir Lenkijos paraiškos su NCBJ bendravadovis (sprendimo dar nėra). Penktas: straipsnio „Open Science with the LHCb Ntupling Service“ bendraautoris (arXiv:2610.28296, pateiktas „EPJ Research Infrastructures“); pranešimas „Fast simulation in LHCb“ 8-ajame LHC eksperimentų mašininio mokymosi seminare; trijų CHEP pranešimų santraukų bendraautoris („LHCb Ntupling Service: official public release with access to Run 2 open data“; „Deploying the new LHCb simulation framework based on Gaussino for distributed production of simulated samples“; „New developments in the experiment-independent Gaussino simulation software and its use in LHCb“); interviu Fizikos fakulteto pranešimui apie naują dalelę Ξcc+, kurį perspausdino LRT ir kiti. Šeštas: vadovavo CERN vasaros studentui J. Kimminsui („New Decay Descriptor Parsing for LHCb“, 2026 09 11, kartu su C. Burru).
Šarūnas Jacevičius. Analizė: pentakvarkų paieška Λb0 → Σc+ D̄0 K− skilimuose Run 3 duomenyse. Nuo gegužės – jaunesnysis mokslo darbuotojas projekte S-LJB-26-1 („Penta-Charm“). Pranešimai: žodinis – „Exotic Hadrons“ darbo seminare Nagojoje (lapkričio 24–27 d.); stendiniai – „Open Readings 2026“ (Vilnius, balandžio 27–30 d.), 121-ojoje LHCb savaitėje (Vilnius, rugsėjo 14–18 d.) ir „CERN Baltic Conference 2026“ (Ryga, spalio 13–15 d.). Doktorantų mokyklos: „Terascale Statistics School 2026“ (DESY, Hamburgas, vasario 23–27 d.) ir „Flavour physics at LHC School 2026“ (CERN, birželio 15–19 d.).
PJAS metai grupės vadovo sąraše nenurodyti; skaidrėje – 2026 m. (atviras klausimas).
Šaltiniai: grupės vadovo sąrašai (2026 12 01); repository.cern/records/n2818-90761; lhcb-simulation.web.cern.ch/WPF, /WPS, /mcchief/production_chief; indico.cern.ch/event/1691500/contributions/7350974; indico.cern.ch/event/1471803/contributions/6968302, 6967955, 6968023; ff.vu.lt/en/news/3627; lrt.lt/naujienos/mokslas-ir-it/11/2891374; arxiv.org/abs/2610.28296; en.ktu.edu/projects/lithuanian-chips-competence-centre-chipsc2-lt; indico.desy.de/event/51468; indico.cern.ch/event/1606446; indico.cern.ch/event/1691653; indico.rcnp.osaka-u.ac.jp/event/2981.
(~0,7 min)
-->

---
class: snug
space: { at: [-34, -1, 0], dist: 22.5, yaw: 10, pitch: 4, sway: 2, dim: 0.8 }
---

<div class="kick"><b>2027</b>Perspektyvos</div>

# ERC Starting Grant paraiška: AUGUSTAS

<p class="muted" style="margin: -0.2rem 0 0.8rem"><em>Autonomous Universal Generative Unbiased Spectroscopy Toolkit for Anomaly Searches</em> · vadovas – dr.&nbsp;M.&nbsp;Šarpis (VU)</p>

<div class="g3 stretch" style="margin-bottom: 0.8rem; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr) minmax(0, 2.2fr)">
  <div class="panel kpi"><div class="n">60<small>mėn.</small></div><div class="l">trukmė</div></div>
  <div class="panel kpi"><div class="n">≥20</div><div class="l">neištirtų kanalų</div></div>
  <div class="panel" style="display: grid; align-content: center"><div>Autonominė pentakvarkų paieška LHCb duomenyse: pradžioje – žinomų <Tex v="P_c" /> atradimas iš naujo „aklai“</div></div>
</div>

<div class="arch"><img src="/figures/augustas_architecture.png" alt="AUGUSTAS sandara: žmonių priežiūra keturiuose patikros taškuose, agentų orkestravimas ir deterministiniai fizikos įrankiai su nekeičiamu veiksmų žurnalu"></div>

<!--
Kalbėtojui. Viena iš 2027 m. krypčių – ERC pradedančiųjų tyrėjų dotacijos paraiška AUGUSTAS, 60 mėnesių, vadovas – grupės vadovas, institucija – Vilniaus universitetas. Klausimas: kaip kvarkai jungiasi į pentakvarkus; jei tai hadronų molekulės, sunkiųjų kvarkų simetrija numato septynių būsenų šeimą, iš kurios keturios dar nepatvirtintos. LHCb duomenų jau yra (daugiau nei 600 PB, Run 1–3), bet vienos amplitudžių analizės komandai reikia metų, todėl ištirta tik keletas kanalų.
Schema (anglų k., paraiškos paveikslas): apačioje – deterministiniai fizikos įrankiai (duomenų rinkiniai, kalibravimas, amplitudžių modelio generatorius ir GPU pritaikymas, anomalijų statistika); fizikos neskaičiuoja kalbos modelis. Viduryje – agentas, kuris planuoja, kviečia įrankius, tikrina ir dokumentuoja. Viršuje – fizikai, kurie keturiuose patikros taškuose (analizės strategija, akli rezultatai, atakinimas, publikacija) išleidžia rezultatą arba grąžina. Kiekvienas veiksmas įrašomas į nekeičiamą žurnalą, bet kurį žingsnį galima pakartoti.
Programa: pradžioje „aklai“ iš naujo atrasti žinomus P_c, toliau – bent 20 neištirtų kanalų.
AUGUSTAS – viena iš dviejų 2026 m. pateiktų ERC paraiškų (abi kartu – 4 mln. EUR; grupės vadovo žodžiai, 2026 12 01).
Šaltiniai: grupės vadovo ERC paraiškos B1 dalies titulinis puslapis ir sandaros paveikslas (2026 12 01).
Vaizdas: paraiškos sandaros paveikslas (grupės vadovo).
(~0,6 min)
-->

---
bare: true
class: p-0
space: { at: [-34, -1, 0], dist: 22.5, yaw: 10, pitch: 4, sway: 2, dim: 0.9 }
---

<!-- 1 Dec 2026, the owner: "ldfk need to finish on an outlook to 2027"; "a strong outlook"; "like a finale slide".
     The clip is the middle of Licejus' recorded close (LHCb, a collision, the climb to the LHC and FCC rings), silent
     as the whole deck; the outlook comes in over its last frame. -->
<VideoPlayer src="lhcb_to_fcc2.mp4" muted :controls="false" transition="fade" />
<AtClipEnd :lead="2.5">
<div class="finale">
  <div class="veil"></div>
  <div class="out">
    <div class="yr">2027<small>m. perspektyvos</small></div>
    <div class="tl">
      <div class="d">4&nbsp;mln.&nbsp;EUR</div><div>sprendimai dėl dviejų ERC paraiškų, tarp jų AUGUSTAS</div>
      <div class="d">3</div><div>straipsniai: ECC metodo ir du Run&nbsp;2 analizės</div>
      <div class="d">Run&nbsp;3</div><div>doktorantų analizių rezultatai konferencijose</div>
      <div class="d">2027 10</div><div>Gustė – trečioji doktorantė; antrasis darbo seminaras su Japonijos teoretikais</div>
      <div class="d">Studijos</div><div>didelių energijų fizikos dalykų peržiūra ir struktūrizavimas</div>
    </div>
    <div class="ctx">„Penta-Charm“ – iki 2028&nbsp;m. kovo<br>LHC: ilgoji stotelė iki 2030&nbsp;m., HL-LHC fizika nuo 2030&nbsp;m. birželio<br>FCC: CERN Tarybos sprendimas – iki 2028&nbsp;m.</div>
  </div>
  <div class="ring-lbl" style="left: 53%; top: 15%">LHC</div>
  <div class="ring-lbl" style="left: 80%; top: 42%">FCC</div>
</div>
</AtClipEnd>

<!-- facts: cern-ls3-hllhc, cern-espp-2026, cern-fcc-council-2025, lt-fcc-unis -->

<!--
Kalbėtojui. Pabaiga – 2027 metai. Filmukas be garso, 28 s: LHCb detektorius iš taškų, tikras LHCb susidūrimas, tada kamera pakyla iki žemėlapio su LHC žiedu ir siūlomu FCC žiedu. Kalbėti galima per filmuką; 2027 m. planai pasirodo jam baigiantis.
Pirmiausia – sprendimai dėl dviejų ERC paraiškų, iš viso 4 mln. EUR; viena jų – AUGUSTAS (ankstesnė skaidrė). Toliau 2027 m. laukiami trys straipsniai: ECC metodo ir dviejų Run 2 analizių (antrasis – metų pradžioje). Doktorantų Run 3 analizių rezultatai – konferencijose. Spalį pradeda trečioji doktorantė Gustė, ir spalį – antrasis bendras darbo seminaras su Japonijos teoretikais; projektas „Penta-Charm“ tęsiasi iki 2028 m. kovo. Studijose – didelių energijų fizikos (HEP) dalykų peržiūrėjimas ir struktūrizavimas Vilniaus universitete.
Fonas: LHC dabar ilgojoje stotelėje (LS3) iki 2030 m.; ją baigus pradės veikti didelio šviesio LHC (HL-LHC), fizikos duomenys – nuo 2030 m. birželio. Ilgosios stotelės metai skirti jau surinktiems Run 3 duomenims analizuoti. FCC: CERN Taryba siekia sprendimo dėl jo statybos iki 2028 m.; VU kartu su KTU ir LSMU 2025 m. prisijungė prie FCC galimybių studijos.
Šaltiniai: grupės pasitarimo skaidrės (2026 10 14); grupės vadovo žodžiai (2026 11 26: darbo seminaras 2027 m. spalį; 2026 12 01: AUGUSTAS, HEP studijų dalykai); LMT ir JSPS projekto sąlygos (2026 04 – 2028 03); home.cern (LS3, 2026 06 29; FCC, 2025 11); CERN Tarybos rezoliucija dėl Europos dalelių fizikos strategijos (2026 05 22); ff.vu.lt (2025 09 22).
Vaizdas: „Užsikrauk karjerai“ pabaigos įrašas (grupės vizualizacija; LHCb modelis – „HSF Phoenix“, susidūrimas – CERN atvirieji duomenys).
(~0,3 min)
-->

---
space: { at: [-34, -1, 0], dist: 22.5, yaw: 10, pitch: 4, sway: 2, dim: 0.12 }
---

<div class="cover-rep">
  <div class="t">Ačiū</div>
  <div class="s">LHCb Vilnius</div>
  <div class="w">lhcb-vilnius.web.cern.ch</div>
</div>

<!--
Kalbėtojui. Padėka konsorciumui ir ministerijai; klausimai.
Šaltiniai: nėra, pabaigos skaidrė.
Vaizdų autoriai ir licencijos (skaidrėje jų nėra – grupės vadovo sprendimas, 2026 12 01): LHCb savaitės filmas ir jo kadrai: Nebula Moments (Rimantas Unkevičius). Nagojos darbo seminaro nuotrauka: seminaro organizatoriai. Vaizdo įrašo kadras: „Veritasium“ („YouTube“). SciFi modulio modelis: LHCb SciFi projektas. LHCb detektoriaus modelis: © CERN LHCb kolaboracijos naudai (GPL-3.0), „HSF Phoenix“ (Apache-2.0). SciFi nuotrauka: CERN.
(~0,1 min)
-->
