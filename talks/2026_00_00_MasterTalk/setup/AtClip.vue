<script setup>
import { ref, watch, onUnmounted } from 'vue'
import { useIsSlideActive, useSlideContext } from '@slidev/client'

// <AtClip :at="56" :until="61"><p>…</p></AtClip>: what it holds shows while the slide's clip is
// between `at` and `until` seconds of its own time (Act 1's numbers at their time codes,
// notes/storyboard-v2.md), and fades out (0.6 s) once the clip passes `until`, so each number
// gives way to the next (4 Dec). Without `until` it stays once shown (3 Dec's behaviour). It reads
// the clip itself every frame while the slide is up, so a clip that starts late, is paused (P) or
// is moved with [ and ] keeps the right number on its picture. Entered again, it waits again.
// Outside the audience's and the presenter's slide (print, the overview, a preview) a number
// without `until` shows at once, one with `until` only with `still` (a printed page shows one
// number, not the whole ladder). With no clip after 3 s, or a clip that has not loaded a frame
// (readyState < 2: a 404, an asset missing from the zip), the time since the slide opened less
// 3 s stands in for the clip's.
const props = defineProps({
  at: { type: Number, required: true },
  until: { type: Number, default: null },
  still: { type: Boolean, default: false },
})
const { $renderContext } = useSlideContext()
const active = useIsSlideActive()
const root = ref(null)
const on = ref(false)
const out = ref(false)
let raf = 0, t0 = 0, outTimer = 0

const live = () => ['slide', 'presenter'].includes($renderContext?.value)
const clipOf = () => root.value?.closest('.slidev-page')?.querySelector('.video-player video') || null

function show(v) {
  if (v) { clearTimeout(outTimer); out.value = false; on.value = true; return }
  if (!on.value || out.value) return
  out.value = true
  outTimer = setTimeout(() => { on.value = false; out.value = false }, 600)
}
function tick(now) {
  const v = clipOf()
  const waited = (now - t0) / 1000
  const t = v && v.readyState >= 2 ? (v.ended ? Infinity : v.currentTime) : waited - 3
  const due = t >= props.at && (props.until == null || t < props.until)
  show(due)
  // without `until` a number, once shown, stays: nothing more to watch
  if (due && props.until == null) return
  raf = requestAnimationFrame(tick)
}

watch(active, (a) => {
  cancelAnimationFrame(raf); clearTimeout(outTimer); out.value = false
  if (!live()) { on.value = props.until == null || props.still; return }
  on.value = false
  if (a) { t0 = performance.now(); raf = requestAnimationFrame(tick) }
}, { immediate: true })
onUnmounted(() => { cancelAnimationFrame(raf); clearTimeout(outTimer) })
</script>

<template>
  <div ref="root" class="at-clip" :class="{ out }"><slot v-if="on" /></div>
</template>

<style>
.at-clip { display: contents; }
.at-clip.out > * { animation: at-clip-out 0.6s ease forwards !important; }
@keyframes at-clip-out { from { opacity: 1; } to { opacity: 0; } }
</style>
