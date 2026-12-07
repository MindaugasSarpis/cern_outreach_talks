<script setup>
import { watch, onUnmounted } from 'vue'
import { useNav, useSlideContext } from '@slidev/client'

// <ClickPose :at="1" pose="hlt2" :flight="3.5" />: from click `at` on, the camera flies (`flight` s) to `pose` (a
// named pose, a station or [x, y, z], with `dist`, `yaw`, `pitch` if given) and stays; below that click the slide's
// own `space` holds. MasterTalk, 7 Dec 2026 (the data chain's merged trigger slide: HLT1, then on the click the
// buffer and HLT2, the camera following our packet). The engine's own per-click move, `space.stops`, hides the
// slide's layout at a stop (its record's HUD has the screen), and a `path` overrides a stop's pose, so this calls
// the engine's documented `space.setPose` itself, just after the engine has applied the slide's pose for the click,
// with the slide's own `space` (so its rates, ambient and steadiness stay as they are) and the click's place.
const props = defineProps({
  at: { type: Number, default: 1 },
  pose: { type: [String, Array], required: true },
  dist: { type: Number, default: undefined },
  yaw: { type: Number, default: undefined },
  pitch: { type: Number, default: undefined },
  flight: { type: Number, default: 3.5 },
})
const { $renderContext, $page } = useSlideContext()
const nav = useNav()
const page = () => $page?.value ?? $page
const live = () => $renderContext?.value === 'slide' && !nav.isPresenter?.value && !nav.isPrintMode?.value
let timer = 0
function go() {
  const sp = globalThis.__stage?.space
  if (!sp?.setPose || nav.currentSlideNo?.value !== page()) return
  const fm = nav.slides?.value?.[page() - 1]?.meta?.slide?.frontmatter?.space || {}
  const p = { ...fm, at: props.pose, flight: props.flight }
  for (const k of ['dist', 'yaw', 'pitch']) { if (props[k] != null) p[k] = props[k]; else delete p[k] }
  delete p.path
  sp.setPose(p, { key: nav.currentSlideNo.value })
}
watch(() => [nav.currentSlideNo?.value, nav.clicks?.value], ([n, k]) => {
  clearTimeout(timer)
  if (n !== page() || !live() || (k || 0) < props.at) return
  timer = setTimeout(go, 40)   // after the engine's own apply() for this click (Stage.vue watches the clicks too)
}, { immediate: true })
onUnmounted(() => clearTimeout(timer))
</script>

<template><span class="click-pose" aria-hidden="true" /></template>
