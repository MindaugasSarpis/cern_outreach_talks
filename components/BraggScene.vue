<script setup>
import { ref, computed, watch, onMounted, onUnmounted } from 'vue'
import { useIsSlideActive, useSlideContext } from '@slidev/client'
import { createBraggScene } from './scenes/bragg-peak.js'
import { asset } from './kit/asset.js'

// Full-bleed 3D scene: X-rays (upper lane) and protons (lower lane) enter one
// block of tissue from the left, the tumour at the same depth in both. The
// X-ray dose is highest just under the surface and goes on through the far
// side; the protons leave a low dose on the way in, the Bragg peak in the
// tumour, and stop (scenes/bragg-peak.js).
//
//   <BraggScene fallback="/figures/medaustron-synchrotron.jpg" />
//
// The scene runs only while the slide is active, in the live slide and the
// presenter view, and starts its story again each time the slide is entered.
// Everywhere else, without WebGL2, under reduced motion or after a lost
// context, the slide shows the `fallback` photograph.

const props = defineProps({ fallback: { type: String, default: '' } })

const root = ref(null)
const canvas = ref(null)
const isActive = useIsSlideActive()
const { $renderContext } = useSlideContext()
const isLive = computed(() => $renderContext.value === 'slide' || $renderContext.value === 'presenter')
const still = ref(!isLive.value)   // the photograph stands in for the scene
let scene = null
let mounted = false

function drop() {
  scene?.dispose()
  scene = null
  still.value = true
}

function boot() {
  if (scene || still.value) return
  if (!isLive.value || matchMedia('(prefers-reduced-motion: reduce)').matches) { still.value = true; return }
  try {
    scene = createBraggScene(canvas.value, root.value, { onLost: drop })
  } catch {
    drop()
  }
}

function activate() {
  boot()
  if (!scene) return
  scene.restart()
  scene.setPaused(document.hidden)
}

watch(isActive, (active) => {
  if (!mounted) return
  if (active) activate()
  else scene?.setPaused(true)
})

const onVisibility = () => scene?.setPaused(document.hidden || !isActive.value)

onMounted(() => {
  mounted = true
  document.addEventListener('visibilitychange', onVisibility)
  if (isActive.value) activate()
})
onUnmounted(() => {
  mounted = false
  document.removeEventListener('visibilitychange', onVisibility)
  scene?.dispose()
  scene = null
})
</script>

<template>
  <div ref="root" class="scene-root" data-scene="bragg">
    <canvas v-show="!still" ref="canvas" class="scene-canvas" aria-hidden="true"></canvas>
    <img v-if="still && fallback" class="scene-fallback" :src="asset(fallback)" alt="" />
  </div>
</template>

<style scoped>
.scene-root { position: absolute; inset: 0; background: #000; overflow: hidden; }
.scene-canvas { position: absolute; inset: 0; width: 100%; height: 100%; display: block; }
.scene-fallback { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; opacity: .55; }
</style>
