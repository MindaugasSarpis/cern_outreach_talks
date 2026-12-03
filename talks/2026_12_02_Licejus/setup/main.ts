// The talk's own pieces join the stage here, before it boots. A form of the
// talk's own: `import { registerBuilder } from 'slidev-addon-stage'`, then
// registerBuilder(type, build, { fields: ['pos', ...] }); `pnpm talk check`
// finds the type and validates the deck with it. A component:
// app.component('Name', Component). (A plain function: Slidev's
// defineAppSetup is the identity, and @slidev/types is not a dependency of
// the talk.)
//
// What the deck draws live: the cover (coverCollision.js, pentaquark.js), the quark recipes and the Dalitz plot
// (their own three.js scenes), the world's stations. What it plays as clips: the data slide, the globe and the
// finale, recorded from takes.md (takes/README.md); their code is setup/takes/, loaded only in a takes build.
// globe.js, CollabGlobe.vue, view.js and afterCover.js's `places` latch came from Innoday (27 Oct); CloseStill.vue
// too (26 Oct); grains.js, pentaquark.js and the cover from Užsikrauk karjerai (10 Nov).
import { registerBuilder, soundLevel, onSoundLevel, music } from 'slidev-addon-stage'
import CloseStill from './CloseStill.vue'
import AtClipEnd from './AtClipEnd.vue'
import QuarkRecipes from './QuarkRecipes.vue'
import Dalitz3D from './Dalitz3D.vue'
import CollabGlobe from './CollabGlobe.vue'
import { installGlobe } from './globe.js'
import { armAfterCover } from './afterCover.js'
import CoverCollision from './CoverCollision.vue'
import { installCoverCollision } from './coverCollision.js'
import { installPentaquark } from './pentaquark.js'
import { installLook } from './look.js'
import { installInteriors } from './interiors.js'
import QcdStorm from './QcdStorm.vue'
import ClipLoop from './ClipLoop.vue'
import ClipSteps from './ClipSteps.vue'
import ZoomOn from './ZoomOn.vue'
import EndDrift from './EndDrift.vue'
import AtLoopRest from './AtLoopRest.vue'
import PanCanvas from './PanCanvas.vue'
import BehindFlags from './BehindFlags.vue'

// 12 Nov: the music now runs across slides at different levels, and a press that comes while a fade is still
// running made the toolkit's cancelAndHoldAtTime throw in Chromium ("setValueCurveAtTime … overlaps"; v0.11.0,
// stage/soundtrack.js `release`): an uncaught error, the level left where it was. Here the call falls back to
// what it means: the schedule cancelled, the present value held. For the toolkit: the same catch in `release`.
function holdOnOverlap() {
  const P = globalThis.AudioParam?.prototype
  if (!P?.cancelAndHoldAtTime || P.__tokyoHold) return
  const hold = P.cancelAndHoldAtTime
  P.__tokyoHold = true
  P.cancelAndHoldAtTime = function (t) {
    try { return hold.call(this, t) } catch { const v = this.value; try { this.cancelScheduledValues(0); this.setValueAtTime(v, t) } catch { /* no device */ } return this }
  }
}

// 2 Dec (the owner, after the talk at Vilnius Lyceum: "the entire soundtrack didn't work just the way effect", "From zip using
// hdmi, from mac", "Can we somehow avoid this behavior on mac?"): the clips sounded, the music did not. The clips are <video>
// elements, which play to whatever output the Mac uses now; the music went through Web Audio (createMediaElementSource), whose
// context keeps the output it opened on (the MacBook's speakers, when the HDMI came after the page) and, in Safari, starts only
// when resumed inside a key or pointer handler. So:
// - the music plays as a plain <audio> element: createMediaElementSource refuses an <audio> element, and the toolkit falls back
//   to the element's volume, stepped for its fades (stage/soundtrack.js: "no Web Audio: the element's volume"); <video> is left
//   alone, so the clips' path is unchanged;
// - every AudioContext (the stage's synthesized sounds: the cover's collision, the heartbeats) is resumed inside each key and
//   pointer press, and on a change of the Mac's outputs it is moved to the new default output (setSinkId, where the browser has it).
function musicFollowsTheOutput() {
  const w = globalThis as any
  const AC = w.AudioContext || w.webkitAudioContext
  if (!AC || AC.__licejus) return
  const make = AC.prototype.createMediaElementSource
  AC.prototype.createMediaElementSource = function (el: any) {
    if (el && el.tagName === 'AUDIO') throw new DOMException('music plays on its own element (Licėjus, 2 Dec)', 'NotSupportedError')
    return make.call(this, el)
  }
  const live = new Set<any>()
  const Wrapped: any = function (...a: any[]) { const c = new AC(...a); live.add(c); return c }
  Wrapped.prototype = AC.prototype
  Object.setPrototypeOf(Wrapped, AC)
  Wrapped.__licejus = true
  w.AudioContext = Wrapped
  if (w.webkitAudioContext) w.webkitAudioContext = Wrapped
  const kick = () => { for (const c of live) if (c.state !== 'running' && c.state !== 'closed') { try { c.resume() } catch { /* gone */ } } }
  for (const ev of ['keydown', 'pointerdown', 'touchend']) w.addEventListener?.(ev, kick, true)
  w.navigator?.mediaDevices?.addEventListener?.('devicechange', () => {
    for (const c of live) { if (typeof c.setSinkId === 'function') c.setSinkId('').catch(() => {}); kick() }
  })
}
musicFollowsTheOutput()

