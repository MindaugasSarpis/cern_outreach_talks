<script setup>
import { ref, onMounted, onUnmounted, watch } from 'vue'
import { useNav, useSlideContext } from '@slidev/client'
import { music, musicClock } from 'slidev-addon-stage'
import { funnelSeq } from './funnel.js'
import { prepareCosmosMorph } from './cosmos.js'
import { checkAfterCover, currentSlide } from './afterCover.js'
import { swell, settle } from './sfx.js'
import { loadBars, heard, nextDownbeat } from './bars.js'

// <FunnelMorph>…number…</FunnelMorph> on Act 2's morph slide (notes/storyboard-v2.md, beat 2.2), 4 Dec 2026 (B3).
// Provenance: the driving part of this talk's setup/WebTakeover.vue (lines 296-325, Karjera's, 26 Oct: the
// `funnelSeq.at` it set from its own slide, the drivers count, the watch on the slide number that hides, plays
// or shows the funnel), without the picture's grains: the morph's source is the `cosmos` builder's grains
// (setup/cosmos.js), and the start is on the music's clock, not the step's.
//   - funnelSeq.at is set from this slide (the slide before it is the morph's source); no literal number.
//     The funnel shows on this slide and the next (`span` 2), hidden everywhere else.
//   - On the step here from the slide before, with the music sounding: the morph starts on the next downbeat
//     of `track` that the music marks (its bars file's `heard`) at least `lead` s ahead (if that is more than
//     `maxWait` s away, the next downbeat of the grid), through music.accent on the audio clock. The swell
//     rises under it; three bars later (`land`), as the mesh lands (funnel.js STEPS: 9.0 s, three bars of
//     80 bpm are 9.0015 s), the settle sounds and the slot (the number) appears.
//   - Any other arrival (a direct load, a jump, a step back from the next slide) finds the funnel whole and the
//     number shown. Without music (no press yet, muted, the presenter's window) the morph starts `noMusic` s in.
//   - The cosmos's targets are worked out under the Cassini slide (the one before this one since 7 Dec, when the
//     web's own slide merged into this one), where the world rests black under the clip, or on the way here if
//     that slide was skipped. Not under the web's flight two slides back: there it would stall the takeover.
//   - (7 Dec) Arriving from Cassini, this slide's <StageSoundtrack start> begins the music: arm() waits up to 2 s
//     for its clock before it counts the music as silent. The slide sets `max-wait` 12.5 and `no-music` 12, so
//     the morph waits for Starfire's first heard downbeat (file 12.0 s) while the web comes up and drifts.
//   - The camera (4 Dec, visual fixes): the slide's `cameraRate` stops the camera clock once it has flown to the
//     path's first key (2 s); the morph's start lets it go again (`window.__stage.space.setRate(1, { camera: 1 })`,
//     the engine's documented handle), so the path's later keys count from the morph's start and the camera swings
//     to the side while the grains fly, whatever the downbeat's wait. Every other arrival, and a run that does not
//     start (no downbeat found, the slide left), lets it go at once; a guard lets it go `maxWait` + 1 s in anyway.
// window.__mtMorph keeps what the last run measured (the downbeat, the music's clock at the call), window.__mtFunnel the
// funnel's controller: the walk reads both.
const props = defineProps({
  track: { type: String, default: 'starfire_act2' },
  bars: { type: String, default: 'audio/starfire_act2.bars.json' },
  lead: { type: Number, default: 0.3 },
  land: { type: Number, default: 3 },        // bars from the start to the mesh landing
  maxWait: { type: Number, default: 6.6 },
  swellLevel: { type: Number, default: 0.6 },
  settleLevel: { type: Number, default: 0.4 },
  noMusic: { type: Number, default: 0.6 },
  span: { type: Number, default: 2 },        // slides from this one on that show the funnel (the dive's take: 3)
})
const { $renderContext, $page } = useSlideContext()
const nav = useNav()
const page = () => $page?.value ?? $page
const print = () => !!nav.isPrintMode?.value
const live = () => $renderContext?.value === 'slide' && !nav.isPresenter?.value && !print()
const here = () => nav.currentSlideNo?.value === page()
const landed = ref(print())

