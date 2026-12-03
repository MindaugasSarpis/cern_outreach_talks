<script setup>
import { ref, watch, onUnmounted } from 'vue'
import { useIsSlideActive, useSlideContext } from '@slidev/client'

// <AtClip :at="56"><p>…</p></AtClip>: what it holds shows once the slide's clip reaches
// `at` seconds of its own time (Act 1's numbers at their time codes, notes/act1.md), and
// stays. It reads the clip itself, so a clip that starts late, is paused (P) or is moved
// with [ and ] keeps the number on its picture. Entered again, it waits again. Outside the
// audience's and the presenter's slide (print, the overview, a preview) it shows at once;
// so it does when the slide has no clip after 3 s (one that failed to load).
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
  if (v ? (v.ended || v.currentTime >= props.at) : now - t0 > 3000) { on.value = true; return }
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
