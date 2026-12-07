import { registerBuilder } from 'slidev-addon-stage'
import { setLhcbTracks } from 'slidev-addon-stage/plugins/lhcb'
import { installGrains } from './grains.js'
import { installRoute } from './route.js'
import { installOpening } from '../components/lhc-opening/index.js'
import { trajectories } from '../components/lhc-opening/event.js'
import Clock from './Clock.vue'
// Act 1 (3 Dec): a number shown when the slide's clip reaches its time code (<AtClip :at>)
import AtClip from './AtClip.vue'
import Crossing from './Crossing.vue'
// Inherited 26 Oct from Užsikrauk karjerai, the newest copies (the toolkit takes them over in
// v0.11): the funnel those grains make (funnel.js; here shown on its own slide only),
// the latch that keeps the funnel's CMB decode off the cover (afterCover.js) and <AfterFlight>.
import { installFunnel, funnelSeq } from './funnel.js'
import { armAfterCover } from './afterCover.js'
import AfterFlight from './AfterFlight.vue'
import { trackSlides } from './slideNav.js'
// Act 1 rebuilt as one flow (4 Dec, notes/storyboard-v2.md): the cosmic web round the zoom's last
// frame as a world object (setup/cosmos.js, `cosmos`, station `web`), the web slide's cues (the swell
// as the still breaks, the flare on the music's climax: setup/WebCues.vue) and the talk's sound
// effects on the stage's output (setup/sfx.js). The music is the engine's <StageSoundtrack>, and the
// engine's master control owns `+` `-` `0`: <WebTakeover>, Soundtrack.vue and soundLevel.js stay in
// git unregistered (storyboard decision 12; the Licėjus failure "+- also didn't work").
import { installCosmos } from './cosmos.js'
import WebCues from './WebCues.vue'
// Act 2's morph (B3, 4 Dec): the web's grains into the funnel on Starfire's downbeat (setup/FunnelMorph.vue)
import FunnelMorph from './FunnelMorph.vue'
// slide 9's cue: the proton's triplet and its chord on a downbeat after the takeover (setup/DownbeatCue.vue)
import DownbeatCue from './DownbeatCue.vue'
// Act 3 (4 Dec): the crossing on the bed's downbeat (setup/CrossingCue.vue) and the globe of LHCb's institutes
// (setup/globe.js, Innoday's `collab-globe`, steps on the kit's bus)
import CrossingCue from './CrossingCue.vue'
import { installGlobe } from './globe.js'
// Karjera's forms on the kit's step bus (setup/kgrains.js: `khistogram`, `path`, `map`, …),
// and <FillClock>, the days or years of data on a plot as its grains land
import { installKGrains } from './kgrains.js'
import FillClock from './FillClock.vue'
// OpenData's piles of terabytes as Karjera last had them (setup/piles.js: `floor`, `lineup`) and <Count>
import { installPiles } from './piles.js'
import Count from './Count.vue'
// the inventions under spine A: a strand from the part that forced each one to its picture (setup/offshoot.js)
import { installOffshoot, installRing } from './offshoot.js'
// Karjera's colour-charge particles: `triplet` (here also a meson, count 2) and its cover's `kpentaquark`
import { installTriplet } from './triplet.js'
import { installPentaquark } from './pentaquark.js'
// The talk's one collision: a real 2012 LHCb crossing from the DIMUON stream
// (CERN Open Data record 28040, CC0; run 124143, event 39463039) holding an
// anti-Λb⁰ → J/ψ p̄ K⁺ candidate, m(J/ψ p̄) = 4437.5 MeV. Provenance and the
// candidate's tracks: setup/data/candidate-lb.json; extraction in
// ~/talks/.cache/opendata/mastertalk-event/.
// Act 4 (4 Dec 2026): Tokyo's pieces, copied with a provenance header each (CLAUDE.md, "Talk-owned code"): the colour-charge
// pentaquark `pentaquark-cc` and the three interiors (`interior`, with a step), the Dalitz plot in 3D, the data take's loop,
// drift and end labels; and the talk's cues on the act's bed: the clip's hit on a downbeat (<ClipCue>), the heartbeats
// (<HeartCue>), the grains' landing ticks (<FillTicks>)
import { installPentaquark as installPentaquarkCC } from './pentaquarkcc.js'
import { installInteriors } from './interiors.js'
// import Dalitz3D from './Dalitz3D.vue'   // (7 Dec) the Dalitz plot's slide cut (decision 87); the file stays in git, unregistered
import ClipLoop from './ClipLoop.vue'
import EndDrift from './EndDrift.vue'
import AtClipEnd from './AtClipEnd.vue'
import ClipCue from './ClipCue.vue'
import HeartCue from './HeartCue.vue'
import BlackDip from './BlackDip.vue'   // a fade through black for a change of place inside the world (Act 5, the Close)
import Drone from './Drone.vue'   // Act 5's held drone (Innoday's, on ctx.audio(): setup/sfx.js)
import FillTicks from './FillTicks.vue'
import ClickPose from './ClickPose.vue'   // (7 Dec) a camera move on a click (the merged trigger slide)
import StepLater from './StepLater.vue'   // (7 Dec, the visual review) steps set some world-seconds after entry (slide 17's grid)
import { installNameLabel } from './namelabel.js'   // (7 Dec, the visual review) the kit's `label` with a dark shadow and a step
import EVENT_LB from './data/event-lb.json'

