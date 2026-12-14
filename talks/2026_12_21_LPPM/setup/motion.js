// LPPM's own (14 Dec 2026): what <LoopTile> (slide 3) and <SlowDrift> (slide 8) read before they move.
//   - the page's marks on <html>, read through one MutationObserver for the page: the stage's layer
//     (data-stage-layer, slidev-addon-stage README, "When the world cannot run") and the videos addon's
//     data-video-buffering (set while the current slide's clips are short of their buffer)
//   - whether this copy of the slide is the audience's view: not print or PDF export (?print, html.print),
//     not the overview, the presenter window or its next-slide preview (Slidev's render context)
import { reactive, computed } from 'vue'
import { useSlideContext, useNav } from '@slidev/client'

const marks = reactive({ layer: '', buffering: false })
let observing = false
function observe() {
  if (observing || typeof document === 'undefined') return
  observing = true
  const html = document.documentElement
  const read = () => { marks.layer = html.dataset.stageLayer || ''; marks.buffering = html.dataset.videoBuffering != null }
  read()
  new MutationObserver(read).observe(html, { attributes: true, attributeFilter: ['data-stage-layer', 'data-video-buffering', 'class'] })
}

export function pageMarks() {
  observe()
  return marks
}

// a file under public/ at the deck's base (a prop's string is not rewritten as a markdown <img src> is)
export const publicUrl = (p) => `${import.meta.env.BASE_URL || '/'}${String(p).replace(/^\//, '')}`

const PRINTING = typeof location !== 'undefined' && (/[?&]print\b/.test(location.search) || !!document.documentElement?.classList.contains('print'))

// true where this copy of the slide is the one the audience sees
export function useAudienceView() {
  const { $renderContext } = useSlideContext()
  const { isPrintMode } = useNav()
  return computed(() => !PRINTING && !isPrintMode?.value && $renderContext.value === 'slide')
}
