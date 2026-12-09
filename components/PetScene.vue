<script setup>
// How a PET scanner makes its picture (scenes/petring/scene.js draws it): a
// ring of scintillator crystals; inside it a positron meets an electron and
// two 511 keV photons leave back to back; the two crystals they stop in
// flash, and the scanner keeps the line between them. The lines cross where
// the tracer is, so the picture of a small hot spot builds up from the lines
// alone. One camera move, from outside the ring to looking along its axis,
// over about 26 s; the picture is formed by about 35 s and events go on.
//
//   <PetRing fallback="/figures/pet-ct-scanner-cermep.jpg" />
//
// position:absolute; inset:0. It runs only while its slide is the active one,
// in the live slide and the presenter view, and starts again from the
// beginning each time the slide is entered. Elsewhere (overview, print), and
// without WebGL2 and float targets, under reduced motion or after a lost
// context, it shows the fallback picture, dimmed.
import { ref, computed, watch, onMounted, onUnmounted } from 'vue'
import { useIsSlideActive, useSlideContext } from '@slidev/client'
import { createPetRing } from './scenes/pet-ring.js'
import { tick } from './kit/sound.js'

const props = defineProps({ fallback: { type: String, default: '' } })

const root = ref(null)
const canvas = ref(null)
const isActive = useIsSlideActive()
const { $renderContext } = useSlideContext()
const isLive = computed(() => $renderContext.value === 'slide' || $renderContext.value === 'presenter')
const failed = ref(false)
const showFallback = computed(() => failed.value || !isLive.value)
// a root-absolute path in a prop is not rewritten for the deck's base
const fallbackSrc = computed(() => {
  const f = props.fallback, base = import.meta.env.BASE_URL || '/'
  return f.startsWith('/') && !f.startsWith('//') && !f.startsWith(base) ? base + f.slice(1) : f
})

let scene = null
let mounted = false

function webgl2Ok() {
  try {
    const gl = document.createElement('canvas').getContext('webgl2')
    const ok = !!gl && (gl.getExtension('EXT_color_buffer_float') !== null
      || gl.getExtension('EXT_color_buffer_half_float') !== null)
    gl?.getExtension('WEBGL_lose_context')?.loseContext()
    return ok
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
    scene = createPetRing(canvas.value, root.value, { onLost: fail, onHit: (x) => tick({ freq: 2900, gain: 0.035, decay: 0.025, pan: x * 1.6 }) })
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
  <div ref="root" class="scene-root" data-full-bleed data-scene="pet">
    <canvas v-show="!showFallback" ref="canvas" class="scene-canvas" aria-hidden="true"></canvas>
    <img v-if="showFallback && fallback" class="scene-fallback" :src="fallbackSrc" alt="" />
  </div>
</template>

<style scoped>
.scene-root { position: absolute; inset: 0; background: #000; overflow: hidden; }
.scene-canvas { position: absolute; inset: 0; width: 100%; height: 100%; display: block; }
.scene-fallback { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; opacity: .55; }
</style>
