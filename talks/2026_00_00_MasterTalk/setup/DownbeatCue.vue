<script setup>
import { ref, onUnmounted } from 'vue'
import { onSlideLeave, useIsSlideActive, useNav, useSlideContext } from '@slidev/client'
import { whenEntered, music, musicClock, setSteps } from 'slidev-addon-stage'
import { converge, settle, swell } from './sfx.js'
import { loadBars, nextDownbeat } from './bars.js'

// <DownbeatCue :after="2.85" :set="{ baryon: 1 }" sound="converge">…numbers…</DownbeatCue> (MasterTalk B3, 4 Dec
// 2026; storyboard v2 beat 2.5): on entry, the first downbeat of `track` the music marks at least `after` s in
// (slide 9: after the takeover's still has dissolved, 0.45 + 2.4 s), set on the audio clock by music.accent, sets
// the steps in `set`, plays `sound` (setup/sfx.js: the three tones gliding into one chord as the triplet gathers)
// and shows the slot. Without music sounding (no press yet, muted) it fires `after` s in. A call checks the music
// really stands there (rc.5 fires a call at once when its track stops: WebCues.vue). Printed it shows the slot.
// window.__mtCue keeps the last run's downbeat and the music's clock at the call, for the walk.
const props = defineProps({
  track: { type: String, default: 'starfire_act2' },
  bars: { type: String, default: 'audio/starfire_act2.bars.json' },
  after: { type: Number, default: 2.85 },
  set: { type: Object, default: () => ({}) },
  sound: { type: String, default: '' },
  level: { type: Number, default: 0.4 },
  maxWait: { type: Number, default: 6.6 },
})
const { $renderContext, $page } = useSlideContext()
const nav = useNav()
const page = () => $page?.value ?? $page
const print = () => !!nav.isPrintMode?.value
const live = () => $renderContext?.value === 'slide' && !nav.isPresenter?.value && !print()
const here = () => nav.currentSlideNo?.value === page()
const on = ref(print())

let cancel = null, timer = 0, run = 0
function stop() { cancel?.(); cancel = null; clearTimeout(timer); timer = 0; run++ }
function fire(rec) {
  if (!here()) return
  rec.calledAt = musicClock(props.track)
  if (Object.keys(props.set).length) setSteps(props.set)
  const voice = { converge: () => converge(undefined, { level: props.level }), settle: () => settle(props.level), swell: () => swell(props.level, 3, 4) }[props.sound]
  voice?.()
  on.value = true
}
async function arm() {
  stop()
  const id = run
  on.value = false
  const entered = musicClock(props.track)
  const g = await loadBars(props.bars)
  if (id !== run || !here()) return
  const rec = { entered, downbeat: null, calledAt: null }
  globalThis.__mtCue = rec
  const now = musicClock(props.track)
  if (now == null || entered == null) { timer = setTimeout(() => fire(rec), props.after * 1000); return }
  const pick = nextDownbeat(g, entered + props.after, { lead: 0, maxWait: props.maxWait })
  if (!pick) { timer = setTimeout(() => fire(rec), props.after * 1000); return }
  const d = pick[0]
  rec.downbeat = d
  cancel = music.accent(props.track, d, { call: () => {
    const c = musicClock(props.track)
    if (c == null || c < d - 0.5) { if (id === run) arm(); return }
    fire(rec)
  } })
}
whenEntered(useIsSlideActive(), () => { if (live()) arm() })
onSlideLeave(stop)
onUnmounted(stop)
</script>

<template><div class="downbeat-cue"><template v-if="on"><slot /></template></div></template>
