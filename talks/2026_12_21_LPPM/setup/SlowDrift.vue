<script setup>
// LPPM's own (14 Dec 2026), slide 8: a photo that moves slowly while its slide is up.
// <SlowDrift src="figures/students_cern.jpg" path="a" alt="…" />
//
// The motion is CSS (styles/index.css, `.sd`): the photo pushes in over 30 s with an ease that comes to rest
// (`sd-push-a` / `sd-push-b`, each from its own transform-origin, so the two move in different directions), then a
// drift of about one per cent in scale and a fraction of a per cent across, on two ease-in-out alternating
// animations of different periods (`scale` and `translate`), which begin where the push ends with no speed.
// Each time the slide becomes the current one (a forward step or a back-step) the motion starts again from rest,
// two frames after the photo is painted; leaving the slide does not stop it, so a fade-out shows no jump.
// At rest (no class `run`): print and export, the overview, the presenter window and its preview, and the stage's
// `still` layer (reduced motion, respected).
import { ref, computed, watch, nextTick, onMounted } from 'vue'
import { useIsSlideActive } from '@slidev/client'
import { pageMarks, useAudienceView, publicUrl } from './motion.js'

const props = defineProps({
  src: { type: String, required: true },   // under public/
  path: { type: String, default: 'a' },    // a | b: which push and which drift (styles/index.css)
  alt: { type: String, default: '' },
})
const marks = pageMarks()
const audience = useAudienceView()
const isActive = useIsSlideActive()
const allowed = computed(() => audience.value && marks.layer !== 'still')
const root = ref(null)
// The motion starts a moment after the slide is shown, not with it: an image whose animation begins in the frame
// it is first displayed is painted a frame late (its layer is rastered apart from the page), which showed as one
// black frame in the 7 → 8 crossfade. So the photo is painted at rest with the page, decoded, and the class `run`
// comes two frames later; the push starts from the photo as it stands, so nothing jumps.
const going = ref(false)
const run = computed(() => allowed.value && going.value)
let token = 0
async function begin() {
  const mine = ++token
  going.value = false
  await nextTick()
  const img = root.value?.querySelector('img')
  try { await img?.decode?.() } catch { /* shown as it loads */ }
  await new Promise((ok) => requestAnimationFrame(() => requestAnimationFrame(ok)))
  if (mine === token && isActive.value) going.value = true
}
// each time the slide becomes the current one (a forward step or a back-step) the motion starts again from rest;
// leaving the slide does not stop it, so a fade-out shows no jump
watch(isActive, (on) => { if (on) begin() })
onMounted(() => { if (isActive.value) begin() })
</script>

<template>
  <div ref="root" class="sd" :class="[`sd-${path}`, { run }]">
    <div class="sd-drift"><img :src="publicUrl(src)" :alt="alt" decoding="sync" loading="eager"></div>
  </div>
</template>