// The MasterTalk's pieces, registered before the stage boots: the histogram
// (the 2019 peak the talk opens and closes on, setup/grains.js), the shared
// LHC opening's collision drawing (components/lhc-opening/) with the talk's
// own Λb⁰ event, the kit's detector (plugins: [lhcb]) lit along the event's
// tracks, the kit's <StageSteps> for the forms' steps, <Clock>
// for the running time since the crossing, and <Crossing>, which starts and
// stops the collision without the opening's Lithuanian captions.
// (A plain function: Slidev's defineAppSetup is the identity, and
// @slidev/types is not a dependency of the talk.)
export default ({ app, router }) => {
  // Act 2 (B3, 4 Dec): no slide number here. <FunnelMorph> sets `funnelSeq.at` from its own slide (null
  // until it mounts: the funnel on no slide), and the CMB decode's latch waits for the Cassini clip (the world
  // black under it), read from funnelSeq at run time. (7 Dec: the web's own slide merged into the morph's, so
  // Cassini is `funnelSeq.at` itself, the slide before the morph's; `at - 1` would be the web's takeover.)
  armAfterCover(router, () => funnelSeq.at)
  trackSlides(router)   // the slide the deck came from (<Crossing :lead>)
  installGrains(registerBuilder)
  installKGrains(registerBuilder)   // Karjera's forms (setup/kgrains.js)
  installPiles(registerBuilder)   // the piles of data (setup/piles.js)
  installTriplet(registerBuilder)
  installPentaquark(registerBuilder)
  installOffshoot(registerBuilder)   // the inventions' strands (setup/offshoot.js)
  installRing(registerBuilder)   // `ring-grains`, Act 5's LHC (setup/offshoot.js)
  installPentaquarkCC(registerBuilder)   // `pentaquark-cc`, Act 4's close-up (setup/pentaquarkcc.js, Tokyo's)
  installInteriors(registerBuilder)   // `interior`, Act 4's three pictures (setup/interiors.js, Tokyo's)
  installFunnel(registerBuilder)   // the Universe's history in grains (setup/funnel.js)
  installCosmos(registerBuilder)   // the web round the zoom's last frame (setup/cosmos.js)
  installGlobe(registerBuilder)   // `collab-globe`, Act 3's globe of institutes (setup/globe.js)
  installOpening({ app, registerBuilder, event: EVENT_LB })
  installRoute(registerBuilder)   // the data's route, the grid, the dot (setup/route.js)
  installNameLabel(registerBuilder)   // `label` with `shadow` / `name` (setup/namelabel.js); without them the kit's own
  // the detector's hits: the grains our tracks pass through (the kit's lhcb plugin, `plugins: [lhcb]`; Act 3's `opening` station)
  setLhcbTracks(trajectories(EVENT_LB).tracks.map((t) => t.pts))
  app.component('Clock', Clock)
  app.component('AtClip', AtClip)
  app.component('Crossing', Crossing)
  app.component('AfterFlight', AfterFlight)
  app.component('FillClock', FillClock)
  app.component('Count', Count)
  app.component('WebCues', WebCues)
  app.component('FunnelMorph', FunnelMorph)
  app.component('DownbeatCue', DownbeatCue)
  app.component('CrossingCue', CrossingCue)
  app.component('ClipLoop', ClipLoop)
  app.component('EndDrift', EndDrift)
  app.component('AtClipEnd', AtClipEnd)
  app.component('ClipCue', ClipCue)
  app.component('HeartCue', HeartCue)
  app.component('Drone', Drone)
  app.component('BlackDip', BlackDip)
  app.component('FillTicks', FillTicks)
  app.component('ClickPose', ClickPose)
  app.component('StepLater', StepLater)
}
