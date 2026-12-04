<script setup>
// <FillTicks name="th1" :n="140" /> (MasterTalk Act 4, 4 Dec 2026; beat 4.6): a tiny tick as each grain lands in the
// plot `name` (a `khistogram`, setup/kgrains.js), read from its fill share every frame, so the patter is fast at first and
// thins as the shape fills. From Užsikrauk karjerai's setup/DataSfx.vue (its "data" voice), on the stage's output
// (setup/sfx.js `tick`), not an AudioContext of its own. At most `per` ticks a frame; only the audience's window.
import { onUnmounted, watch } from 'vue'
import { useIsSlideActive, useNav, useSlideContext } from '@slidev/client'
import { fillShare } from './kgrains.js'
import { tick } from './sfx.js'
const props = defineProps({
  name: { type: String, required: true },
  n: { type: Number, default: 140 },      // ticks over a whole fill
  per: { type: Number, default: 3 },
  gain: { type: Number, default: 0.08 },
  x: { type: Number, default: 0.2 },
})
const { $renderContext } = useSlideContext()
const nav = useNav()
const active = useIsSlideActive()
const live = () => $renderContext?.value === 'slide' && !nav.isPresenter?.value && !nav.isPrintMode?.value
let raf = 0, played = 0, last = 0
function frame() {
  const s = fillShare(props.name)
  if (s != null) {
    if (s < last - 0.05) played = Math.floor(s * props.n)   // refilled: start over
    last = s
    const due = Math.floor(s * props.n) - played
    for (let i = 0; i < Math.min(due, props.per); i++) tick({ f: 3200 + Math.random() * 1800, gain: props.gain, x: props.x + (Math.random() - 0.5) * 0.6 })
    played += Math.max(0, due)
  }
  raf = requestAnimationFrame(frame)
}
function stop() { cancelAnimationFrame(raf); raf = 0 }
watch(active, (a) => { stop(); if (a && live()) { played = 0; last = 0; raf = requestAnimationFrame(frame) } }, { immediate: true })
onUnmounted(stop)
</script>
<template><span class="fill-ticks" aria-hidden="true" /></template>
