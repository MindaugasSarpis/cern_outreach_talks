// Talk-owned components. `components/` is the symlink to the shared kit, so this
// talk's own pieces are registered here instead of being auto-imported.
// Slidev loads KaTeX's stylesheet only for Markdown maths; <Tex> needs it too
import 'katex/dist/katex.min.css'
// the theme's typeface from the build, not from Google Fonts at run time (headmatter `fonts.provider: none`)
import '@fontsource/pt-serif/400.css'
import '@fontsource/pt-serif/700.css'
import '@fontsource/pt-serif/400-italic.css'
import '@fontsource/pt-serif/700-italic.css'
import { registerBuilder } from 'slidev-addon-stage'
import { installInteriors } from './interiors.js'
import HexTile from './HexTile.vue'
import HexTeam from './HexTeam.vue'
import Tex from './Tex.vue'
import AtClipEnd from './AtClipEnd.vue'
import Dalitz3D from './Dalitz3D.vue'
import DecayTree from './DecayTree.vue'
import AugustasDiagram from './AugustasDiagram.vue'

export default ({ app }: { app: import('vue').App }) => {
  installInteriors(registerBuilder)   // `interior`: the three pictures of the pentaquark (molecule, compact, hadroquarkonium), station `hero`
  app.component('HexTile', HexTile)
  app.component('HexTeam', HexTeam)
  app.component('Tex', Tex)
  app.component('Dalitz3D', Dalitz3D)              // the 2019 J/ψ p Dalitz plot in 3D (the Tokyo/Licėjus talks')
  app.component('DecayTree', DecayTree)            // the two open-charm channels as decay trees
  app.component('AugustasDiagram', AugustasDiagram) // the AUGUSTAS architecture in the deck's style
  app.component('AtClipEnd', AtClipEnd)   // the Licejus talk's: what it wraps comes in as the slide's clip ends (the 2027 finale)
}
