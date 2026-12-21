<script setup>
// LPPM's own (16 Dec 2026), slide 3: <RestWorld src="lw-grid" /> rests the world under a slide whose picture is the page's own.
//
// Slide 3 is four looping <video> tiles over a black world. With the world drawing under them the browser's frames
// settled near 30 a second in a headless walk, the stage's frame-rate guard read that as a slow machine and stepped the
// pixel ratio down (1 → 0.7 → 0.5 within about 5 s), and nothing steps it back: the rest of the deck ran at half
// resolution (found by Home, 16 Dec; the deck before this change did the same). A clip that covers its slide rests the
// world through the videos addon's event `slidev-videos:cover` (Stage.vue: 600 ms after `covered: true` the renderer
// stops, and the guard is not fed). This says the same for slide 3: covered once the slide is the audience's current
// one, in a timeout of 0 so it lands after the aftermovie's own `covered: false` as slide 2 is left; uncovered at once
// when the slide is left, before whatever the next slide's clip announces. The world is black there anyway, so the
// picture does not change. An engine-side guard that recovers is the engine's plan after the talk.
import { watch, onBeforeUnmount } from 'vue'
import { useIsSlideActive } from '@slidev/client'
import { useAudienceView } from './motion.js'

const props = defineProps({ src: { type: String, default: 'page' } })
const active = useIsSlideActive()
const audience = useAudienceView()
let on = false
let timer = 0
const send = (covered) => {
  if (typeof window === 'undefined') return
  window.dispatchEvent(new CustomEvent('slidev-videos:cover', { detail: covered ? { covered: true, fit: 'cover', src: props.src } : { covered: false, src: props.src } }))
}
watch(() => active.value && audience.value, (now) => {
  clearTimeout(timer)
  if (now) timer = setTimeout(() => { on = true; send(true) }, 0)
  else if (on) { on = false; send(false) }
}, { immediate: true })
onBeforeUnmount(() => { clearTimeout(timer); if (on) { on = false; send(false) } })
</script>

<template><span hidden aria-hidden="true" /></template>
