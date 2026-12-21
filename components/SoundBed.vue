<script setup>
// <SoundBed>: one continuous low hum under a whole talk (components/kit/sound.js).
// Put it in the talk's global-bottom.vue. It starts at the first key press or
// click (autoplay policy), runs in the audience window only (not /presenter,
// so two windows never hum twice), and follows the slide:
//   a clip with its own sound (VideoPlayer without `muted`)  -> silent
//   a ParticleHero slide (cover, part cards, finale)          -> full, with a swell on arrival
//   anything else                                             -> `level`
// A slide's frontmatter `bed: 0..1.2` overrides. `m` mutes and unmutes.
import { onMounted, onUnmounted, watch, nextTick } from 'vue'
import { useNav } from '@slidev/client'
import { warm, ready, setBed, swell, setMuted, muted } from './kit/sound.js'

const props = defineProps({ level: { type: Number, default: 0.55 } })
const { currentSlideNo, currentSlideRoute, isPresenter, isPrintMode } = useNav()
let started = false

function decide() {
  const fm = currentSlideRoute.value?.meta?.slide?.frontmatter || {}
  if (typeof fm.bed === 'number') return { level: fm.bed, swell: false }
  const page = document.querySelector(`.slidev-page[data-slidev-no="${currentSlideNo.value}"]`)
  if (!page) return { level: props.level, swell: false }
  const vids = [...page.querySelectorAll('.video-player video, video')]
  if (vids.some((v) => !v.muted)) return { level: 0, swell: false }
  if (page.querySelector('.particle-hero, .ph-root, [data-hero]') || page.innerHTML.includes('particle-hero')) return { level: 1, swell: true }
  if (page.querySelector('[data-scene]')) return { level: 0.7, swell: true }
  return { level: props.level, swell: false }
}

async function follow(first = false) {
  if (!ready()) return
  await nextTick(); await new Promise((r) => setTimeout(r, 120))
  const d = decide()
  setBed(d.level, d.level === 0 ? 0.6 : first ? 4 : 2.2)
  if (d.swell && !first) swell()
}

function onGesture(e) {
  if (e.type === 'keydown' && (e.key === 'm' || e.key === 'M') && !e.ctrlKey && !e.metaKey && !e.altKey) {
    const t = e.target
    if (!(t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.isContentEditable))) { setMuted(!muted()); return }
  }
  if (started) return
  const a = warm()
  if (!a) return
  started = true
  // resume() is async; follow once it runs
  const go = () => (ready() ? follow(true) : setTimeout(go, 80))
  go()
}

watch(currentSlideNo, () => { if (started) follow() })
onMounted(() => {
  if (isPresenter.value || isPrintMode?.value) return
  window.addEventListener('keydown', onGesture, true)
  window.addEventListener('pointerdown', onGesture, true)
})
onUnmounted(() => {
  window.removeEventListener('keydown', onGesture, true)
  window.removeEventListener('pointerdown', onGesture, true)
  setBed(0, 0.5)
})
</script>

<template><div class="sound-bed" aria-hidden="true" /></template>
