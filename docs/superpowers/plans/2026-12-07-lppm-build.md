# LPPM2026 deck: build plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build `talks/2026_12_21_LPPM` as the approved 10-slide, ~11.5-minute deck: a pentaquark cover, the LHCb Week aftermovie, the globe, LHCb, four SciFi/LIS slides, LDFK's honeycomb, the hall still.

**Architecture:** One Slidev deck on slidev-addon-stage v1.0.0-rc.7 (rc.8 when Home says), one world (`public/data/space.json`) with four stations (`cover`, `globe`, `lhcb`, `lis`), talk-owned builders lifted from MasterTalk (same engine) and LDFK, each copied with a provenance header; two clips on the talk's own release.

**Tech Stack:** Slidev 52, slidev-addon-stage / slidev-addon-videos (v1.0.0-rc.7), three.js builders, Vue 3, `pnpm talk` (check, lint, map, review, record, ready), the `slidev-videos` CLI.

**Spec:** `docs/superpowers/specs/2026-12-07-lppm-design.md` (approved 7 Dec 2026). Brief and Decisions: `talks/2026_12_21_LPPM/CLAUDE.md`.

## Global Constraints

- Every command runs from the worktree root `.claude/worktrees/lppm`, with `~/micromamba/envs/outreach_talks/bin` first on PATH; heavy renders (review shots, record, encodes) inside `flock /tmp/slidev-stage-shots.lock`.
- Never edit `talks/2026_00_00_MasterTalk` or `talks/2026_12_02_LDFK`; copy, and start each copied file with `// Lifted <date> from talks/<dir>/<path> @ <short sha>; <what changed>`.
- On screen only: the cover's "LHCb in Lithuania" and "Mindaugas Šarpis, Vilnius University"; "SciFi" (slide 5); "LIS" (slide 8); first names on the honeycomb; tiny credits on slide 10. No numbers anywhere on screen.
- Sound: the aftermovie's own track only. `stage.sound: { hum: false, flight: false, clip: false }`; no `<StageSoundtrack>`, no sfx.
- Transitions: headmatter `transition: none`, `videos.transition: fade`; a change of place is a fade through black (`<BlackDip />`); no dust, no `advance-on-end`.
- Grain budget ≤ 600 000 per slide, forms on screen together counted; `stage.options.maxBufferWidth: 1920`; `stage.motion: floor`.
- Notes: one line on the picture, `Sources:`, `(~N min)`; facts ids in a separate `<!-- facts: … -->` comment before the notes comment. No spoken script.
- Pin: v1.0.0-rc.7 now; when Home announces rc.8, `pnpm talk pin lppm v1.0.0-rc.8`, then restore any `path: /packages/stage` key pnpm strips from other talks' blocks in `pnpm-lock.yaml`, and rerun `pnpm talk check lppm`.
- Commit by path after each task (`git add talks/2026_12_21_LPPM …`), push `talk/lppm`; never main.

## Review Focus

1. Stepping back (←) across every slide: forms of a later slide must not linger, the aftermovie must restart cleanly. Test: Task 8's burst shots run backward over slides 10 → 1.
2. The aftermovie's end: it holds its last frame and waits for the press (no `advance-on-end`); a press mid-clip moves on, as the presenter chose. Test: Task 3's lint (ADVANCE) and Task 8's burst over slide 2's end.
3. A Mac on battery or with Zoom sharing: the LHCb slide (heaviest) must hold frame rate. Test: Task 8 records slide 4 and writes the Mac rehearsal item into Status.
4. A slow or offline venue network: clips must come from the venue zip. Test: Task 8 runs `pnpm talk ready lppm` (preflight, `venue --dry-run`).
5. Zoom's video-optimised share: thin grains and small names blur. Test: Task 8's re-encode at 1280×720 ~1.5 Mbps, judged by the review subagent for slides 3, 4, 5, 8, 9.

---

### Task 1: Headmatter, the world's stations and the lifted builders

