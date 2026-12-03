# MasterTalk, Act 1 ("Out") Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** MasterTalk restructured as the 90-minute seminar, with Act 1 (from FTMC out to the cosmic web, real stops on the way, the web becoming grains) built, recorded and deployed on engine rc for the owner to watch.

**Architecture:** The talk (outreach_talks, `talk/mastertalk`) is brought up to main and pinned to engine v1 rc; Act 1 is clip-led (the owner's SpaceEngine zoom with real NASA/ESA stops cut in) with the stage world as glue; the one engine piece Act 1 needs, the frame-to-grains `takeover`, becomes the engine's first element (presentation_tools, `feat/engine-v1`, rc.2). Acts 2–5 and the close stand as one still each until built.

**Tech Stack:** Slidev + slidev-addon-stage/slidev-addon-videos (engine v1 rc), three.js, the `slidev-videos` CLI (clips, publish, venue zip), `pnpm talk` (outreach_talks `scripts/talk.py`), ffmpeg, Playwright.

**Spec:** `docs/superpowers/specs/2026-12-03-mastertalk-seminar-design.md` (this worktree); engine: `presentation_tools/.claude/worktrees/engine-v1/docs/superpowers/specs/2026-12-02-engine-v1-design.md`.

## Global Constraints

- outreach_talks house rules (root `CLAUDE.md`): no title or section slides, titles or statements; on screen only numbers with their unit or a word naming them, and a name of a word or two for a thing shown; white or light blue, never gold; licence credits in tiny print on the last slide; one worktree per talk (`.claude/worktrees/mastertalk`), the main checkout stays on `main`; never merge `pnpm-lock.yaml` by hand (take main's, `pnpm install`, commit); facts from `pnpm talk facts search` first; `pnpm talk lint` before handing back; "deployed" only after the Pages run is green and the URL returns 200.
- No `advance-on-end` on any clip (lint ADVANCE). No speaker-notes writing (owner, 24 Oct): keep existing notes and fact ids.
- English, general public. No marketing lines in any caption, label or note.
- Real imagery where it exists; NASA/ESA public domain or CC with credit; no `mars_surface.mp4` (licensed).
- Video: web tier (≤1920 H.264 ≤10 Mbps, AAC, −16 LUFS); a re-cut clip gets a new name.
- 1920×1080 is the target screen; every 3D slide has a recorded plate.
- Heavy renders through `pnpm talk render -- …` (or `flock /tmp/slidev-stage-shots.lock`), one at a time.
- Toolkit repo is `MindaugasSarpis/presentation_tools` (renamed; `github:MindaugasSarpis/slidev-videos#…` still resolves); engine work only in `presentation_tools/.claude/worktrees/engine-v1` on `feat/engine-v1`.
- Commits end with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.

## Review Focus

1. The talk opened from the venue zip on the Mac (file://), not only the web → Act 1's clips and the takeover play from local files. Test in Task 6 (`pnpm venue`, open over file://, slides 1–N of Act 1 play).
2. A venue laptop without WebGL2 → the takeover slide shows its plate, never a bare still. Test in Task 6 (`talk shots --force no-webgl2` on the takeover slide).
3. The 4 min 27 s zoom streamed on a slow link → it plays without stalling at 1080p web tier (≤10 Mbps). Test in Task 3 (`videos:preflight` passes; bitrate in the encode report).
4. Pressing ahead mid-zoom (the presenter skips) → the next slide comes at once, the clip does not keep its sound. Test in Task 5 (a shots/venue check: press during the zoom, next slide current, previous clip paused).
5. The deck's acts 2–5 still placeholders → the deck still runs start to end without errors or empty slides. Test in Task 5 (`pnpm talk check` and a full shots pass).

---

### Task 1: Bring the talk up to main and onto engine rc.1

**Files:**
- Modify: `talks/2026_00_00_MasterTalk/package.json`, `pnpm-lock.yaml` (via the pin verb), `scripts/talk.py` (only if `pin` rejects a pre-release tag), `tests/test_talk*.py` (the matching test)

**Interfaces:**
- Produces: `talk/mastertalk` containing origin/main; the talk pinned to `v1.0.0-rc.1` for both addons.

- [ ] **Step 1:** In the worktree: `git fetch origin && git merge origin/main` (204 commits); resolve conflicts keeping main's shared files and the talk's own `talks/2026_00_00_MasterTalk/**`; `pnpm-lock.yaml` by the house rule.
- [ ] **Step 2:** `pnpm talk pin mastertalk v1.0.0-rc.1`. If it refuses the `-rc.1` suffix: extend the tag pattern in `scripts/talk.py` to accept `vX.Y.Z` and `vX.Y.Z-rc.N`, with a test (`pin` accepts `v1.0.0-rc.1`, still refuses `v1.0`), then pin.
- [ ] **Step 3:** `pnpm talk check mastertalk` → exit 0 (the pilot's stations still build on rc.1; fix what the toolkit moves broke, nothing else).
- [ ] **Step 4:** Commit.

### Task 2: The talk's notes say what it is now

**Files:**
- Modify: `talks/2026_00_00_MasterTalk/CLAUDE.md` (Brief, Status, Decisions), `notes/master.md` (a header pointing to the new spec; the 26 Oct plan stays as history), root `CLAUDE.md` talk table row for MasterTalk

**Interfaces:**
- Produces: the Brief that every later act reads.

- [ ] **Step 1:** Brief: 90-minute seminar, general public, English, no date (maybe the Vilnius Lyceum, weeks or early 2027), the six acts and their moments (spec §4), the owner's words of 2–3 Dec quoted, the decisions of spec §9.
- [ ] **Step 2:** Root CLAUDE.md row: `2026_00_00_MasterTalk` → "the 90-min seminar (general public, English), built act by act on engine v1; the test bench". Keep the file under 12 KB.
- [ ] **Step 3:** Commit.

### Task 3: Act 1's footage, licensed and published

**Files:**
- Modify: `talks/2026_00_00_MasterTalk/videos/manifest.toml`, `assets/photos/photos.toml` (stills), `research/facts.jsonl` (new scale numbers)
- Create: `talks/2026_00_00_MasterTalk/notes/act1.md` (the storyboard and the asset/licence table)

**Interfaces:**
- Produces: clip names Act 1 uses (exact names recorded in `notes/act1.md`), each on the talk's release or the shared library; a facts id per on-screen number.

- [ ] **Step 1:** Storyboard in `notes/act1.md`: the zoom `nftmc_zoom.mp4` (267 s, `videos/raw/spaceengine/`) as the spine, the stops cut in at the matching scale (Mars: NASA public-domain rover/orbiter footage found with `slidev-videos discover`; Saturn: `cassini_grand_finale.mp4`; deep sky: `webb_reel.mp4`), the zoom resumed after each stop (`scripts/remap_zoom.py` in Karjera shows how to cut/remap the same source and its `.motion.npy`), the web-to-grains at the end; one number per scale (with unit), each with a fact id. Target ~15 min including the stops; each slide ≥ 1 min unless it is a cut.
- [ ] **Step 2:** For every asset: source URL, licence, credit line in the table; no asset without one.
- [ ] **Step 3:** Facts: `pnpm talk facts search` for each number; research and `facts add` what is missing (talk-research skill).
- [ ] **Step 4:** Manifest entries, `pnpm videos:sync`, encodes through `pnpm talk render -- pnpm videos:encode`, `pnpm videos:publish --only <names>`; `pnpm videos:preflight` → no errors; each clip ≤ 10 Mbps.
- [ ] **Step 5:** Commit.

### Task 4 (engine, presentation_tools): the `takeover` element → rc.2

**Files:**
- Create: `packages/stage/elements/takeover/{index.js,README.md}`, `packages/stage/test/takeover.test.mjs`
- Modify: `packages/stage/index.js` (export), `packages/stage/scripts/venue.mjs` + `example/venue.md` (one slide using it), versions → `1.0.0-rc.2`, `CHANGELOG.md`

**Interfaces:**
- Consumes: Innoday's `setup/takeover.js` (`sampleFrame(img, opts)`, the grain placement along lines of sight) and `setup/WebTakeover.vue` (outreach_talks origin/main), engine `registerBuilder`, the plate fallback.
- Produces: `<StageTakeover src="<clip or still>" :n="140000" />` — on the slide after a clip, the clip's last frame becomes grains placed along their lines of sight, then the camera may move; draws in the stage's renderer (no second WebGL context); its plate is recorded like any slide; with no WebGL2 the plate plays.

- [ ] **Step 1: Write the failing tests** — `sampleFrame` on a synthetic 4×4 image returns grains only where luminance > `floor`; the same seed gives the same grains; the element registers with the stage's builder registry; no `new WebGLRenderer` in the element's source.
- [ ] **Step 2:** `node --test packages/stage/test/takeover.test.mjs` → FAIL.
- [ ] **Step 3:** Lift `takeover.js` + `WebTakeover.vue` into the element (best of Innoday/Karjera: Karjera's `LisTakeover` cut-down notes in its CLAUDE.md), on the shared renderer.
- [ ] **Step 4:** Tests pass; venue scenario: the takeover slide shows grains (live) and its plate under `?stage-force=no-webgl2`; full venue suite green.
- [ ] **Step 5:** Versions `1.0.0-rc.2`, CHANGELOG line, push, CI green, tag `v1.0.0-rc.2` (owner approved the act-by-act rc releases, 3 Dec).

### Task 5: Act 1 slides and the seminar's skeleton

**Files:**
- Modify: `talks/2026_00_00_MasterTalk/deck.md`, `setup/main.ts`, `styles/*`
- Create: nothing outside the talk

**Interfaces:**
- Consumes: Task 3's clip names, Task 4's `<StageTakeover>` (after `pnpm talk pin mastertalk v1.0.0-rc.2`).
- Produces: the deck: Act 1 built; Acts 2–5 and the close one still each (a frame from their source, no title text); the pilot's stations kept below the Act 4 still, hidden (`hide: true`), for Acts 3–4 later.

- [ ] **Step 1:** Re-pin to rc.2 (Task 1's command).
- [ ] **Step 2:** Act 1 slides per `notes/act1.md`; `stage.check.lang: en`; `stage.sound.labels` default English; clips end and wait (no advance-on-end); the zoom's numbers as HTML (swappable for a Lithuanian cut).
- [ ] **Step 3:** `pnpm talk lint mastertalk` → 0 errors; `pnpm talk check mastertalk` → exit 0; `pnpm talk review mastertalk` → shots of every slide; look at each: no text beyond the house rule, nothing gold, numbers legible at 1920×1080.
- [ ] **Step 4:** Skip check (Review Focus 4): in a dev build, press → during the zoom: the next slide is current within 0.5 s and the zoom clip is paused.
- [ ] **Step 5:** Commit.

### Task 6: Plates, the zip, deploy, the owner's link

**Files:**
- Modify: `talks/2026_00_00_MasterTalk/CLAUDE.md` (Status), `videos/venue.json` (via `pnpm venue` upload)

- [ ] **Step 1:** `pnpm talk record mastertalk --plates`; `pnpm videos:publish --only <plates>`.
- [ ] **Step 2:** `pnpm talk shots mastertalk --force no-webgl2` on the takeover slide → the plate, not a still (Review Focus 2).
- [ ] **Step 3:** `pnpm venue`; open the zip's `index.html` over file:// in Chromium: Act 1 plays through, the takeover shows (Review Focus 1); upload it (the landing page's ZIP link).
- [ ] **Step 4:** `pnpm talk ready mastertalk` → pass; `pnpm talk deploy mastertalk`; the Pages run green and the URL returns 200.
- [ ] **Step 5:** Tell the owner: the link, Act 1's first and last slide numbers, the zip, what to try (Shift+C, R/L, + - 0, V and [ ]), and the one question that decides Act 1's second pass (e.g. the stops' order or length).
