# The photo-and-number kit (no stage)

For a talk without the stage engine: photographs and CERN clips full bleed,
numbers the only words, one low hum under the whole talk. First used by
`talks/2026_12_10_SmartTechCERN`. Everything lives in the shared
`components/` (auto-imported by every deck):

| Piece | Use |
| --- | --- |
| `<PhotoSlide src="/figures/x.jpg" />` | full bleed; `fit="contain"` for portraits and documents; `focus="50% 30%"`; `tone="dim" \| "deep" \| "soft" \| "neg"` (soft darkens a white archival frame, neg shows a white plate as a negative); `drift="in" \| "out" \| "none"` (a 24 s push inside the image's own box, Chromium's `object-view-box`; still elsewhere) |
| `<BigNumber value="45,000" unit="accelerators" at="tr" count />` | `at`: `tl`, `tr`, `bl`, `br` (with a veil), `side` (in the black band beside a `contain` photo), `c`, `row`; `count` counts up from zero when the slide opens (quantities, never years) |
| `<NumberRow place="middle\|high\|low">` | two or three `<BigNumber at="row">` side by side, over a `tone="dim"` photo or a clip with `<div class="kit-shade"></div>` |
| `<QuoteSlide who="Ken Olsen, DEC, 1977">…</QuoteSlide>` | a quotation the speaker reads, on black |
| `<div class="kit-label" style="top: 22%">protons</div>` | the name of a thing in a scene, at the left edge |
| `<div class="kit-credit">…</div>` | the licence credits, tiny, top left of the last slide |
| `<SoundBed />` | in the talk's `global-bottom.vue`: a 55 Hz hum from the first key press or click, silent under clips with sound, full with a swell on ParticleHero slides and `data-scene` slides; slide frontmatter `bed: 0..1.2` overrides; `m` mutes; audience window only |
| `components/kit/sound.js` | `warm`, `setBed`, `swell`, `tick` (a detector click, for scenes), `muted` |
| `components/kit/asset.js` | `asset('/figures/x.jpg')`: a public path under the Pages base, for paths passed as props |

Setup in a talk: `styles/index.css` holds
`@import '../../../components/kit/kit.css';`, the headmatter sets
`transition: drift` (a crossfade with a slight push forward), and
`global-bottom.vue` holds `<template><SoundBed /></template>`.

The 3D scenes (each a framework-free core in components/scenes/, see its README; `<CloudChamberScene>`, `<MagneticTracksScene>`, `<SpectralXrayScene>`, `<TouchScene>`, `<WebScene>`, `<TriggerScene>`, `<DipoleScene>`, and `<TimepixScene>`: a Timepix chip recording an alpha, electrons, muons and gammas, with a click per hit; `<PetScene>`: annihilations in a PET ring, the image building from lines of response, a click per crystal hit; `<BraggScene>`: X-ray and proton dose in tissue side by side)
follow the same contract: full bleed, run only while their slide is active
in the audience or presenter window, a `fallback` photograph without WebGL,
no text in the scene.
