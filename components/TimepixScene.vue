<script setup>
// A Timepix hybrid pixel detector recording single particles: a gamma, an
// electron, a muon and an alpha first, then random hits, a click per hit,
// while the camera pulls up from a grazing close-up to the whole matrix seen
// almost top-down (about 28 s). The scene itself is scenes/timepix.js.
//
//   <TimepixScene fallback="/figures/lhcb-velo-install-2022-b.jpg" />
//
// Runs only while the slide is active and only in the live slide / presenter
// views; anything else (overview, print, no WebGL2, reduced motion, a lost
// context) shows the `fallback` photograph. Coming back to the slide restarts
// the story. The clock is the rAF timestamp, so the headless shots tool can
// drive it (`pnpm talk shots NAME --slides N -- --dust 280` is second 28).
import { ref, computed, watch, onMounted, onUnmounted } from 'vue'
import { useIsSlideActive, useSlideContext } from '@slidev/client'
import { createTimepixScene } from './scenes/timepix.js'
import { asset } from './kit/asset.js'

const props = defineProps({ fallback: { type: String, default: '' } })

const root = ref(null)
const canvas = ref(null)
const veil = ref(null)
const isActive = useIsSlideActive()
const { $renderContext } = useSlideContext()
const isLive = computed(() => $renderContext.value === 'slide' || $renderContext.value === 'presenter')
const failed = ref(false)
const showFallback = computed(() => failed.value || !isLive.value)

let sc = null
let mounted = false

function fallBack() {
  failed.value = true
  sc?.dispose()
  sc = null
}
function boot() {
  if (sc || failed.value || !isLive.value) return
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) { failed.value = true; return }
  try {
    sc = createTimepixScene(canvas.value, root.value, { onLost: fallBack, veil: veil.value })
  } catch {
    sc = null
    failed.value = true
  }
}
function activate() {
  boot()
  if (!sc) return
  sc.restart()
  sc.setPaused(document.hidden)
}
watch(isActive, (active) => {
  if (!mounted) return
  if (active) activate()
  else sc?.setPaused(true)
})
const onVisibility = () => sc?.setPaused(document.hidden || !isActive.value)

onMounted(() => {
  mounted = true
  document.addEventListener('visibilitychange', onVisibility)
  if (isActive.value) activate()
})
onUnmounted(() => {
  mounted = false
  document.removeEventListener('visibilitychange', onVisibility)
  sc?.dispose()
  sc = null
})
</script>

<template>
  <div ref="root" class="scene-root" data-scene="timepix">
    <canvas v-show="!showFallback" ref="canvas" class="scene-canvas" aria-hidden="true"></canvas>
    <div v-show="!showFallback" ref="veil" class="scene-veil" aria-hidden="true"></div>
    <img v-if="fallback && showFallback" class="scene-fallback" :src="asset(fallback)" alt="" />
  </div>
</template>

<style scoped>
.scene-root { position: absolute; inset: 0; background: #000; overflow: hidden; }
.scene-canvas { position: absolute; inset: 0; width: 100%; height: 100%; display: block; }
.scene-veil {
  position: absolute; inset: 0; pointer-events: none;
  background:
    radial-gradient(ellipse 50% 58% at 0% 0%, rgba(0,0,0,.95) 0%, rgba(0,0,0,.95) 50%, rgba(0,0,0,0) 100%),
    radial-gradient(ellipse 44% 54% at 100% 100%, rgba(0,0,0,.95) 0%, rgba(0,0,0,.95) 50%, rgba(0,0,0,0) 100%);
}
.scene-fallback { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; opacity: .55; }
</style>