// 2 Dec (the owner: "Or have some control over it", "+- also didn't work", "Even for effects"): one master control in every
// window. Every slide here gives `+` / `-` to the music (`keys`), so the clips never heard them; the music's level changed, but
// the music was not reaching the HDMI. Now:
// - `+` (or `=`) / `-`: the toolkit's level (0 to 2×, in tenths) for the music, and the same factor on every clip's volume
//   (a <video>'s volume is what its player asks for times the factor, at most 1);
// - `0`: silence everything, and again to bring it back;
// - a small badge, bottom right, in the window being presented too (the toolkit shows its own only in the presenter's).
function masterSound() {
  const w = globalThis as any
  const M = w.HTMLMediaElement?.prototype
  if (!M || M.__licejusVol) return
  M.__licejusVol = true
  const d = Object.getOwnPropertyDescriptor(M, 'volume')!
  let muted = false
  const factor = (el: any) => (muted ? 0 : (el.tagName === 'VIDEO' ? soundLevel() : 1))
  Object.defineProperty(M, 'volume', {
    configurable: true,
    get() { return this.__base ?? d.get!.call(this) },
    set(v: number) { this.__base = v; d.set!.call(this, Math.max(0, Math.min(1, v * factor(this)))) },
  })
  const reapply = () => {
    for (const el of w.document.querySelectorAll('video')) el.volume = el.__base ?? d.get!.call(el)
    for (const t of music.tracks?.() || []) { const e = t.e; if (e) e.volume = e.__base ?? d.get!.call(e) }
  }
  onSoundLevel(() => reapply())
  let badge: any = null, timer = 0
  const show = (text: string) => {
    if (!badge) {
      badge = w.document.createElement('div')
      Object.assign(badge.style, { position: 'fixed', right: '16px', bottom: '16px', zIndex: 2147483000, padding: '6px 12px', borderRadius: '6px',
        font: '600 15px/1.2 system-ui, sans-serif', color: '#fff', background: 'rgba(0,0,0,0.72)', transition: 'opacity 0.3s', opacity: '0', pointerEvents: 'none' })
      w.document.body.appendChild(badge)
    }
    badge.textContent = text; badge.style.opacity = '1'
    clearTimeout(timer); timer = setTimeout(() => { badge.style.opacity = '0' }, 1400)
  }
  w.addEventListener('keydown', (e: any) => {
    if (e.metaKey || e.ctrlKey || e.altKey) return
    const t = e.target
    if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.isContentEditable)) return
    if (e.key === '0') { muted = !muted; reapply(); show(muted ? 'Garsas išjungtas' : `Garsas ${Math.round(soundLevel() * 100)} %`); return }
    if (['+', '=', '-', '_'].includes(e.key)) setTimeout(() => { reapply(); show(muted ? 'Garsas išjungtas' : `Garsas ${Math.round(soundLevel() * 100)} %`) }, 30)
  }, true)   // capture: the toolkit's music keys stop the press before a bubbling listener sees it
}
masterSound()

export default async ({ app, router }) => {
  holdOnOverlap()
  armAfterCover(router)                     // the globe's data loads once the cover is behind
  installLook()                             // the ground's glows lowered, the nearest dust capped (look.js)
  installCoverCollision(registerBuilder)    // `cover-collision`: the cover's slow, silent CMS loop
  installInteriors(registerBuilder)         // `interior`: slide 14's molecule, compact particle and hadroquarkonium, moving
  installPentaquark(registerBuilder)        // `pentaquark-cc`: the cover's particle, u u d c c̄ in colour charge
  app.component('CoverCollision', CoverCollision)
  installGlobe(registerBuilder)             // `collab-globe`: the globe of grains, Vilnius and Nagoya joined
  app.component('CollabGlobe', CollabGlobe) // the globe forming on its slide (the globe take; the deck plays its clip)
  app.component('QuarkRecipes', QuarkRecipes) // the six quarks and their recipes, in 3D
  app.component('Dalitz3D', Dalitz3D)         // the 2019 Dalitz plot built up in 3D
  app.component('AtClipEnd', AtClipEnd)     // what it wraps comes in as the slide's clip ends
  app.component('QcdStorm', QcdStorm)         // QCD's equations and diagrams floating at different depths (slide 6)
  app.component('ClipSteps', ClipSteps)       // a recorded scene in steps, one press a step (the road)
  app.component('ClipLoop', ClipLoop)         // a looping clip that takes over as the slide's clip ends (the finale)
  app.component('BehindFlags', BehindFlags)   // Lithuania's and Japan's flags behind the finale's pentaquark
  app.component('ZoomOn', ZoomOn)             // after the slide's clip ends, its picture goes on in towards a point (the globe)
  app.component('PanCanvas', PanCanvas)       // a photograph pushing in and drifting, on a canvas (the group photo)
  app.component('EndDrift', EndDrift)         // after a clip ends, the picture and its labels drift together (the data slide)
  app.component('AtLoopRest', AtLoopRest)     // shown while a loop stands on the view its content was drawn for (the globe's names)
  app.component('CloseStill', CloseStill)   // the finale's last frame on the credits page, the world resting
  // the takes' detector, collision and histogram: only in a takes build (takes/build.sh sets VITE_TAKES)
  if (import.meta.env.VITE_TAKES) (await import('./takes/index.js')).installTakes({ app, registerBuilder })
}
