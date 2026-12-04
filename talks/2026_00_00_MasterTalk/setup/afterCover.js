import { ref } from 'vue'

// Innoday's setup/afterCover.js, cut down to its `disk` latch: the funnel's CMB
// picture (funnel.js warmDisk: a 2048² decode and its upload) waits until the
// cover is behind. The cover's five-quark form flies in over 3 s on a clock that
// a long task freezes rather than skips, so a stall there shows (Innoday's owner,
// 14 Oct: "slight lag on cover slide animation"), nor in the zoom clip (slide 2) or
// the fade to the web's slide (3): <WebTakeover> flips it once the still copy of the picture stands, in
// the 0.45 s it holds before the dissolve, so the stall does not show. The step to
// slide 4 flips it if the takeover did not run; a page opened past the cover flips
// it at once. router.beforeEach, not 'hashchange': Vue Router's hash mode moves
// with pushState.
function latch() {
  const on = ref(false), waiting = new Set()
  return {
    on,
    // run fn once the latch flips (now, if it has); returns an unsubscribe
    when(fn) {
      if (on.value) { fn(); return () => {} }
      waiting.add(fn)
      return () => waiting.delete(fn)
    },
    flip() {
      if (on.value) return
      on.value = true
      for (const fn of [...waiting]) { waiting.delete(fn); try { fn() } catch (e) { console.warn('afterCover:', e) } }
    },
  }
}
export const disk = latch()

const slideOf = (path) => Number((/^\/(?:presenter\/)?(\d+)/.exec(path || '') || [])[1] || 1)

// MasterTalk B3 (4 Dec, notes/storyboard-v2.md "The setup/ files"): the slide the decode waits for is no
// literal now. `from()` gives it at run time (main.ts: the slide before the morph's source slide, i.e. the
// Cassini clip under which the world rests black, found from <FunnelMorph>'s own slide; null until that slide
// has mounted). The latch flips on the route reaching it or any later slide; a page opened at or past it
// flips it as soon as the slide is known (check(), which <FunnelMorph> calls on mount). Opened before it (the
// web's takeover, slide 3) it waits: the 2048² decode and upload must not stall the takeover.
let warmFrom = () => null
export function checkAfterCover(n) {
  const at = warmFrom()
  if (at != null && n >= at) disk.flip()
}
export function armAfterCover(router, from) {
  if (from) warmFrom = from
  if (typeof window === 'undefined') return disk.flip()
  router?.beforeEach?.((to) => checkAfterCover(slideOf(to.path)))
}
export const currentSlide = () => slideOf(globalThis.location?.hash?.slice(1))
