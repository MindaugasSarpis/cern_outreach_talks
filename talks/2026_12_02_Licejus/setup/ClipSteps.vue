<script setup>
// <ClipSteps :srcs="['route_1.mp4', …]" />: a recorded scene in steps, one press a step (the owner, 1 Dec: "the map
// on 17 should be clickable"). The slide's own <VideoPlayer> plays step 0; press k plays srcs[k-1] over it from its
// first frame, and each step holds its last frame until the next press. A step back shows the earlier step at its
// end. The steps were recorded one after another (slidev-stage-record --clicks all), so each begins where the one
// before ended. Each file plays from where the player found the slide's clip: its address is the clip's own with
// the file's name changed (the release, the local encode or the venue copy), as ClipLoop does. The slide needs
// `clicks: <srcs.length>` in its frontmatter. Silent. Off the live slide it does nothing.
import { computed, onBeforeUnmount, ref, watch } from 'vue'
import { useIsSlideActive, useNav, useSlideContext } from '@slidev/client'

const props = defineProps({ srcs: { type: Array, required: true } })
const { $renderContext, $clicks } = useSlideContext()
const nav = useNav()
const active = useIsSlideActive()
const live = computed(() => ['slide', 'presenter'].includes($renderContext?.value) && !nav.isPrintMode?.value)
const root = ref(null), vids = ref([])
const shown = ref(0)          // how many steps are up (the top one is the current)
let main = null, timer = null, armed = ''

function arm() {
  if (!main) {
    const page = root.value?.closest('.slidev-page') || root.value?.parentElement
    main = page?.querySelector('.video-player video') || null
  }
  const at = main?.currentSrc
  if (at && armed !== at) {
    armed = at
    props.srcs.forEach((name, i) => {
      const v = vids.value[i]
      if (!v) return
      v.src = at.replace(/[^/?#]+(?=($|[?#]))/, name)
      v.load()
    })
  }
}
function go(k) {
  arm()
  if (!armed) return
  const prev = shown.value
  shown.value = k
  // the step just pressed plays from its start; every step under it (and the top one after a step back) stands on its
  // last frame; the steps above are hidden at their start
  const atEnd = (v) => {
    v.pause()
    const set = () => { try { v.currentTime = Math.max(0, v.duration - 0.05) } catch { /* not loaded */ } }
    if (Number.isFinite(v.duration) && v.duration > 0) set()
    else v.addEventListener('loadedmetadata', set, { once: true })
  }
  vids.value.forEach((v, i) => {
    if (!v) return
    if (i === k - 1 && k > prev) { try { v.currentTime = 0 } catch { /* not loaded */ } v.play().catch(() => {}) }
    else if (i < k) atEnd(v)
    else { v.pause(); try { v.currentTime = 0 } catch { /* not loaded */ } }
  })
}
function stop() {
  clearInterval(timer); timer = null
  main = null; shown.value = 0
  vids.value.forEach((v) => { if (v) { try { v.pause(); v.currentTime = 0 } catch { /* gone */ } } })
}
watch([active, live], ([a, l]) => {
  stop()
  if (a && l) {
    timer = setInterval(() => { arm(); if (armed && shown.value !== ($clicks?.value || 0)) go($clicks?.value || 0) }, 40)
  }
}, { immediate: true, flush: 'post' })
onBeforeUnmount(stop)
</script>

<template>
  <div ref="root" class="clip-steps" aria-hidden="true">
    <video v-for="(s, i) in srcs" :key="s" :ref="(el) => { vids[i] = el }" :class="{ on: i < shown }" :style="{ zIndex: 3 + i }"
      muted playsinline webkit-playsinline preload="auto" />
  </div>
</template>

<style>
.slidev-layout .clip-steps { position: absolute; inset: 0; z-index: 2; pointer-events: none; }
.slidev-layout .clip-steps video { position: absolute; inset: 0; display: block; width: 100%; height: 100%; object-fit: cover; opacity: 0; }
.slidev-layout .clip-steps video.on { opacity: 1; }
</style>
