<script setup>
// <HeartCue /> (MasterTalk Act 4, 4 Dec 2026; notes/storyboard-v2.md beat 4.10): the pentaquark's four heartbeats, Act 4's
// last accent, on the bed's beats: the first on the first downbeat the bars file marks heard at least `after` s after entry
// (the particle has gathered by then), the others `gaps` beats later (2, 2, 4: slowing, as Tokyo's four slowed); each
// heartbeat is setup/sfx.js's (Tokyo's two thumps) set by music.accent on the audio clock. The bed dips to `duck` under them
// and comes back after. Without music the same on timers. window.__mtHeart keeps the beats and the music's clock at each.
import { onUnmounted } from 'vue'
import { onSlideLeave, useIsSlideActive, useNav, useSlideContext } from '@slidev/client'
import { whenEntered, music, musicClock } from 'slidev-addon-stage'
import { loadBars, nextDownbeat } from './bars.js'
import { heartbeat } from './sfx.js'
const props = defineProps({
  track: { type: String, default: 'starfire_bed_b' },
  bars: { type: String, default: 'audio/starfire_bed_b.bars.json' },
  after: { type: Number, default: 4 },
  gaps: { type: Array, default: () => [2, 2, 4] },   // in beats (a quarter of a bar)
  level: { type: Number, default: 0.3 },
  duck: { type: Number, default: 0.18 },
  maxWait: { type: Number, default: 6.6 },
})
const { $renderContext, $page } = useSlideContext()
const nav = useNav()
const page = () => $page?.value ?? $page
const live = () => $renderContext?.value === 'slide' && !nav.isPresenter?.value && !nav.isPrintMode?.value
const here = () => nav.currentSlideNo?.value === page()
let cancels = [], timers = [], run = 0
function stop() { cancels.forEach((c) => c?.()); cancels = []; timers.forEach(clearTimeout); timers = []; run++ }
async function arm() {
  stop()
  const id = run
  const rec = { beats: [], at: [], mode: 'music' }
  globalThis.__mtHeart = rec
  const g = await loadBars(props.bars)
  if (id !== run || !here()) return
  const now = musicClock(props.track)
  const pick = now != null ? nextDownbeat(g, now + props.after, { lead: 0, maxWait: props.maxWait }) : null
  const beat = (g.bar || 3.0005) / 4
  const offs = [0]; for (const k of props.gaps) offs.push(offs[offs.length - 1] + k * beat)
  const beat1 = () => { if (here()) { heartbeat(0.8); rec.at.push(musicClock(props.track)) } }
  if (!pick) { rec.mode = 'timers'; offs.forEach((o) => timers.push(setTimeout(beat1, (props.after + o) * 1000))); return }
  const d = pick[0]
  rec.beats = offs.map((o) => +(d + o).toFixed(3))
  cancels.push(music.accent(props.track, d - beat, { level: props.duck }))
  for (const s of rec.beats) cancels.push(music.accent(props.track, s, { call: () => {
    const c = musicClock(props.track)
    if (c == null || c < s - 0.5) return
    beat1()
  } }))
  cancels.push(music.accent(props.track, rec.beats[rec.beats.length - 1] + 2 * beat, { level: props.level }))
}
whenEntered(useIsSlideActive(), () => { if (live()) arm() })
onSlideLeave(stop)
onUnmounted(stop)
</script>
<template><span class="heart-cue" aria-hidden="true" /></template>
