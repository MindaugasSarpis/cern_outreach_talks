<script setup>
// How the LHC's main dipoles steer two beams (scenes/dipole.js draws it, and
// says what each thing on screen is): one magnet cut across, the field up in
// one aperture and down in the other, bunches running opposite ways in the
// two pipes; then one move up and back until the magnets, end to end, bend
// into an arc with the two beams inside. The arc is there by about 30 s; the
// bunches go on.
//
//   <DipoleScene fallback="/figures/lhc-tunnel-dipoles-2021.jpg" />
//
// position:absolute; inset:0. It runs only while its slide is the active one,
// in the live slide and the presenter view, and starts again from the
// beginning each time the slide is entered. Elsewhere (overview, print), and
// without WebGL2, under reduced motion or after a lost context, it shows the
// fallback picture, dimmed. All of the scene is in scenes/dipole.js, which
// knows nothing of Vue or Slidev.
import { ref, computed, watch, onMounted, onUnmounted } from 'vue'
import { useIsSlideActive, useSlideContext } from '@slidev/client'
import { createDipoleScene } from './scenes/dipole.js'
import { asset } from './kit/asset.js'

const props = defineProps({ fallback: { type: String, default: '' } })

const root = ref(null)
const canvas = ref(null)
const isActive = useIsSlideActive()
const { $renderContext } = useSlideContext()
const isLive = computed(() => $renderContext.value === 'slide' || $renderContext.value === 'presenter')
const failed = ref(false)
const showFallback = computed(() => failed.value || !isLive.value)

let scene = null
let mounted = false

function webgl2Ok() {
  try {
    const gl = document.createElement('canvas').getContext('webgl2')
    gl?.getExtension('WEBGL_lose_context')?.loseContext()
    return !!gl
  } catch { return false }
}

function fail() {
  failed.value = true
  scene?.dispose()
  scene = null
}

function boot() {
  if (scene || failed.value || !isLive.value) return
  if (matchMedia('(prefers-reduced-motion: reduce)').matches || !webgl2Ok()) { failed.value = true; return }
  try {
    scene = createDipoleScene(canvas.value, root.value, { onLost: fail })
  } catch {
    scene = null
    failed.value = true
  }
}

function sync(entered = false) {
  if (!mounted) return
  if (isActive.value && isLive.value) {
    boot()
    if (entered) scene?.restart()
    scene?.setPaused(document.hidden)
  } else {
    scene?.setPaused(true)
  }
}

watch(isActive, (active) => sync(active))
const onVisibility = () => sync(false)

onMounted(() => {
  mounted = true
  document.addEventListener('visibilitychange', onVisibility)
  sync(isActive.value)
})
onUnmounted(() => {
  mounted = false
  document.removeEventListener('visibilitychange', onVisibility)
  scene?.dispose()
  scene = null
})
</script>

<template>
  <div ref="root" class="scene-root" data-full-bleed data-scene="dipole">
    <canvas v-show="!showFallback" ref="canvas" class="scene-canvas" aria-hidden="true"></canvas>
    <img v-if="showFallback && fallback" class="scene-fallback" :src="asset(fallback)" alt="" />
  </div>
</template>

<style scoped>
.scene-root { position: absolute; inset: 0; background: #000; overflow: hidden; }
.scene-canvas { position: absolute; inset: 0; width: 100%; height: 100%; display: block; }
.scene-fallback { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; opacity: .55; }
</style>
