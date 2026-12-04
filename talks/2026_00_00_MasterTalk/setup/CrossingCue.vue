<script setup>
// <CrossingCue /> (MasterTalk Act 3, 4 Dec 2026; notes/storyboard-v2.md beat 3.3): on deck slide 13 the bunches,
// stopped short of each other at the end of slide 12, run in so that they cross on a downbeat of the act's bed, and the
// collision's thump (components/lhc-opening/sound.js, on the run's `cross`) lands with it. The slide holds the world and
// the camera (`rate: 0`, `cameraRate: 0`); on entry this picks the first downbeat the bars file marks heard at least
// `lead` s ahead (music.accent on the audio clock, never the world's), and at `runIn` s before it lets the world run at
// the rate that brings the bunches to the crossing at that downbeat, the camera's path with it. On the downbeat the
// world nearly stops (bullet time, 0.03), 3.5 s later it bursts (2.2), then runs at 1: the pilot's rate keys of 18 Oct,
// moved from the slide's clock onto the music's. The bed ducks a bar before the crossing and comes back after it.
// Opened directly (or back from a later slide) the run is set where slide 12 leaves it first. Without music sounding
// (no press yet, muted) the same happens on timers, `lead` s in. window.__mtCross keeps the downbeat and the music's
// clock at the crossing, for the walk.
// Built on setup/Crossing.vue's phase shift (27 Oct) and setup/DownbeatCue.vue's accent (B3).
import { onUnmounted } from 'vue'
import { onSlideLeave, useIsSlideActive, useNav, useSlideContext } from '@slidev/client'
import { whenEntered, music, musicClock } from 'slidev-addon-stage'
import { bus } from '../components/lhc-opening/bus.js'
import { setClock } from './clock.js'
import { loadBars, nextDownbeat } from './bars.js'
const props = defineProps({
  name: { type: String, default: 'crossing' },
  track: { type: String, default: 'wonder_act3' },
  bars: { type: String, default: 'audio/wonder_act3.bars.json' },
  runIn: { type: Number, default: 1.5 },     // wall s from the release to the crossing
  lead: { type: Number, default: 2.4 },      // at least this long from entry to the crossing
  left: { type: Number, default: 0.27 },     // world s from the bunches' stop (slide 12's end) to the crossing
  level: { type: Number, default: 0.3 },     // the bed's level on this slide
  duck: { type: Number, default: 0.16 },     // … a bar before the crossing
  maxWait: { type: Number, default: 6.6 },
})
const { $renderContext, $page } = useSlideContext()
const nav = useNav()
const page = () => $page?.value ?? $page
const live = () => $renderContext?.value === 'slide' && !nav.isPresenter?.value && !nav.isPrintMode?.value
const here = () => nav.currentSlideNo?.value === page()
const space = () => globalThis.__stage?.space
let cancels = [], timers = [], run = 0, offCross = null
function stop() { cancels.forEach((c) => c?.()); cancels = []; timers.forEach(clearTimeout); timers = []; offCross?.(); offCross = null; run++ }
function runUniforms() {
  const h = document.querySelector('.stage canvas')?.__space
  let u = null
  h?.scene?.traverse((o) => { const m = o.material?.uniforms; if (!u && m?.uStart && m?.uTc && m?.uVB) u = m })
  return u
}
// the run where slide 12 leaves it: started, its bunches `left` world-s short of the crossing
function ensureRun(id) {
  return new Promise((resolve) => {
    let pending = bus.state.get(props.name) === 1
    const off = bus.on('start', (e) => { if (e?.name === props.name) pending = true })
    if (!pending) bus.set(props.name, 1)
    const t0 = performance.now()
    const look = () => {
      if (id !== run) { off(); return resolve(null) }
      const u = pending && runUniforms()
      if (u) {
        off()
        const now = u.uTime.value
        if (!(u.uTc.value - now > 0.02 && u.uTc.value - now < 3.5)) {   // not a run waiting short of its crossing: set one
          u.uTc.value = now + props.left; u.uStart.value = Math.max(0, now - 3.05); u.uHide.value = -1
        }
        return resolve(u)
      }
      if (performance.now() - t0 > 20000) { off(); return resolve(null) }
      requestAnimationFrame(look)
    }
    look()
  })
}
const sched = (fn, ms) => timers.push(setTimeout(fn, Math.max(0, ms)))
function release(u, rec) {
  if (!here()) return
  const R = Math.max(0.02, u.uTc.value - u.uTime.value)
  const r = Math.min(1.4, R / props.runIn)
  // the ease of `over` (0.06 s, linear-ish from 0) loses about half of it in world time: start the run that much shorter
  u.uTc.value = u.uTime.value + r * (props.runIn - 0.03)
  rec.rate = r
  space()?.setRate?.(r, { over: 0.06, camera: 1 })
  setClock({ unit: 'ns', keys: [[0, -25], [props.runIn, 0], [props.runIn + 4.3, 0], [props.runIn + 7, 63]] })
}
function freeze() { if (here()) space()?.setRate?.(0.03, { over: 0.15, camera: 1 }) }
function burst() { if (here()) space()?.setRate?.(2.2, { over: 0.8, camera: 1 }) }
function settle() { if (here()) space()?.setRate?.(1, { over: 2.0, camera: 1 }) }
async function arm() {
  stop()
  const id = run
  const rec = { downbeat: null, crossAt: null, rate: null, mode: 'music' }
  globalThis.__mtCross = rec
  offCross = bus.on('cross', (e) => { if (e?.name === props.name && rec.crossAt == null) { rec.crossAt = musicClock(props.track); rec.crossWall = performance.now() } })
  const [u, g] = await Promise.all([ensureRun(id), loadBars(props.bars)])
  if (id !== run || !here() || !u) return
  const now = musicClock(props.track)
  const pick = now != null ? nextDownbeat(g, now + props.lead, { lead: 0, maxWait: props.maxWait }) : null
  if (!pick) {   // no music: the same on timers
    rec.mode = 'timers'
    const t = props.lead * 1000
    sched(() => release(u, rec), t - props.runIn * 1000); sched(freeze, t); sched(burst, t + 3500); sched(settle, t + 7000)
    return
  }
  const d = pick[0], bar = g.bar || 2.925
  rec.downbeat = d
  const at = (s, call) => cancels.push(music.accent(props.track, s, { call: () => {
    const c = musicClock(props.track)
    if (c == null || c < s - 0.5) { if (id === run) arm(); return }   // a held or restarted track: pick again
    call()
  } }))
  cancels.push(music.accent(props.track, d - bar, { level: props.duck }))
  at(d - props.runIn, () => release(u, rec))
  at(d, freeze)
  at(d + 3.5, burst)
  at(d + 7, settle)
  cancels.push(music.accent(props.track, d + 3.5, { level: props.level }))
}
whenEntered(useIsSlideActive(), () => { if (live()) arm() })
onSlideLeave(stop)
onUnmounted(stop)
</script>
<template><span class="crossing-cue" aria-hidden="true" /></template>
