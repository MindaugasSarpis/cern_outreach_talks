<script setup>
// How a cloud chamber makes a track: vapour molecules, a fast charged particle,
// the ions it leaves, the droplets that grow on them, and, as the camera pulls
// back (29 s), the row of droplets as a white track among those of alphas,
// electrons and muons. The scene itself is scenes/cloud-chamber.js.
//
//   <CloudChamberScene fallback="/figures/wilson-cloud-chamber-apparatus.jpg" />
//
// Runs only while the slide is active and only in the live slide / presenter
// views; anything else (overview, print, no WebGL2, reduced motion, a lost
// context) shows the `fallback` photograph. Coming back to the slide restarts
// the story. The clock is the rAF timestamp, so the headless shots tool can
// drive it (`pnpm talk shots NAME --slides N -- --dust 100` is second 10).
import { ref, computed, watch, onMounted, onUnmounted } from 'vue'
import { useIsSlideActive, useSlideContext } from '@slidev/client'
import { createCloudChamberScene } from './scenes/cloud-chamber.js'
import { asset } from './kit/asset.js'

const props = defineProps({ fallback: { type: String, default: '' } })

const root = ref(null)
const canvas = ref(null)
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
    sc = createCloudChamberScene(canvas.value, root.value, { onLost: fallBack })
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
  <div ref="root" class="scene-root" data-scene="cloud-chamber">
    <canvas v-show="!showFallback" ref="canvas" class="scene-canvas" aria-hidden="true"></canvas>
    <img v-if="fallback && showFallback" class="scene-fallback" :src="asset(fallback)" alt="" />
  </div>
</template>

<style scoped>
.scene-root { position: absolute; inset: 0; background: #000; overflow: hidden; }
.scene-canvas { position: absolute; inset: 0; width: 100%; height: 100%; display: block; }
.scene-fallback { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; opacity: .55; }
</style>
