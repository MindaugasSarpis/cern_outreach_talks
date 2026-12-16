// The talk's own pieces join the stage here, before it boots (a plain function: Slidev's
// defineAppSetup is the identity, and @slidev/types is not a dependency of the talk).
// Lifted 2026-12-07 from MasterTalk (same engine, v1.0.0-rc.7), each file with its provenance line:
//   setup/kgrains.js    Karjera's forms on the kit's step bus (pentaquark.js builds on it)
//   setup/pentaquark.js `kpentaquark` (MasterTalk's `pq5`; not on a slide since 8 Dec)
//   setup/BlackDip.vue  <BlackDip />, a fade through black for a change of place
import { registerBuilder } from 'slidev-addon-stage'
import { installKGrains } from './kgrains.js'
import { installPentaquark } from './pentaquark.js'
// the cover's pentaquark and the three pictures of its inside come from the library since 15 Dec (`pentaquark-colour`,
// `pentaquark-interior`); the talk's copies (setup/pentaquarkcc.js, setup/interiors.js) went with that
import BlackDip from './BlackDip.vue'
// Lifted from LDFK (slide 9, the owner: "the hex interactive one from ldfk"): the group's honeycomb
import HexTile from './HexTile.vue'
import HexTeam from './HexTeam.vue'
// lifted from LDFK: <AtClipEnd> (the last slide's "Thank you"). AUGUSTAS (slide 10) is the library's `augustas-flow`
// since 15 Dec; the talk's SVG schematic (setup/AugustasFlow.vue) went with that
import AtClipEnd from './AtClipEnd.vue'
// LPPM's own (14 Dec): <LoopTile> (slide 3's tiles, a muted loop over each still) and <SlowDrift> (slide 8's photos)
import LoopTile from './LoopTile.vue'
import SlowDrift from './SlowDrift.vue'
// LPPM's own (16 Dec): <RestWorld> (slide 3: the world rests under the page's own looping tiles, so the stage's
// frame-rate guard is not fed there)
import RestWorld from './RestWorld.vue'
// The globe (`globe`, since 15 Dec: was setup/globe.js, `collab-globe`), LHCb (`lhcb-shaded`), the module's end and its light
// (`lis-module`, `lis-module-pulse`) and the rings (`lhc-fcc-rings`) come from the library since 14 Dec (slidev-addon-visuals, an addon: it registers them itself); the talk's own
// copies (setup/idetector.js, setup/lispulse.js and their data) went with that.

// the honeycomb's portraits, fetched and decoded while the cover and the aftermovie play: decoded on arrival at
// slide 4 they added to its dropped frames (the owner, 8 Dec: "A hang when switching to slide 4")
import { members, openSlots, openFrom } from './team'
// the group's board live in the world (slide 7, the library's `hex-board`, 15 Dec): the same people as the DOM
// honeycomb, handed in from setup/team.ts, and the seven states of the slide's clicks, then the board parted for
// the camera's flight to slide 8's photographs. The addon registers the builder itself; this registers it again
// with the talk's people (the deck's setup runs after the addon's).
import { installVisuals } from 'slidev-addon-visuals'
const SPECTROSCOPY = ['mindaugas', 'adam', 'olegas', 'ruta', 'sarunas', 'anni', 'guste', 'dominykas', 'meda', 'neilas']
const DETECTORS = ['augustas', 'ramunas', 'margarita', 'eliza']
const DATA = ['mindaugas', 'olegas', 'adam', 'dominykas']
const board = {
  tiles: members, open: openSlots, openFrom, photos: 'team/',
  states: [{ year: 2024 }, { year: 2025 }, { year: 2026 }, { year: 2027 },
    { year: 2027, focus: SPECTROSCOPY }, { year: 2027, focus: DETECTORS }, { year: 2027, focus: DATA },
    { year: 2027, part: true }],
}
function warmPortraits() {
  if (typeof window === 'undefined') return
  const go = () => members.forEach((m, i) => { if (m.photo) setTimeout(() => { const im = new Image(); im.src = `${import.meta.env.BASE_URL}team/${m.photo}`; im.decode?.().catch(() => {}); (window.__lppmPortraits ||= []).push(im) }, 300 * i) })
  if (document.readyState === 'complete') setTimeout(go, 3000); else window.addEventListener('load', () => setTimeout(go, 3000), { once: true })
}

// LPPM's own (16 Dec): `lppm-pins` (setup/pins.js), where points of the world are on screen, for slide 11's names as words
// on the page (<VisualPin>) in the deck's own face
import { installPins } from './pins.js'
// LPPM's own (17 Dec): slide 10's words, <AugustasWords> (the library's <AugustasLabels> with the twelve parts' names, each
// lit with its part); `augustas-flow` registered again, wrapped, to send where those names stand and the parts' lights
import { installAugustasWords } from './augustasWords.js'
import AugustasWords from './AugustasWords.vue'

export default ({ app }) => {
  warmPortraits()
  installPins(registerBuilder)
  installKGrains(registerBuilder)
  installPentaquark(registerBuilder)
  installVisuals(registerBuilder, { only: ['hex-board'], options: { 'hex-board': { boards: { team: board } } } })
  installAugustasWords(registerBuilder)
  app.component('BlackDip', BlackDip)
  app.component('HexTile', HexTile)
  app.component('HexTeam', HexTeam)
  app.component('AtClipEnd', AtClipEnd)
  app.component('LoopTile', LoopTile)
  app.component('SlowDrift', SlowDrift)
  app.component('RestWorld', RestWorld)
  app.component('AugustasWords', AugustasWords)
}