let cancels = [], timers = [], runId = 0
function stop() { for (const c of cancels) c?.(); cancels = []; for (const t of timers) clearTimeout(t); timers = []; runId++ }
// the camera clock, held by the slide's cameraRate at the path's first key, runs again (on this slide only; a
// later slide sets its own rates). After the engine's own slide opening has set the slide's rates (ms).
let releaseTimer = 0
function release(ms = 0) {
  clearTimeout(releaseTimer)
  const go = () => { if (here()) globalThis.__stage?.space?.setRate?.(1, { over: 0.4, camera: 1 }) }
  if (ms > 0) releaseTimer = setTimeout(go, ms); else go()
}
const prepare = () => { try { return prepareCosmosMorph() } catch (e) { console.warn('FunnelMorph:', e); return false } }

function start(rec) {
  if (!here()) return
  rec.calledAt = musicClock(props.track); rec.started = performance.now()
  release()
  prepare()
  funnelSeq.play()
  swell(props.swellLevel, 5.4, 3.6)
}
function finish(rec) {
  if (!here()) return
  rec.landedAt = musicClock(props.track)
  settle(props.settleLevel)
  landed.value = true
}

async function arm() {
  stop()
  const id = runId
  landed.value = false
  funnelSeq.hide()
  prepare()
  release((props.maxWait + 1) * 1000 + 2000)   // the guard: never a camera held for good
  const g = await loadBars(props.bars)
  if (id !== runId || !here()) return
  // (7 Dec) the music may start with this slide (from Cassini nothing plays): wait for its clock, up to 2 s
  let now = musicClock(props.track), waited = 0
  while (now == null && waited < 2000) {
    await new Promise((r) => setTimeout(r, 100)); waited += 100
    if (id !== runId || !here()) return
    now = musicClock(props.track)
  }
  const rec = { now, downbeat: null, heard: null, calledAt: null, landedAt: null, music: now != null }
  globalThis.__mtMorph = rec
  if (now == null) {   // no music sounding: on the world's time, as near as a timer gets
    const nm = Math.max(0, props.noMusic * 1000 - waited)
    timers.push(setTimeout(() => start(rec), nm))
    timers.push(setTimeout(() => finish(rec), nm + props.land * (g.bar || 3.0005) * 1000))
    return
  }
  const db = g.downbeats || []
  const pick = nextDownbeat(g, now, { lead: props.lead, maxWait: props.maxWait })
  if (!pick) { release(); return }
  const [d, i] = pick
  const dl = db[i + props.land] ?? d + props.land * (g.bar || 3.0005)
  rec.downbeat = d; rec.heard = heard(g, d); rec.land = dl
  // each call checks the music really stands there: rc.5 fires a call at once when its track stops (WebCues.vue)
  cancels.push(music.accent(props.track, d, { call: () => {
    const c = musicClock(props.track)
    if (c == null || c < d - 0.5) { if (id === runId) arm(); return }
    start(rec)
  } }))
  cancels.push(music.accent(props.track, dl, { call: () => {
    const c = musicClock(props.track)
    if (c == null || c < dl - 0.5) return
    finish(rec)
  } }))
}

// what this slide and the two after the source slide do, by the slide on screen
let last = null, early = 0
function route(n) {
  const prev = last; last = n
  const p = page()
  funnelSeq.at = p - 1
  funnelSeq.span = props.span
  checkAfterCover(n)
  if (n === p - 1) { clearTimeout(early); early = setTimeout(prepare, 1200) }   // under Cassini: the world rests black (7 Dec: not p - 2, the web's flight)
  if (!live() && funnelSeq.drivers) return
  if (n !== p) stop()
  if (n < p || n > p + props.span - 1) { funnelSeq.hide(); landed.value = false; return }
  if (n === p) {
    if (live() && prev === p - 1) { arm(); return }
    release(300)
    funnelSeq.show(); landed.value = true; return
  }
  if (funnelSeq.mode !== 'playing') funnelSeq.show()   // the next slide: whole (a morph still under way finishes)
}

let driving = false
globalThis.__mtFunnel = funnelSeq
onMounted(() => {
  if (print()) return
  if (live()) { funnelSeq.drivers++; driving = true }
  route(nav.currentSlideNo?.value ?? currentSlide())
})
watch(() => nav.currentSlideNo?.value, (n) => { if (!print() && n != null && n !== last) route(n) })
onUnmounted(() => { stop(); clearTimeout(early); clearTimeout(releaseTimer); if (driving) funnelSeq.drivers-- })
</script>

<template><div class="funnel-morph"><template v-if="landed"><slot /></template></div></template>
