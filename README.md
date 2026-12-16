# CERN Outreach Talks

Monorepo of [Slidev](https://sli.dev) decks for CERN outreach talks.
Shared theme and content components at the root; each talk is a pnpm
workspace under `talks/<name>/`. Videos are handled by the
[slidev-videos](https://github.com/MindaugasSarpis/slidev-videos) package
(CLI + `VideoPlayer` addon + the shared clip library); this repo holds
only decks and per-talk config.

## Talks

| Date       | Path                                   | Deployed |
| ---------- | -------------------------------------- | -------- |
| 2026-04-28 | `talks/2026_04_28_editAI/`             | [link](https://mindaugassarpis.github.io/cern_outreach_talks/2026_04_28_editAI/) |
| 2026-05-11 | `talks/2026_05_11_Sceptics/`           | [link](https://mindaugassarpis.github.io/cern_outreach_talks/2026_05_11_Sceptics/) |
| 2026-07-18 | `talks/2026_07_18_Yaga/`               | [link](https://mindaugassarpis.github.io/cern_outreach_talks/2026_07_18_Yaga/) |
| 2026-09-10 | `talks/2026_09_10_WorldOfParticles/`   | [link](https://mindaugassarpis.github.io/cern_outreach_talks/2026_09_10_WorldOfParticles/) |
| 2026-09-15 | `talks/2026_09_15_Startertalk/`        | [link](https://mindaugassarpis.github.io/cern_outreach_talks/2026_09_15_Startertalk/) |
| 2026-10-21 | `talks/2026_10_21_OpenData/`           | [link](https://mindaugassarpis.github.io/cern_outreach_talks/2026_10_21_OpenData/) · given |
| 2026-10-23 | `talks/2026_10_23_Innoday/`            | [link](https://mindaugassarpis.github.io/cern_outreach_talks/2026_10_23_Innoday/) · given |
| 2026-10-26 | `talks/2026_10_26_UzsikraukKarjerai/`  | [link](https://mindaugassarpis.github.io/cern_outreach_talks/2026_10_26_UzsikraukKarjerai/) · filmed |
| 2026-11-18 | `talks/2026_11_18_Tokyo/`              | [link](https://mindaugassarpis.github.io/cern_outreach_talks/2026_11_18_Tokyo/) |
| (no date)  | `talks/2026_00_00_MasterTalk/`         | [link](https://mindaugassarpis.github.io/cern_outreach_talks/2026_00_00_MasterTalk/) |

Index of all talks: https://mindaugassarpis.github.io/cern_outreach_talks/

## New machine

The two repos sit side by side in one directory, `$OUTREACH_ROOT`; the rest
is made from them.

```bash
mkdir talks && cd talks            # on a cluster: a directory on the shared filesystem
git clone https://github.com/MindaugasSarpis/cern_outreach_talks outreach_talks
git clone https://github.com/MindaugasSarpis/slidev-videos
outreach_talks/scripts/bootstrap.sh --dry-run   # every action it would take
outreach_talks/scripts/bootstrap.sh             # on a cluster: OUTREACH_PREFIX=/scratch/$USER/micromamba first
```

`scripts/bootstrap.sh` can run again at any time; what is there already stays. It

- makes the micromamba env from `env.yaml` under `$OUTREACH_PREFIX` (default
  `~/micromamba`, package cache included, so scratch space works where the
  home directory is small) and installs the slidev-videos CLI from the
  checkout beside this repo (`pip install -e`);
- runs `pnpm install` in both repos and fetches the headless Chromium the
  stage tools drive. When the home directory is on another filesystem than
  the repos, the browsers and the pnpm store go to `$OUTREACH_ROOT/.cache/`,
  and the store also into pnpm's own global config (`pnpm config set
  store-dir … --location=global`), so a plain `pnpm install` uses it too;
- picks the render backend (Slurm if `sbatch` is there, HTCondor if
  `condor_submit` is, else this machine) and the WebGL backend: a native
  NVIDIA driver, WSL's GPU through Mesa's d3d12 driver (`--mesa-d3d12` fetches
  it, about 250 MB), else llvmpipe;
- writes all of it to `~/.config/outreach_talks/env`;
- prints the optional Claude Code permission rules. It never writes
  `~/.claude/settings.json` or a hook: add the rules by hand if you want them.

Then Claude: run `claude` once and `/login`. Every session starts with
Remote Control under its own name, so the phone app lists it, and runs in its
own window of the tmux session `talks`:

```bash
cd outreach_talks
pnpm talk session scheduler     # coordinates the others: outreach_talks, with --add-dir ../slidev-videos
pnpm talk session tools         # the toolkit, in ../slidev-videos
pnpm talk session opendata      # one per active talk, in its worktree (made if missing)
tmux attach -t talks
pnpm talk sessions              # the windows, each with its line in $OUTREACH_STATE/status.md
```

`session` on a window that is open already prints the attach command. A
parked talk's session writes its Status and its status line and commits;
then its window is closed (`/exit` in Claude, or `tmux kill-window -t
talks:<slug>`). `pnpm talk session <talk>` opens it again later.

On a cluster, compute nodes may have no internet. The sessions run on a
login or dev node, and renders (shots, recordings, encodes, frame strips) go
to the compute nodes through `pnpm talk render -- <command>`: srun with a GPU
where the cluster has GPUs, or `condor_run` on HTCondor (it writes the submit
file and waits for the job; the job runs in the current directory, so the
repos must be on a filesystem the execute nodes see). `pnpm talk shots`,
`record` and `safe` go through the same slot themselves. On one machine
renders run one at a time under a lock instead: the holder is written beside
it (`<lock>.who`: pid, worktree, talk, verb, start), a waiter says who holds
it and for how long, and waiters queue by priority (tickets in `<lock>.q/`:
deploy and ready first, then record and pptx, then shots and review, then
the rest; `render --priority N` sets it). A bare `flock <lock> cmd` by hand
still excludes and is excluded, it only does not queue. `--wait-max S` on any
verb that renders gives up after S seconds with exit 75 (`TALK_WAIT_MAX` sets
a default); `pnpm talk sessions` shows the holder and the queue.

The settings (`pnpm talk config` shows each with where it came from; the
environment wins over `~/.config/outreach_talks/env`, the file over the
defaults, and every line of the file also reaches the tools talk runs):

| Setting | Default |
| ------- | ------- |
| `OUTREACH_ROOT` | the directory holding outreach_talks |
| `SLIDEV_VIDEOS_DIR` | `$OUTREACH_ROOT/slidev-videos` |
| `OUTREACH_STATE` | `~/.local/state/outreach_talks`: logs, `status.md` |
| `OUTREACH_ENV_BIN` | the env's `bin` (bootstrap writes it), else `$CONDA_PREFIX/bin`, else `~/micromamba/envs/outreach_talks/bin` |
| `RENDER_BACKEND` | `slurm`, `condor` or `local`, detected |
| `RENDER_LOCK` | `/tmp/slidev-stage-shots.lock` where it exists (the stage tools' own lock, so talk and the tools keep one queue), else `$OUTREACH_STATE/render.lock` |
| `RENDER_GPUS` | ask for a GPU (`auto`: when the cluster has GPUs) |
| `RENDER_SRUN_ARGS` | srun options (`-p`, `--cpus-per-task`, `--time`, `--account`); default `-p photon_primary --cpus-per-task=16` where that partition exists (photon has the free cores), else none. The slot always runs one task (`--ntasks=1`) unless this names a count: srun with only `-c` starts several copies of the job |
| `RENDER_BROWSERS` | `/var/tmp/$USER/ms-playwright`: node-local Playwright browsers. A job uses them only on a node that has every browser the checkout pins; else Playwright's own `~/.cache/ms-playwright`. Install per node, and after a toolkit bump: `srun -p <partition> --ntasks=1 scripts/playwright-local.sh` (Playwright's own installer stalls unpacking onto the NFS home) |
| `TALK_TMP` | where builds go: the temp directory, on a cluster `$OUTREACH_ROOT/.cache/talk-builds` |
| `SLIDEV_STAGE_GL`, `SLIDEV_STAGE_MESA_D3D12`, `SLIDEV_STAGE_CHROMIUM_ARGS`, `SLIDEV_STAGE_CHROMIUM_ENV` | the stage launcher's; passed to shots, record, safe and render as they are. A backend set in `SLIDEV_STAGE_GL` is forced (a run that cannot reach it fails); `auto` falls through to the next |

Without bootstrap: `conda env create -f env.yaml`, `conda activate
outreach_talks`, `pip install -e ../slidev-videos`, `pnpm install`, then
`cd talks/2026_09_10_WorldOfParticles && pnpm dev` (http://localhost:3030).

No videos live in git. Empty `public/videos/` and `videos/raw/` dirs are
normal: clips stream from GitHub Releases, and everything is
re-fetchable (`pnpm videos:pull`, `pnpm videos:sync`).

## Day to day

One command per step, the same for the owner and for agents (the skills in
`.claude/skills/` call these). Run them from the repo root or a talk's
worktree; NAME is any part of a talk's directory name (`opendata`). A talk's
own worktree, the one `open`, `session`, `deploy` and `pin` use, is named
after the talk, is on its `talk/<slug>` branch, or changes that talk and no
other; a branch that changes several talks, or the notes (`CLAUDE.md`) of
several and nothing else, is none of theirs.

| Step | Command | Skill |
| ---- | ------- | ----- |
| Start a talk: worktree, scaffold, install | `pnpm talk new 2026_11_05_Name --stage blue --lang lt --duration 20` | talk-new |
| Pick a talk up again | `pnpm talk open NAME` (prints its worktree) | talk-new |
| A second session on one talk | `pnpm talk open NAME --lane L`: `<slug>-L` on `talk/<slug>-L`, from `talk/<slug>`, its own build dir; `ready` and `deploy` refuse there (merge the lane into `talk/<slug>`) | |
| Every worktree, its talks, the last deploy | `pnpm talk status` · `pnpm talk list` | |
| Find a figure before researching it | `pnpm talk facts search WORDS` · `facts add` · `facts show ID` | talk-research |
| Edit with live reload | `pnpm talk dev NAME` | |
| Clips: find, encode, publish, frames | `slidev-videos discover WORDS`, then `pnpm videos:*` in the talk | talk-videos |
| Language, slop, timing, sources | `pnpm talk lint NAME` | lt-copy, talk-quality |
| What each slide shows, poses, timing, the transition at each boundary; its stable id | `pnpm talk map NAME` (`--ids`: the ids alone; it writes `slides.ids.json`, commit it) | talk-quality |
| Videos, stage and build in one go | `pnpm talk check NAME` | talk-verify |
| Look at the slides | `pnpm talk shots NAME --slides 3-5` | talk-verify |
| A review round | `pnpm talk review NAME` | talk-quality |
| Check every figure's source | `pnpm talk facts check` | talk-verify |
| Filmed for TV | `pnpm talk new … --broadcast` · `pnpm talk safe NAME` · `pnpm talk record NAME` | talk-broadcast |
| Plates for a venue PC without WebGL (stage talks) | `pnpm talk record NAME --plates` (`-- --slides 7-8`: only the stale ones), then `pnpm videos:publish --only <plates>` in the talk; an older `plates.json`: `--plates --adopt` once | talk-broadcast, talk-verify |
| The deck as a PPTX, on request only (stage talks) | `pnpm talk pptx NAME`, then commit `videos/pptx.json` | talk-broadcast, talk-verify |
| Before the venue | `pnpm talk ready NAME` (lint, check, shots, preflight, the plates; the PPTX only if there is one), then `pnpm venue` in the talk | talk-verify |
| Deploy, when the owner asks | `pnpm talk deploy NAME` (`--dry-run` checks only) | talk-deploy |
| A render: an encode, a capture, a probe | `pnpm talk render -- COMMAND` (`--wait-max S` on any verb that renders) | talk-videos, talk-verify |
| One talk onto a toolkit release | `pnpm talk pin vX.Y.Z`, in the talk's worktree; the visual library: `pnpm talk pin --visuals visuals-vX.Y.Z` | |
| The lockfile lost a `path: /packages/…` key | `pnpm talk lock --fix` (check and pin name it; a frozen install checks the result) | |
| Everything onto a toolkit release | `pnpm talk bump-toolkit vX.Y.Z --active` (when the owner asks) | |
| Start or find a session | `pnpm talk session NAME` (`tools`, `scheduler`) · `pnpm talk sessions` | scheduler |
| Is this machine set up? | `pnpm talk doctor` · `pnpm talk config` | |

- `talk VERB …` does the same from any directory once linked (from the repo
  root: `ln -s "$PWD/scripts/talk" ~/.local/bin/talk`). It also puts the env's
  `bin` first, ahead of a Windows pnpm shim a bare WSL shell may find.
- A slide has a stable id besides its number: its frontmatter `id:`, else a
  slug of its heading (or first notes line) and four hex of its content at
  first sight. `talk map` and `record --plates` keep them in the talk's
  `slides.ids.json` (commit it), and they find an edited or moved slide again
  by its content, its heading, then its place. The map, the lint and the
  plates step print `slide 14 [globe-3f2a]`; once the file exists, the lint
  warns (`SLIDE-NUM-REF`) on a slide named by number alone in the talk's
  CLAUDE.md Status.
- A fact the bank keeps without a source URL is a warning in `facts check`
  and an error (`FACT-NO-URL`) only in the lint of a talk that cites it.
- Every verb takes `--json`: one JSON object on stdout, the rest on stderr;
  exit 0 ok, 1 problems found, 2 usage error, 75 when `--wait-max` ran out
  waiting for the render lock. Through pnpm, add `-s`
  (`pnpm -s talk status --json`) or pnpm's own banner lands on stdout.
- What builds, checks, lint and the tools print goes to
  `$OUTREACH_STATE/logs/<slug>-<verb>-<sha>-<time>.log`, a new file each run;
  the terminal gets one line per step, the first problem lines (the last
  lines too when a step fails) and the log's path, which `--json` carries as
  `log`.
- Builds for checks and shots go to `$TALK_TMP/talk-<slug>/site`
  (`talk-<slug>-<lane>` in a lane), never a talk's `dist/`; shots land in `talks/<name>/shots/` (not committed). Point
  `SLIDEV_STAGE_BIN` at a slidev-videos `packages/stage/bin` to use newer
  shots, record or safe tools than the talk's pin.
- Two ways to move toolkit pins. `pnpm talk pin [NAME] vX.Y.Z` moves one
  talk's two addon pins (`slidev-addon-videos`, `slidev-addon-stage`) and runs
  `pnpm install`, in the talk's own worktree, and changes nothing else;
  `--visuals visuals-vX.Y.Z` moves the library's `slidev-addon-visuals` (its
  own tags: a toolkit tag is refused there, a library tag for the stage).
  A plain `pnpm install` can drop other talks' `path: /packages/…` keys from
  `pnpm-lock.yaml` (pnpm 10.33); every install talk runs (`pin`, `open`,
  `new`, the post-merge hook) puts them back with `pnpm talk lock --fix`,
  which then runs `pnpm install --frozen-lockfile` and restores the file if
  that fails.
  `pnpm talk bump-toolkit vX.Y.Z --active` (or `--talk NAME …`) is the
  release-wide move: the pins of several talks, env.yaml's CLI pin and the
  scaffolder's `ADDONS_REF`. Both take release tags; a bare commit only with
  `--allow-sha` (pin spells a short one out from the slidev-videos checkout).

## The policy (since 2026-07-18)

- Venues play the **1080p H.264 web tier** (no 4K/HEVC masters — they froze at Yaga).
- Audio is **loudness-normalized to −16 LUFS**; set the venue volume once.
  On a video slide `p` toggles play/pause, `+`/`-` step the volume and
  the level sticks for the rest of the deck.
- `pnpm videos:preflight` before every talk.

## Starting a new talk

```bash
pnpm talk new 2026_09_15_SomeVenue --title "My talk"   # worktree .claude/worktrees/somevenue, branch talk/somevenue
cd .claude/worktrees/somevenue                         # the talk's own checkout; installed already
```

The talk gets `talks/<name>/CLAUDE.md`: the Brief (with the questions to
ask the owner), Status, Arc, Figures, Talk-owned code, Decisions, Verify.

Don't clone an old talk directory; the scaffold carries the current
layout (`videos.toml`, addon headmatter, empty manifest).

A talk told inside the 3D stage (one world under every slide, clips that
arrive and leave as particles):

```bash
pnpm talk new 2026_10_15_SomeKeynote --title "My talk" --stage blue   # classic | blue | ember; --broadcast for TV
pnpm talk check somekeynote   # after editing public/data/space.json or a slide's `space:`
pnpm videos:frames            # in the talk, after adding clips; commit public/video-frames/
pnpm talk record somekeynote --plates   # before the venue: the world alone per slide, played where WebGL is missing
```

`talks/2026_10_23_Innoday/` (Innoday, in Lithuanian) is the worked example. The engine is
[`slidev-addon-stage`](https://github.com/MindaugasSarpis/slidev-videos/tree/main/packages/stage).

## Videos

**Library clips** (CERN/LHC footage, space B-roll, science sims) are
listed in the package's
[`shared.toml`](https://github.com/MindaugasSarpis/slidev-videos/blob/main/src/slidev_videos/shared.toml)
and served from its `videos-shared` release. Reference them by name and
nothing else is needed:

```md
<VideoPlayer src="cern_overview_short.mp4" />
<VideoPlayer src="expansion_funnel.webm" muted />
```

**Talk-owned clips** (venue footage, chart renders): add a `[[videos]]`
entry to `talks/<name>/videos/manifest.toml`, put the raw on the gdrive
`released/` folder or straight into the repo raw bank `videos/raw/`, then

```bash
pnpm videos:sync        # raws listed in the manifest -> <repo>/videos/raw/
pnpm videos:encode      # ffmpeg -> public/videos/ (H.264 1080p, loudnorm)
pnpm videos:publish     # -> the talk's GitHub Release (videos-<talk>)
pnpm videos:check       # manifest / files / slide refs consistent?
```

Finding new clips: `slidev-videos discover "cloud chamber" lhc` searches
CDS, NASA, ESO/Hubble/Webb/NOIRLab and Wikimedia Commons and prints
manifest snippets.

## Facts, photos and the lint

`research/facts.jsonl` holds the claims earlier talks checked, each with a
public source and a verdict; search it before researching anything
(`research/README.md`). `assets/photos/photos.toml` lists photos whose
licence and credit were read on their record.

```bash
python3 scripts/facts.py search touchscreen      # what is already checked
python3 scripts/facts.py add --from-lane talks/<name>/research/*.json --dry-run   # file a research run
python3 scripts/talk_lint.py talks/<name>        # language, wording, density, sources, timing, facts
python3 scripts/talk_map.py talks/<name>         # one line per slide, numbered as Slidev numbers them
python3 scripts/photo_fetch.py cds:<ID> --dry-run  # licence and credit before fetching
python3 -m unittest discover -s tests            # the tools' own tests
```

## Before the talk

From the repo root, `python3 scripts/talk_lint.py talks/<name> --release`
(open marks fail: `[CHECK…]`, `[PATIKSLINTI…]`, `[ASR…]`, `[TODO…]` in the
slides or notes, except optional questions in the notes such as
`[PATIKSLINTI, neprivaloma: …]`; so does overtime); then in the talk directory:

```bash
pnpm videos:check
pnpm videos:preflight    # probes what each slide will actually serve: codec, size, bitrate, audio, loudness
pnpm venue               # offline bundle <talk>-venue.zip (RUN_ME.txt inside)
```

A stage talk also carries **plates**: the world alone for every non-clip
slide, which the stage plays where WebGL is missing (a venue PC), over the
committed still; without a plate the still drifts on its own. `pnpm talk
record <name> --plates` (the render slot; about an hour on a CPU renderer)
records them at 1080p25 with a 20 s hold and `--max 120` (a deck's close can
take 50 s to settle, and the recorder's own 40 s cut it off mid-flight; the
recorder's flags after `--` override these) into
`$TALK_TMP/talk-<slug>/plates`, copies `NN-plate.mp4` into `public/videos/`
(gitignored), writes `videos/plates.json` and a `# >>> plates … # <<< plates`
block of `generated = true` entries in `videos/manifest.toml`, and prints the
`pnpm videos:publish --only …` line to run in the talk. Commit `plates.json`
and the manifest; the clips' `pull`, `venue` and `preflight` carry the plates
along (the `slidev-videos` on the machine must know `generated` entries: the
release with the live fallback, installed as the env's editable CLI; `record
--plates` refuses otherwise). `pnpm talk ready` then lists the release and
checks each plate is on it (a plate that is only local is not in a Pages
build: the publish line again), or at least local, that each plate is
current (what it draws, `videos/plates.json`'s `inputs`: the world's files
and pins, the slide's content without notes or comments and the shared
components it uses, the slide before's world; a notes, CLAUDE.md or theme
edit stales nothing, and the warning names the stale plates and the
`-- --slides` to re-record), that no plate was cut off unsettled at the recorder's
`--max` (the warning names the `-- --max N` to re-record with) and that the
sizes are within 40 MB a plate and 600 MB a deck: warnings, since a
re-record takes an hour; `--strict-plates` makes them fail; without
`plates.json` the step is "skipped: no plates". A plate cut at the asked
`--max` after its camera arrived (`space.arrive`, else the path's last
5 % move) is an info line, not a warning. `record --plates` fails a plate
whose last frame is black where the slide's still is lit. A talk that pins
stage v1.0.0-rc.9 or later also gets a plate for each click on which the
world changes (`NN-cK-plate.mp4`, `--clicks world`) and the stage's plate
index `public/plates.json` (commit it).

The venue zip (`pnpm venue`, uploaded to the talk's release, linked from
`videos/venue.json`) is every talk's standard offline copy. A **PPTX** is
made only on request, not as part of a talk by default (the owner dropped it
for Innoday and Užsikrauk karjerai on 22 Oct 2026): the deck as a
PowerPoint of the stage's takes, one video per slide and click that plays on
entry and holds its last frame, the speaker notes in the Notes pane. `pnpm
talk pptx <name>` (the render slot; about half an hour for a 10-minute deck
on this machine's GPU, an hour for 25 minutes) pulls the clips with
`--include-shared`, records the takes at 1080p50 with an 8 s hold and every
click into `$TALK_TMP/talk-<slug>/pptx/rec` (kept while the talk's content
is unchanged; `--rerecord` records them again, `-- --slides N-M` those
slides), with `--max` past the longest clip, builds `<talk>.pptx` with
`slidev-videos pptx`, uploads it to the talk's videos release and writes
`videos/pptx.json`: commit it. The cover's `<PptxButton />` and the site
index link that asset; `pnpm talk ready` warns when it is missing from the
release, of another size, stale or over 1.5 GB (`--strict-pptx` fails).
`--dry-run` prints the plan, `--no-publish` builds only. The `slidev-videos`
on the machine must have the `pptx` subcommand; `talk pptx` refuses
otherwise.

## After the talk

```bash
pnpm videos:clean            # dry run: what is safe to delete locally and why
pnpm videos:clean -- --yes
pnpm videos:publish -- --prune   # drop release assets the manifest no longer lists
```

World of Particles: run `pnpm videos:publish -- --prune` in its talk dir
after 2026-09-10 to drop the six superseded Yaga-lineage copies.

## Deploying

Only when the owner asks: `pnpm talk deploy <name>`, from the talk's
worktree. It refuses uncommitted changes and a branch that is not on top of
`origin/main` (and prints the rebase), runs `pnpm talk ready` unless ready
already passed this very commit (the stamp ready leaves in
`.git/talk-status/<slug>.ready.json`, with no more steps skipped than deploy
skips; `--rerun-ready` runs it anyway), pushes the commit that ready passed
to `main` (it stops if anything was committed or edited in the worktree while
ready ran), watches the Pages run and checks the talk's URL before it says
"deployed". A stage talk whose plates are missing, stale or over budget
deploys with ready's warnings: on a PC without WebGL it then shows the
drifting still until the plates are recorded and published.

The Pages workflow builds each talk on its own: a talk whose files did not
change comes from the cache, and a talk that fails to build keeps its last
good build on the site and turns the run red without holding the others
back. The index (`scripts/site_index.py`) lists each talk by its label in
`talk-labels.toml`; a talk whose `videos/venue.json` is committed gets a
"ZIP · size" download on the right of its line (the venue zip), and one
with a committed `videos/pptx.json` a "PPTX · size" one. Pull requests build the
talks they change, as a check, without deploying.

## More detail

- [CLAUDE.md](CLAUDE.md) — repo conventions, theme, authoring, gotchas.
- [docs/authoring.md](docs/authoring.md) — the player, ParticleHero and QuizCard, the stage, aspect ratio, embedded sites.
- `talks/<name>/CLAUDE.md` — each talk's notes; `components/hadron-space/CLAUDE.md` — Startertalk's world.
- slidev-videos README — CLI, profiles, player props, `videos.toml`.
- `docs/superpowers/specs/2026-09-08-slidev-videos-migration-design.md` — why things are laid out this way.
