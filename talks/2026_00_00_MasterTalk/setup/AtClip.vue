<script setup>
import { ref, watch, onUnmounted } from 'vue'
import { useIsSlideActive, useSlideContext } from '@slidev/client'

// <AtClip :at="56"><p>…</p></AtClip>: what it holds shows once the slide's clip reaches
// `at` seconds of its own time (Act 1's numbers at their time codes, notes/act1.md), and
// stays. It reads the clip itself, so a clip that starts late, is paused (P) or is moved
// with [ and ] keeps the number on its picture. Entered again, it waits again. Outside the
// audience's and the presenter's slide (print, the overview, a preview) it shows at once;
// so it does when the slide has no clip after 3 s, or a clip that has not loaded a frame
// (readyState < 2: a 404, an asset missing from the zip) `at` + 3 s after the slide opened.
const props = defineProps({ at: { type: Number, required: true } })
const { $renderContext } = useSlideContext()
const active = useIsSlideActive()
const root = ref(null)
const on = ref(false)
let raf = 0, t0 = 0

const live = () => ['slide', 'presenter'].includes($renderContext?.value)
const clipOf = () => root.value?.closest('.slidev-page')?.querySelector('.video-player video') || null

function tick(now) {
  const v = clipOf()
  const waited = now - t0
  const due = v ? (v.ended || v.currentTime >= props.at || (v.readyState < 2 && waited > (props.at + 3) * 1000)) : waited > 3000
  if (due) { on.value = true; return }
  raf = requestAnimationFrame(tick)
}

watch(active, (a) => {
  cancelAnimationFrame(raf)
  if (!live()) { on.value = true; return }
  on.value = false
  if (a) { t0 = performance.now(); raf = requestAnimationFrame(tick) }
}, { immediate: true })
onUnmounted(() => cancelAnimationFrame(raf))
</script>

<template>
  <div ref="root" class="at-clip"><slot v-if="on" /></div>
</template>

<style>
.at-clip { display: contents; }
</style>