**Files:**
- Modify: `talks/2026_12_21_LPPM/deck.md` (headmatter; delete the scaffold's sample slides)
- Modify: `talks/2026_12_21_LPPM/public/data/space.json` (stations `cover`, `globe`, `lhcb`, `lis`)
- Modify: `talks/2026_12_21_LPPM/setup/main.ts`
- Create (copies, provenance header each): `setup/kgrains.js`, `setup/pentaquark.js`, `setup/globe.js`, `setup/BlackDip.vue` from MasterTalk; `public/data/globe.json`, `public/figures/person_grains.png` from MasterTalk; `public/data/lis-module.bin` from LDFK

**Interfaces:**
- Produces: builder types `kpentaquark` (name `pq`), `collab-globe` (name `globe`), the kit's `detector`/`supports`/`floor`/`emblem` via `plugins: [lhcb]` (names `det`, `cradles`, `cavern`, `person`), `detector` on `data/lis-module.bin` (name `lis`); global component `<BlackDip />`; step names `pq`, `globe`, `det`, `lis` used by every later task.

- [ ] **Step 1:** Write the headmatter: MasterTalk's `transition`, `videos` (release `videos-2026-12-21-lppm`, `fit: cover`, `transition: fade`), `stage` block (`palette: { base: blue, bg: '#000206' }`, `sound` all false, `options` as MasterTalk's with `maxBufferWidth: 1920`, `plugins: [lhcb]`, `check: { lang: en }`, `motion: floor`), `title: LHCb in Lithuania`, `duration: 15min`, `lang: en`; headmatter `steps: { pq: 0, globe: 0, det: 0, lis: 0 }`. Leave one placeholder slide.
- [ ] **Step 2:** Add the four stations to `space.json`: `cover` = MasterTalk `paper`'s `kpentaquark` alone (not flat, `spread` 1.1, at the station's centre); `globe` = MasterTalk's `globe` station verbatim; `lhcb` = MasterTalk's `opening` station without `lhc-collision`; `lis` = LDFK's `lis` station verbatim. Positions far apart (e.g. x = 0, 200, 400, 600).
- [ ] **Step 3:** Run `pnpm talk check lppm`. Expected: FAIL in stage:check naming the unregistered types `kpentaquark` and `collab-globe`.
- [ ] **Step 4:** Copy the files listed above; register in `setup/main.ts` exactly as MasterTalk does: `installKGrains`, `installPentaquark`, `installGlobe`, `app.component('BlackDip', BlackDip)`. No `setLhcbTracks` (no collision here).
- [ ] **Step 5:** Run `pnpm talk check lppm`. Expected: lockfile ok, videos:check ok, stage:check ok, build ok.
- [ ] **Step 6:** Commit `lppm: the world's four stations and the builders lifted from MasterTalk and LDFK`; push.

### Task 2: Clips on the talk's release

**Files:**
- Modify: `talks/2026_12_21_LPPM/videos/manifest.toml`

**Interfaces:**
- Produces: `lhcb_week_aftermovie.mp4` (2:28, its own sound), `lis_flag_50.mp4` (16.4 s, silent), served from release `videos-2026-12-21-lppm`.

- [ ] **Step 1:** Copy the two `[[videos]]` entries from `talks/2026_12_02_LDFK/videos/manifest.toml` (raw names, encode settings, provenance text).
- [ ] **Step 2:** Run `pnpm -C talks/2026_12_21_LPPM videos:check`. Expected: both clips named, raws found in `videos/raw/` (or `videos:sync` lists what to fetch).
- [ ] **Step 3:** `flock /tmp/slidev-stage-shots.lock pnpm talk render -- pnpm -C talks/2026_12_21_LPPM videos:encode`, then `pnpm -C talks/2026_12_21_LPPM videos:publish --only lhcb_week_aftermovie.mp4,lis_flag_50.mp4` (skill talk-videos; never the flag combination it warns about).
- [ ] **Step 4:** Run `pnpm -C talks/2026_12_21_LPPM videos:preflight`. Expected: both clips pass (≤1920, H.264, AAC, −16 LUFS for the aftermovie).
- [ ] **Step 5:** Commit the manifest; push.

### Task 3: Slides 1–2, the cover and the aftermovie

