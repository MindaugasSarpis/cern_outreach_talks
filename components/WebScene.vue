<script setup>
// What the Web is (scenes/web.js draws it): documents on many computers,
// joined by links. One page floats above one server, the black cube of the
// slide before; a link on it is clicked, a request runs along the network to
// a far server, the page lifts off that server and a copy comes back, and a
// thread now joins the link to the page it points at. It repeats, faster,
// while the camera pulls back over a field of servers (about 34 s); then a
// click now and then.
//
//   <WebScene fallback="/figures/first-web-server-1990.jpg" />
//
// Runs only while the slide is active and only in the live slide / presenter
// views; anything else (overview, print, no WebGL2, reduced motion, a lost
// context) shows the `fallback` photograph. Coming back to the slide restarts
// the story. The clock is the rAF timestamp, so the headless shots tool can
// drive it (`pnpm talk shots NAME --slides N -- --dust 280` is second 28).
import { ref, computed, watch, onMounted, onUnmounted } from 'vue'
import { useIsSlideActive, useSlideContext } from '@slidev/client'
import { createWebScene } from './scenes/web.js'
import { asset } from './kit/asset.js'

const props = defineProps({
  fallback: { type: String, default: '' },
  // a very soft click per request (silent until a key press, muted with `m`)
  sound: { type: Boolean, default: true },
})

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
    sc = createWebScene(canvas.value, root.value, { onLost: fallBack, sound: props.sound })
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
  <div ref="root" class="scene-root" data-scene="web">
    <canvas v-show="!showFallback" ref="canvas" class="scene-canvas" aria-hidden="true"></canvas>
    <img v-if="fallback && showFallback" class="scene-fallback" :src="asset(fallback)" alt="" />
  </div>
</template>

<style scoped>
.scene-root { position: absolute; inset: 0; background: #000; overflow: hidden; }
.scene-canvas { position: absolute; inset: 0; width: 100%; height: 100%; display: block; }
.scene-fallback { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; opacity: .55; }
</style>
