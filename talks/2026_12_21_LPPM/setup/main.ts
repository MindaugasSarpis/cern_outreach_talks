// The talk's own pieces join the stage here, before it boots (a plain function: Slidev's
// defineAppSetup is the identity, and @slidev/types is not a dependency of the talk).
// Lifted 2026-12-07 from MasterTalk (same engine, v1.0.0-rc.7), each file with its provenance line:
//   setup/kgrains.js    Karjera's forms on the kit's step bus (pentaquark.js builds on it)
//   setup/pentaquark.js `kpentaquark`, the cover's pentaquark (MasterTalk's `pq5`)
//   setup/globe.js      `collab-globe`, the globe of LHCb's institutes, Vilnius last (Innoday's builder)
//   setup/view.js       the globe's point-size helpers
//   setup/BlackDip.vue  <BlackDip />, a fade through black for a change of place
import { registerBuilder } from 'slidev-addon-stage'
import { installKGrains } from './kgrains.js'
import { installPentaquark } from './pentaquark.js'
// the cover's pentaquark (8 Dec): Tokyo's detailed colour-charge one, MasterTalk's copy on the kit's bus
import { installPentaquark as installPentaquarkCC } from './pentaquarkcc.js'
// the three pictures of a pentaquark's inside (Tokyo's, MasterTalk's copy): the results slide
import { installInteriors } from './interiors.js'
import { installGlobe } from './globe.js'
import BlackDip from './BlackDip.vue'
// Lifted from LDFK (slide 9, the owner: "the hex interactive one from ldfk"): the group's honeycomb
import HexTile from './HexTile.vue'
import HexTeam from './HexTeam.vue'
// LPPM's own: the AUGUSTAS schematic (slide 6); lifted from LDFK: <AtClipEnd> (slide 12's "Thank you")
import AugustasFlow from './AugustasFlow.vue'
import AtClipEnd from './AtClipEnd.vue'
// LPPM's own (14 Dec): <LoopTile> (slide 3's tiles, a muted loop over each still) and <SlowDrift> (slide 8's photos)
import LoopTile from './LoopTile.vue'
import SlowDrift from './SlowDrift.vue'
// LHCb (`lhcb-shaded`), the module's end and its light (`lis-module`, `lis-module-pulse`) and the rings (`lhc-fcc-rings`)
// come from the library since 14 Dec (slidev-addon-visuals, an addon: it registers them itself); the talk's own
// copies (setup/idetector.js, setup/lispulse.js and their data) went with that.

// the honeycomb's portraits, fetched and decoded while the cover and the aftermovie play: decoded on arrival at
// slide 4 they added to its dropped frames (the owner, 8 Dec: "A hang when switching to slide 4")
import { members } from './team'
function warmPortraits() {
  if (typeof window === 'undefined') return
  const go = () => members.forEach((m, i) => { if (m.photo) setTimeout(() => { const im = new Image(); im.src = `${import.meta.env.BASE_URL}team/${m.photo}`; im.decode?.().catch(() => {}); (window.__lppmPortraits ||= []).push(im) }, 300 * i) })
  if (document.readyState === 'complete') setTimeout(go, 3000); else window.addEventListener('load', () => setTimeout(go, 3000), { once: true })
}

export default ({ app }) => {
  warmPortraits()
  installKGrains(registerBuilder)
  installPentaquark(registerBuilder)
  installPentaquarkCC(registerBuilder)
  installInteriors(registerBuilder)
  installGlobe(registerBuilder)
  app.component('BlackDip', BlackDip)
  app.component('HexTile', HexTile)
  app.component('HexTeam', HexTeam)
  app.component('AugustasFlow', AugustasFlow)
  app.component('AtClipEnd', AtClipEnd)
  app.component('LoopTile', LoopTile)
  app.component('SlowDrift', SlowDrift)
}