**Files:**
- Modify: `talks/2026_12_21_LPPM/deck.md`
- Create: `talks/2026_12_21_LPPM/styles/index.css` (the cover's title and name line only)

**Interfaces:**
- Consumes: station `cover`, step `pq`; clip `lhcb_week_aftermovie.mp4`.

- [ ] **Step 1:** Slide 1: `space` at `cover` (dist so the pentaquark fills the right half, `dim: 0`, `ambient: 0`), `steps: { pq: 1 }`; the title "LHCb in Lithuania" and the line "Mindaugas Šarpis, Vilnius University", left, white, no kicker. Notes: picture line, `(~0.3 min)`.
- [ ] **Step 2:** Slide 2: `<VideoPlayer src="lhcb_week_aftermovie.mp4" :controls="false" transition="fade" />`, world black under it (`dim: 1`), `steps: { pq: 0 }`; holds its last frame. Facts `lhcb-week-vilnius`, `lhcb-week-vilnius-attendance-sources`. `(~2.5 min)`.
- [ ] **Step 3:** Run `pnpm talk lint lppm`. Expected: exit 0 (no TEXT on slide 2, cover words allowed, no ADVANCE).
- [ ] **Step 4:** Run `pnpm talk check lppm`. Expected: ok.
- [ ] **Step 5:** Commit; push.

### Task 4: Slides 3–4, the globe and LHCb

**Files:**
- Modify: `talks/2026_12_21_LPPM/deck.md`

**Interfaces:**
- Consumes: stations `globe`, `lhcb`; steps `globe`, `det`; `<BlackDip />`.

- [ ] **Step 1:** Slide 3: `<BlackDip />`, MasterTalk slide 30's `space.path` with `at: globe`, `steps: { globe: 1 }`; no number (MasterTalk's `1 891` is dropped). Facts `lhcb-collaboration-sep-2026`, `lhcb-vilnius-joined`, `lhcb-vilnius-associate-institute`. `(~1.5 min)`.
- [ ] **Step 2:** Slide 4: `<BlackDip />`, MasterTalk slide 13's `space.path` re-based on station `lhcb`, `steps: { globe: 0, det: 1 }`; no `<Crossing>`, `<Clock>` or soundtrack; no numbers (MasterTalk's 100 m and 18.8 m dropped). `(~1.5 min)`.
- [ ] **Step 3:** Run `pnpm talk check lppm` and `pnpm talk lint lppm`. Expected: both exit 0; stage:check reports slide 4's grains ≤ 600 000.
- [ ] **Step 4:** Commit; push.

### Task 5: Slides 5–7, SciFi in LHCb, the photo, the flag

