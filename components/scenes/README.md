# Scene cores

The 3D explainer scenes, each a framework-free ES module that runs in any web
page. The `<Name>Scene.vue` beside `components/` is a thin Slidev wrapper
around each.

## Contract

- Imports only `three` and, optionally, `../kit/sound.js`. No Vue, no
  `@slidev/client`, no `import.meta.env`.
- Exports `create<Name>Scene(canvas, container, opts)` and returns
  `{ setPaused(bool), restart(), dispose() }`.
- Sizes itself to `container` (a ResizeObserver, plus a periodic check,
  because a CSS transform such as Slidev's slide scale is not seen by it),
  owns its `requestAnimationFrame` loop, caps the pixel ratio at 1.5.
- Throws when WebGL2 (or a float render target it needs) is missing. Calls
  `opts.onLost()` when the WebGL context is lost; the host then disposes it
  and shows a still.
- Starts paused. `restart()` puts the story back to time zero;
  `setPaused(false)` runs it.

The wrapper's job: pause when the slide is not active, the tab is hidden or
the view is not live; restart on re-entry; a fallback image (`asset()` from
`../kit/asset.js`) without WebGL2 or under `prefers-reduced-motion`; a
`data-scene` attribute on its root.

## From plain JS or React

The container needs a size and `position: relative` (or absolute); the canvas
fills it.

```jsx
import { useEffect, useRef } from 'react'
import { createTimepixScene } from './scenes/timepix.js'

export function Timepix() {
  const box = useRef(null), cv = useRef(null)
  useEffect(() => {
    let scene
    try { scene = createTimepixScene(cv.current, box.current, { onLost: () => scene?.dispose() }) }
    catch { return }               // no WebGL2: show a still instead
    const vis = () => scene.setPaused(document.hidden)
    scene.restart(); vis()
    document.addEventListener('visibilitychange', vis)
    return () => { document.removeEventListener('visibilitychange', vis); scene.dispose() }
  }, [])
  return (
    <div ref={box} style={{ position: 'relative', width: '100%', aspectRatio: '16/9', background: '#000' }}>
      <canvas ref={cv} style={{ position: 'absolute', inset: 0, width: '100%', height: '100%' }} />
    </div>
  )
}
```

`three` must resolve as a bare import (a bundler, or an import map in a plain
page).

## The scenes

| Module | Export | Options | Shows |
| ---- | ---- | ---- | ---- |
| `timepix.js` | `createTimepixScene` | `onLost`, `sound = true`, `veil` (an element whose opacity darkens two corners early on) | A Timepix chip (256 × 256 pixels of 55 µm) recording a gamma, an electron, a muon and an alpha, then random hits, a click per hit; the camera pulls up from a grazing close-up to the whole matrix over 28 s |
| `pet-ring.js` | `createPetScene` (also `createPetRing`) | `onLost`, `onHit(x)` (a crystal hit; x, in metres, of the crystal across the 82 cm bore, for panning) | A PET ring of 6720 crystals: annihilations send two 511 keV photons back to back, the line between the two crystals stays, and the image of a hot spot builds from the lines over about 35 s |
| `bragg-peak.js` | `createBraggScene` (also `createScene`) | `onLost` | One block of tissue, X-rays in the upper lane and protons in the lower: the X-ray dose highest under the surface and leaving through the far side, the protons' Bragg peak in the tumour 16 cm deep |
| `cloud-chamber.js` | `createCloudChamberScene` | `onLost` | Inside a cloud chamber: supersaturated vapour, a charged particle ionises the gas, droplets grow on the ions into a beaded track; pulling back, alpha, electron and muon tracks as in a real chamber. |
| `magnetic-tracks.js` | `createMagneticTracksScene` | `onLost` | Tracks in a magnetic field: an electron-positron pair curling apart, curvature by momentum, then a particle crossing a lead plate and curving tighter after it (Anderson 1932). |
| `spectral-xray.js` | `createSpectralXrayScene` | `onLost` | Colour X-ray: photons through a wrist-like object onto a pixel chip; first a grey shadow, then each photon's energy sorted into colours, bone, tissue and contrast agent apart (Medipix3, MARS). |
| `touch.js` | `createTouchScene` | `onLost`, `sound = true` | A capacitive touchscreen: electrode grid under glass, a fingertip bends the field, the nearest electrodes light, two fingers, the panel seen whole (CERN 1972/1977). |
| `web.js` | `createWebScene` | `onLost`, `sound = true` | The Web: a link clicked on a page, a request to a far server, the page coming back; pages linked across many servers. |
| `trigger.js` | `createTriggerScene` | `onLost`, `sound = true` | LHCb's trigger: bunch crossings at the collision point, event packets through a filter plane, almost all dissolving, a few into the store; the clicks speed up. |
| `dipole.js` | `createDipoleScene` | `onLost` | An LHC two-in-one dipole: cross-section (coils, yoke, two pipes, opposite fields), counter-running bunches, then the pull-back to the ring's arc. |
