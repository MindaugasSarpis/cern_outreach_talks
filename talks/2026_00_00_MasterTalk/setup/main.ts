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
// v0.11): the opening's cosmic web as a picture that breaks into grains (<WebTakeover>,
// takeover.js), the funnel those grains make (funnel.js; here shown on its own slide only),
// the latch that keeps the funnel's CMB decode off the cover (afterCover.js), <AfterFlight>,
// and Innoday's music player with Starfire's bed (<Soundtrack>, `+` / `-` from soundLevel.js).
import { installFunnel, funnelSeq } from './funnel.js'
import { armAfterCover } from './afterCover.js'
import WebTakeover from './WebTakeover.vue'
import AfterFlight from './AfterFlight.vue'
import Soundtrack from './Soundtrack.vue'
import { installSoundKeys } from './soundLevel.js'
import { trackSlides } from './slideNav.js'
// Karjera's forms on the kit's step bus (setup/kgrains.js: `khistogram`, `path`, `map`, …),
// and <FillClock>, the days or years of data on a plot as its grains land
import { installKGrains } from './kgrains.js'
import FillClock from './FillClock.vue'
// OpenData's piles of terabytes as Karjera last had them (setup/piles.js: `floor`, `lineup`) and <Count>
import { installPiles } from './piles.js'
import Count from './Count.vue'
// the inventions under spine A: a strand from the part that forced each one to its picture (setup/offshoot.js)
import { installOffshoot } from './offshoot.js'
// Karjera's colour-charge particles: `triplet` (here also a meson, count 2) and its cover's `kpentaquark`
import { installTriplet } from './triplet.js'
import { installPentaquark } from './pentaquark.js'
// The talk's one collision: a real 2012 LHCb crossing from the DIMUON stream
// (CERN Open Data record 28040, CC0; run 124143, event 39463039) holding an
// anti-Λb⁰ → J/ψ p̄ K⁺ candidate, m(J/ψ p̄) = 4437.5 MeV. Provenance and the
// candidate's tracks: setup/data/candidate-lb.json; extraction in
// ~/talks/.cache/opendata/mastertalk-event/.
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
  // Parked until Act 2 is built (3 Dec): its funnel slides are hidden, so the funnel shows on no slide
  // and its CMB disk is never warmed (the latch unarmed; it fired on Act 1's Sun clip). Un-parking
  // for Act 2 means re-deriving two slide numbers from Act 2's deck slide: `funnelSeq.at` (the
  // takeover's slide, default 3, setup/funnel.js) and the slide number in afterCover.js (the CMB
  // decode waits for slide 4, default), then calling armAfterCover(router). Restoring only the old
  // lines would fire the CMB decode and show the funnel inside Act 1.
  funnelSeq.at = Number.MAX_SAFE_INTEGER
  trackSlides(router)   // the slide the deck came from (<Crossing :lead>)
  installGrains(registerBuilder)
  installKGrains(registerBuilder)   // Karjera's forms (setup/kgrains.js)
  installPiles(registerBuilder)   // the piles of data (setup/piles.js)
  installTriplet(registerBuilder)
  installPentaquark(registerBuilder)
  installOffshoot(registerBuilder)   // the inventions' strands (setup/offshoot.js)
  installFunnel(registerBuilder)   // the Universe's history in grains (setup/funnel.js)
  installOpening({ app, registerBuilder, event: EVENT_LB })
  installRoute(registerBuilder)   // the data's route, the grid, the dot (setup/route.js)
  setLhcbTracks(trajectories(EVENT_LB).tracks.map((t) => t.pts))   // the detector's hits: the grains our tracks pass through
  app.component('Clock', Clock)
  app.component('AtClip', AtClip)
  app.component('Crossing', Crossing)
  app.component('WebTakeover', WebTakeover)
  app.component('AfterFlight', AfterFlight)
  app.component('Soundtrack', Soundtrack)
  app.component('FillClock', FillClock)
  app.component('Count', Count)
  installSoundKeys()
}