**Files:**
- Modify: `talks/2026_12_21_LPPM/deck.md`
- Modify: `talks/2026_12_21_LPPM/public/data/space.json` (a second detector part map, `scifi` white, the rest faint, as LDFK's `det` station's `parts`)
- Create: `talks/2026_12_21_LPPM/public/figures/scifi.jpg` (copy of LDFK's; its `assets/photos/photos.toml` entry already exists)

**Interfaces:**
- Consumes: station `lhcb`, step `det` (step 2 = the SciFi-only look, added here); clip `lis_flag_50.mp4`.

- [ ] **Step 1:** Slide 5: the camera moves in on the SciFi stations from slide 4's last pose; `steps: { det: 2 }`; the word "SciFi" beside them. Facts `lhcb-scifi`, `lhcb-scifi-layout`, `lhcb-vilnius-scifi-lis`. `(~1 min)`.
- [ ] **Step 2:** Slide 6: `scifi.jpg` full bleed, world black. `(~0.5 min)`.
- [ ] **Step 3:** Slide 7: `<VideoPlayer src="lis_flag_50.mp4" muted :controls="false" transition="fade" />`, world black. Facts `lhcb-scifi-lis`, `lhcb-vilnius-scifi-lis`. `(~0.7 min)`.
- [ ] **Step 4:** Run `pnpm talk check lppm` and `pnpm talk lint lppm`. Expected: exit 0.
- [ ] **Step 5:** Commit; push.

### Task 6: Slide 8, the module's end and the light pulse (prototype, owner's gate)

**Files:**
- Create: `talks/2026_12_21_LPPM/setup/lispulse.js`
- Modify: `talks/2026_12_21_LPPM/setup/main.ts`, `public/data/space.json` (station `lis`: add `{ "type": "lis-pulse", "name": "pulse", "src": "data/lis-module.bin", "scale": 8 }` beside the `detector`), `deck.md`

**Interfaces:**
- Consumes: `state`, `listen`, `material`, `PLACE` from `setup/kgrains.js`; the bin format (little-endian Int16 `[x, y, z, group]` in mm; group 5 = the LIS block, group 7 = the LIS fibres across the mats; `talks/2026_12_02_LDFK/bake/lis_module.py`).
- Produces: `export function installLisPulse(registerBuilder): void`, builder type `lis-pulse`, step name `pulse` (0 off; 1 the block and fibres lit; 2 a light packet runs from the block along the fibres, every 2.5 s).

- [ ] **Step 1:** Slide 8 in `deck.md`: `space` at `lis` (LDFK slide 11's pose), `steps: { det: 0, lis: 1, pulse: 1 }`, one click to `pulse: 2`; the word "LIS" by the block. Facts `lhcb-scifi-lis`, `lhcb-scifi-lis-vcsel`. `(~1.5 min)`.
- [ ] **Step 2:** Run `pnpm talk check lppm`. Expected: FAIL, stage:check names the unknown type `lis-pulse`.
- [ ] **Step 3:** Implement `installLisPulse` in `setup/lispulse.js`: load the bin, keep groups 5 and 7, order fibre points by path distance from the block, draw them as grains in the `detector`'s frame (same `scale`), brightness `exp(-((d - v·t) / w)²)` with v so a packet crosses in ~1.2 s, w ≈ 4 cm; register in `main.ts`.
- [ ] **Step 4:** Run `pnpm talk check lppm`. Expected: ok.
- [ ] **Step 5:** `flock /tmp/slidev-stage-shots.lock pnpm talk review lppm` with a burst on slide 8; a talk-verify subagent judges whether the pulse reads as light running along the fibres.
- [ ] **Step 6:** Commit; push; send the owner the slide-8 burst (contact sheet) with one question: "does the pulse read as the light injection system at work?" Do not build on the pulse until he answers (house rule §4.2); the rest of the plan does not depend on it.

### Task 7: Slides 9–10, the honeycomb and the hall

**Files:**
- Create (copies, provenance header): `setup/HexTile.vue`, `setup/HexTeam.vue`, `setup/team.ts`, `public/team/*.jpg` (all 19) from LDFK; `public/figures/lw_hall.jpg` from LDFK
- Modify: `setup/main.ts` (`app.component('HexTile', HexTile)`, `app.component('HexTeam', HexTeam)`), `deck.md`

**Interfaces:**
- Consumes: `<HexTeam :year :until :size />` as in LDFK's slide 6.

- [ ] **Step 1:** Slide 9: `<HexTeam :year="[2024, 2025, 2026, 2027][$clicks]" :until="2027" :size="108" />`, `clicks: 3`, world black; the tiles show first names only (drop the role line in the copy). Facts `lhcb-vilnius-students`, `lhcb-vilnius-racz`, `lhcb-vilnius-work`. `(~2 min)`.
- [ ] **Step 2:** Slide 10: `lw_hall.jpg` full bleed; `.credits` in tiny print for anything `assets/photos/photos.toml` says needs a credit (none for CERN's). `(~0.5 min)`.
- [ ] **Step 3:** Run `pnpm talk lint lppm` and `pnpm talk check lppm`. Expected: both exit 0; lint's timing sums to ≤ 15.75 min.
- [ ] **Step 4:** Commit; push.

### Task 8: Review, Zoom test, plates, ready

**Files:**
- Modify: `talks/2026_12_21_LPPM/CLAUDE.md` (Arc, Figures, Talk-owned code, Status with the Mac checklist)

- [ ] **Step 1:** `pnpm talk map lppm`. Expected: 10 slides, ~11.5 min timed.
- [ ] **Step 2:** `flock /tmp/slidev-stage-shots.lock pnpm talk review lppm`, plus bursts forward 1 → 10 and backward 10 → 1; a talk-verify subagent reads the contact sheets and metrics. Expected: no high finding, no form left from another slide.
- [ ] **Step 3:** `flock … pnpm talk record lppm`; re-encode slides 3, 4, 5, 8, 9 at 1280×720, ~1.5 Mbps H.264 (`pnpm talk render -- ffmpeg …`); the subagent judges legibility; raise grain `size` or exposure where it reads as mush; repeat Step 2 for changed slides.
- [ ] **Step 4:** `flock … pnpm talk record lppm --plates`; `pnpm -C talks/2026_12_21_LPPM videos:publish --only <the plates>`.
- [ ] **Step 5:** Write Status: the Mac checklist (Chrome, HDMI as sound output before opening, Zoom "Share sound" + "Optimize for video clip", the venue zip from the Pages site on the Mac, slide 4 start-to-end-and-back with Zoom sharing, result logged), the PDF fallback (`pnpm -C talks/2026_12_21_LPPM export`).
- [ ] **Step 6:** `pnpm talk ready lppm`. Expected: exit 0, nothing skipped.
- [ ] **Step 7:** Commit; push; ask Home (send_message @parent) for main before any deploy.
