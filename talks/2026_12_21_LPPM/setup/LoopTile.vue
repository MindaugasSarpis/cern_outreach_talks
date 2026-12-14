<script setup>
// LPPM's own (14 Dec 2026), slide 3: a tile that shows its still at once and plays a short muted loop over it
// once the loop is playing. <LoopTile src="lw_president_loop.mp4" still="figures/lw_president.jpg" alt="…" />
//
// - A plain <video> (muted, loop, no controls, no audio track in the file), not <VideoPlayer>: the player covers
//   its slide (the stage rests its world under it), counts towards html[data-video-buffering] (the soundtrack waits
//   on it) and its pause holds the slide's <StageSoundtrack> (it listens on `.video-player video`). This element
//   does none of these, and nothing here moves the deck.
// - The URL chain is the player's: the talk's release first on a deploy, the deck's own videos/ first in dev and in
//   a VITE_VIDEOS_LOCAL_FIRST=1 build (the venue zip); the next URL on an error; the still stays if all fail.
// - It loads while its slide is the current one, the next (once the current slide's clips have their buffer:
//   html[data-video-buffering] is gone), or the one before; elsewhere it has no <video>.
// - Stills only (no <video>) in print and export, the overview, the presenter window and its preview, and when the
//   stage's layer is not the live world (`plate`, `living`, `still`: no WebGL, a slow machine, reduced motion).
import { ref, computed, watch, nextTick, onBeforeUnmount } from 'vue'
import { useIsSlideActive, useNav, useSlideContext, configs } from '@slidev/client'
import { pageMarks, useAudienceView, publicUrl } from './motion.js'

const props = defineProps({
  src: { type: String, required: true },     // the clip's name on the talk's release and in public/videos/
  still: { type: String, required: true },   // under public/, e.g. figures/lw_president.jpg
  alt: { type: String, default: '' },
})

const ENV = import.meta.env
const BASE = ENV.BASE_URL || '/'
const CFG = (configs && configs.videos) || {}
const REPO = CFG.repo || ENV.VITE_VIDEO_REPO || ''
const RELEASE = CFG.release || ENV.VITE_VIDEO_RELEASE || ''
const LOCAL_FIRST = !!ENV.DEV || ENV.VITE_VIDEOS_LOCAL_FIRST === '1'
const local = `${BASE}videos/${props.src}`
const remote = REPO && RELEASE ? `https://github.com/${REPO}/releases/download/${RELEASE}/${props.src}` : ''
const chain = (LOCAL_FIRST ? [local, remote] : [remote, local]).filter(Boolean)
const stillUrl = publicUrl(props.still)

const marks = pageMarks()
const audience = useAudienceView()
const isActive = useIsSlideActive()
const { currentPage } = useNav()
const { $page } = useSlideContext()
const distance = computed(() => ($page?.value && currentPage?.value) ? $page.value - currentPage.value : null)
const worldRuns = computed(() => marks.layer === '' || marks.layer === 'world' || marks.layer === 'world-floor')
// the window: the slide before this one, this one, the one after. A loop begins loading on the slide before only
// once that slide's clips have their buffer (the aftermovie's comes first), at once on this slide or a back-step,
// and once begun it stays until the deck leaves the window.
const inWindow = computed(() => distance.value !== null && distance.value >= -1 && distance.value <= 1)
// (the players set html[data-video-buffering] in their own watchers after a slide change, so the slide before is
// read 1.5 s after it became the current one, not in the same tick)
const began = ref(false)
const looked = ref(false)
let lookTimer = 0
watch(distance, (d) => {
  clearTimeout(lookTimer); looked.value = false
  if (d === 1) lookTimer = setTimeout(() => { looked.value = true }, 1500)
}, { immediate: true })
watch([distance, looked, () => marks.buffering], ([d, seen, buffering]) => {
  if (!inWindow.value) began.value = false
  else if (d <= 0 || (seen && !buffering)) began.value = true
}, { immediate: true })
const idx = ref(0)
const failed = computed(() => idx.value >= chain.length)
const run = computed(() => audience.value && worldRuns.value && began.value && !failed.value)
const url = computed(() => chain[idx.value] || '')

const video = ref(null)
const shown = ref(false)

function release(v) {
  if (!v) return
  try { v.pause(); v.removeAttribute('src'); v.load() } catch { /* gone */ }
}
// before v-if takes the element away: stop its fetch and free its decoder
watch(run, (on) => { if (!on) { shown.value = false; release(video.value) } }, { flush: 'pre' })

function start() {
  const v = video.value
  if (!v || !isActive.value) return
  v.muted = true
  if (v.currentTime > 0.01) { try { v.currentTime = 0 } catch { /* not seekable yet */ } }
  v.play().catch(() => { /* the still stays */ })
}
function rest() {
  const v = video.value
  shown.value = false
  if (!v) return
  v.pause()
  try { v.currentTime = 0 } catch { /* not seekable yet */ }
}
watch(isActive, (on) => { if (on) nextTick(start); else rest() })
watch([run, url], ([on]) => { if (on) nextTick(start) })

// the loop takes over from the still once a frame of it has been presented
function onPlaying() {
  const v = video.value
  if (!v) return
  const show = () => { if (isActive.value && !v.paused) shown.value = true }
  if (typeof v.requestVideoFrameCallback === 'function') v.requestVideoFrameCallback(show)
  else requestAnimationFrame(() => requestAnimationFrame(show))
}
function onError() {
  const v = video.value
  if (!v || !v.getAttribute('src')) return   // the src just removed by release()
  shown.value = false
  idx.value += 1
}
onBeforeUnmount(() => { clearTimeout(lookTimer); release(video.value) })
</script>

<template>
  <div class="lw-tile">
    <img :src="stillUrl" :alt="alt">
    <video v-if="run" ref="video" :src="url" :class="{ on: shown }" muted loop playsinline preload="auto"
      disablepictureinpicture disableremoteplayback aria-hidden="true" tabindex="-1"
      @playing="onPlaying" @error="onError" />
  </div>
</template>
