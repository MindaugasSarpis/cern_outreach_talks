<script setup>
// <ClipCue :hit="10.65" /> (MasterTalk Act 4, 4 Dec 2026; notes/storyboard-v2.md beat 4.8): the slide's clip, whose own
// sound has a low hit `hit` s in (data2019e.mp4: the crossing), starts so that the hit lands on a downbeat of the act's bed.
// The clip waits on its first frame (`<VideoPlayer … :autoplay="false">`); on entry this picks the first downbeat the bars
// file marks heard at least `hit` + `lead` s ahead (else the grid's next, past `maxWait`) and plays the clip at that
// downbeat minus `hit` (music.accent on the audio clock, never the world's). Without music sounding (no press yet, muted)
// the clip plays `lead` s in. window.__mtClip keeps the downbeat, the music's clock at play() and the clip's offset, for
// the walk (`offset`: music minus clip time at the start, so the hit is at offset + hit before the rate's nudge). Built on setup/CrossingCue.vue's pattern (Act 3).
import { onUnmounted, ref } from 'vue'
import { onSlideLeave, useIsSlideActive, useNav, useSlideContext } from '@slidev/client'
import { whenEntered, music, musicClock } from 'slidev-addon-stage'
import { loadBars, nextDownbeat } from './bars.js'
const props = defineProps({
  hit: { type: Number, default: 10.65 },     // s into the clip
  track: { type: String, default: 'starfire_bed_b' },
  bars: { type: String, default: 'audio/starfire_bed_b.bars.json' },
  lead: { type: Number, default: 0.6 },      // at least this long from entry to the clip's start
  maxWait: { type: Number, default: 6.6 },
})
const { $renderContext, $page } = useSlideContext()
const nav = useNav()
const page = () => $page?.value ?? $page
const live = () => $renderContext?.value === 'slide' && !nav.isPresenter?.value && !nav.isPrintMode?.value
const here = () => nav.currentSlideNo?.value === page()
let cancels = [], timers = [], run = 0
function stop() { cancels.forEach((c) => c?.()); cancels = []; timers.forEach(clearTimeout); timers = []; run++; const v = video(); if (v) v.playbackRate = 1 }
const root = ref(null)
const video = () => (root.value?.closest('.slidev-page') || root.value?.parentElement)?.querySelector('.video-player video') || null
function findVideo(id) {
  return new Promise((resolve) => {
    const t0 = performance.now()
    const look = () => {
      if (id !== run) return resolve(null)
      const v = video()
      if (v) return resolve(v)
      if (performance.now() - t0 > 8000) return resolve(null)
      requestAnimationFrame(look)
    }
    look()
  })
}
function play(v, rec) {
  if (!here()) return
  try { v.currentTime = 0 } catch { /* not seekable yet */ }
  rec.playAt = musicClock(props.track); rec.playWall = performance.now()
  v.play()?.catch?.(() => {})
  // the clip starts a little after play() (≈ 0.14 s in the walk): once it runs, its rate is set so that the hit lands on
  // the downbeat (within ±6 %, pitch kept), and back to 1 at the hit
  const sample = () => {
    if (!here()) return
    if (v.currentTime > 0.3 && rec.offset == null) {
      const c = musicClock(props.track)
      if (c == null) return
      rec.offset = c - v.currentTime
      if (rec.downbeat != null) {
        const left = rec.downbeat - c, clipLeft = props.hit - v.currentTime
        if (left > 1 && clipLeft > 1) {
          const r = Math.max(0.94, Math.min(1.06, clipLeft / left))
          v.preservesPitch = true; v.playbackRate = r; rec.rate = +r.toFixed(4)
          timers.push(setTimeout(() => { v.playbackRate = 1 }, left * 1000))
        }
      }
      return
    }
    requestAnimationFrame(sample)
  }
  requestAnimationFrame(sample)
}
async function arm() {
  stop()
  const id = run
  const rec = { downbeat: null, playAt: null, offset: null, mode: 'music' }
  globalThis.__mtClip = rec
  const [v, g] = await Promise.all([findVideo(id), loadBars(props.bars)])
  if (id !== run || !here() || !v) return
  v.pause()
  try { v.currentTime = 0 } catch { /* not ready */ }
  const now = musicClock(props.track)
  const pick = now != null ? nextDownbeat(g, now + props.hit + props.lead, { lead: 0, maxWait: props.maxWait }) : null
  if (!pick) { rec.mode = 'timers'; timers.push(setTimeout(() => play(v, rec), props.lead * 1000)); return }
  const d = pick[0]
  rec.downbeat = d
  cancels.push(music.accent(props.track, d - props.hit, { call: () => {
    const c = musicClock(props.track)
    if (c == null || c < d - props.hit - 0.5) { if (id === run) arm(); return }   // a held or restarted track: pick again
    play(v, rec)
  } }))
  // for the walk: the clip's time on the downbeat (the hit lands late by hit − that)
  cancels.push(music.accent(props.track, d, { call: () => { rec.clipAtDownbeat = +v.currentTime.toFixed(3); rec.hitLate = +(props.hit - v.currentTime).toFixed(3) } }))
}
whenEntered(useIsSlideActive(), () => { if (live()) arm() })
onSlideLeave(stop)
onUnmounted(stop)
</script>
<template><span ref="root" class="clip-cue" aria-hidden="true" /></template>
