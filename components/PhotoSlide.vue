<script setup>
// <PhotoSlide src="/figures/x.jpg" /> — a photograph full bleed on black.
//   fit    cover (default) | contain (a portrait or a document, whole)
//   focus  object-position of the crop, e.g. "50% 30%"
//   tone   '' | dim | deep (darker, for numbers in the middle) | soft (a white archival frame darkened) | neg (a white plate shown as a negative)
//   drift  in (default: a slow push in, one movement over 24 s) | out | none
// The drift zooms inside the image's own box (object-view-box), so nothing
// grows past the slide; browsers without it show the still photograph.
// A soft vignette deepens the edges. Numbers go over it with <BigNumber>.
import { computed } from 'vue'
import { asset } from './kit/asset.js'
const props = defineProps({
  src: { type: String, required: true },
  fit: { type: String, default: 'cover' },
  focus: { type: String, default: '50% 50%' },
  tone: { type: String, default: '' },
  drift: { type: String, default: 'in' },
  alt: { type: String, default: '' },
})
const url = computed(() => asset(props.src))
</script>

<template>
  <div class="kit-photo" :class="[`fit-${fit}`, tone && `tone-${tone}`, `drift-${fit === 'contain' ? 'none' : drift}`]" :style="{ '--focus': focus }">
    <img :src="url" :alt="alt" decoding="async" />
  </div>
</template>
