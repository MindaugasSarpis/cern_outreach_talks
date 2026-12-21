#!/usr/bin/env python3
"""One command per step of a talk's life, the same for the owner and for agents.

    pnpm talk <verb> [args]      from the repo root or a worktree's root
    talk <verb> [args]           from anywhere, with scripts/talk linked into ~/.local/bin

  new NAME [--title T] [--stage PALETTE] [--lang lt|en] [--duration MIN] [--broadcast]
                  a worktree .claude/worktrees/<slug> on branch talk/<slug> from
                  origin/main, the scaffold (scripts/new_talk.py), pnpm install
  open NAME       print the talk's worktree; make one from origin/main if it has none
  list            the talks: title, language, toolkit pin, worktrees
  status          every worktree: branch, talks it changes, ahead/behind origin/main,
                  dirty files; the last deploys and the last Pages run
  dev NAME        pnpm dev in the talk (more args after --)
  build NAME      build into $TALK_TMP/talk-<slug>/site (base /; --pages: the Pages base)
  check NAME      videos:check, stage:check with the talk's own types, build
  shots NAME      slidev-stage-shots of that build into talks/<t>/shots/
  review NAME     check, then shots --changed --sheet
  lint NAME       scripts/talk_lint.py
  facts ...       scripts/facts.py, everything after `facts` passed as it is
  map NAME        scripts/talk_map.py
  ready NAME      before the venue: lint --release, check, shots, videos:preflight,
                  venue --dry-run, the plates, the PPTX (and the safe-area check for a broadcast talk)
  record NAME     slidev-stage-record of the build: one MP4 per slide; --plates: the
                  world alone for every non-clip slide (1080p25, a 20 s hold, 120 s at most) into
                  public/videos/NN-plate.mp4, videos/plates.json and the manifest's
                  plates block, for the stage to play where WebGL is missing
  pptx NAME       the deck as a PPTX, one autoplaying video per slide and click: pull the clips,
                  record the takes (1080p25, an 8 s hold, every click; a clip slide is its clip) unless current,
                  `slidev-videos pptx` into $TALK_TMP/talk-<slug>/pptx/, upload <talk>.pptx to
                  the talk's videos release, write videos/pptx.json (commit it: the site's PPTX link)
  export NAME     slidev export (PDF; --format png|pptx) in the render slot, with
                  --wait-until load --wait 4000 (the stage never lets the network go idle),
                  into $TALK_TMP/talk-<slug>/ unless --out; more slidev args after --
  safe NAME       slidev-stage-safe of the build: the TV safe area
  deploy NAME     only when the owner asked: from the talk's worktree, ready (unless
                  ready already passed this commit), then push the commit ready passed
                  to main, watch the Pages run, check the URL; --dry-run checks only
  render -- CMD   run CMD in the render slot: srun on Slurm, condor_run on HTCondor,
                  else under the machine's render lock
  pin [NAME] REF  both addon pins of one talk to a toolkit tag, then pnpm install,
                  in the talk's own worktree
  session NAME|tools|scheduler
                  a Claude session in its own window of the tmux session "talks"
  sessions        the windows of "talks" and each one's line in the status file
  config          the settings talk resolved, and where each came from
  doctor          tool versions, and which pnpm a bare shell runs
  bump-toolkit vX.Y.Z [--talk NAME ... | --active]
                  move the talks' addon pins, env.yaml and the scaffolder together

Every verb takes --json: one JSON object on stdout, human text on stderr
(through pnpm add -s, `pnpm -s talk status --json`, or pnpm prints its own
banner on stdout). Exit 0 ok, 1 problems found, 2 usage error. NAME is any case-insensitive part
of a talk directory's name ("opendata", "karjer"); without it, the talk is
the one the current directory is in, or the only one the worktree changes.
Talks resolve from the git worktree the command runs in, else the main checkout.
A talk's own worktree (what open, session, deploy and pin use) is named after the talk,
is on its talk/<slug> branch, or changes that talk and no other. The talks' CLAUDE.md
files count only where nothing else in talks/ changed: a branch that edits every talk's
notes is none of theirs.
What builds, checks and tools print goes to $OUTREACH_STATE/logs/<slug>-<verb>-<sha>-<time>.log,
a new file each run; the terminal gets a summary and the log's path.

Settings come from the environment, then ~/.config/outreach_talks/env (KEY=VALUE
lines; scripts/bootstrap.sh writes it), then defaults: `talk config` shows them.
"""
from __future__ import annotations

import argparse
import datetime as dt
import fcntl
import functools
import hashlib
import json
import math
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import time
import tomllib
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from typing import Mapping

SCRIPTS = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS))
sys.dont_write_bytecode = True      # no __pycache__ left in the checkouts it runs from
import new_talk  # noqa: E402  (NAME_RE, REPO, PAGES, worktree_slug: one source for names and URLs)

REPO_NAME = new_talk.REPO.split("/")[1]
STAGE_BINS = {"shots": "slidev-stage-shots", "record": "slidev-stage-record", "safe": "slidev-stage-safe"}
DELEGATES = {"lint": "talk_lint.py", "facts": "facts.py", "map": "talk_map.py"}
PASSTHROUGH = {"dev", "build", "shots", "record", "safe", "export", "render", "pptx"}   # extra args go to the tool
SHA_RE = re.compile(r"^[0-9a-f]{7,40}$")
TAG_RE = re.compile(r"^v\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?$")
PIN_RE = re.compile(r'("slidev-addon-(?:videos|stage)"\s*:\s*"github:MindaugasSarpis/slidev-videos#)([^"&]+)')
# the visual library's pin moves on its own tags, visuals-vX.Y.Z (pin --visuals)
VISUALS_TAG_RE = re.compile(r"^visuals-v\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?$")
VISUALS_PIN_RE = re.compile(r'("slidev-addon-visuals"\s*:\s*"github:MindaugasSarpis/(?:slidev-videos|presentation_tools)#)([^"&]+)')
ENV_PIN_RE = re.compile(r"(slidev-videos(?:\[[\w,-]+\])? @ git\+https://github\.com/MindaugasSarpis/slidev-videos@)([^\"'\s]+)")
REF_RE = re.compile(r'^(ADDONS_REF\s*=\s*")([^"]+)(")', re.M)
TYPE_RE = re.compile(r"registerBuilder\(\s*['\"]([\w:-]+)['\"]")
# The plates `record --plates` makes: the recorder's NN-plate.mp4 at 1080p25 with a 20 s hold, up to
# 120 s a plate (a deck's close can take 50 s to settle; the recorder's own --max 40 cut it off mid-flight),
# in public/videos/ and on the talk's videos release, which the stage plays where WebGL is missing.
# ready's budget for one plate and for a deck's: with the toolkit's plate encoder about 5 to 8 MB a
# 25 s plate, 25 to 35 MB a close that settles late.
PLATE_FPS, PLATE_HOLD, PLATE_MAX = 25, 20, 120
PLATE_MB, PLATES_MB = 40, 600
MB = 1024 * 1024
# a slide's plate NN-plate.mp4, and (a stage from v1.0.0-rc.9 on) a click's NN-cK-plate.mp4
PLATE_RE = re.compile(r"^(\d{2,})(?:-c(\d+))?-plate\.mp4$")
PLATE_INDEX = "plates.json"        # the stage's plate index, public/plates.json (the recorder's --plate-index)
CLICK_PLATES_FROM = "1.0.0-rc.9"   # the first stage that plays click plates and reads the index
PLATES_BEGIN = "# >>> plates: written by `pnpm talk record NAME --plates` and replaced by every take; edits here are lost"
PLATES_END = "# <<< plates"
PLATES_BLOCK_RE = re.compile(r"\n*^# >>> plates.*?^# <<< plates[^\n]*\n?", re.S | re.M)
# `talk pptx`: the takes at 1080p25 (the plates look fine at 25; `-- --fps 50`) with an 8 s hold and
# every click (one PPTX slide each); a clip slide is not filmed (the recorder's --skip-clips: the PPTX
# gets the clip file itself), so --max is the settle's 120 s. --film-clips films them as before, --max
# past the longest clip by a settle (a clip slide holds for the rest of its clip), 600 s when a clip's
# length is unknown. ready warns on a PPTX over 1.5 GB (GitHub takes 2 GB an asset).
PPTX_FPS, PPTX_HOLD, PPTX_MAX, PPTX_SETTLE, PPTX_MAX_UNKNOWN = 25, 8, 120, 60, 600
PPTX_CAP = "6M"
PPTX_MB = 1536
VIDEO_SRC_RE = re.compile(r"<VideoPlayer\b[^>]*?\bsrc\s*=\s*\"([^\"]+)\"[^>]*>", re.S)


class UsageError(Exception):
    """Exit 2: the command line is wrong (bad name, ambiguous talk, missing tool)."""

    def __init__(self, msg: str, **data):
        super().__init__(msg)
        self.data = data


class RenderWaitTimeout(Exception):
    """Exit 75 (EX_TEMPFAIL): --wait-max ran out before the render slot was free."""

    def __init__(self, msg: str, **data):
        super().__init__(msg)
        self.data = data


WAIT_EXIT = 75
# what this run is, for the render lock's holder record and queue: main() fills it in
RUN: dict = {"verb": None, "worktree": None, "wait_max": None, "priority": None}


class Out:
    """--json: the result object alone on stdout, everything else on stderr."""

    json = False

    def say(self, *a) -> None:          # progress, hints, warnings
        print(*a, file=sys.stderr, flush=True)

    def show(self, *a) -> None:         # a verb's primary human output (a path, a table)
        print(*a, file=sys.stderr if self.json else sys.stdout, flush=True)

    def child_stdout(self):
        return sys.stderr.fileno() if self.json else None


OUT = Out()


# ---------------------------------------------------------------- settings
# One resolver for everything that differs between machines: the environment
# first, then ~/.config/outreach_talks/env ($OUTREACH_CONFIG elsewhere; KEY=VALUE
# lines that scripts/bootstrap.sh writes), then the defaults below. Every
# KEY=VALUE in that file also reaches the tools talk runs (SLIDEV_STAGE_GL,
# PLAYWRIGHT_BROWSERS_PATH, ...) unless the environment has it already.

# The stage tools' own lock. Where it exists, sessions on this machine already
# queue on it (the toolkit's shots and hand-run `flock` calls), so the render
# lock defaults to it and every headless run here keeps one queue.
TOOLKIT_LOCK = Path("/tmp/slidev-stage-shots.lock")
CONFIG_KEYS = ("OUTREACH_ROOT", "SLIDEV_VIDEOS_DIR", "OUTREACH_STATE", "OUTREACH_ENV_BIN", "RENDER_BACKEND",
               "RENDER_LOCK", "RENDER_QUEUE", "RENDER_GPUS", "RENDER_SRUN_ARGS", "RENDER_BROWSERS", "TALK_TMP")
# the stage launcher's knobs: talk passes them to shots, record, safe and render as they are
GL_KEYS = ("SLIDEV_STAGE_GL", "SLIDEV_STAGE_MESA_D3D12", "SLIDEV_STAGE_CHROMIUM_ARGS", "SLIDEV_STAGE_CHROMIUM_ENV")
BACKENDS = ("slurm", "condor", "local")


@dataclass
class Config:
    values: dict
    sources: dict
    path: Path
    file: dict = field(default_factory=dict)

    def __getitem__(self, key: str) -> str | None:
        return self.values.get(key)

    def path_of(self, key: str) -> Path | None:
        v = self.values.get(key)
        return Path(v) if v else None


def config_file(environ: Mapping[str, str]) -> Path:
    return Path(environ.get("OUTREACH_CONFIG") or Path(environ.get("HOME") or Path.home()) / ".config/outreach_talks/env")


def read_env_file(path: Path, environ: Mapping[str, str] | None = None) -> dict:
    """KEY=VALUE lines, `export` allowed; '...' is literal, "..." and bare values expand ~ and $VAR."""
    environ = os.environ if environ is None else environ
    home = environ.get("HOME") or str(Path.home())

    def expand(v: str) -> str:
        v = re.sub(r"\$\{(\w+)\}|\$(\w+)", lambda m: environ.get(m.group(1) or m.group(2), m.group(0)), v)
        return home + v[1:] if v == "~" or v.startswith("~/") else v
    out = {}
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return out
    for line in text.splitlines():
        m = re.match(r"\s*(?:export\s+)?([A-Za-z_][A-Za-z0-9_]*)=(.*)$", line)
        if not m:
            continue
        v = m.group(2).strip()
        if len(v) >= 2 and v[0] == v[-1] == "'":
            out[m.group(1)] = v[1:-1]
            continue
        if len(v) >= 2 and v[0] == v[-1] == '"':
            v = v[1:-1]
        else:
            v = re.sub(r"\s+#.*$", "", v)
        out[m.group(1)] = expand(v)
    return out


def detect_backend(environ: Mapping[str, str]) -> str:
    path = environ.get("PATH", "")
    if shutil.which("sbatch", path=path):
        return "slurm"
    if shutil.which("condor_submit", path=path):
        return "condor"
    return "local"


# On the owner's cluster every render goes to photon (2026-10-08): it has the
# free cores, gluon is oversubscribed by jobs outside Slurm. 16 cores: a record
# measured 1.03 s/frame at 4, 0.86 at 8, 0.80-0.88 at 16 and 1.14-1.16 at 32.
PHOTON, GLUON = "photon_primary", "gluon_primary"
SLOT_CPUS = "--cpus-per-task=16"
PHOTON_SRUN_ARGS = f"-p {PHOTON} {SLOT_CPUS}"
GLUON_SRUN_ARGS = f"-p {GLUON} {SLOT_CPUS}"
# node states (sinfo %t) in which a partition takes no new job: drained or
# draining, down, failing, in maintenance, powered off; `*` = not responding
DEAD_STATES = re.compile(r"drain|drng|drained|down|fail|maint|unk|no_respond|powered_down|power_down|inval|\*|~")


def partition_state(part: str, environ: Mapping[str, str]) -> str | None:
    """sinfo's node state(s) for a partition ("idle", "mix", "drng" …), None if it does not exist."""
    try:
        r = subprocess.run(["sinfo", "-h", "-p", part, "-o", "%t"], capture_output=True, text=True,
                           timeout=20, env={**environ})
    except (OSError, subprocess.SubprocessError):
        return None
    states = " ".join(r.stdout.split()) if r.returncode == 0 else ""
    return states or None


def default_srun_args(environ: Mapping[str, str]) -> tuple[str, str]:
    """photon_primary while it takes jobs, else gluon_primary; 16 cores either way. Clusters
    without those partitions get nothing (srun's own default)."""
    if not shutil.which("sinfo", path=environ.get("PATH", "")):
        return "", "default"
    photon = partition_state(PHOTON, environ)
    if photon and not DEAD_STATES.search(photon):
        return PHOTON_SRUN_ARGS, f"default: {PHOTON} is {photon}"
    gluon = partition_state(GLUON, environ)
    if gluon and not DEAD_STATES.search(gluon):
        why = f"{PHOTON} is {photon}" if photon else f"no {PHOTON}"
        return GLUON_SRUN_ARGS, f"default: {GLUON} ({why})"
    return "", "default"


def default_env_bin(environ: Mapping[str, str], home: Path) -> tuple[str | None, str]:
    conda = environ.get("CONDA_PREFIX")
    if conda and (Path(conda) / "bin" / "pnpm").exists():
        return str(Path(conda) / "bin"), "the active conda env ($CONDA_PREFIX)"
    guess = home / "micromamba" / "envs" / "outreach_talks" / "bin"
    if guess.is_dir():
        return str(guess), "bootstrap's default prefix"
    return None, "none found: tools come from PATH"


def resolve_config(environ: Mapping[str, str], main: Path) -> Config:
    """`main` is the outreach_talks main checkout; OUTREACH_ROOT defaults to the directory holding it."""
    path = config_file(environ)
    file = read_env_file(path, environ)
    values, sources = {}, {}
    home = Path(environ.get("HOME") or Path.home())

    def pick(key: str, default, why: str = "default") -> str | None:
        if environ.get(key):
            values[key], sources[key] = environ[key], "environment"
        elif file.get(key):
            values[key], sources[key] = file[key], str(path)
        else:
            d = default() if callable(default) else default
            if isinstance(d, tuple):
                d, why = d
            values[key], sources[key] = (str(d) if d is not None else None), why
        return values[key]

    root = Path(pick("OUTREACH_ROOT", main.parent, "default: the directory holding outreach_talks"))
    pick("SLIDEV_VIDEOS_DIR", root / "slidev-videos", "default: beside outreach_talks")
    state = Path(pick("OUTREACH_STATE", home / ".local" / "state" / "outreach_talks"))
    pick("OUTREACH_ENV_BIN", lambda: default_env_bin(environ, home))
    backend = pick("RENDER_BACKEND", lambda: (detect_backend(environ), "detected (sbatch, condor_submit on PATH)"))
    pick("RENDER_LOCK", lambda: (TOOLKIT_LOCK, "default: the stage tools' lock, which exists here")
         if TOOLKIT_LOCK.exists() else state / "render.lock")
    # local renders through `slidev-videos queue` where the CLI has it (auto), never (0)
    pick("RENDER_QUEUE", "auto")
    pick("RENDER_GPUS", "auto")
    pick("RENDER_SRUN_ARGS", lambda: default_srun_args(environ) if backend == "slurm" else "")
    # node-local Playwright browsers (scripts/playwright-local.sh); used by a job only where complete
    pick("RENDER_BROWSERS", f"/var/tmp/{environ.get('USER') or 'user'}/ms-playwright")
    # a build has to be where the render runs: /tmp on one machine, the shared filesystem on a cluster
    pick("TALK_TMP", lambda: tempfile.gettempdir() if backend == "local"
         else (root / ".cache" / "talk-builds", "default on a cluster: shared with the compute nodes"))
    return Config(values, sources, path, file)


@functools.lru_cache(maxsize=None)
def cfg() -> Config:
    r = subprocess.run(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], cwd=SCRIPTS,
                       capture_output=True, text=True)
    main = Path(r.stdout.strip()).resolve().parent if r.returncode == 0 and r.stdout.strip() else SCRIPTS.parent
    return resolve_config(os.environ, main)


def env_bin() -> Path | None:
    p = cfg().path_of("OUTREACH_ENV_BIN")
    return p if p and p.is_dir() else None


# ---------------------------------------------------------------- processes

def tool_env(extra: dict | None = None) -> dict:
    """What every tool talk runs gets: the env file's settings under the environment's,
    the resolved settings, and the env's bin first on PATH (node, pnpm, the NVENC ffmpeg;
    a bare shell may find a Windows pnpm shim and a static ffmpeg that crashes on HTTPS)."""
    c = cfg()
    env = dict(c.file)
    env.update(os.environ)
    for k in CONFIG_KEYS:
        if c[k] is not None:
            env.setdefault(k, c[k])
    b = env_bin()
    if b:
        rest = [p for p in env.get("PATH", "").split(os.pathsep) if p and Path(p) != b]
        env["PATH"] = os.pathsep.join([str(b), *rest])
    env.update(extra or {})
    return env


def which(name: str, env: dict | None = None) -> str | None:
    return shutil.which(name, path=(env or tool_env())["PATH"])


ANSI_RE = re.compile(r"\x1b\[[0-9;?]*[A-Za-z]")
ERR_RE = re.compile(r"(?i:\b(errors?|failed|failure|fatal|exception|traceback|cannot|not found)\b)|\w+Error\b|ERR_|ERR!|✖|✗")
NO_ERR_RE = re.compile(r"\b(0|no) (errors?|problems?|failed|failures?)\b|^\s*[\w ]*errors?:\s*$", re.I)  # "page errors:" heads a list
WARN_RE = re.compile(r"\bwarn(ing)?s?\b|\(!\)|⚠", re.I)


class Log:
    """One file per verb run, $OUTREACH_STATE/logs/<slug>-<verb>-<sha>-<time>.log: what the tools
    print goes there, the terminal gets a summary. Made on the first command that writes to it,
    and never reused: two runs at one commit (queued renders, a rerun) each keep their own."""

    def __init__(self):
        self.ctx: tuple | None = None
        self.path: Path | None = None
        self.f = None

    def begin(self, root: Path, slug: str, verb: str) -> None:
        if self.ctx is None:             # deploy's ready writes into deploy's log
            self.ctx = (root, slug, verb)

    def open(self):
        if self.f or not self.ctx:
            return self.f
        root, slug, verb = self.ctx
        sha = git_out(["rev-parse", "--short=12", "HEAD"], root) or "nosha"
        d = Path(cfg()["OUTREACH_STATE"]) / "logs"
        d.mkdir(parents=True, exist_ok=True)
        now = dt.datetime.now()
        stem = f"{slug}-{verb}-{sha}-{now:%Y%m%d-%H%M%S}"
        for n in range(1, 1000):
            self.path = d / (stem + (f"-{n}" if n > 1 else "") + ".log")
            try:        # O_EXCL: a new file, never one another run has; O_APPEND: children and we never overwrite
                fd = os.open(self.path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_APPEND, 0o644)
                break
            except FileExistsError:
                continue
        else:
            raise FileExistsError(f"{d}/{stem}-*.log: 999 runs in one second?")
        self.f = os.fdopen(fd, "a", encoding="utf-8", buffering=1)
        self.f.write(f"# talk {verb} {slug} at {sha} in {root}, {now.isoformat(timespec='seconds')}, pid {os.getpid()}\n")
        OUT.say(f"log: {self.path}")
        return self.f

    def write(self, text: str) -> None:
        if self.open():
            self.f.write(text if text.endswith("\n") else text + "\n")


LOG = Log()


def clip(line: str, n: int = 200) -> str:
    return line if len(line) <= n else line[:n - 1] + "…"


def summarize(text: str, ok: bool, first: int = 5, tail: int = 15, keep: str | None = None) -> dict:
    """Counts and the first problem lines of a tool's output; its last lines when it failed.
    `keep` matches lines that always belong in the summary (a renderer string)."""
    lines = [ANSI_RE.sub("", l).rstrip() for l in text.splitlines()]
    lines = [l for l in lines if l.strip()]
    errs = [l for l in lines if ERR_RE.search(l) and not NO_ERR_RE.search(l)]
    warns = [l for l in lines if l not in errs and WARN_RE.search(l)]
    kept = [l for l in lines if keep and re.search(keep, l)][:3]
    s = {"lines": len(lines), "error_lines": len(errs), "warning_lines": len(warns),
         "first": [clip(l) for l in dict.fromkeys(kept + errs + warns)][:first + len(kept)]}
    if not ok:
        s["tail"] = [clip(l) for l in lines[-tail:]]
    return s


def say_summary(s: dict | None, indent: str = "    ") -> None:
    if not s:
        return
    for l in s.get("first", []):
        OUT.say(indent + l)
    if s.get("tail"):
        OUT.say(f"{indent}-- last {len(s['tail'])} lines:")
        for l in s["tail"]:
            if l not in s.get("first", []):
                OUT.say(indent + l)


def run(cmd: list, cwd: Path | None = None, env: dict | None = None, capture: bool = False,
        timeout: float | None = None, quiet: bool = False, stdin=None, log: bool = False) -> subprocess.CompletedProcess:
    """log=True: the child's stdout and stderr go to the verb's log, and come back as .stdout."""
    cmd = [str(c) for c in cmd]
    if not quiet:
        OUT.say("$ " + shlex.join(cmd) + (f"   # in {cwd}" if cwd else ""))
    f = LOG.open() if log and not capture else None
    try:
        if capture:
            return subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, text=True, timeout=timeout, stdin=stdin)
        if f:
            f.write(f"\n$ {shlex.join(cmd)}" + (f"   # in {cwd}" if cwd else "") + "\n")
            start = LOG.path.stat().st_size
            try:
                r = subprocess.run(cmd, cwd=cwd, env=env, stdout=f, stderr=subprocess.STDOUT, timeout=timeout,
                                   stdin=stdin if stdin is not None else subprocess.DEVNULL)
            finally:
                with open(LOG.path, encoding="utf-8", errors="replace") as fh:
                    fh.seek(start)
                    out = fh.read()
            f.write(f"# exit {r.returncode}\n")
            return subprocess.CompletedProcess(cmd, r.returncode, out, "")
        return subprocess.run(cmd, cwd=cwd, env=env, stdout=OUT.child_stdout(), timeout=timeout, stdin=stdin)
    except FileNotFoundError:
        if f:
            f.write(f"# {cmd[0]}: not found\n")
        return subprocess.CompletedProcess(cmd, 127, f"{cmd[0]}: not found", f"{cmd[0]}: not found")
    except subprocess.TimeoutExpired:
        if f:
            f.write(f"# timed out after {timeout:.0f} s\n")
        return subprocess.CompletedProcess(cmd, 124, f"timed out after {timeout:.0f} s", f"timed out after {timeout:.0f} s")


def git(args: list, cwd: Path, timeout: float = 60) -> subprocess.CompletedProcess:
    return run(["git", *args], cwd=cwd, capture=True, timeout=timeout, quiet=True)


def git_out(args: list, cwd: Path) -> str | None:
    r = git(args, cwd)
    return r.stdout.rstrip() if r.returncode == 0 else None     # porcelain lines start with a space


# ---------------------------------------------------------------- repo, worktrees, talks

@dataclass
class Repo:
    main: Path      # the main checkout; it stays on main
    common: Path    # the .git directory every worktree shares
    here: Path      # the checkout talks resolve from: the current worktree, else main

    @property
    def in_worktree(self) -> bool:
        return self.here.resolve() != self.main.resolve()


@dataclass
class Worktree:
    path: Path
    head: str
    branch: str | None
    main: bool
    prunable: bool


def invocation_dir() -> Path:
    # pnpm runs scripts from the package root and keeps the caller's directory in INIT_CWD
    return Path(os.environ.get("INIT_CWD") or os.getcwd())


LOCK_DRIVER = ("pnpm-lock", "sh scripts/lockfile-merge.sh %O %A %B")


HOOK_MARK = "# talk.py: pnpm install after a merge or rebase that moved the lockfile or a package.json"
HOOK_BODY = f"""#!/bin/sh
{HOOK_MARK}
top=$(git rev-parse --show-toplevel 2>/dev/null) && [ -f "$top/scripts/post-merge.sh" ] && exec sh "$top/scripts/post-merge.sh" "$@"
exit 0
"""


def ensure_lock_driver(root: Path) -> None:
    """Register the pnpm-lock.yaml merge driver (.gitattributes names it; git keeps drivers
    in the repo's config, which every worktree shares), and the post-merge / post-rewrite
    hooks that reinstall after it (scripts/post-merge.sh). Idempotent; a hook of someone
    else's is left alone."""
    name, cmd = LOCK_DRIVER
    if git_out(["config", "--get", f"merge.{name}.driver"], root) != cmd:
        git(["config", f"merge.{name}.name", "take main's pnpm-lock.yaml, then pnpm install"], root)
        git(["config", f"merge.{name}.driver", cmd], root)
    if not (root / "scripts" / "post-merge.sh").is_file():
        return
    hooks = git_out(["rev-parse", "--path-format=absolute", "--git-path", "hooks"], root)
    if not hooks:
        return
    for hook in ("post-merge", "post-rewrite"):
        path = Path(hooks) / hook
        try:
            if path.is_file() and HOOK_MARK not in path.read_text(encoding="utf-8", errors="ignore"):
                continue                          # someone else's hook
            if not path.is_file() or path.read_text(encoding="utf-8") != HOOK_BODY:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(HOOK_BODY, encoding="utf-8")
                path.chmod(0o755)
        except OSError:
            pass


def lock_fix(wt: Path) -> list[str]:
    return [f"git -C {wt} checkout origin/main -- pnpm-lock.yaml && (cd {wt} && pnpm install && python3 scripts/talk.py lock --fix) "
            f"&& git -C {wt} add pnpm-lock.yaml && git -C {wt} commit -m 'chore: pnpm-lock.yaml from main, reinstalled'"]


LOCK_DRIFT_SAY = ("pnpm-lock.yaml does not record this talk's pins (a lockfile merged as text, or pins moved "
                  "without an install). Take main's and reinstall:\n  ")


def lock_specifiers(lock_text: str, importer: str) -> dict[str, str]:
    """{package: specifier} of one importer (`talks/<name>`) in a pnpm v9 lockfile, read by
    indentation (stdlib only): importers: > <importer>: > (dev|optional)Dependencies: > name: > specifier."""
    out, inside, section, name = {}, False, None, None
    in_importers = False
    for line in lock_text.splitlines():
        if not line.strip():
            continue
        ind = len(line) - len(line.lstrip(" "))
        key = line.strip()
        if ind == 0:
            in_importers = key == "importers:"
            inside = False
            continue
        if not in_importers:
            continue
        if ind == 2:
            inside = key.rstrip(":").strip("'\"") == importer
            section = None
        elif inside and ind == 4:
            section = key.rstrip(":") if key.rstrip(":") in ("dependencies", "devDependencies", "optionalDependencies") else None
        elif inside and section and ind == 6 and key.endswith(":"):
            name = key[:-1].strip("'\"")
        elif inside and section and ind == 8 and key.startswith("specifier:") and name:
            out[name] = key.split(":", 1)[1].strip().strip("'\"")
    return out


def lock_drift(root: Path, talk: str) -> list[str]:
    """The talk's package.json pins that its pnpm-lock.yaml importer does not record as such."""
    try:
        pkg = json.loads((root / "talks" / talk / "package.json").read_text(encoding="utf-8"))
        lock = (root / "pnpm-lock.yaml").read_text(encoding="utf-8")
    except (OSError, ValueError):
        return []
    want = {**pkg.get("dependencies", {}), **pkg.get("devDependencies", {}), **pkg.get("optionalDependencies", {})}
    have = lock_specifiers(lock, f"talks/{talk}")
    if not have:
        return [f"talks/{talk} is not in pnpm-lock.yaml"]
    return [f"{n}: package.json {v}, lockfile {have.get(n, '(none)')}" for n, v in sorted(want.items()) if have.get(n) != v]


def find_repo(cwd: Path) -> Repo:
    common = git_out(["rev-parse", "--path-format=absolute", "--git-common-dir"], SCRIPTS)
    if not common:
        raise UsageError(f"{SCRIPTS} is not in a git checkout")
    common_p = Path(common).resolve()
    here = main = common_p.parent
    if cwd.is_dir():
        top = git_out(["rev-parse", "--show-toplevel"], cwd)
        theirs = git_out(["rev-parse", "--path-format=absolute", "--git-common-dir"], cwd)
        if top and theirs and Path(theirs).resolve() == common_p:
            here = Path(top).resolve()
    return Repo(main=main, common=common_p, here=here)


def worktrees(repo: Repo) -> list[Worktree]:
    out = git_out(["worktree", "list", "--porcelain"], repo.main) or ""
    res, cur = [], {}
    for line in out.splitlines() + [""]:
        if not line:
            if cur:
                p = Path(cur["worktree"])
                res.append(Worktree(p, cur.get("HEAD", ""), cur.get("branch", "").removeprefix("refs/heads/") or None,
                                    p.resolve() == repo.main.resolve(), "prunable" in cur))
            cur = {}
            continue
        key, _, val = line.partition(" ")
        cur[key] = val
    return res


def talks_in(root: Path) -> list[str]:
    d = root / "talks"
    if not d.is_dir():
        return []
    return sorted(p.name for p in d.iterdir()
                  if p.is_dir() and new_talk.NAME_RE.match(p.name) and ((p / "deck.md").exists() or (p / "package.json").exists()))


def wt_slug(talk: str) -> str:
    return new_talk.worktree_slug(talk)


def norm(s: str) -> str:
    return re.sub(r"[\s_\-]+", "", s.lower())


def match_talk(query: str, names: list[str]) -> str:
    """Case-insensitive part of a directory name; an exact name or slug wins."""
    q = norm(query)
    if not q:
        raise UsageError("empty talk name", candidates=names)
    exact = [n for n in names if q in (norm(n), norm(n[11:]))]
    if len(exact) == 1:
        return exact[0]
    hits = [n for n in names if q in norm(n)]
    if len(hits) == 1:
        return hits[0]
    if not hits:
        raise UsageError(f"no talk matches {query!r}", candidates=names)
    raise UsageError(f"{query!r} matches {len(hits)} talks; say which", candidates=hits)


def porcelain_paths(text: str) -> list[str]:
    paths = []
    for line in text.splitlines():
        if len(line) > 3:
            paths.append(line[3:].split(" -> ")[-1].strip('"'))
    return paths


NOTES_RE = re.compile(r"^talks/[^/]+/CLAUDE\.md$")


@functools.lru_cache(maxsize=None)
def talks_touched(wt: Path, base: str = "origin/main", notes: bool = False) -> list[str]:
    """Talk directories a worktree changes: its commits since the merge base, plus its working tree.
    A talk's notes file (talks/<t>/CLAUDE.md) counts only with notes=True: a branch that edits
    every talk's notes (docs, tooling) does not change the talks."""
    paths = (git_out(["diff", "--name-only", f"{base}...HEAD", "--", "talks/"], wt) or "").splitlines()
    paths += porcelain_paths(git_out(["status", "--porcelain", "--", "talks/"], wt) or "")
    names = {p.split("/")[1] for p in paths
             if p.startswith("talks/") and p.count("/") >= 1 and (notes or not NOTES_RE.match(p))}
    return sorted(n for n in names if new_talk.NAME_RE.match(n))


def own_talks(wt: Path) -> list[str]:
    """The talks a worktree changes, for telling whose it is: talks_touched, or, where it has
    changed nothing but notes so far, the talks whose notes it changed."""
    return talks_touched(wt) or talks_touched(wt, notes=True)


LANE_RE = re.compile(r"^[a-z0-9][a-z0-9.-]*$")
LANE_MARK = "talk-lane"           # in a lane worktree's own git dir: {"talk", "lane"}


@functools.lru_cache(maxsize=None)
def lane_of(wt: Path, branch: str | None = None) -> dict | None:
    """{talk, lane} when the worktree is a lane, a second worktree of one talk (`open NAME --lane L`:
    .claude/worktrees/<slug>-<L> on talk/<slug>-<L>): its marker in the worktree's git dir, or that
    naming (a lane made by hand). Else None."""
    gitdir = git_out(["rev-parse", "--absolute-git-dir"], wt) if wt.is_dir() else None
    if gitdir:
        mark = read_json(Path(gitdir) / LANE_MARK)
        if mark.get("talk") and mark.get("lane"):
            return {"talk": mark["talk"], "lane": mark["lane"]}
    if branch is None:
        branch = git_out(["branch", "--show-current"], wt) if wt.is_dir() else None
    for t in talks_in(wt) if wt.is_dir() else []:
        slug = wt_slug(t)
        if wt.name.startswith(slug + "-") and branch == f"talk/{wt.name}" and LANE_RE.match(wt.name[len(slug) + 1:]):
            return {"talk": t, "lane": wt.name[len(slug) + 1:]}
    return None


def owns(path: Path, branch: str | None, talk: str) -> bool:
    """The worktree is the talk's own: named after it, on its talk/<slug> branch, one of its lanes,
    or changing that talk and no other (own_talks). A branch that changes several talks (tooling, a
    toolkit move, every talk's notes) is none of theirs, so open, session, deploy and pin never pick it."""
    slug = wt_slug(talk)
    return (path.name == slug or branch == f"talk/{slug}" or (lane_of(path, branch) or {}).get("talk") == talk
            or own_talks(path) == [talk])


def owners(repo: Repo, talk: str, lanes: bool = False) -> list[Worktree]:
    """Linked worktrees that are the talk's own (owns); its lanes only with lanes=True, last."""
    slug = wt_slug(talk)
    res = [w for w in worktrees(repo)
           if not (w.main or w.prunable or not w.path.is_dir()) and owns(w.path, w.branch, talk)]
    if not lanes:
        res = [w for w in res if (lane_of(w.path, w.branch) or {}).get("talk") != talk]
    res.sort(key=lambda w: ((lane_of(w.path, w.branch) or {}).get("talk") == talk,
                            w.path.name != slug, w.branch != f"talk/{slug}"))   # the one named after the talk first
    return res


def refuse_in_lane(repo: Repo, talk: str, verb: str) -> None:
    """ready and deploy run in the talk's own worktree, never in a lane: a lane's take or stamp
    would ship work the talk's branch has not got."""
    lane = lane_of(repo.here)
    if lane and lane["talk"] == talk:
        slug = wt_slug(talk)
        own = owners(repo, talk)
        raise UsageError(f"{repo.here.name} is lane {lane['lane']} of {talk}: {verb} runs in the talk's own worktree"
                         f"{' (' + str(own[0].path) + ')' if own else ''}, never in a lane. Merge talk/{slug}-{lane['lane']} "
                         f"into talk/{slug} there, then {verb} from it", lane=lane["lane"],
                         candidates=[str(w.path) for w in own])


def default_talk(repo: Repo, cwd: Path) -> str | None:
    try:
        rel = cwd.resolve().relative_to((repo.here / "talks").resolve())
        if rel.parts:
            return rel.parts[0]
    except ValueError:
        pass
    if repo.in_worktree:
        touched = own_talks(repo.here)
        if len(touched) == 1:
            return touched[0]
        named = [t for t in talks_in(repo.here) if wt_slug(t) == repo.here.name]
        if len(named) == 1 and not touched:         # the talk's own worktree, nothing changed yet
            return named[0]
        lane = lane_of(repo.here)
        if lane and not touched:                    # a lane of the talk, nothing changed yet
            return lane["talk"]
    return None


def resolve_talk(repo: Repo, name: str | None, cwd: Path) -> tuple[str, Path]:
    names = talks_in(repo.here)
    if name is None:
        talk = default_talk(repo, cwd)
        if not talk:
            raise UsageError("which talk? name one (any part of its directory name)", candidates=names)
    else:
        talk = match_talk(name, names)
    return talk, repo.here / "talks" / talk


def is_broadcast(raw: str) -> bool:
    """A talk made for television: `stage.look: broadcast`, `broadcast: true`, or the
    stage's film grain off (`stage.options.grain` exactly 0; 0.012 is a projector deck's)."""
    try:
        import talk_deck
        hm = talk_deck.parse_yaml(raw)
    except Exception:        # talk_deck.py missing, or a headmatter it cannot read: by the text
        return bool(re.search(r"^\s*(look:\s*['\"]?broadcast|broadcast:\s*true)\b", raw, re.M)
                    or re.search(r"\bgrain:\s*0(?:\.0*)?(?![.\d])", raw))
    if not isinstance(hm, dict):
        return False
    stage = hm.get("stage") if isinstance(hm.get("stage"), dict) else {}
    opts = stage.get("options") if isinstance(stage.get("options"), dict) else {}
    grain = opts.get("grain")
    return (str(stage.get("look", "")).lower() == "broadcast" or hm.get("broadcast") is True
            or (isinstance(grain, (int, float)) and not isinstance(grain, bool) and grain == 0))


def headmatter(deck: Path) -> tuple[dict, str]:
    """Top-level scalar keys of the deck's headmatter, and its raw text."""
    try:
        text = deck.read_text(encoding="utf-8")
    except OSError:
        return {}, ""
    m = re.match(r"---\r?\n(.*?)\r?\n---", text, re.S)
    if not m:
        return {}, ""
    keys = {}
    for line in m.group(1).splitlines():
        kv = re.match(r"^([\w-]+):\s*(.*?)\s*(?:#.*)?$", line)
        if kv and kv.group(2):
            keys[kv.group(1)] = kv.group(2).strip("'\"")
    return keys, m.group(1)


def read_json(p: Path) -> dict:
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def addon_pin(pkg: dict) -> str | None:
    deps = {**pkg.get("dependencies", {}), **pkg.get("devDependencies", {})}
    spec = deps.get("slidev-addon-videos") or deps.get("slidev-addon-stage") or ""
    return spec.split("#", 1)[1].split("&", 1)[0] if "#" in spec else None


def talk_info(root: Path, talk: str) -> dict:
    d = root / "talks" / talk
    pkg = read_json(d / "package.json")
    keys, raw = headmatter(d / "deck.md")
    deps = {**pkg.get("dependencies", {}), **pkg.get("devDependencies", {})}
    return {
        "name": talk,
        "slug": wt_slug(talk),
        "date": talk[:10].replace("_", "-"),
        "title": keys.get("title"),
        "description": pkg.get("description"),
        "lang": keys.get("lang"),
        "duration": keys.get("duration"),
        "stage": "slidev-addon-stage" in deps,
        "broadcast": is_broadcast(raw),
        "pin": addon_pin(pkg),
        "url": f"{new_talk.PAGES}/{talk}/",
    }


def upcoming(talk: str, today: dt.date | None = None) -> bool:
    """Dated today or later, or not dated yet (a 00 month or day)."""
    y, m, d = (int(x) for x in talk[:10].split("_"))
    if m == 0 or d == 0:
        return True
    try:
        return dt.date(y, m, d) >= (today or dt.date.today())
    except ValueError:
        return True


# ---------------------------------------------------------------- builds and the stage bins

SKIP_DIRS = {"node_modules", "dist", "dist-portable", "shots", ".scratch", ".wf", ".git"}


def talk_files(root: Path, talk: str, skip=None):
    """The files a build reads, as (path relative to root, path), in a fixed order: the talk, theme
    and components trees (the talk's components symlink is not followed), then the root lockfile and
    package.json. `skip(relative path)` leaves files out."""
    for base in (root / "talks" / talk, root / "theme", root / "components"):
        for dirpath, dirnames, filenames in os.walk(base):
            dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
            for f in sorted(filenames):
                p = Path(dirpath) / f
                rel = p.relative_to(root)
                if not (skip and skip(rel)):
                    yield rel, p
    for f in ("pnpm-lock.yaml", "package.json"):
        yield Path(f), root / f


def fingerprint(root: Path, talk: str, skip=None) -> str:
    """What a build depends on, by path, size and mtime (the build cache: the same machine and
    checkout, so a touch is as good as a change and no file is read)."""
    h = hashlib.sha1()
    for rel, p in talk_files(root, talk, skip):
        try:
            st = p.lstat() if len(rel.parts) > 1 else p.stat()
        except OSError:
            continue
        h.update(f"{rel}\0{st.st_size}\0{st.st_mtime_ns}\n".encode())
    return h.hexdigest()


def take_fingerprint(root: Path, talk: str) -> str:
    """What a recorded take shows (the plates, the PPTX's takes), by path, size and content: a take's
    fingerprint is committed (plates.json, pptx.json), and must stay current in another checkout,
    after a merge or a pull, where every mtime is new and no byte is. Left out: public/videos* (the
    clips, published on their own, and the plates themselves) and what the takes write (plates.json,
    pptx.json, the manifest). The stills stay in: a plate drifts over its own."""
    skip = take_skip(talk)
    h = hashlib.sha1()
    for rel, p in talk_files(root, talk, skip):
        try:
            with open(p, "rb") as f:
                digest = hashlib.file_digest(f, "sha1").hexdigest()
                size = os.fstat(f.fileno()).st_size
        except OSError:
            continue
        h.update(f"{rel}\0{size}\0{digest}\n".encode())
    return h.hexdigest()


plates_fingerprint = take_fingerprint      # the whole-take rule of plates.json before per-plate inputs


def take_skip(talk: str):
    """What a take's fingerprint leaves out: what the takes write (plates.json, pptx.json, the manifest,
    the stage's index public/plates.json), the plates, and public/videos*."""
    own = {Path("talks", talk, "videos", n) for n in ("plates.json", "pptx.json", "manifest.toml")}
    own.add(Path("talks", talk, "public", PLATE_INDEX))
    public = ("talks", talk, "public")

    def skip(rel: Path) -> bool:
        return (rel in own or bool(PLATE_RE.match(rel.name))
                or (rel.parts[:3] == public and len(rel.parts) > 4 and rel.parts[3].startswith("videos")))
    return skip


# ---------------------------------------------------------------- what a plate draws (its inputs)
#
# A plate is the world alone: the recorder hides the slide's DOM (.slidev-layout and the rest of
# lib/record-page.mjs's PLATE_HIDDEN), so the notes, the theme, styles/, CLAUDE.md, another talk's
# pins, and shared components a slide does not use cannot change it. Each plate's inputs, as three
# hashes, are kept per slide in videos/plates.json ("inputs"):
#   deck  what every plate's world is made of: the headmatter's world keys (stage:, videos:, the
#         aspect, the addons, the default transition), setup/**, public/data/** and the files the data
#         names, vite.config.*, the talk's package.json dependencies and its own importer in
#         pnpm-lock.yaml (the pins as resolved; no other talk's entries)
#   own   the slide: its frontmatter (less the deck's metadata on slide 1), its content with every
#         HTML comment (notes, facts ids) taken out, and the shared components it names, with the
#         files they import
#   prev  the slide before: its world keys (space, steps, clicks, transition, stage) and its component
#         tags with their attributes (a plate arrives from the slide before at its last click, its
#         clip run out, under the transition the slide before names)

HEAD_WORLD = ("stage", "videos", "aspectRatio", "canvasWidth", "addons", "transition", "colorSchema")
HEAD_META = {"title", "titleTemplate", "info", "lang", "htmlAttrs", "duration", "sources", "onscreen", "author",
             "keywords", "exportFilename", "download", "fonts", "theme", "routerMode", "drawings", "record",
             "presenter", "favicon", "seoMeta", "mdc", "highlighter", "lineNumbers", "monaco", "remoteAssets",
             "selectable", "contextMenu", "wakeLock", "browserExporter", "export", "info"}
SLIDE_WORLD = ("space", "steps", "clicks", "transition", "stage")
COMMENT_RE = re.compile(r"<!--[\s\S]*?-->")
COMPONENT_TAG_RE = re.compile(r"<([A-Z][A-Za-z0-9]*|[a-z][a-z0-9]*(?:-[a-z0-9]+)+)\b([^>]*)>")
IMPORT_RE = re.compile(r"""(?:\bfrom\s*|\bimport\s*\(\s*|\bimport\s+)['"](\.{1,2}/[^'"]+)['"]""")
CODE_SUFFIXES = (".vue", ".js", ".mjs", ".ts", ".json", ".glsl", ".frag", ".vert")


class FsTree:
    """The checkout's files by path relative to its root (posix strings)."""

    def __init__(self, root: Path):
        self.root = root

    def read(self, rel: str) -> bytes | None:
        try:
            p = self.root / rel
            return None if p.is_symlink() and p.is_dir() else p.read_bytes()
        except OSError:
            return None

    def files(self, rel: str) -> list[str]:
        base = self.root / rel
        out = []
        for dirpath, dirnames, filenames in os.walk(base):
            dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
            for f in sorted(filenames):
                out.append((Path(dirpath) / f).relative_to(self.root).as_posix())
        return out


class GitTree:
    """The same at a commit (git ls-tree, git cat-file): the take a plates.json was committed with."""

    def __init__(self, root: Path, rev: str):
        self.root, self.rev = root, rev
        out = git(["ls-tree", "-r", "-z", rev], root).stdout or ""
        self.blobs: dict[str, str] = {}
        for entry in out.split("\0"):
            if "\t" in entry:
                meta, path = entry.split("\t", 1)
                mode, kind, _sha = meta.split()
                if kind == "blob" and mode != "120000":          # a symlink (a talk's components/) is not followed
                    self.blobs[path] = _sha

    def read(self, rel: str) -> bytes | None:
        if rel not in self.blobs:
            return None
        r = subprocess.run(["git", "cat-file", "blob", self.blobs[rel]], cwd=self.root, capture_output=True)
        return r.stdout if r.returncode == 0 else None

    def files(self, rel: str) -> list[str]:
        """Under rel, in os.walk's order (a directory's files, then its subdirectories), SKIP_DIRS left out."""
        pre = rel.rstrip("/") + "/"
        tree: dict = {}
        for p in self.blobs:
            if p.startswith(pre):
                parts = p[len(pre):].split("/")
                if any(x in SKIP_DIRS for x in parts[:-1]):
                    continue
                node = tree
                for x in parts[:-1]:
                    node = node.setdefault(x, {})
                node.setdefault("\0files", []).append(parts[-1])

        def walk(node, prefix):
            for f in sorted(node.get("\0files", [])):
                yield prefix + f
            for d in sorted(k for k in node if k != "\0files"):
                yield from walk(node[d], prefix + d + "/")
        return list(walk(tree, pre))


def tree_take_fingerprint(tree, talk: str) -> str:
    """take_fingerprint, read from a tree (a commit): the old whole-take rule, to find the commit a
    plates.json of before the per-plate inputs was recorded at."""
    skip = take_skip(talk)
    h = hashlib.sha1()
    rels = [r for base in (f"talks/{talk}", "theme", "components") for r in tree.files(base)] + ["pnpm-lock.yaml", "package.json"]
    for rel in rels:
        if skip(Path(rel)):
            continue
        data = tree.read(rel)
        if data is None:
            continue
        h.update(f"{rel}\0{len(data)}\0{hashlib.sha1(data).hexdigest()}\n".encode())
    return h.hexdigest()


def canon(v) -> str:
    return json.dumps(v, sort_keys=True, ensure_ascii=False, default=str)


def lock_importer(text: str, importer: str) -> str:
    """The importer block of one workspace package in pnpm-lock.yaml (its specifiers and resolved
    versions), as text: the talk's own lock entries, no other talk's."""
    out, inside, in_importers = [], False, False
    for line in text.splitlines():
        if line and not line[0].isspace():
            in_importers = line.rstrip() == "importers:"
            inside = False
            continue
        if not in_importers:
            continue
        if line.startswith("  ") and not line.startswith("   ") and line.strip():
            inside = line.strip().rstrip(":").strip("'\"") == importer
            continue
        if inside:
            out.append(line.rstrip())
    return "\n".join(l for l in out if l.strip())


def json_strings(v):
    if isinstance(v, str):
        yield v
    elif isinstance(v, dict):
        for x in v.values():
            yield from json_strings(x)
    elif isinstance(v, list):
        for x in v:
            yield from json_strings(x)


def component_files(tree, talk: str):
    """{component name: [files]} of the shared components/ (and a talk's own components/ when it is a
    directory, not the symlink), and the tree's code files there, for imports."""
    files = tree.files("components") + tree.files(f"talks/{talk}/components")
    by_name: dict[str, list[str]] = {}
    for f in files:
        if f.endswith(".vue"):
            by_name.setdefault(Path(f).stem, []).append(f)
    return by_name, set(files)


def with_imports(tree, start: list[str], known: set[str]) -> list[str]:
    """The files, and the relative imports they make (transitively) that the tree has."""
    seen, todo = [], list(start)
    while todo:
        f = todo.pop(0)
        if f in seen:
            continue
        seen.append(f)
        data = tree.read(f)
        if data is None or not f.endswith(CODE_SUFFIXES):
            continue
        for m in IMPORT_RE.finditer(data.decode("utf-8", "replace")):
            target = os.path.normpath(str(Path(f).parent / m.group(1))).replace(os.sep, "/")
            for cand in (target, *(target + s for s in CODE_SUFFIXES), target + "/index.js", target + "/index.ts"):
                if cand in known:
                    todo.append(cand)
                    break
    return seen


def pascal(tag: str) -> str:
    return "".join(x[:1].upper() + x[1:] for x in tag.split("-")) if "-" in tag else tag


def world_of(slide) -> str:
    """What of a slide the next slide's plate arrives from: its world keys and its component tags."""
    if slide is None:
        return ""
    fm = {k: slide.frontmatter[k] for k in SLIDE_WORLD if k in slide.frontmatter}
    body = COMMENT_RE.sub("", slide.body)
    tags = [(pascal(m.group(1)), " ".join(m.group(2).split())) for m in COMPONENT_TAG_RE.finditer(body)]
    return canon({"fm": fm, "tags": tags})


def slide_text(slide) -> str:
    """The slide's content without notes or comments, whitespace evened out."""
    body = COMMENT_RE.sub("", slide.content)
    return "\n".join(l.rstrip() for l in body.splitlines() if l.strip())


def sha(*parts: str) -> str:
    h = hashlib.sha1()
    for p in parts:
        h.update(p.encode("utf-8", "replace") + b"\0")
    return h.hexdigest()


def plate_inputs(tree, talk: str) -> dict:
    """{"v": 1, "slides": {"N": {"deck", "own", "prev"}}} for every slide of the deck, by Slidev's
    number (hidden slides left out): what each plate draws (see above)."""
    import talk_deck
    t = f"talks/{talk}"
    text = (tree.read(f"{t}/deck.md") or b"").decode("utf-8", "replace")
    deck = talk_deck.parse_deck_text(text, Path(t) / "deck.md")
    head = deck.headmatter or {}
    h = hashlib.sha1()
    h.update(canon({k: head.get(k) for k in HEAD_WORLD if k in head}).encode())
    data_files = tree.files(f"{t}/public/data")
    named = []
    for f in data_files:
        if f.endswith(".json"):
            try:
                named += [x.lstrip("/") for x in json_strings(json.loads(tree.read(f) or b"null"))]
            except ValueError:
                pass
    refs = sorted({f"{t}/public/{x}" for x in named if "." in x and tree.read(f"{t}/public/{x}") is not None} - set(data_files))
    vite = [f for f in tree.files(t) if f.count("/") == 2 and Path(f).name.startswith("vite.config.")]
    for f in tree.files(f"{t}/setup") + data_files + refs + vite:
        data = tree.read(f)
        if data is not None:
            h.update(f"{f}\0{hashlib.sha1(data).hexdigest()}\n".encode())
    pkg = {}
    try:
        pkg = json.loads(tree.read(f"{t}/package.json") or b"{}")
    except ValueError:
        pass
    h.update(canon({k: pkg.get(k) for k in ("dependencies", "devDependencies", "optionalDependencies")}).encode())
    h.update(lock_importer((tree.read("pnpm-lock.yaml") or b"").decode("utf-8", "replace"), t).encode())
    deck_hash = h.hexdigest()
    by_name, known = component_files(tree, talk)
    slides, prev = {}, None
    for s in deck.visible:
        fm = {k: v for k, v in s.frontmatter.items() if k not in HEAD_META and not (s.index == 0 and k in HEAD_WORLD)}
        used = sorted({pascal(m.group(1)) for m in COMPONENT_TAG_RE.finditer(COMMENT_RE.sub("", s.body))})
        comp = with_imports(tree, [f for n in used for f in sorted(by_name.get(n, []))], known)
        ch = hashlib.sha1()
        for f in comp:
            ch.update(f"{f}\0{hashlib.sha1(tree.read(f) or b'').hexdigest()}\n".encode())
        slides[str(s.number)] = {"deck": deck_hash, "own": sha(canon(fm), slide_text(s), ch.hexdigest()),
                                 "prev": sha(world_of(prev))}
        prev = s
    return {"v": 1, "slides": slides}


def plate_key(inputs: dict) -> str:
    """One string for a plate's three hashes (the stage index's fingerprint of the plate)."""
    return sha(inputs.get("deck", ""), inputs.get("own", ""), inputs.get("prev", ""))[:16]


def take_commits(root: Path, talk: str) -> list[str]:
    """The commits a plates.json of the old rule may have been recorded at: the last that wrote it,
    and its parent."""
    last = git_out(["log", "-1", "--format=%H", "--", f"talks/{talk}/videos/plates.json"], root)
    if not last:
        return []
    parent = git_out(["rev-parse", "--verify", "--quiet", f"{last}^"], root)
    return [last] + ([parent] if parent else [])


def take_inputs(root: Path, talk: str, take: dict) -> tuple[dict | None, str | None]:
    """The inputs a take was recorded with, and how they are known: "recorded" (plates.json has them),
    "current" (an old plates.json whose whole-take fingerprint still matches the checkout), "commit
    <sha>" (one whose fingerprint matches the tree of the commit that wrote it, or its parent),
    "commit <sha>, approximately" (none matches: the commit that wrote it). (None, None) without a
    fingerprint or a git history: the whole-take rule applies."""
    rec = take.get("inputs")
    if isinstance(rec, dict) and isinstance(rec.get("slides"), dict):
        return rec, "recorded"
    fp = take.get("fingerprint")
    if not isinstance(fp, str):
        return None, None
    if fp == take_fingerprint(root, talk):
        return plate_inputs(FsTree(root), talk), "current"
    commits = take_commits(root, talk)
    for c in commits:
        tree = GitTree(root, c)
        if tree_take_fingerprint(tree, talk) == fp:
            return plate_inputs(tree, talk), f"commit {c[:12]}"
    if commits:
        return plate_inputs(GitTree(root, commits[0]), talk), f"commit {commits[0][:12]}, approximately"
    return None, None


def stale_plates(was: dict, now: dict, slides: list[int]) -> dict[int, str]:
    """{slide: why} for the plates whose inputs differ."""
    out = {}
    for n in slides:
        a, b = (was.get("slides") or {}).get(str(n)), (now.get("slides") or {}).get(str(n))
        if a == b:
            continue
        if not a:
            out[n] = "no inputs recorded"
        elif not b:
            out[n] = "the slide is gone"
        else:
            why = [w for k, w in (("deck", "the world"), ("own", f"slide {n}"), ("prev", f"slide {n - 1}'s world")) if a.get(k) != b.get(k)]
            if why:
                out[n] = " and ".join(why) + " changed"
    return out


def ranges(ns: list[int]) -> str:
    """[7, 8, 10] → "7-8,10"."""
    out, ns = [], sorted(set(ns))
    i = 0
    while i < len(ns):
        j = i
        while j + 1 < len(ns) and ns[j + 1] == ns[j] + 1:
            j += 1
        out.append(f"{ns[i]}-{ns[j]}" if j > i else str(ns[i]))
        i = j + 1
    return ",".join(out)


def version_key(v: str) -> tuple:
    """Semver precedence: 1.0.0-rc.9 < 1.0.0-rc.10 < 1.0.0."""
    v = v.lstrip("v").split("+", 1)[0]
    main, _, pre = v.partition("-")
    nums = tuple(int(x) if x.isdigit() else 0 for x in main.split(".")[:3])
    if not pre:
        return (nums, 1, ())
    return (nums, 0, tuple((0, int(x), "") if x.isdigit() else (1, 0, x) for x in pre.split(".")))


def stage_version(d: Path) -> str | None:
    """The stage the talk pins: the tag in its slidev-addon-stage spec, else the installed package's version."""
    deps = {**read_json(d / "package.json").get("dependencies", {}), **read_json(d / "package.json").get("devDependencies", {})}
    spec = deps.get("slidev-addon-stage") or ""
    ref = spec.split("#", 1)[1].split("&", 1)[0] if "#" in spec else ""
    if TAG_RE.match(ref):
        return ref.lstrip("v")
    return read_json(d / "node_modules" / "slidev-addon-stage" / "package.json").get("version")


def click_plates_on(d: Path) -> bool:
    """The talk pins a stage that plays click plates and reads the plate index (CLICK_PLATES_FROM)."""
    v = stage_version(d)
    try:
        return bool(v) and version_key(v) >= version_key(CLICK_PLATES_FROM)
    except ValueError:
        return False


def build_dir(talk: str) -> Path:
    """$TALK_TMP/talk-<slug>, or talk-<slug>-<lane> in a lane: two worktrees of one talk never share
    a build, a plates take or shots."""
    here = RUN.get("worktree")
    lane = lane_of(Path(here)) if here else None
    suffix = f"-{lane['lane']}" if lane and lane["talk"] == talk else ""
    return Path(cfg()["TALK_TMP"]) / f"talk-{wt_slug(talk)}{suffix}"


def installed(root: Path, talkdir: Path) -> bool:
    return (root / "node_modules").is_dir() and (talkdir / "node_modules").is_dir()


def do_build(repo: Repo, talk: str, pages: bool = False, extra: list | None = None,
             out_name: str = "site") -> tuple[int, dict]:
    """Build the talk into $TALK_TMP/talk-<slug>/<out_name>. Only the `site` build is the
    one shots, record and safe reuse (build.json); another (`pages`) is left out of it."""
    d = repo.here / "talks" / talk
    out = build_dir(talk) / out_name
    own = out_name == "site"
    base = f"/{REPO_NAME}/{talk}/" if pages else "/"
    data = {"talk": talk, "out": str(out), "base": base}
    if not installed(repo.here, d):
        data["error"] = f"not installed: run `pnpm install` in {repo.here}"
        OUT.say(f"error: {data['error']}")
        return 1, data
    env = tool_env({"VITE_VIDEOS_LOCAL_FIRST": "1"})   # clips from public/videos first, not GitHub
    pnpm = which("pnpm", env)
    if not pnpm:
        data["error"] = "pnpm not found"
        return 1, data
    if out.exists():
        shutil.rmtree(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    LOG.begin(repo.here, wt_slug(talk), "build")
    t0 = time.monotonic()
    r = run([pnpm, "build", "--base", base, "--out", out, *(extra or [])], cwd=d, env=env, log=True)
    data["seconds"] = round(time.monotonic() - t0, 1)
    ok = r.returncode == 0 and (out / "index.html").exists()
    data["summary"] = summarize(r.stdout, ok)
    if LOG.path:
        data["log"] = str(LOG.path)
    meta_path = build_dir(talk) / "build.json"
    if ok and not own:
        return 0, data
    if ok:
        meta = {"talk": talk, "root": str(repo.here), "head": git_out(["rev-parse", "HEAD"], repo.here),
                "fingerprint": fingerprint(repo.here, talk), "base": base,
                "built_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}
        meta_path.write_text(json.dumps(meta, indent=2) + "\n")
        return 0, data
    if own:
        meta_path.unlink(missing_ok=True)
    data["error"] = f"build failed (exit {r.returncode})"
    say_summary(data["summary"])
    return 1, data


def pages_check(root: Path, talk: str, *, url: str | None = None, site: str | None = None,
                prefix: str | None = None) -> dict:
    """scripts/pages_check.mjs in the render slot: a Pages-base build served under its prefix
    (site, prefix), or the live deck (url). → {ok, slides, failed, context_lost, …}"""
    env = tool_env()
    node = which("node", env)
    script = next((p for p in (root / "scripts" / "pages_check.mjs", SCRIPTS / "pages_check.mjs") if p.is_file()), None)
    if not node or not script:
        return {"ok": False, "error": "node not found" if not node else "scripts/pages_check.mjs not on this branch"}
    report = build_dir(talk) / ("pages-live.json" if url else "pages-check.json")
    report.parent.mkdir(parents=True, exist_ok=True)
    report.unlink(missing_ok=True)
    where = ["--url", url] if url else ["--site", site, "--prefix", prefix]
    t0 = time.monotonic()
    r, _plan = render_run([node, script, *where, "--json", report], root, env)
    rep = read_json(report)
    out = {"seconds": round(time.monotonic() - t0, 1), "exit": r.returncode, "report": str(report)}
    if not rep:
        say_summary(summarize(r.stdout, False))
        return {"ok": False, **out, "error": f"pages check wrote no report (exit {r.returncode})"}
    out.update(ok=r.returncode == 0 and rep.get("ok") is True, slides=rep.get("slides"), tier=rep.get("tier"),
               failed=(rep.get("failed") or [])[:20], context_lost=(rep.get("context_lost") or [])[:10])
    if rep.get("error"):
        out["error"] = rep["error"]
    if not out["ok"]:
        for f in out["failed"][:8]:
            OUT.say(f"  slide {f.get('slide')}: {f.get('request')}")
        for c in out["context_lost"][:4]:
            OUT.say(f"  slide {c.get('slide')}: {c.get('text')}")
    return out


def live_summary(live: dict) -> str:
    """One pages_check result in a line: what failed, and how far the walk got."""
    parts = [f"{len(live.get('failed') or [])} failed request(s)",
             f"{len(live.get('context_lost') or [])} lost context(s)",
             f"{live.get('slides') or 0} slide(s) walked"]
    if live.get("error"):
        parts.append(str(live["error"]))
    return ", ".join(parts)


def build_current(repo: Repo, talk: str) -> bool:
    meta = read_json(build_dir(talk) / "build.json")
    return (meta.get("root") == str(repo.here) and meta.get("base") == "/"
            and meta.get("fingerprint") == fingerprint(repo.here, talk)
            and (build_dir(talk) / "site" / "index.html").exists())


def stage_bin(kind: str, talkdir: Path) -> Path | None:
    """$SLIDEV_STAGE_BIN first, then the talk's installed slidev-addon-stage, then
    another talk's in the same checkout (the bins photograph any built deck)."""
    name = STAGE_BINS[kind]
    dirs = [Path(os.environ["SLIDEV_STAGE_BIN"])] if os.environ.get("SLIDEV_STAGE_BIN") else []
    dirs.append(talkdir / "node_modules" / "slidev-addon-stage" / "bin")
    dirs += sorted(talkdir.parent.glob("*/node_modules/slidev-addon-stage/bin"), reverse=True)
    for b in dirs:
        for cand in (b / name, b / f"{kind}.mjs", b / f"{kind}.js"):
            if cand.is_file():
                return cand
        rel = read_json(b.parent / "package.json").get("bin", {}).get(name)
        if rel and (b.parent / rel).is_file():
            return b.parent / rel
    return None


# ---------------------------------------------------------------- the render slot

def flock_holders(lock: Path) -> set[int]:
    """The pids /proc/locks names as holding a flock on `lock` (flock(1) by hand included)."""
    try:
        ino = lock.stat().st_ino
        text = Path("/proc/locks").read_text()
    except OSError:
        return set()
    holders = set()
    for line in text.splitlines():
        parts = line.split()
        if len(parts) > 5 and parts[1] == "FLOCK" and "->" not in parts:
            if parts[5].rsplit(":", 1)[-1] == str(ino):
                holders.add(int(parts[4]))
    return holders


def proc_locks_held_by_ancestor(lock: Path) -> bool:
    """An ancestor of this process holds a flock on `lock` (a run started inside `flock <lock> ...`)."""
    holders = flock_holders(lock)
    if not holders:
        return False
    pid = os.getppid()
    for _ in range(64):
        if pid in holders:
            return True
        try:
            stat = Path(f"/proc/{pid}/stat").read_text()
            pid = int(stat.rsplit(")", 1)[1].split()[1])
        except (OSError, ValueError, IndexError):
            return False
        if pid <= 1:
            return False
    return False


def pid_alive(pid) -> bool:
    try:
        os.kill(int(pid), 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    except (TypeError, ValueError, OverflowError):
        return False
    return True


def proc_age(pid: int) -> float | None:
    """Seconds since the process started (/proc/<pid>/stat's starttime, /proc/stat's btime)."""
    try:
        start = int(Path(f"/proc/{pid}/stat").read_text().rsplit(")", 1)[1].split()[19])
        btime = next(int(l.split()[1]) for l in Path("/proc/stat").read_text().splitlines() if l.startswith("btime "))
        return max(0.0, time.time() - (btime + start / os.sysconf("SC_CLK_TCK")))
    except (OSError, ValueError, IndexError, StopIteration):
        return None


def ago(seconds: float | None) -> str:
    if seconds is None:
        return "?"
    s = int(seconds)
    return f"{s // 3600}h{s % 3600 // 60:02d}m" if s >= 3600 else f"{s // 60}m{s % 60:02d}s" if s >= 60 else f"{s}s"


# The render queue's order: what blocks a venue first (deploy, ready), then recordings, then looks
# (shots, review), then the rest (render, export, safe, a suite run through talk render).
PRIORITY = {"deploy": 0, "ready": 0, "record": 1, "pptx": 1, "shots": 2, "review": 2}
PRIORITY_REST = 3


class RenderLock:
    """The machine's render lock ($RENDER_LOCK; flock(1) and flock(2) agree). A run already in
    the slot (talk render, a stage tool told so, a hand-run `flock <lock> ...`) does not take it again.

    Beside the lock: `<lock>.who`, the holder (pid, worktree, talk, verb, started), written on
    acquire and removed on release, so a waiter can say who it waits for and how long they have
    held it; and `<lock>.q/`, one ticket per waiter, `<priority>-<ns>-<pid>.json`, so waiters go in
    priority order (PRIORITY), first come first within one. Only the first ticket tries the lock; a
    ticket whose pid is dead is removed by whoever sees it. A hand-run `flock <lock> cmd` takes no
    ticket and writes no holder: it still excludes and is excluded by the flock itself, it only
    does not queue (a waiter names it by its pid from /proc/locks). `wait_max` seconds of waiting
    raise RenderWaitTimeout (exit 75)."""

    POLL = 0.2

    def __init__(self, path: Path | None = None, *, verb: str | None = None, talk: str | None = None,
                 wait_max: float | None = None, priority: int | None = None):
        self.path = Path(path or cfg()["RENDER_LOCK"])
        self.who = Path(f"{self.path}.who")
        self.queue = Path(f"{self.path}.q")
        self.verb = verb or RUN.get("verb") or "render"
        self.talk = talk if talk is not None else (LOG.ctx[1] if LOG.ctx else None)
        self.wait_max = wait_max if wait_max is not None else RUN.get("wait_max")
        pr = priority if priority is not None else RUN.get("priority")
        self.priority = int(pr) if pr is not None else PRIORITY.get(self.verb, PRIORITY_REST)
        self.f = None
        self.ticket: Path | None = None
        self.waited: float | None = None

    def held(self) -> bool:
        return (os.environ.get("TALK_RENDER_SLOT") is not None
                or os.environ.get("SLIDEV_STAGE_SHOTS_LOCKED") == str(self.path)
                or proc_locks_held_by_ancestor(self.path))

    # ---- the holder record and the queue, also read by `talk sessions`
    def holder(self) -> dict | None:
        """The live holder: its record, else a bare flock's pid from /proc/locks; None when free."""
        rec = read_json(self.who)
        if rec and pid_alive(rec.get("pid")) and int(rec["pid"]) in (flock_holders(self.path) or {int(rec["pid"])}):
            started = rec.get("started_ts")
            return {**rec, "age": time.time() - started if isinstance(started, (int, float)) else None}
        pids = sorted(flock_holders(self.path) - {os.getpid()})
        if pids:
            return {"pid": pids[0], "bare": True, "age": proc_age(pids[0])}
        return None

    def tickets(self) -> list[dict]:
        """The live tickets in queue order; dead ones removed."""
        out = []
        try:
            names = sorted(p.name for p in self.queue.iterdir() if p.suffix == ".json")
        except OSError:
            return out
        for n in names:
            p = self.queue / n
            try:
                prio, ns, pid = n[:-5].split("-")
                rec = {**read_json(p), "ticket": n, "priority": int(prio), "pid": int(pid), "since_ns": int(ns)}
            except ValueError:
                continue
            if not pid_alive(rec["pid"]):
                p.unlink(missing_ok=True)
                continue
            out.append(rec)
        return out

    def describe(self, h: dict | None) -> str:
        if not h:
            return "free"
        if h.get("bare"):
            return f"held by pid {h['pid']} for {ago(h.get('age'))} (no holder record: a hand-run flock?)"
        what = ", ".join(x for x in (h.get("verb"), h.get("talk"), h.get("worktree")) if x)
        return f"held by pid {h['pid']} ({what}) for {ago(h.get('age'))}"

    def record(self) -> dict:
        return {"pid": os.getpid(), "worktree": str(RUN.get("worktree") or os.getcwd()), "talk": self.talk,
                "verb": self.verb, "priority": self.priority, "started_ts": time.time(),
                "started": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}

    def _try(self) -> bool:
        try:
            fcntl.flock(self.f, fcntl.LOCK_EX | fcntl.LOCK_NB)
            return True
        except BlockingIOError:
            return False

    def _write_who(self) -> None:
        tmp = Path(f"{self.who}.{os.getpid()}")
        try:
            tmp.write_text(json.dumps(self.record()) + "\n", encoding="utf-8")
            os.replace(tmp, self.who)
        except OSError:
            tmp.unlink(missing_ok=True)

    def __enter__(self):
        if self.held():
            return self
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.f = open(self.path, "a")
        if not self.tickets() and self._try():          # free, and nobody queued before us
            self.waited = 0.0
            LOG.write(f"# render wait: 0 s, the slot {self.path} was free")
            self._write_who()
            return self
        self.queue.mkdir(parents=True, exist_ok=True)
        self.ticket = self.queue / f"{self.priority}-{time.time_ns():020d}-{os.getpid()}.json"
        self.ticket.write_text(json.dumps(self.record()) + "\n", encoding="utf-8")
        t0, said = time.monotonic(), None
        try:
            while True:
                line = self.tickets()
                mine = next((i for i, t in enumerate(line) if t["ticket"] == self.ticket.name), None)
                if mine is None:                       # removed by someone (a cleanup): take a place again
                    self.ticket.write_text(json.dumps(self.record()) + "\n", encoding="utf-8")
                    continue
                if mine == 0 and self._try():
                    break
                h = self.holder()
                news = (self.describe(h), mine)
                if news != said:
                    ahead = f"; {mine} ahead in the queue" if mine else ""
                    line = (f"waiting for {self.path} (another render): {news[0]}{ahead}"
                            + (f"; giving up after {self.wait_max:g} s" if self.wait_max is not None else ""))
                    OUT.say(line)
                    LOG.write(f"# {dt.datetime.now().isoformat(timespec='seconds')} {line}")    # the waits, measurable later
                    said = news
                waited = time.monotonic() - t0
                if self.wait_max is not None and waited >= self.wait_max:
                    LOG.write(f"# render wait: gave up after {waited:.1f} s (--wait-max {self.wait_max:g}): {self.describe(h)}")
                    raise RenderWaitTimeout(
                        f"the render slot was not free within --wait-max {self.wait_max:g} s: {self.describe(h)}",
                        lock=str(self.path), holder=h, waited=round(waited, 1))
                time.sleep(self.POLL)
        except BaseException:
            self.f.close()
            self.f = None
            raise
        finally:
            self.ticket.unlink(missing_ok=True)
        self.waited = round(time.monotonic() - t0, 1)
        LOG.write(f"# render wait: {self.waited:g} s for {self.path}")
        OUT.say(f"render slot: waited {self.waited:g} s")
        self._write_who()
        return self

    def __exit__(self, *exc):
        if self.f:
            if read_json(self.who).get("pid") == os.getpid():
                self.who.unlink(missing_ok=True)
            fcntl.flock(self.f, fcntl.LOCK_UN)
            self.f.close()
            self.f = None


def truthy(v: str | None) -> bool | None:
    v = (v or "").strip().lower()
    return True if v in ("1", "yes", "true", "on") else False if v in ("0", "no", "false", "off") else None


def queue_cli(env: dict) -> str | None:
    """`slidev-videos` with a `queue` verb on the tools' PATH, or None (then the flock, RenderLock, as
    before). RENDER_QUEUE=0 turns it off. The answer must be the queue's status object, so a CLI
    without the verb (or a stand-in) is not taken for one."""
    if truthy(cfg()["RENDER_QUEUE"]) is False:
        return None
    exe = which("slidev-videos", env)
    if not exe:
        return None
    r = run([exe, "queue", "status", "--json"], env=env, capture=True, timeout=20, quiet=True)
    try:
        status = json.loads(r.stdout) if r.returncode == 0 else None
    except ValueError:
        status = None
    return exe if isinstance(status, dict) and isinstance(status.get("jobs"), list) and "lock" in status else None


def queue_wait(q: str, env: dict, name: str, since_ns: int) -> dict | None:
    """The queue's record of the job `queue run` just ran (by its name, submitted after since_ns):
    {id, waited_s, ran_s}, for the log; None when the status does not say."""
    r = run([q, "queue", "status", "--json"], env=env, capture=True, timeout=20, quiet=True)
    try:
        status = json.loads(r.stdout)
    except ValueError:
        return None
    jobs = [j for j in (status.get("jobs") or []) + (status.get("recent") or [])
            if isinstance(j, dict) and j.get("name") == name and (j.get("submitted_ns") or 0) >= since_ns]
    if not jobs:
        return None
    j = max(jobs, key=lambda x: x.get("submitted_ns") or 0)
    sub = (j.get("submitted_ns") or 0) / 1e9
    out = {"id": j.get("id"), "state": j.get("state")}
    if j.get("start_ts") and sub:
        out["waited_s"] = round(j["start_ts"] - sub, 1)
    if j.get("start_ts") and j.get("end_ts"):
        out["ran_s"] = round(j["end_ts"] - j["start_ts"], 1)
    return out


def cluster_gpus(backend: str, env: dict) -> bool:
    """Does the cluster have GPU nodes: a gpu gres in sinfo, TotalGpus in condor_status."""
    if backend == "slurm":
        r = run(["sinfo", "-h", "-o", "%G"], env=env, capture=True, timeout=20, quiet=True)
        return r.returncode == 0 and "gpu" in r.stdout
    if backend == "condor":
        r = run(["condor_status", "-af", "TotalGpus"], env=env, capture=True, timeout=30, quiet=True)
        return r.returncode == 0 and any(x.isdigit() and int(x) > 0 for x in r.stdout.split())
    return False


def playwright_dirs(root: Path) -> list[str]:
    """The browser directories every playwright-core in this checkout needs, as Playwright
    names them under its browsers path (chromium_headless_shell-1217, chromium-1217, ffmpeg-1011)."""
    want = set()
    for bj in root.glob("node_modules/.pnpm/playwright-core@*/node_modules/playwright-core/browsers.json"):
        try:
            for b in json.loads(bj.read_text()).get("browsers", []):
                if b.get("name") in ("chromium", "chromium-headless-shell", "ffmpeg") and b.get("revision"):
                    want.add(f"{b['name'].replace('-', '_')}-{b['revision']}")
        except (OSError, ValueError):
            continue
    return sorted(want)


# A job uses the node-local browsers only when that node has every one this
# checkout needs; otherwise Playwright keeps its own path (~/.cache on the share).
BROWSERS_PRELUDE = ('d=$1; shift; ok=1; while [ "$1" != -- ]; do [ -f "$d/$1/INSTALLATION_COMPLETE" ] || ok=0; shift; done; '
                    'shift; [ "$ok" = 1 ] && export PLAYWRIGHT_BROWSERS_PATH="$d"; exec "$@"')


def with_local_browsers(cmd: list) -> list:
    d = cfg()["RENDER_BROWSERS"]
    dirs = playwright_dirs(find_repo(invocation_dir()).here) if d else []
    if not dirs or os.environ.get("PLAYWRIGHT_BROWSERS_PATH"):
        return cmd
    return ["sh", "-c", BROWSERS_PRELUDE, "talk-render", d, *dirs, "--", *cmd]


# srun starts one task per share of the allocation when only --cpus-per-task is
# given (photon: -c 4 ran 8 recorders, -c 16 ran 2, writing the same files), so
# the slot always asks for one task unless RENDER_SRUN_ARGS names a count.
NTASKS_RE = re.compile(r"^(-n\d*|--ntasks(=.*)?)$")


def srun_args(args: str) -> list:
    a = shlex.split(args or "")
    return a if any(NTASKS_RE.match(x) for x in a) else ["--ntasks=1", *a]


def render_plan(cmd: list, env: dict, gpu: bool | None = None) -> dict:
    """How the render backend runs `cmd`: {backend, argv, env (added variables), lock, gpu, note}.
    Slurm: srun, with --gres=gpu:1 where the cluster has GPUs, plus $RENDER_SRUN_ARGS.
    HTCondor: condor_run (it writes the submit file, waits for the job and prints its output;
    the job runs in the current directory, so the repos must be on a filesystem the execute
    nodes see), with request_gpus = 1 where the pool has GPUs. Else: the command itself under
    $RENDER_LOCK. Inside the slot already (a job, or talk render calling talk), the command itself."""
    cmd = [str(c) for c in cmd]
    backend = cfg()["RENDER_BACKEND"] or "local"
    if backend not in BACKENDS:
        raise UsageError(f"RENDER_BACKEND={backend}: {', '.join(BACKENDS)} ({cfg().sources['RENDER_BACKEND']})")
    inside = (os.environ.get("TALK_RENDER_SLOT") and "talk render") or (
        backend == "slurm" and os.environ.get("SLURM_JOB_ID") and "a Slurm job") or (
        backend == "condor" and os.environ.get("_CONDOR_JOB_AD") and "an HTCondor job")
    if inside:
        return {"backend": backend, "argv": cmd, "env": {}, "lock": None, "gpu": None, "note": f"already in {inside}"}
    if backend == "local":
        lock = str(cfg()["RENDER_LOCK"])
        q = queue_cli(env)
        if q:
            # the toolkit's queue (docs/render-queue.md there): the same flock, the same records, one
            # worker; the priority, name and --wait-max are RenderLock's
            verb = RUN.get("verb") or "render"
            pr = RUN.get("priority")
            prio = int(pr) if pr is not None else PRIORITY.get(verb, PRIORITY_REST)
            name = " ".join(x for x in (verb, LOG.ctx[1] if LOG.ctx else None) if x)
            wait = ["--wait-max", f"{RUN['wait_max']:g}"] if RUN.get("wait_max") is not None else []
            argv = [q, "queue", "run", "--name", name, "--priority", str(prio), *wait,
                    "--env", "TALK_RENDER_SLOT=local", "--", *cmd]
            # no SLIDEV_STAGE_SHOTS_LOCKED here: the worker sets it for the job
            return {"backend": "local", "argv": argv, "lock": None, "queue": True, "queue_name": name, "gpu": None,
                    "env": {"SLIDEV_RENDER_LOCK": lock}}
        return {"backend": "local", "argv": cmd, "lock": lock, "gpu": None,
                "env": {"TALK_RENDER_SLOT": "local", "SLIDEV_STAGE_SHOTS_LOCKED": lock}}
    if gpu is None:
        gpu = truthy(cfg()["RENDER_GPUS"])
    if gpu is None:
        gpu = cluster_gpus(backend, env)
    cmd = with_local_browsers(cmd)
    if backend == "slurm":
        slot = ["srun", *(["--gres=gpu:1"] if gpu else []), *srun_args(cfg()["RENDER_SRUN_ARGS"])]
        argv = [*slot, *cmd]
    else:
        slot = ["condor_run", *(["-a", "request_gpus = 1"] if gpu else []), "-a", "getenv = True"]
        argv = [*slot, shlex.join(cmd)]
    return {"backend": backend, "argv": argv, "slot": slot, "env": {"TALK_RENDER_SLOT": backend}, "lock": None, "gpu": gpu}


def render_run(cmd: list, cwd: Path, env: dict, gpu: bool | None = None) -> tuple[subprocess.CompletedProcess, dict]:
    plan = render_plan(cmd, env, gpu)
    env = {**env, **plan["env"]}
    if plan.get("note"):
        OUT.say(f"render: {plan['note']}")
    elif plan["backend"] == "slurm":
        # what runs, --ntasks=1 and --gres included, not only the setting
        OUT.say(f"render slot: {shlex.join(plan['slot'])} (RENDER_SRUN_ARGS: {cfg().sources['RENDER_SRUN_ARGS']})")
    if plan["lock"]:
        with RenderLock(Path(plan["lock"])) as lk:
            plan["waited_s"] = lk.waited
            return run(plan["argv"], cwd=cwd, env=env, log=True), plan
    if plan.get("queue"):
        env.pop("SLIDEV_STAGE_SHOTS_LOCKED", None)      # else `queue run` takes itself to be in the slot already
        since = time.time_ns()
        LOG.write(f"# render: through the queue as {plan['queue_name']!r}, submitted {dt.datetime.now().isoformat(timespec='seconds')}")
        r = run(plan["argv"], cwd=cwd, env=env, log=True)       # the queue's wait lines (stderr) land in the log too
        job = queue_wait(plan["argv"][0], env, plan["queue_name"], since)
        if job:
            plan["job"] = job
            if job.get("waited_s") is not None:
                plan["waited_s"] = job["waited_s"]
            LOG.write(f"# render wait: {job.get('waited_s', '?')} s in the queue before job {job.get('id')} started"
                      + (f"; it ran {job['ran_s']} s" if job.get("ran_s") is not None else ""))
        if r.returncode == WAIT_EXIT and "did not start within --wait-max" in (r.stdout or ""):
            raise RenderWaitTimeout(f"the render queue did not start the job within --wait-max {RUN['wait_max']:g} s",
                                    lock=env.get("SLIDEV_RENDER_LOCK"), waited=RUN["wait_max"])
        return r, plan
    return run(plan["argv"], cwd=cwd, env=env, log=True), plan


def gl_settings(env: dict) -> dict:
    return {k: env[k] for k in GL_KEYS if env.get(k)}


def ensure_build(repo: Repo, talk: str, no_build: bool, rebuild: bool) -> tuple[int, dict | None]:
    site = build_dir(talk) / "site"
    if no_build:
        if not (site / "index.html").exists():
            return 1, {"error": f"no build at {site}: drop --no-build"}
        return 0, None
    if rebuild or not build_current(repo, talk):
        return do_build(repo, talk)
    OUT.say(f"the build at {site} is current")
    return 0, None


def run_stage_bin(repo: Repo, kind: str, talk: str, args: list, *, no_build=False, rebuild=False) -> tuple[int, dict]:
    d = repo.here / "talks" / talk
    data: dict = {"talk": talk}
    b = stage_bin(kind, d)
    if not b:
        raise UsageError(f"{STAGE_BINS[kind]} is not installed: set SLIDEV_STAGE_BIN to a slidev-videos "
                         f"packages/stage/bin, or install the talk")
    data["bin"] = str(b)
    code, built = ensure_build(repo, talk, no_build, rebuild)
    if built:
        data["build"] = built
    if code:
        data.setdefault("error", (built or {}).get("error", "build failed"))
        return code, data
    env = tool_env()
    node = which("node", env)
    if not node:
        data["error"] = "node not found"
        return 1, data
    # shots, record and safe queue for the render slot themselves; the GL settings
    # (SLIDEV_STAGE_GL, ..._CHROMIUM_ARGS, ..._CHROMIUM_ENV) reach them through env
    data["gl"] = gl_settings(env)
    LOG.begin(repo.here, wt_slug(talk), kind)
    r, plan = render_run([node, b, build_dir(talk) / "site", *args], d, env)
    data["render"] = {k: plan[k] for k in ("backend", "lock", "queue", "gpu", "waited_s") if plan.get(k) is not None}
    data["tool_exit"] = r.returncode
    data["summary"] = summarize(r.stdout, r.returncode == 0, keep=r"\b(renderer|backend)\b|WARNING")
    if LOG.path:
        data["log"] = str(LOG.path)
    say_summary(data["summary"])
    # shots exits 2 on bad arguments (safe's 2 is "could not check"); any other failure is 1
    return (0 if r.returncode == 0 else 2 if (r.returncode, kind) == (2, "shots") else 1), data


def supports(binfile: Path, flag: str) -> bool:
    try:
        return f"'{flag}'" in binfile.read_text() or f'"{flag}"' in binfile.read_text()
    except OSError:
        return False


def do_shots(repo: Repo, talk: str, *, slides=None, changed=False, sheet=False, out=None,
             no_build=False, rebuild=False, extra: list | None = None, quiet_flags: bool = False) -> tuple[int, dict]:
    d = repo.here / "talks" / talk
    b = stage_bin("shots", d)
    outdir = Path(out) if out else d / "shots"
    args = [outdir]
    if slides:
        args += ["--slides", slides]
    for flag, on in (("--changed", changed), ("--sheet", sheet)):
        if on:
            if b and supports(b, flag):
                args.append(flag)
            elif not quiet_flags:
                OUT.say(f"warning: this slidev-stage-shots has no {flag} (SLIDEV_STAGE_BIN gives the new one); going without")
    # the settling shots tool writes <out>/shots.ndjson itself; the first one wants --json
    report = outdir / "shots.ndjson"
    if b and not supports(b, "--changed") and supports(b, "--json") and "--json" not in (extra or []):
        report = outdir / "report.json"
        args += ["--json", report]
    started = time.time()
    code, data = run_stage_bin(repo, "shots", talk, args + list(extra or []), no_build=no_build, rebuild=rebuild)
    data["out"] = str(outdir)
    if report.exists() and report.stat().st_mtime >= started:      # this run's, not an old one
        data["report"] = str(report)
    return code, data


# ---------------------------------------------------------------- steps for check / review / ready

def step(name: str, cmd: list | None, cwd: Path, env: dict | None = None, skip: str | None = None) -> dict:
    if skip:
        OUT.say(f"-- {name}: skipped ({skip})")
        return {"name": name, "ok": True, "skipped": skip}
    OUT.say(f"-- {name}")
    t0 = time.monotonic()
    r = run(cmd, cwd=cwd, env=env or tool_env(), log=True)
    res = {"name": name, "ok": r.returncode == 0, "exit": r.returncode, "seconds": round(time.monotonic() - t0, 1),
           "cmd": shlex.join(str(c) for c in cmd), "summary": summarize(r.stdout, r.returncode == 0)}
    if LOG.path:
        res["log"] = str(LOG.path)
    if r.returncode == 127:
        res["error"] = f"{cmd[0]} not found"
    if r.returncode:
        say_summary(res["summary"])
    return res


def stage_types(d: Path) -> list[str]:
    """The talk's own object types: registerBuilder('x', ...) in setup/, plus --types in its stage:check."""
    types = set()
    if (d / "setup").is_dir():
        for p in (d / "setup").rglob("*"):
            if p.suffix in (".js", ".mjs", ".ts", ".vue") and p.is_file():
                types.update(TYPE_RE.findall(p.read_text(encoding="utf-8", errors="replace")))
    script = read_json(d / "package.json").get("scripts", {}).get("stage:check", "")
    m = re.search(r"--types[=\s]+([\w:,-]+)", script)
    if m:
        types.update(t for t in m.group(1).split(",") if t)
    return sorted(types)


# pnpm-lock.yaml's `packages:` block of a tarball with a subpath
# (`…#path:/packages/stage`) keeps `path:` in its resolution. A pnpm 10.33 reinstall
# (Innoday's v0.8.2 pin) rewrote the older toolkit tarballs without it: three talks
# installed the slidev-videos root as slidev-addon-stage and failed to build on Pages
# (fixed on main, e3a23df). A missing `gitHosted` alone is sound: 10.33 writes new
# blocks without it, and they build.
LOCK_KEY_RE = re.compile(r"^  '?([^\s'][^']*?)'?:\s*$")
# a tarball key ends `…#path:/packages/stage`, a git one `…#<sha>&path:/packages/stage`
LOCK_SUBPATH_RE = re.compile(r"[#&]path:([^&#\s]+)$")
LOCK_FIX = "pnpm talk lock --fix (puts each lost `path:` back, then pnpm install --frozen-lockfile)"


def lock_subpath_problems(text: str) -> list[dict]:
    """Every block in `packages:` keyed `…#path:P` or `…&path:P` whose resolution lacks `path: P`:
    [{package, missing, line}], in the file's order."""
    problems: list[dict] = []
    section, key = None, None
    for n, line in enumerate(text.splitlines(), 1):
        if line and not line[0].isspace():
            section, key = line.rstrip().rstrip(":"), None
            continue
        if section != "packages":
            continue
        m = LOCK_KEY_RE.match(line)
        if m:
            key = m.group(1)
            continue
        if key and line.startswith("    resolution:"):
            sub = LOCK_SUBPATH_RE.search(key)
            want = f"path: {sub.group(1)}" if sub else ""
            if want and not re.search(r"[{,]\s*" + re.escape(want) + r"\s*[,}]", line.split(":", 1)[1]):
                problems.append({"package": key, "missing": want, "line": n})
            key = None
    return problems


def lock_restore_paths(text: str) -> tuple[str, list[dict]]:
    """Put `path: P` back into every `packages:` resolution whose key ends in `#path:P` or `&path:P`
    (lock_subpath_problems). The other keys stay as pnpm wrote them; `path` goes before the first
    key that sorts after it, as pnpm orders them (git: commit, path, repo, type; tarball: gitHosted,
    integrity, path, tarball). → the text, and the problems it fixed."""
    probs = lock_subpath_problems(text)
    if not probs:
        return text, []
    lines = text.splitlines(keepends=True)
    fixed = []
    for p in probs:
        i = p["line"] - 1
        line = lines[i]
        body = line.rstrip("\r\n")
        nl = line[len(body):]
        head, brace, rest = body.partition("{")
        if not brace or "}" not in rest:
            continue                                   # not pnpm's flow form: left for a person
        inner, _, tail = rest.rpartition("}")
        items = [x.strip() for x in inner.split(",") if x.strip()]
        at = next((j for j, x in enumerate(items) if x.split(":", 1)[0].strip() > "path"), len(items))
        items.insert(at, p["missing"])
        lines[i] = head + "{" + ", ".join(items) + "}" + tail + nl
        fixed.append(p)
    return "".join(lines), fixed


def lock_step(root: Path) -> dict:
    """The lockfile check as a step of check (so review and ready) and of pin."""
    lock = root / "pnpm-lock.yaml"
    probs = lock_subpath_problems(lock.read_text(encoding="utf-8")) if lock.is_file() else []
    res = {"name": "lockfile", "ok": not probs, "problems": probs}
    for p in probs:
        OUT.say(f"error: pnpm-lock.yaml:{p['line']}: {p['package']} lacks `{p['missing']}` in its resolution")
    if probs:
        res["fix"] = LOCK_FIX
        OUT.say(f"fix: {LOCK_FIX}")
    return res


def pnpm_install(wt: Path, *args: str) -> int:
    """pnpm install in a checkout, never prompting (agents have no TTY, and a prompt there exits 0
    having done nothing); its output goes to the verb's log."""
    env = tool_env()
    pnpm = which("pnpm", env)
    if not pnpm:
        OUT.say("error: pnpm not found")
        return 127
    r = run([pnpm, "install", *args, "--config.confirm-modules-purge=false"], cwd=wt, env=env,
            stdin=subprocess.DEVNULL, log=True)
    if r.returncode:
        say_summary(summarize(r.stdout, False))
    return r.returncode


def lock_repair(root: Path, frozen: bool = True) -> dict:
    """lock --fix: restore the lost `path:` keys (lock_restore_paths), then `pnpm install
    --frozen-lockfile` must pass, which also installs what the restored keys name. A failure there
    means the lockfile is wrong for another reason: the file goes back as it was. pin, install()
    (open, new) and the post-merge hook run this after every plain `pnpm install`, the operation
    that drops the keys (pnpm 10.33, e3a23df)."""
    lock = root / "pnpm-lock.yaml"
    res: dict = {"name": "lockfile", "restored": 0, "fixed": []}
    if not lock.is_file():
        return {**res, "ok": True, "problems": [], "note": "no pnpm-lock.yaml"}
    before = lock.read_text(encoding="utf-8")
    after, fixed = lock_restore_paths(before)
    left = lock_subpath_problems(after)
    res.update(restored=len(fixed), fixed=fixed)
    if not fixed:
        res.update(ok=not left, problems=left)
        if left:
            res["error"] = f"{len(left)} resolution(s) lack their `path:` and are not in pnpm's flow form: edit them by hand"
        return res
    if left:
        res.update(ok=False, problems=left, error=f"{len(left)} resolution(s) could not be restored; nothing written")
        return res
    lock.write_text(after, encoding="utf-8")
    for p in fixed:
        OUT.say(f"pnpm-lock.yaml:{p['line']}: {p['package']}: `{p['missing']}` restored")
    res.update(ok=True, problems=[], frozen=frozen)
    if not frozen:
        OUT.say("not checked with pnpm install --frozen-lockfile (--no-install): run it before committing")
        return res
    code = pnpm_install(root, "--frozen-lockfile")
    if code:
        lock.write_text(before, encoding="utf-8")
        res.update(ok=False, frozen_exit=code,
                   error=(f"pnpm install --frozen-lockfile failed (exit {code}) after restoring {len(fixed)} `path:` "
                          "key(s): the lockfile disagrees with the pins for another reason; put back as it was. Take "
                          "main's (git checkout origin/main -- pnpm-lock.yaml), pnpm install, pnpm talk lock --fix"))
    return res


def cmd_lock(repo: Repo, a, extra) -> tuple[int, dict]:
    """The lockfile check alone: deploy.yml's plan job runs it before any build. --fix repairs it."""
    if getattr(a, "fix", False):
        LOG.begin(repo.here, "outreach", "lock")
        res = lock_repair(repo.here, frozen=not a.no_install)
        if res.get("error"):
            OUT.say(f"error: {res['error']}")
        elif res["restored"]:
            OUT.say(f"restored {res['restored']} `path:` key(s) in pnpm-lock.yaml"
                    + (", and pnpm install --frozen-lockfile passed: commit it" if res.get("frozen") else ""))
        else:
            OUT.say("pnpm-lock.yaml: every subpath is there; nothing to restore")
        return (0 if res["ok"] else 1), res
    res = lock_step(repo.here)
    if res["ok"]:
        OUT.say("pnpm-lock.yaml: every tarball keeps its subpath")
    return (0 if res["ok"] else 1), res


def do_check(repo: Repo, talk: str, pages: bool = False) -> tuple[int, dict]:
    d = repo.here / "talks" / talk
    env = tool_env()
    info = talk_info(repo.here, talk)
    steps = [lock_step(repo.here)]
    sv = which("slidev-videos", env)
    if (d / "videos.toml").exists():
        steps.append(step("videos:check", [sv or "slidev-videos", "check"], d, env))
    types = stage_types(d) if info["stage"] else []
    if info["stage"]:
        pnpm = which("pnpm", env) or "pnpm"
        steps.append(step("stage:check", [pnpm, "exec", "slidev-stage-check", ".", *(["--types", ",".join(types)] if types else [])], d, env))
    OUT.say("-- build")
    code, b = do_build(repo, talk, pages=pages)
    steps.append({"name": "build", "ok": code == 0, **b})
    ok = all(s["ok"] for s in steps)
    return (0 if ok else 1), {"talk": talk, "types": types, "steps": steps, "site": b.get("out")}


def delegate_script(repo: Repo, verb: str) -> Path | None:
    for root in (repo.here, SCRIPTS.parent):
        p = root / "scripts" / DELEGATES[verb]
        if p.is_file():
            return p
    return None


def run_delegate(repo: Repo, verb: str, args: list, capture_json: bool = False) -> tuple[int, dict | None]:
    """lint / facts / map live in their own scripts; the JSON object is theirs.
    capture_json: run it with --json, its whole output into the log, its object back."""
    script = delegate_script(repo, verb)
    if not script:
        raise UsageError(f"`{verb}` is not installed on this branch (scripts/{DELEGATES[verb]} comes with feat/facts-lint)")
    args = list(args)
    cut = args.index("--") if "--" in args else len(args)
    if (OUT.json or capture_json) and "--json" not in args[:cut]:
        args.insert(cut, "--json")      # before a `--`, where it is still an option
    cmd = [sys.executable, script, *args]
    if capture_json:
        r = run(cmd, cwd=repo.here, env=tool_env(), capture=True)
        LOG.write(f"\n$ {shlex.join(str(c) for c in cmd)}\n{r.stdout}{r.stderr}# exit {r.returncode}")
        try:
            return r.returncode, json.loads(r.stdout) if r.stdout.strip() else None
        except ValueError:
            return r.returncode, None
    r = subprocess.run([str(c) for c in cmd], cwd=repo.here, env=tool_env())   # its stdout is ours
    return r.returncode, None


def lint_digest(obj: dict | None, first: int = 5) -> dict:
    """The counts of a talk_lint report and its first findings, errors first."""
    if not isinstance(obj, dict):
        return {"error": "lint printed no JSON report (see the log)"}
    fs = sorted(obj.get("findings") or [], key=lambda f: f.get("severity") != "error")
    lines = []
    for f in fs[:first]:
        where = f"{f.get('file')}:{f.get('line')}" if f.get("line") else str(f.get("file"))
        sl = f" slide {f['slide']}" if f.get("slide") else ""
        lines.append(clip(f"{where}{sl} {'E' if f.get('severity') == 'error' else 'W'} {f.get('code')} {f.get('message')}"))
    return {"errors": obj.get("errors"), "warnings": obj.get("warnings"), "counts": obj.get("counts"),
            "findings_total": len(fs), "first": lines}


# ---------------------------------------------------------------- github

def on_github(repo: Repo) -> bool:
    url = git_out(["remote", "get-url", "origin"], repo.main) or ""
    return "github.com" in url and which("gh") is not None


def gh_json(args: list, cwd: Path, timeout: float = 20):
    r = run(["gh", *args], cwd=cwd, capture=True, timeout=timeout, quiet=True)
    if r.returncode != 0:
        return None, (r.stderr or r.stdout).strip().splitlines()[-1:] or [f"gh exit {r.returncode}"]
    try:
        return json.loads(r.stdout), None
    except ValueError:
        return None, ["gh printed no JSON"]


RUN_FIELDS = "databaseId,headSha,status,conclusion,url,event,createdAt,displayTitle"


def last_pages_run(repo: Repo) -> dict:
    if not on_github(repo):
        return {"error": "origin is not on GitHub, or gh is missing"}
    data, err = gh_json(["run", "list", "--workflow", "deploy.yml", "-L", "1", "--json", RUN_FIELDS], repo.main)
    if err:
        return {"error": err[0] if err else "gh failed"}
    return data[0] if data else {}


def http_status(url: str, timeout: float = 15) -> int:
    try:
        with urllib.request.urlopen(urllib.request.Request(url, method="GET"), timeout=timeout) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except (urllib.error.URLError, OSError):
        return 0


def videos_release(root: Path, talkdir: Path) -> tuple[str | None, str]:
    """The talk's videos release as the videos CLI resolves it: [defaults] of the root videos.toml
    under the talk's; the tag defaults to videos-<talk>, the repo to origin's GitHub one."""
    defaults: dict = {}
    for p in (root / "videos.toml", talkdir / "videos.toml"):
        try:
            with open(p, "rb") as f:
                defaults.update(tomllib.load(f).get("defaults", {}))
        except (OSError, tomllib.TOMLDecodeError):
            pass
    tag = defaults.get("release_tag") or f"videos-{talkdir.name.lower().replace('_', '-')}"
    repo_name = defaults.get("repo")
    if not repo_name:
        m = re.search(r"github\.com[:/]([^/\s]+/[^/\s]+?)(?:\.git)?/?$", git_out(["remote", "get-url", "origin"], root) or "")
        repo_name = m.group(1) if m else None
    return repo_name, tag


def release_assets(repo_name: str | None, tag: str, cwd: Path) -> dict[str, int] | None:
    """{asset: bytes} of a videos release; None when gh is missing or cannot list it."""
    if not which("gh"):
        return None
    data, err = gh_json(["release", "view", tag, *(["--repo", repo_name] if repo_name else []), "--json", "assets"], cwd)
    if err or not isinstance(data, dict):
        return None
    return {a["name"]: int(a.get("size") or 0) for a in data.get("assets", []) if a.get("name")}


# ---------------------------------------------------------------- verbs

def cmd_new(repo: Repo, a, extra) -> tuple[int, dict]:
    if not new_talk.NAME_RE.match(a.name):
        raise UsageError(f"{a.name!r} is not YYYY_MM_DD_Name")
    slug = wt_slug(a.name)
    wt = repo.main / ".claude" / "worktrees" / slug
    branch = f"talk/{slug}"
    data = {"talk": a.name, "worktree": str(wt), "branch": branch, "url": f"{new_talk.PAGES}/{a.name}/"}
    if wt.exists():
        data["error"] = f"{wt} exists: `pnpm talk open {slug}`"
        OUT.say(f"error: {data['error']}")
        return 1, data
    if git(["rev-parse", "--verify", "--quiet", f"refs/heads/{branch}"], repo.main).returncode == 0:
        data["error"] = f"branch {branch} exists: `pnpm talk open {slug}`"
        OUT.say(f"error: {data['error']}")
        return 1, data
    if not a.no_fetch:
        r = git(["fetch", "--quiet", "origin"], repo.main, timeout=60)
        if r.returncode:
            OUT.say(f"warning: git fetch failed ({r.stderr.strip()[:200]}); using the {a.base} this clone has")
    if git(["cat-file", "-e", f"{a.base}:talks/{a.name}"], repo.main).returncode == 0:
        data["error"] = f"talks/{a.name} already exists on {a.base}: `pnpm talk open {slug}`"
        OUT.say(f"error: {data['error']}")
        return 1, data
    r = run(["git", "worktree", "add", wt, "-b", branch, a.base, "--no-track"], cwd=repo.main, capture=True)
    if r.returncode:
        data["error"] = f"git worktree add failed: {r.stderr.strip()}"
        OUT.say(f"error: {data['error']}")
        return 1, data
    scaffold = [sys.executable, wt / "scripts" / "new_talk.py", a.name, "--lang", a.lang]
    if a.title:
        scaffold += ["--title", a.title]
    if a.stage:
        scaffold += ["--stage", a.stage]
    if a.duration:
        scaffold += ["--duration", str(a.duration)]
    if a.broadcast:
        scaffold.append("--broadcast")
    if a.aspect:
        scaffold += ["--aspect", a.aspect]
    r = run(scaffold, cwd=wt, capture=True)
    OUT.say((r.stdout + r.stderr).rstrip())
    if r.returncode:
        data["error"] = f"scaffold failed (exit {r.returncode}); the worktree stays at {wt}"
        return 1, data
    data["installed"] = False
    if not a.no_install:
        LOG.begin(wt, slug, "new")
        code = install(wt)
        data["installed"] = code == 0
        if code:
            data["error"] = f"pnpm install failed in {wt}; rerun it there"
            return 1, data
    OUT.show(str(wt))
    OUT.say(f"\nNext: cd {wt}\n  talks/{a.name}/CLAUDE.md: ask the owner the Brief questions, write the answers there\n"
            f"  pnpm talk dev {slug}")
    return 0, data


def install(wt: Path, report: dict | None = None) -> int:
    """pnpm install, then the lockfile repair (lock_repair): a plain install may drop other talks'
    `path:` keys, and nothing that installs leaves them dropped. `report` gets the repair's result."""
    LOG.begin(wt, wt.name, "install")
    code = pnpm_install(wt)
    if code:
        return 1 if code == 127 else code
    rep = lock_repair(wt)
    if report is not None:
        report["lockfile"] = rep
    if rep["restored"] and rep["ok"]:
        OUT.say(f"pnpm install dropped {rep['restored']} `path:` key(s) from pnpm-lock.yaml; restored, "
                "and pnpm install --frozen-lockfile passed")
    if not rep["ok"]:
        OUT.say(f"error: {rep.get('error', 'pnpm-lock.yaml lost its subpaths')}")
        return 1
    return 0


def known_talks(repo: Repo) -> dict[str, list[str]]:
    """Every talk any checkout has, and where: worktree paths, or 'origin/main'."""
    where: dict[str, list[str]] = {}
    for w in [Worktree(repo.here, "", None, False, False)] + worktrees(repo):
        if w.path.is_dir():
            for t in talks_in(w.path):
                where.setdefault(t, [])
                if str(w.path) not in where[t]:
                    where[t].append(str(w.path))
    for line in (git_out(["ls-tree", "--name-only", "origin/main", "talks/"], repo.main) or "").splitlines():
        t = line.split("/")[-1]
        if new_talk.NAME_RE.match(t):
            where.setdefault(t, []).append("origin/main")
    return where


def open_lane(repo: Repo, talk: str, lane: str, no_install: bool = False, dry_run: bool = False) -> tuple[int, dict]:
    """A second worktree of the talk: .claude/worktrees/<slug>-<lane> on talk/<slug>-<lane>, made from
    talk/<slug> (origin/main when the talk has no branch yet), with its own build dir; ready and
    deploy refuse there. Found again when it exists."""
    if not LANE_RE.match(lane):
        raise UsageError(f"--lane {lane!r}: lower-case letters, digits, '.' and '-'")
    slug = wt_slug(talk)
    name = f"{slug}-{lane}"
    wt, branch = repo.main / ".claude" / "worktrees" / name, f"talk/{name}"
    data = {"talk": talk, "lane": lane}
    for w in worktrees(repo):
        if w.path.resolve() == wt.resolve() or w.branch == branch:
            data.update(worktree=str(w.path), branch=w.branch, created=False)
            return 0, data
    if git(["cat-file", "-e", f"origin/main:talks/{talk}"], repo.main).returncode != 0 and \
            git(["rev-parse", "--verify", "--quiet", f"refs/heads/talk/{slug}"], repo.main).returncode != 0:
        data["error"] = f"talks/{talk} is on neither origin/main nor talk/{slug}: a lane starts from one of them"
        OUT.say(f"error: {data['error']}")
        return 1, data
    has_branch = git(["rev-parse", "--verify", "--quiet", f"refs/heads/{branch}"], repo.main).returncode == 0
    base = f"talk/{slug}" if git(["rev-parse", "--verify", "--quiet", f"refs/heads/talk/{slug}"], repo.main).returncode == 0 \
        else "origin/main"
    add = ["git", "worktree", "add", wt, branch] if has_branch else \
        ["git", "worktree", "add", wt, "-b", branch, base, "--no-track"]
    data["base"] = None if has_branch else base
    if dry_run:
        OUT.say("dry run: would run " + shlex.join(str(x) for x in add))
        data.update(worktree=str(wt), branch=branch, created=False, would_create=True)
        return 0, data
    r = run(add, cwd=repo.main, capture=True)
    if r.returncode:
        data["error"] = f"git worktree add failed: {r.stderr.strip()}"
        OUT.say(f"error: {data['error']}")
        return 1, data
    gitdir = git_out(["rev-parse", "--absolute-git-dir"], wt)
    if gitdir:
        (Path(gitdir) / LANE_MARK).write_text(json.dumps({"talk": talk, "lane": lane}) + "\n", encoding="utf-8")
    lane_of.cache_clear()
    data.update(worktree=str(wt), branch=branch, created=True, installed=False)
    OUT.say(f"lane {lane} of {talk}: {wt} on {branch}" + (f", from {base}" if not has_branch else "")
            + f"; its builds go to {Path(cfg()['TALK_TMP']) / ('talk-' + name)}; ready and deploy run in the talk's own worktree")
    if not no_install:
        LOG.begin(wt, name, "open")
        data["installed"] = install(wt) == 0
        if LOG.path:
            data["log"] = str(LOG.path)
    return (0 if no_install or data["installed"] else 1), data


def open_worktree(repo: Repo, name: str, no_install: bool = False, dry_run: bool = False,
                  lane: str | None = None) -> tuple[int, dict]:
    """The talk's worktree, made from origin/main (or its talk/<slug> branch) when it has none;
    with lane, a second one (open_lane)."""
    where = known_talks(repo)
    talk = match_talk(name, sorted(where))
    if lane:
        return open_lane(repo, talk, lane, no_install, dry_run)
    found = owners(repo, talk)
    data = {"talk": talk}
    if found:
        w = found[0]
        data.update(worktree=str(w.path), branch=w.branch, created=False, others=[str(o.path) for o in found[1:]])
        for o in found[1:]:
            OUT.say(f"also changed in {o.path} ({o.branch})")
        return 0, data
    slug = wt_slug(talk)
    wt = repo.main / ".claude" / "worktrees" / slug
    branch = f"talk/{slug}"
    if git(["cat-file", "-e", f"origin/main:talks/{talk}"], repo.main).returncode != 0:
        data["error"] = f"talks/{talk} is in no worktree of its own and not on origin/main ({', '.join(where[talk])})"
        OUT.say(f"error: {data['error']}")
        return 1, data
    has_branch = git(["rev-parse", "--verify", "--quiet", f"refs/heads/{branch}"], repo.main).returncode == 0
    add = ["git", "worktree", "add", wt, branch] if has_branch else \
        ["git", "worktree", "add", wt, "-b", branch, "origin/main", "--no-track"]
    if dry_run:
        OUT.say("dry run: would run " + shlex.join(str(x) for x in add))
        data.update(worktree=str(wt), branch=branch, created=False, would_create=True)
        return 0, data
    r = run(add, cwd=repo.main, capture=True)
    if r.returncode:
        data["error"] = f"git worktree add failed: {r.stderr.strip()}"
        OUT.say(f"error: {data['error']}")
        return 1, data
    data.update(worktree=str(wt), branch=branch, created=True, installed=False)
    if not no_install:
        LOG.begin(wt, slug, "open")
        data["installed"] = install(wt) == 0
        if LOG.path:
            data["log"] = str(LOG.path)
    return (0 if no_install or data["installed"] else 1), data


def cmd_open(repo: Repo, a, extra) -> tuple[int, dict]:
    code, data = open_worktree(repo, a.name, a.no_install, lane=getattr(a, "lane", None))
    if data.get("worktree"):
        OUT.show(data["worktree"])
    return code, data


def cmd_list(repo: Repo, a, extra) -> tuple[int, dict]:
    where = known_talks(repo)
    here_talks = set(talks_in(repo.here))
    rows = []
    for t in sorted(where):
        root = repo.here if t in here_talks else Path(next((p for p in where[t] if p != "origin/main"), str(repo.here)))
        info = talk_info(root, t) if (root / "talks" / t).is_dir() else {"name": t, "slug": wt_slug(t)}
        info["where"] = where[t]
        info["worktrees"] = [str(w.path) for w in owners(repo, t)]
        rows.append(info)
    for r in rows:
        flags = " ".join(x for x in (r.get("lang") or "", "stage" if r.get("stage") else "", "broadcast" if r.get("broadcast") else "") if x)
        wts = ", ".join(Path(w).name for w in r["worktrees"])
        OUT.show(f"{r['name']:<34} {(r.get('description') or r.get('title') or '')[:48]:<48} {flags:<16} "
                 f"{(r.get('pin') or '')[:10]:<10} {wts}")
    return 0, {"talks": rows}


def cmd_status(repo: Repo, a, extra) -> tuple[int, dict]:
    if not a.no_fetch:
        r = git(["fetch", "--quiet", "origin"], repo.main, timeout=20)
        if r.returncode:
            OUT.say("warning: git fetch failed (offline?); ahead/behind is against the origin/main this clone last saw")
    problems, rows = [], []
    for w in worktrees(repo):
        row = {"path": str(w.path), "branch": w.branch, "head": w.head[:12], "main_checkout": w.main}
        if w.prunable or not w.path.is_dir():
            row["missing"] = True
            rows.append(row)
            continue
        counts = git_out(["rev-list", "--left-right", "--count", "origin/main...HEAD"], w.path)
        if counts:
            behind, ahead = (int(x) for x in counts.split())
            row.update(ahead=ahead, behind=behind)
        dirty = porcelain_paths(git_out(["status", "--porcelain"], w.path) or "")
        talks = talks_touched(w.path)
        row.update(dirty=len(dirty), dirty_files=dirty[:12], talks=talks,
                   notes=[t for t in talks_touched(w.path, notes=True) if t not in talks])   # their CLAUDE.md only
        if w.main and w.branch != "main":
            problems.append(f"the main checkout is on {w.branch or 'a detached HEAD'}; it stays on main "
                            f"(work in a worktree: pnpm talk open <name>)")
        rows.append(row)
    deploys, readies = [], []
    sd = repo.common / "talk-status"
    if sd.is_dir():
        deploys = [read_json(p) for p in sorted(sd.glob("*.json")) if not p.name.endswith(".ready.json")]
        readies = [read_json(p) for p in sorted(sd.glob("*.ready.json"))]
    pages = last_pages_run(repo)
    # The table is the human form of the object: under --json it is not printed at all, so stdout,
    # and a shell that merges stderr into it (as agents' tools do), carries the one object alone.
    show = (lambda *_: None) if OUT.json else OUT.show
    for r in rows:
        name = "main checkout" if r["main_checkout"] else Path(r["path"]).name
        if r.get("missing"):
            show(f"{name:<22} missing (git worktree prune)")
            continue
        ab = f"ahead {r.get('ahead', '?')}, behind {r.get('behind', '?')}"
        notes = f"notes of {len(r['notes'])} talk{'s' * (len(r['notes']) != 1)}" if r["notes"] else ""
        show(f"{name:<22} {r['branch'] or '(detached)':<28} {ab:<22} dirty {r['dirty']:<4} "
             + " ".join(r["talks"] + ([notes] if notes else [])))
    for d in readies:
        show(f"ready   {d.get('talk')}: {'passed' if d.get('ok') else 'FAILED'} {(d.get('sha') or '')[:12]} "
             f"{d.get('finished_at', '')}" + (f" (skipped {', '.join(d['skip'])})" if d.get("skip") else ""))
    for d in deploys:
        show(f"deploy  {d.get('talk')}: {'deployed' if d.get('deployed') else 'NOT deployed'} {d.get('sha', '')[:12]} "
             f"{d.get('finished_at', '')} {d.get('url', '')}")
    if pages.get("error"):
        show(f"pages   unknown ({pages['error']})")
    elif pages:
        show(f"pages   {pages.get('status')} {pages.get('conclusion') or ''} {pages.get('headSha', '')[:12]} "
             f"{pages.get('createdAt', '')} {pages.get('url', '')}")
    for p in problems:
        OUT.say(f"problem: {p}")
    return (1 if problems else 0), {"worktrees": rows, "deploys": deploys, "ready": readies, "pages": pages,
                                    "problems": problems}


def cmd_dev(repo: Repo, a, extra) -> tuple[int, dict]:
    talk, d = resolve_talk(repo, a.name, invocation_dir())
    if not installed(repo.here, d):
        raise UsageError(f"not installed: run `pnpm install` in {repo.here}")
    env = tool_env()
    r = run([which("pnpm", env) or "pnpm", "dev", *extra], cwd=d, env=env)
    return (0 if r.returncode in (0, 130) else 1), {"talk": talk, "tool_exit": r.returncode}


def cmd_build(repo: Repo, a, extra) -> tuple[int, dict]:
    talk, _ = resolve_talk(repo, a.name, invocation_dir())
    LOG.begin(repo.here, wt_slug(talk), "build")
    code, data = do_build(repo, talk, pages=a.pages, extra=extra)
    report_steps([{"name": "build", "ok": code == 0, **data}])
    return code, data


def cmd_check(repo: Repo, a, extra) -> tuple[int, dict]:
    talk, _ = resolve_talk(repo, a.name, invocation_dir())
    LOG.begin(repo.here, wt_slug(talk), "check")
    code, data = do_check(repo, talk, pages=a.pages)
    report_steps(data["steps"])
    return code, data


def report_steps(steps: list) -> None:
    """One line per step; what the tools printed is in the log, whose path is printed once."""
    for s in steps:
        state = "FAILED" if not s["ok"] else ("skipped" if s.get("skipped") else "ok")
        sm, notes = s.get("summary") or {}, []
        if s.get("errors") is not None:                       # lint
            notes.append(f"{s['errors']} errors, {s['warnings']} warnings")
        elif isinstance(s.get("warnings"), list) and s["warnings"]:          # plates
            notes.append(f"{len(s['warnings'])} warning(s)")
        elif sm.get("error_lines") or sm.get("warning_lines"):
            notes.append(f"{sm.get('error_lines', 0)} error / {sm.get('warning_lines', 0)} warning lines")
        OUT.show(f"{s['name']:<14} {state}" + (f"  ({s['seconds']} s)" if s.get("seconds") is not None else "")
                 + (f"  {s['error']}" if s.get("error") else "") + (f"  {s['skipped']}" if s.get("skipped") else "")
                 + "".join(f"  {n}" for n in notes))
    if LOG.path:
        OUT.show(f"{'log':<14} {LOG.path}")


def cmd_shots(repo: Repo, a, extra) -> tuple[int, dict]:
    talk, _ = resolve_talk(repo, a.name, invocation_dir())
    LOG.begin(repo.here, wt_slug(talk), "shots")
    return do_shots(repo, talk, slides=a.slides, changed=a.changed, sheet=a.sheet, out=a.out,
                    no_build=a.no_build, rebuild=a.rebuild, extra=extra)


def cmd_review(repo: Repo, a, extra) -> tuple[int, dict]:
    talk, _ = resolve_talk(repo, a.name, invocation_dir())
    LOG.begin(repo.here, wt_slug(talk), "review")
    code, check = do_check(repo, talk)
    steps = list(check["steps"])
    shots = None
    if any(s["name"] == "build" and s["ok"] for s in steps):
        OUT.say("-- shots (changed slides, contact sheet)")
        scode, shots = do_shots(repo, talk, changed=True, sheet=True, no_build=True)
        steps.append({"name": "shots", "ok": scode == 0, **{k: v for k, v in shots.items() if k != "talk"}})
    else:
        steps.append({"name": "shots", "ok": False, "skipped": "no build"})
    report_steps(steps)
    ok = all(s["ok"] for s in steps)
    return (0 if ok else 1), {"talk": talk, "steps": steps, "shots": (shots or {}).get("out")}


def cmd_delegate(repo: Repo, a, extra) -> tuple[int, dict | None]:
    if a.verb == "facts":
        code, _ = run_delegate(repo, "facts", list(a.rest))
        return code, None
    talk, d = resolve_talk(repo, a.name, invocation_dir())
    args = [str(d)] + (["--release"] if getattr(a, "release", False) else [])
    args += [f for f, on in (("--ids", getattr(a, "ids", False)), ("--no-write", getattr(a, "no_write", False))) if on]
    if a.verb != "lint":
        code, _ = run_delegate(repo, a.verb, args)
        return code, None
    # lint: its report into the log; the terminal gets the counts and the first findings
    LOG.begin(repo.here, wt_slug(talk), "lint")
    code, obj = run_delegate(repo, "lint", args, capture_json=True)
    if not isinstance(obj, dict):
        OUT.say(f"error: lint printed no JSON report; see {LOG.path}")
        return (code or 1), {"talk": talk, "error": "lint printed no JSON report", "log": str(LOG.path)}
    obj["log"] = str(LOG.path)
    if OUT.json:                     # the delegate's own object, with the log's path added
        print(json.dumps(obj, ensure_ascii=False))
        return (code if code in (0, 1, 2) else 1), None
    dg = lint_digest(obj, first=15)
    for line in dg["first"]:
        OUT.show(line)
    more = dg["findings_total"] - len(dg["first"])
    OUT.show(f"{talk}: {dg['errors']} error(s), {dg['warnings']} warning(s)"
             + (" — " + ", ".join(f"{k} {v}" for k, v in sorted((dg["counts"] or {}).items())) if dg["counts"] else ""))
    OUT.show(f"{'... ' + str(more) + ' more; ' if more > 0 else ''}full report: {LOG.path}")
    return code, None


def plate_name(no: int, click: int = 0) -> str:
    return f"{int(no):02d}{f'-c{int(click)}' if click else ''}-plate.mp4"


def plate_no(name: str) -> int:
    return int(PLATE_RE.match(name).group(1))


def plate_click(name: str) -> int:
    return int(PLATE_RE.match(name).group(2) or 0)


def plates_in(d: Path, clicks: bool = False) -> list[str]:
    """The NN-plate.mp4 in a directory (and the NN-cK-plate.mp4 with clicks), by slide and click
    number (lexical order would put 100 before 11)."""
    return sorted((p.name for p in d.glob("*-plate.mp4") if PLATE_RE.match(p.name) and (clicks or not plate_click(p.name))),
                  key=lambda n: (plate_no(n), plate_click(n)))


def take_names(take: dict) -> list[str]:
    """The plates a take lists: a slide's own (`slides`), then its clicks' (`clicks`: {"10": [1]})."""
    slides = take.get("slides") if isinstance(take.get("slides"), list) else []
    clicks = take.get("clicks") if isinstance(take.get("clicks"), dict) else {}
    names = [plate_name(n) for n in slides if isinstance(n, int)]
    for n in slides:
        if isinstance(n, int):
            names += [plate_name(n, k) for k in clicks.get(str(n), []) if isinstance(k, int) and k > 0]
    return sorted(names, key=lambda x: (plate_no(x), plate_click(x)))


ARRIVE_SHARE = 0.05     # the camera has arrived once no later key moves it more than 5 % of its distance


def camera_at(pose: dict) -> tuple[float, float, float] | None:
    """Where a pose puts the camera: `at` plus `dist` along yaw and pitch (degrees); None if it is not
    numbers (a station's name, a relative pose)."""
    try:
        at = [float(x) for x in pose["at"]]
        dist, yaw, pitch = float(pose.get("dist", 0)), math.radians(float(pose.get("yaw", 0))), math.radians(float(pose.get("pitch", 0)))
    except (KeyError, TypeError, ValueError):
        return None
    if len(at) != 3:
        return None
    return (at[0] + dist * math.cos(pitch) * math.sin(yaw), at[1] + dist * math.sin(pitch),
            at[2] + dist * math.cos(pitch) * math.cos(yaw))


def arrival_seconds(space) -> float | None:
    """When a slide's camera arrives: `space.arrive` (seconds), else the first key of `space.path` after
    which no key moves the camera more than ARRIVE_SHARE of that key's distance (the rule E6 gives the
    stage). None without a path of numeric poses."""
    if not isinstance(space, dict):
        return None
    if isinstance(space.get("arrive"), (int, float)) and not isinstance(space.get("arrive"), bool):
        return float(space["arrive"])
    path = space.get("path")
    if not isinstance(path, list) or not path:
        return None
    keys = []
    for k in path:
        if not (isinstance(k, list) and len(k) == 2 and isinstance(k[1], dict)):
            return None
        try:
            t = float(k[0])
        except (TypeError, ValueError):
            return None
        pos = camera_at(k[1])
        if pos is None:
            return None
        keys.append((t, pos, float(k[1].get("dist", 0) or 0)))
    for i, (t, pos, dist) in enumerate(keys):
        if all(math.dist(pos, p) <= ARRIVE_SHARE * max(dist, 1e-9) for _, p, _ in keys[i + 1:]):
            return t
    return None


def slide_arrivals(d: Path) -> dict[int, float | None]:
    """{slide number: arrival_seconds} of the deck."""
    import talk_deck
    try:
        deck = talk_deck.parse_deck(d / "deck.md")
    except OSError:
        return {}
    return {s.number: arrival_seconds(s.frontmatter.get("space")) for s in deck.visible}


def slide_ids_of(d: Path, write: bool = False) -> dict[int, str]:
    """{number: stable id} of the talk's slides (talk_deck.slide_ids); {} when the deck cannot be read."""
    try:
        import talk_deck
        return talk_deck.slide_ids(d, write=write)
    except (OSError, ValueError):
        return {}


def tagged(name: str, ids: dict[int, str]) -> str:
    """A plate, or a slide number, with the slide's stable id: "07-plate.mp4 [globe-3f2a]"."""
    no = plate_no(name) if PLATE_RE.match(name) else int(name)
    return f"{name} [{ids[no]}]" if no in ids else name


def capped_warning(talk: str, name: str, ids: dict[int, str] | None = None) -> str:
    """The recorder stopped this plate at its --max before the slide settled: it ends mid-flight."""
    return (f"{tagged(name, ids or {})}: cut off unsettled at the recorder's --max "
            f"(re-record: pnpm talk record {wt_slug(talk)} --plates -- --max N)")


def plates_step(repo: Repo, talk: str, strict: bool = False) -> dict:
    """ready's plates step: every plate of the take in videos/plates.json is on the talk's videos
    release (a Pages build has no public/videos: a plate that is only local is not there, and the
    stage shows the living still) or at least local, the take is current (the talk's fingerprint),
    no plate was cut off unsettled at the recorder's --max, the sizes are within budget. Each miss
    is a warning (a re-record takes an hour); --strict-plates makes them fail the step."""
    d = repo.here / "talks" / talk
    pj = d / "videos" / "plates.json"
    if not pj.exists():
        return step("plates", None, d, skip="no plates")
    OUT.say("-- plates (each on the release or local, the take current, within budget)")
    take = read_json(pj)
    slides = [n for n in take.get("slides") or [] if isinstance(n, int)] if isinstance(take.get("slides"), list) else []
    names = take_names(take)
    warnings: list[str] = []
    info: list[str] = []
    if not names:       # a merge's conflict markers, a hand edit: a warning like the rest, the file state named
        warnings.append("videos/plates.json is unreadable or lists no slides (a merge conflict, a hand edit?): "
                        f"restore it from the last take, or pnpm talk record {wt_slug(talk)} --plates")
    dest = d / "public" / "videos"
    local = {n: (dest / n).stat().st_size for n in names if (dest / n).is_file()}
    released: dict[str, int] = {}
    unpublished: list[str] = []
    missing = [n for n in names if n not in local]
    repo_name, tag = videos_release(repo.here, d)
    assets = release_assets(repo_name, tag, d) if names else {}
    if assets is None and missing:
        warnings.append(f"{len(missing)} plate(s) not local, and release {tag} could not be listed (gh)")
    elif assets is None:
        warnings.append(f"release {tag} could not be listed (gh): whether the {len(local)} local plate(s) are on it is unknown")
    else:
        released = {n: assets[n] for n in missing if n in assets}
        unpublished = [n for n in names if n in local and n not in assets]
        for n in names:
            if n in unpublished:
                warnings.append(f"{n}: local only, not on release {tag} (pnpm videos:publish --only {n})")
            elif n in missing and n not in assets:
                warnings.append(f"{n}: not local, not on release {tag} (pnpm talk record {wt_slug(talk)} --plates, then publish)")
    # stale: per plate, by what it draws (plate_inputs); a plates.json of before the inputs is read
    # against the commit it was recorded at, else by the whole-take rule
    slug = wt_slug(talk)
    ids = slide_ids_of(d)
    inputs, basis = take_inputs(repo.here, talk, take) if names else (None, None)
    why: dict[int, str] = {}
    if inputs is None:
        stale = bool(names) and take.get("fingerprint") != plates_fingerprint(repo.here, talk)
        if stale:
            warnings.append(f"stale: the talk changed since the plates were recorded (pnpm talk record {slug} --plates)")
    else:
        why = stale_plates(inputs, plate_inputs(FsTree(repo.here), talk), slides)
        stale = bool(why)
        if stale:
            warnings.append(f"stale: {', '.join(tagged(f'{n:02d}', ids) for n in sorted(why))} ("
                            + "; ".join(f"{n:02d}: {w}" for n, w in sorted(why.items()))
                            + f") (pnpm talk record {slug} --plates -- --slides {ranges(list(why))})")
        if basis != "recorded":
            info.append(f"videos/plates.json has the whole-take fingerprint of before the per-plate inputs; read per plate "
                        f"against {basis}. pnpm talk record {slug} --plates --adopt writes them in (then commit it)")
    if take.get("index") and not (d / "public" / PLATE_INDEX).is_file():
        warnings.append(f"public/{PLATE_INDEX} (the stage's plate index) is missing: the stage asks for no click plate "
                        f"(restore it from the last take, or pnpm talk record {slug} --plates)")
    capped = take.get("capped") if isinstance(take.get("capped"), dict) else {}
    cut = [n for n in names if capped.get(n) is True]       # a take before the settle report says nothing: no warning
    # a plate cut at the --max the take asked for, on a slide whose camera had arrived before it, is the
    # cut the talk asked for (a slow drift that never settles): info. Unknown arrival, or after the cut: a warning
    asked = take.get("max") if isinstance(take.get("max"), (int, float)) and not isinstance(take.get("max"), bool) else None
    arrivals = slide_arrivals(d) if cut and asked is not None else {}
    for n in cut:
        arr = arrivals.get(plate_no(n)) if not plate_click(n) else None
        if arr is not None and arr <= asked:
            info.append(f"{tagged(n, ids)}: cut at the asked --max {asked:g} s, after the camera arrived at {arr:g} s "
                        "(the drift goes on past the cut)")
        else:
            warnings.append(capped_warning(talk, n, ids))
    recorded = take.get("bytes") if isinstance(take.get("bytes"), dict) else {}
    sizes = {n: local[n] if n in local else released[n] if n in released else int(recorded.get(n) or 0) for n in names}
    warnings += [f"{n}: {sizes[n] / MB:.1f} MB, over the {PLATE_MB} MB a plate may take" for n in names if sizes[n] > PLATE_MB * MB]
    total = sum(sizes.values())
    if total > PLATES_MB * MB:
        warnings.append(f"{total / MB:.1f} MB of plates, over the {PLATES_MB} MB a deck may take")
    for w in warnings:
        OUT.say(f"   warning: {w}")
    for i in info:
        OUT.say(f"   info: {i}")
    ok = not (strict and warnings)
    res = {"name": "plates", "ok": ok, "slides": len(names), "local": len(local), "released": len(released),
           "stale": stale, "capped": cut, "bytes": sizes, "warnings": warnings}
    if inputs is not None:
        res.update(stale_slides=sorted(why), inputs=basis)
    if info:
        res["info"] = info
    if unpublished:
        res["publish"] = f"pnpm videos:publish --only {' '.join(unpublished)}"
        OUT.say(f"   to put the local plates on the release, in talks/{talk}: {res['publish']}")
    if not ok:
        res["error"] = f"{len(warnings)} warning{'s' if len(warnings) != 1 else ''} (--strict-plates)"
    return res


def ready_stamp(repo: Repo, talk: str) -> Path:
    return repo.common / "talk-status" / f"{wt_slug(talk)}.ready.json"


def cmd_ready(repo: Repo, a, extra) -> tuple[int, dict]:
    talk, d = resolve_talk(repo, a.name, invocation_dir())
    refuse_in_lane(repo, talk, "ready")
    skip = {x.strip() for v in (a.skip or []) for x in v.split(",") if x.strip()}   # --skip a --skip b, or --skip a,b
    unknown = skip - {"lint", "check", "shots", "pages", "preflight", "venue", "plates", "pptx", "safe"}
    if unknown:
        raise UsageError(f"--skip takes lint, check, shots, pages, preflight, venue, plates, pptx, safe (not {', '.join(sorted(unknown))})")
    LOG.begin(repo.here, wt_slug(talk), "ready")
    # first, before a build that would run on what the lockfile says rather than what is pinned
    drift = lock_drift(repo.here, talk)
    if drift:
        fix = lock_fix(repo.here)
        OUT.say(LOCK_DRIFT_SAY + fix[0])
        OUT.say(f"\n{talk}: NOT ready")
        return 1, {"talk": talk, "ready": False, "error": "pnpm-lock.yaml does not match the talk's package.json",
                   "drift": drift, "fix": fix, "steps": [{"name": "lockfile", "ok": False, "drift": drift}]}
    head0 = git_out(["rev-parse", "HEAD"], repo.here)
    dirty0 = porcelain_paths(git_out(["status", "--porcelain"], repo.here) or "")
    info = talk_info(repo.here, talk)
    env = tool_env()
    steps = []
    if "lint" in skip:
        steps.append(step("lint", None, d, skip="--skip lint"))
    elif not delegate_script(repo, "lint"):
        steps.append({"name": "lint", "ok": False, "error": "not installed on this branch (feat/facts-lint); --skip lint to go without"})
    else:
        OUT.say("-- lint --release")
        code, obj = run_delegate(repo, "lint", [str(d), "--release"], capture_json=True)
        dg = lint_digest(obj)
        steps.append({"name": "lint", "ok": code == 0, "exit": code, **dg, "log": str(LOG.path)})
        if code:
            say_summary({"first": dg.get("first", [])})
    built = False
    if "check" in skip:
        steps.append(step("check", None, d, skip="--skip check"))
    else:
        code, check = do_check(repo, talk)
        steps += [dict(s, name=f"check/{s['name']}") for s in check["steps"]]
        built = any(s["name"] == "build" and s["ok"] for s in check["steps"])
    if "shots" in skip:
        steps.append(step("shots", None, d, skip="--skip shots"))
    elif "check" not in skip and not built:
        steps.append({"name": "shots", "ok": False, "skipped": "no build"})
    else:
        # the slides that changed since the last shots, where the tool can tell (review shot the rest)
        OUT.say("-- shots (changed slides)")
        try:
            code, shots = do_shots(repo, talk, no_build=built, changed=True, quiet_flags=True)
            steps.append({"name": "shots", "ok": code == 0, **{k: v for k, v in shots.items() if k != "talk"}})
        except UsageError as e:
            steps.append({"name": "shots", "ok": False, "error": str(e)})
    # the deck as Pages serves it: built with the Pages base, served under that prefix
    # with nothing at the root, every slide walked; an asset outside the base fails here
    if "pages" in skip:
        steps.append(step("pages", None, d, skip="--skip pages"))
    else:
        OUT.say("-- pages (the Pages base, served under its prefix)")
        code, pb = do_build(repo, talk, pages=True, out_name="pages")
        if code:
            steps.append({"name": "pages", "ok": False, "error": pb.get("error", "the Pages-base build failed"), "build": pb})
        else:
            steps.append({"name": "pages", **pages_check(repo.here, talk, site=pb["out"], prefix=pb["base"])})
    sv = which("slidev-videos", env) or "slidev-videos"
    has_videos = (d / "videos.toml").exists()
    steps.append(step("preflight", [sv, "preflight"], d, env,
                      skip="--skip preflight" if "preflight" in skip else (None if has_videos else "no videos.toml")))
    steps.append(step("venue", [sv, "venue", "--dry-run"], d, env,
                      skip="--skip venue" if "venue" in skip else (None if has_videos else "no videos.toml")))
    # the plates the stage plays where WebGL is missing (record --plates): a warning each unless --strict-plates
    if "plates" in skip:
        steps.append(step("plates", None, d, skip="--skip plates"))
    else:
        steps.append(plates_step(repo, talk, strict=getattr(a, "strict_plates", False)))
    # the PPTX on the release (talk pptx): a warning each unless --strict-pptx
    if "pptx" in skip:
        steps.append(step("pptx", None, d, skip="--skip pptx"))
    else:
        steps.append(pptx_step(repo, talk, strict=getattr(a, "strict_pptx", False)))
    if info["broadcast"] or a.safe:
        if "safe" in skip:
            steps.append(step("safe", None, d, skip="--skip safe"))
        elif not stage_bin("safe", d):
            steps.append({"name": "safe", "ok": True, "skipped": "slidev-stage-safe not installed (SLIDEV_STAGE_BIN)"})
        else:
            OUT.say("-- safe area")
            code, sd = run_stage_bin(repo, "safe", talk, ["--broadcast"] if info["broadcast"] else [], no_build=built)
            steps.append({"name": "safe", "ok": code == 0, **{k: v for k, v in sd.items() if k != "talk"}})
    report_steps(steps)
    ok = all(s["ok"] for s in steps)
    OUT.say(f"\n{talk}: " + ("ready" if ok else "NOT ready"))
    data = {"talk": talk, "ready": ok, "steps": steps}
    # The stamp: the commit these checks passed, so deploy does not run them again. Only a
    # tree that was clean when ready started and when it finished, with HEAD where it was, is
    # stamped: edits made before the run and dropped during it (a restore, a checkout) were
    # checked, not the commit.
    head = git_out(["rev-parse", "HEAD"], repo.here)
    dirty = porcelain_paths(git_out(["status", "--porcelain"], repo.here) or "")
    if head and head == head0 and not dirty0 and not dirty:
        path = ready_stamp(repo, talk)
        path.parent.mkdir(exist_ok=True)
        path.write_text(json.dumps({
            "talk": talk, "slug": wt_slug(talk), "sha": head, "worktree": str(repo.here.resolve()), "ok": ok,
            "skip": sorted(skip), "safe": bool(a.safe), "log": str(LOG.path) if LOG.path else None,
            "finished_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}, indent=2) + "\n")
        data["stamp"] = str(path)
    else:
        data["not_stamped"] = ("uncommitted changes when ready started" if dirty0
                               else "HEAD moved while ready ran" if head != head0
                               else "uncommitted changes when ready finished")
        OUT.say(f"not stamped ({data['not_stamped']}): deploy runs ready again")
    return (0 if ok else 1), data


def flag_value(args: list, flag: str) -> str | None:
    """The value a tool's args give `flag`, as `--fps 25` or `--fps=25`; None when absent."""
    for i, x in enumerate(args):
        if x == flag and i + 1 < len(args):
            return args[i + 1]
        if x.startswith(flag + "="):
            return x.split("=", 1)[1]
    return None


def number(s: str | None, default):
    if s is None:
        return default
    try:
        return int(s)
    except ValueError:
        try:
            return float(s)
        except ValueError:
            return default


def plates_block(names: list[str], fps, hold) -> str:
    """The manifest's [[videos]] entries for the plates, between markers write_plates_block replaces."""
    lines = [PLATES_BEGIN]
    for n in names:
        no, k = plate_no(n), plate_click(n)
        what = f"slide {no}" + (f" after its click {k}" if k else "")
        lines += ["", "[[videos]]", f'name      = "{n}"', 'profile   = "remux"', f'used_in   = ["slide {no}"]',
                  "generated = true",
                  f'notes     = "the world of {what} alone, recorded by slidev-stage-record at 1080p{fps} with a '
                  f'{hold} s hold: the stage plays it where WebGL is missing"']
    return "\n".join(lines + [PLATES_END, ""])


def write_plates_block(manifest: Path, names: list[str], fps, hold) -> None:
    """The plates block of videos/manifest.toml, replaced in place (added at the end the first time, dropped
    when there are no plates); the talk's own entries are left as they are."""
    text = manifest.read_text(encoding="utf-8") if manifest.exists() else ""
    text = PLATES_BLOCK_RE.sub("", text)
    if names:
        text = text.rstrip("\n") + ("\n\n" if text.strip() else "") + plates_block(names, fps, hold)
    manifest.parent.mkdir(parents=True, exist_ok=True)
    manifest.write_text(text, encoding="utf-8")


def videos_cli_knows_generated(env: dict) -> str:
    """The slidev-videos on PATH (the env's editable install, the one every session and ready's
    videos:check run) must know `generated = true` manifest entries, or it reports the plates block
    UNUSED MANIFEST and fails ready and deploy. Asked on a scratch project with one such entry: a CLI
    that knows them answers `check --json` with a `generated` list. The CLI's path, or a UsageError."""
    sv = which("slidev-videos", env)
    if not sv:
        raise UsageError("slidev-videos is not installed (the env's editable CLI, SLIDEV_VIDEOS_DIR): the plates reach "
                         "the release and the venue zip through its publish and pull")
    with tempfile.TemporaryDirectory(prefix="talk-plates-probe-") as tmp:
        scratch = Path(tmp)
        (scratch / "videos.toml").write_text('[defaults]\nrelease_tag = "videos-probe"\n', encoding="utf-8")
        (scratch / "public" / "videos").mkdir(parents=True)
        (scratch / "public" / "videos" / "03-plate.mp4").touch()         # local, so no release is asked
        write_plates_block(scratch / "videos" / "manifest.toml", ["03-plate.mp4"], PLATE_FPS, PLATE_HOLD)
        try:
            r = run([sv, "check", "--json", "--project", scratch], cwd=scratch, env=env, capture=True, quiet=True, timeout=60)
            answer = json.loads(r.stdout)
        except (subprocess.TimeoutExpired, ValueError):
            answer = None
    if not (isinstance(answer, dict) and isinstance(answer.get("generated"), list)):
        raise UsageError(f"the slidev-videos on PATH ({sv}) does not know generated manifest entries: its check "
                         "would fail ready and deploy on the plates block. Install the toolkit release that carries "
                         "the live fallback in the env's editable checkout (SLIDEV_VIDEOS_DIR) first", cli=sv)
    return sv


def plate_report(out: Path, names: list[str]) -> dict[str, tuple[int | float | None, bool]]:
    """Per plate of a take, when the slide settled (seconds; None if it never did) and whether the
    recorder stopped at its --max first, from the recorder's index.json (a segment per file, the
    plate named in `plate`). No index, or one without the report (an older recorder): unknown."""
    index = read_json(out / "index.json")
    segments = index.get("segments") if isinstance(index, dict) and isinstance(index.get("segments"), list) else []
    seen = {s["plate"]: s for s in segments if isinstance(s, dict) and isinstance(s.get("plate"), str)}
    report = {}
    for n in names:
        settle = seen[n].get("settle") if n in seen else None
        report[n] = (settle if isinstance(settle, (int, float)) and not isinstance(settle, bool) else None,
                     n in seen and seen[n].get("capped") is True)
    return report


BLACK_PLATE, LIT_STILL = 2.0, 10.0     # mean luma (0-255): a plate this dark over a still this lit is a failed take


def mean_luma(ffmpeg: str, src: Path, last: bool = False) -> float | None:
    """The mean luma of a picture, or of a video's last frame, at 32x18 (ffmpeg); None if it cannot be read."""
    cmd = [ffmpeg, "-v", "error", *(["-sseof", "-0.5"] if last else []), "-i", str(src), "-frames:v", "1",
           "-vf", "scale=32:18,format=gray", "-f", "rawvideo", "-"]
    try:
        r = subprocess.run(cmd, capture_output=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired):
        return None
    if r.returncode or not r.stdout:
        return None
    return sum(r.stdout) / len(r.stdout)


def black_plates(out: Path, stills: Path, names: list[str], env: dict) -> list[dict]:
    """The plates of a take whose last frame is black where the slide's committed still is lit (a lost
    context in the headless browser records a black world: the globe round, 16 Dec). A plate without a
    still, a click's plate, or no ffmpeg: not judged."""
    ffmpeg = which("ffmpeg", env)
    found = []
    for n in names:
        if plate_click(n):
            continue
        still = next((stills / f"{plate_no(n):02d}{ext}" for ext in (".jpg", ".jpeg", ".png", ".webp")
                      if (stills / f"{plate_no(n):02d}{ext}").is_file()), None)
        if not still or not ffmpeg:
            continue
        lp, ls = mean_luma(ffmpeg, out / n, last=True), mean_luma(ffmpeg, still)
        if lp is not None and ls is not None and lp < BLACK_PLATE and ls > LIT_STILL:
            found.append({"plate": n, "luma": round(lp, 2), "still": still.name, "still_luma": round(ls, 1)})
    return found


def adopt_inputs(repo: Repo, talk: str) -> tuple[int, dict]:
    """record --plates --adopt: write the per-plate inputs into a plates.json of before them, as they
    were when the take was recorded (take_inputs), without recording. The plates whose inputs have
    changed since stay stale; the rest are current under the new rule."""
    d = repo.here / "talks" / talk
    pj = d / "videos" / "plates.json"
    take = read_json(pj)
    data: dict = {"talk": talk, "adopt": True}
    if not take_names(take):
        data["error"] = f"talks/{talk}/videos/plates.json lists no plates: nothing to adopt (pnpm talk record {wt_slug(talk)} --plates)"
        OUT.say(f"error: {data['error']}")
        return 1, data
    inputs, basis = take_inputs(repo.here, talk, take)
    data["basis"] = basis
    if basis == "recorded":
        OUT.say("videos/plates.json has its per-plate inputs already")
        return 0, data
    if inputs is None:
        data["error"] = ("the take's whole-take fingerprint matches neither this checkout nor a commit that wrote "
                         f"plates.json: what its plates were drawn from is unknown. Record them: pnpm talk record {wt_slug(talk)} --plates")
        OUT.say(f"error: {data['error']}")
        return 1, data
    slides = [n for n in take["slides"] if isinstance(n, int)]
    take["inputs"] = {"v": 1, "slides": {str(n): inputs["slides"][str(n)] for n in slides if str(n) in inputs["slides"]}}
    take["inputs_from"] = basis
    pj.write_text(json.dumps(take, indent=2) + "\n", encoding="utf-8")
    why = stale_plates(take["inputs"], plate_inputs(FsTree(repo.here), talk), slides)
    data.update(stale_slides=sorted(why), written=str(pj))
    OUT.say(f"videos/plates.json: the per-plate inputs of {len(take['inputs']['slides'])} plate(s), as at {basis}; commit it"
            + (f". Stale since: {ranges(list(why))} (pnpm talk record {wt_slug(talk)} --plates -- --slides {ranges(list(why))})"
               if why else "; every plate current"))
    return 0, data


def record_plates(repo: Repo, talk: str, a, extra: list) -> tuple[int, dict]:
    """record --plates: the world alone for every non-clip slide (the recorder's --plate-only, at
    1080p25 with a 20 s hold and 120 s at most, unless the args after -- say otherwise: a deck's close
    can take 50 s to settle, and the recorder's own --max 40 cut it off mid-flight) into
    $TALK_TMP/talk-<slug>/plates, copied to public/videos/NN-plate.mp4 (gitignored; local first in dev
    and the venue build, else the talk's videos release). videos/plates.json records the take for ready
    (per plate its bytes, when it settled and whether --max cut it off, from the recorder's index.json,
    and what it draws, plate_inputs; a plate cut off is warned here and in ready's plates step); the
    manifest's plates block carries the files through videos:publish, pull, venue and preflight. A take
    without --slides replaces the last one, plates of slides that are gone included; a take with
    --slides adds its plates to those in public/videos/, which both files then list in full (the
    recorder's out dir holds this take alone, and $TALK_TMP does not survive a reboot), and marks only
    its own slides' inputs current.

    A talk that pins a stage from CLICK_PLATES_FROM on (click_plates_on) also gets a plate for each
    click on which the world changes (--clicks world, NN-cK-plate.mp4) and the stage's plate index,
    public/plates.json (the recorder's --plate-index, with each slide's inputs as --fingerprint);
    plates.json then lists the clicks' plates (`clicks`). An older pin keeps one plate per slide."""
    if getattr(a, "adopt", False):
        return adopt_inputs(repo, talk)
    d = repo.here / "talks" / talk
    b = stage_bin("record", d)
    if b and not supports(b, "--plate-only"):
        raise UsageError(f"this slidev-stage-record has no --plate-only ({b}): pin the talk to the release that carries "
                         f"the live fallback (pnpm talk pin {wt_slug(talk)} <tag>), or SLIDEV_STAGE_BIN")
    clicks = click_plates_on(d)
    if clicks and b and not supports(b, "--plate-index"):
        raise UsageError(f"talks/{talk} pins stage {stage_version(d)}, which plays click plates from public/{PLATE_INDEX}, "
                         f"and this slidev-stage-record has no --plate-index ({b}): install the talk (pnpm install), "
                         "or point SLIDEV_STAGE_BIN at that release's packages/stage/bin")
    videos_cli_knows_generated(tool_env())
    out = (invocation_dir() / a.out).resolve() if a.out else build_dir(talk) / "plates"
    given = {x.split("=")[0] for x in extra}
    args = [] if "--plate-only" in given else ["--plate-only"]
    now = plate_inputs(FsTree(repo.here), talk)
    # --clicks none before the click plates: such a stage plays NN-plate.mp4 alone, never a click's
    for flag, default in (("--fps", PLATE_FPS), ("--hold", PLATE_HOLD), ("--max", PLATE_MAX),
                          ("--clicks", "world" if clicks else "none")):
        if flag not in given:
            args += [flag, str(default)]
    if clicks:
        if "--plate-index" not in given:
            args += ["--plate-index", d / "public" / PLATE_INDEX]
        if "--fingerprint" not in given:
            args += ["--fingerprint", json.dumps({n: plate_key(v) for n, v in now["slides"].items()}, separators=(",", ":"))]
    full = "--slides" not in given
    if full and out.is_dir():
        for p in out.glob("*-plate.mp4"):
            p.unlink()
    LOG.begin(repo.here, wt_slug(talk), "record")
    code, data = run_stage_bin(repo, "record", talk, [out, *args, *extra], no_build=a.no_build, rebuild=a.rebuild)
    data["out"] = str(out)
    data["click_plates"] = clicks
    if code:
        return code, data
    taken = plates_in(out, clicks=clicks)
    if not taken:
        data["error"] = f"the recorder wrote no NN-plate.mp4 into {out}"
        OUT.say(f"error: {data['error']}")
        return 1, data
    ids = slide_ids_of(d, write=True)          # the take names its slides by id too; slides.ids.json, commit it
    black = black_plates(out, d / "public" / "stills", taken, tool_env())
    if black:
        data["black"] = black
        for b_ in black:
            b_["id"] = ids.get(plate_no(b_["plate"]))
            OUT.say(f"error: {tagged(b_['plate'], ids)}: its last frame is black (mean luma {b_['luma']:g}) where its still "
                    f"{b_['still']} is lit ({b_['still_luma']:g})")
        bad = sorted({plate_no(b_["plate"]) for b_ in black})
        data["error"] = (f"{len(black)} plate(s) came out black (a lost WebGL context in the headless browser?); nothing "
                         f"copied in, the take is in {out}. Record them again: pnpm talk record {wt_slug(talk)} --plates "
                         f"-- --slides {ranges(bad)}")
        OUT.say(f"error: {data['error']}")
        return 1, data
    dest = d / "public" / "videos"
    dest.mkdir(parents=True, exist_ok=True)
    for n in taken:
        shutil.copy2(out / n, dest / n)
    if full:
        for n in plates_in(dest, clicks=clicks):
            if n not in taken:
                (dest / n).unlink()
    names = plates_in(dest, clicks=clicks)    # what the talk has now: this take, and the earlier plates a partial take keeps
    fps, hold = number(flag_value(extra, "--fps"), PLATE_FPS), number(flag_value(extra, "--hold"), PLATE_HOLD)
    report = plate_report(out, taken)                                   # this take's settle, per plate
    last = read_json(d / "videos" / "plates.json")                     # a partial take keeps the earlier plates' entries
    last_settle = last.get("settle") if isinstance(last, dict) and isinstance(last.get("settle"), dict) else {}
    last_capped = last.get("capped") if isinstance(last, dict) and isinstance(last.get("capped"), dict) else {}
    settle = {n: report[n][0] if n in taken else last_settle.get(n) for n in names}
    capped = {n: report[n][1] if n in taken else last_capped.get(n) is True for n in names}
    # what each plate draws: this take's slides as they are now; a partial take keeps the others' as recorded
    last_inputs, _ = take_inputs(repo.here, talk, last) if not full and take_names(last) else (None, None)
    took = {plate_no(n) for n in taken}
    per = {}
    for no in sorted({plate_no(n) for n in names}):
        if full or no in took:
            if str(no) in now["slides"]:
                per[str(no)] = now["slides"][str(no)]
        elif last_inputs and str(no) in last_inputs.get("slides", {}):
            per[str(no)] = last_inputs["slides"][str(no)]
    take = {"fingerprint": plates_fingerprint(repo.here, talk), "inputs": {"v": 1, "slides": per}, "fps": fps, "hold": hold,
            "max": number(flag_value(extra, "--max"), PLATE_MAX),
            "slides": [plate_no(n) for n in names if not plate_click(n)], "bytes": {n: (dest / n).stat().st_size for n in names},
            "settle": settle, "capped": capped}
    if clicks:
        by: dict[str, list[int]] = {}
        for n in names:
            if plate_click(n):
                by.setdefault(str(plate_no(n)), []).append(plate_click(n))
        take["clicks"] = by
        take["index"] = f"public/{PLATE_INDEX}"
    (d / "videos").mkdir(exist_ok=True)
    (d / "videos" / "plates.json").write_text(json.dumps(take, indent=2) + "\n", encoding="utf-8")
    write_plates_block(d / "videos" / "manifest.toml", names, fps, hold)
    publish = f"pnpm videos:publish --only {' '.join(taken)}"
    cut = [n for n in names if capped[n]]
    for n in cut:
        OUT.say(f"warning: {capped_warning(talk, n, ids)}")
    data["ids"] = {plate_no(n): ids[plate_no(n)] for n in taken if plate_no(n) in ids}
    data.update(plates=names, taken=taken, copied=str(dest), fps=fps, hold=hold, publish=publish,
                bytes=sum(take["bytes"].values()), capped=cut)
    OUT.say(f"{len(taken)} plate(s) recorded, {len(names)} in {dest} ({data['bytes'] / MB:.1f} MB); videos/plates.json "
            f"{'and public/' + PLATE_INDEX + ' ' if clicks else ''}and the manifest's plates block written (commit them). "
            f"To put this take on the release, in talks/{talk}:")
    OUT.show(f"{'publish':<14} {publish}")
    return 0, data


def cmd_stage(repo: Repo, a, extra) -> tuple[int, dict]:
    """record / safe: the stage package's bins against the talk's build."""
    talk, d = resolve_talk(repo, a.name, invocation_dir())
    if a.verb == "record" and getattr(a, "adopt", False) and not getattr(a, "plates", False):
        raise UsageError("--adopt goes with --plates: pnpm talk record NAME --plates --adopt")
    if a.verb == "record" and getattr(a, "plates", False):
        return record_plates(repo, talk, a, extra)
    args = list(extra)
    if a.verb == "record":
        args = [Path(a.out) if a.out else d / "shots" / "record", *args]
    elif talk_info(repo.here, talk)["broadcast"] and "--broadcast" not in args:
        args.append("--broadcast")      # the rules for a picture that goes to air
    LOG.begin(repo.here, wt_slug(talk), a.verb)
    code, data = run_stage_bin(repo, a.verb, talk, args, no_build=a.no_build, rebuild=a.rebuild)
    return code, data


# ---------------------------------------------------------------- pptx: the deck as a PPTX of the stage's takes

def deck_clips(talkdir: Path) -> list[str]:
    """The clips the deck plays (<VideoPlayer src="...">), by name."""
    try:
        return sorted(set(VIDEO_SRC_RE.findall((talkdir / "deck.md").read_text(encoding="utf-8"))))
    except OSError:
        return []


def clip_seconds(talkdir: Path, names: list[str], env: dict) -> dict[str, float | None]:
    """Each clip's length: ffprobe of the local copy (public/videos, what the recorder plays), else the
    frames index (public/video-frames/index.json, committed by videos:frames); None when neither knows."""
    frames = read_json(talkdir / "public" / "video-frames" / "index.json")
    frames = frames.get("clips") if isinstance(frames, dict) and isinstance(frames.get("clips"), dict) else {}
    ffprobe = which("ffprobe", env)
    out: dict[str, float | None] = {}
    for n in names:
        secs = None
        f = talkdir / "public" / "videos" / n
        if ffprobe and f.is_file():
            r = run([ffprobe, "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                    env=env, capture=True, quiet=True, timeout=60)
            try:
                secs = float(r.stdout.strip().splitlines()[-1])
            except (ValueError, IndexError):
                secs = None
        if secs is None:
            c = frames.get(n)
            d = c.get("duration") if isinstance(c, dict) else None
            if isinstance(d, (int, float)) and not isinstance(d, bool):
                secs = float(d)
        out[n] = secs
    return out


def pptx_max(seconds: dict[str, float | None]) -> int:
    """The recorder's --max for the PPTX's takes: a clip slide holds for the rest of its clip, so past the
    longest clip by a settle; 120 s at least (a deck's close can take 50 s to settle); 600 s at least when
    a clip's length is unknown."""
    known = [v for v in seconds.values() if v is not None]
    floor = PPTX_MAX_UNKNOWN if len(known) < len(seconds) else PPTX_MAX
    return max(floor, math.ceil(max(known, default=0)) + PPTX_SETTLE)


def videos_cli_knows_pptx(env: dict) -> str:
    """The slidev-videos on PATH (the env's editable install) must have the `pptx` subcommand: asked
    with `pptx --help` before anything is pulled or recorded. The CLI's path, or a UsageError."""
    sv = which("slidev-videos", env)
    if not sv:
        raise UsageError("slidev-videos is not installed (the env's editable CLI, SLIDEV_VIDEOS_DIR): it builds the PPTX")
    r = run([sv, "pptx", "--help"], env=env, capture=True, quiet=True, timeout=60)
    if r.returncode != 0:
        raise UsageError(f"the slidev-videos on PATH ({sv}) has no `pptx` subcommand: install the toolkit release that "
                         "carries it in the env's editable checkout (SLIDEV_VIDEOS_DIR) first", cli=sv)
    return sv


def without_slides(args: list) -> list[str]:
    """The recorder's args without --slides (a take's args, what makes another take)."""
    out, skip = [], False
    for x in map(str, args):
        if skip:
            skip = False
        elif x == "--slides":
            skip = True
        elif not x.startswith("--slides="):
            out.append(x)
    return out


def take_segments(index: dict) -> list[dict]:
    segs = index.get("segments") if isinstance(index, dict) else None
    return [s for s in segs if isinstance(s, dict)] if isinstance(segs, list) else []


def merge_take(rec: Path, part: Path) -> None:
    """A take of some slides (--slides) into the whole take: its files over the old ones, its segments in
    place of those slides' in index.json, in deck order."""
    base, new = read_json(rec / "index.json"), read_json(part / "index.json")
    redone = {s.get("slide") for s in take_segments(new)}
    merged = [s for s in take_segments(base) if s.get("slide") not in redone] + take_segments(new)
    merged.sort(key=lambda s: (number(str(s.get("slide")), 0), number(str(s.get("clicks")), 0)))
    for f in part.iterdir():
        if f.is_file() and f.name != "index.json":
            shutil.copy2(f, rec / f.name)
    head = {k: v for k, v in (new if isinstance(new, dict) else {}).items() if k != "segments"}
    (rec / "index.json").write_text(json.dumps({**(base if isinstance(base, dict) else {}), **head, "segments": merged},
                                               indent=2) + "\n", encoding="utf-8")


def last_json(text: str) -> dict:
    """The last line of a tool's output that is a JSON object (its --json), else {}."""
    for line in reversed((text or "").splitlines()):
        line = line.strip()
        if line.startswith("{"):
            try:
                obj = json.loads(line)
            except ValueError:
                continue
            if isinstance(obj, dict):
                return obj
    return {}


def cmd_pptx(repo: Repo, a, extra) -> tuple[int, dict]:
    """The deck as a PPTX, one autoplaying video per slide and click (slidev-videos pptx), from the
    stage's takes: the clips pulled (--include-shared, so no clip slide records without its clip), the
    takes recorded at 1080p25 with an 8 s hold and every click (a clip slide not filmed: --skip-clips, the
    PPTX gets the clip file; --film-clips films it) into $TALK_TMP/talk-<slug>/pptx/rec unless
    the take there is current (take.json: the talk's content fingerprint and the recorder's args), the
    PPTX built in the render slot, uploaded as <talk>.pptx to the talk's videos release (--clobber), and
    videos/pptx.json written for ready's pptx step and the site's PPTX link (commit it). The recorder's
    flags after -- override ours; `-- --slides N-M` records those slides again into the whole take."""
    talk, d = resolve_talk(repo, a.name, invocation_dir())
    slug = wt_slug(talk)
    env = tool_env()
    sv = videos_cli_knows_pptx(env)
    b = stage_bin("record", d)
    if not b:
        raise UsageError(f"{STAGE_BINS['record']} is not installed: set SLIDEV_STAGE_BIN to a slidev-videos "
                         f"packages/stage/bin, or install the talk")
    if not supports(b, "--max"):
        raise UsageError(f"this slidev-stage-record has no --max ({b}): pin the talk to a toolkit release "
                         f"(pnpm talk pin {slug} <tag>), or SLIDEV_STAGE_BIN")
    given = {x.split("=")[0] for x in extra}
    skip_clips = not a.film_clips or "--skip-clips" in given      # by hand after -- counts too
    if skip_clips and not supports(b, "--skip-clips"):
        raise UsageError(f"this slidev-stage-record has no --skip-clips ({b}), so it would film every clip slide frame "
                         f"by frame (a 4-minute clip took 53 min): pin the talk to v0.8.4 or later (pnpm talk pin {slug} "
                         f"<tag>), or SLIDEV_STAGE_BIN at a recorder that has it; --film-clips to film them anyway")
    work = build_dir(talk) / "pptx"
    rec, part, out, deck = work / "rec", work / "rec-part", work / f"{talk}.pptx", d / "deck.md"
    pj_path = d / "videos" / "pptx.json"
    repo_name, tag = videos_release(repo.here, d)
    partial = "--slides" in given
    if partial and not (rec / "index.json").is_file():
        raise UsageError(f"--slides records some slides into a whole take, and {rec} holds none: "
                         f"pnpm talk pptx {slug} without it first")
    LOG.begin(repo.here, slug, "pptx")
    data: dict = {"talk": talk, "out": str(out), "rec": str(rec), "asset": out.name, "tag": tag, "repo": repo_name,
                  "dry_run": a.dry_run, "recorded": False, "uploaded": False}

    def fail(msg: str, code: int = 1, **more) -> tuple[int, dict]:
        data.update(error=msg, **more)
        OUT.say(f"error: {msg}")
        return code, data

    pull = [sv, "pull", "--include-shared"]
    if not a.dry_run:
        r = run(pull, cwd=d, env=env, log=True)
        if r.returncode:
            say_summary(summarize(r.stdout, False))
            return fail(f"slidev-videos pull --include-shared failed (exit {r.returncode}): a clip slide would record "
                        "without its clip", log=str(LOG.path) if LOG.path else None)
    # left to the clips, a clip slide takes no frames: their lengths do not matter
    seconds = {} if skip_clips else clip_seconds(d, deck_clips(d), env)
    unknown = sorted(n for n, v in seconds.items() if v is None)
    mx = pptx_max(seconds)
    data.update(clips=seconds, unknown_clips=unknown, max=mx, skip_clips=skip_clips)
    if unknown:
        OUT.say(f"warning: no length for {', '.join(unknown)} (not in public/videos, not in the frames index): "
                f"the recorder's --max is {mx} s")
    args: list[str] = []
    for flag, default in (("--fps", PPTX_FPS), ("--hold", PPTX_HOLD), ("--clicks", "all"), ("--max", mx)):
        if flag not in given:
            args += [flag, str(default)]
    if skip_clips and "--skip-clips" not in given:
        args.append("--skip-clips")
    args += [str(x) for x in extra]
    key = without_slides(args)
    fp = take_fingerprint(repo.here, talk)
    take = read_json(rec / "take.json")
    current = (not a.rerecord and isinstance(take, dict) and take.get("fingerprint") == fp
               and take.get("args") == key and (rec / "index.json").is_file())
    # some slides into a take made with other flags (another fps, clip slides filmed) would mix the two
    if partial and isinstance(take, dict) and take.get("args") is not None and take.get("args") != key:
        raise UsageError(f"the take in {rec} was recorded with other flags ({shlex.join(map(str, take.get('args') or []))}), "
                         f"not {shlex.join(key)}: record it whole (pnpm talk pptx {slug} with these flags, "
                         f"without --slides) before redoing some slides")
    record = partial or not current
    target = part if partial else rec
    build = [sv, "pptx", rec, "--deck", deck, "--out", out, "--json",
             *(["--cap", a.cap] if a.cap else []), *(["--allow-skips"] if a.allow_skips else [])]
    gh = which("gh", env) or "gh"
    repo_args = ["--repo", repo_name] if repo_name else []
    upload = [gh, "release", "upload", tag, out, "--clobber", *repo_args]
    if a.dry_run:
        plan = {"pull": shlex.join(map(str, pull)),
                "record": (shlex.join([STAGE_BINS["record"], str(build_dir(talk) / "site"), str(target), *args]) if record
                           else f"the take in {rec} is current (--rerecord to record it again)"),
                "build": shlex.join(map(str, build)),
                "upload": "--no-publish" if a.no_publish else shlex.join(["gh", "release", "upload", tag, str(out), "--clobber", *repo_args]),
                "write": "--no-publish" if a.no_publish else str(pj_path)}
        data["plan"] = plan
        for k, v in plan.items():
            OUT.show(f"{k:<14} {v}")
        return 0, data
    if record:
        if target.exists():
            shutil.rmtree(target)
        code, rd = run_stage_bin(repo, "record", talk, [target, *args], no_build=a.no_build, rebuild=a.rebuild)
        data["record"] = {k: v for k, v in rd.items() if k != "talk"}
        if code:
            return fail(rd.get("error") or f"the recorder failed (exit {rd.get('tool_exit')})", code)
        if partial:
            merge_take(rec, part)
        elif not (rec / "index.json").is_file():
            return fail(f"the recorder wrote no index.json into {rec}")
        take = {"fingerprint": fp, "args": key, "max": mx,
                "recorded_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}
        (rec / "take.json").write_text(json.dumps(take, indent=2) + "\n", encoding="utf-8")
        data["recorded"] = True
    else:
        OUT.say(f"the take in {rec} is current (recorded {take.get('recorded_at')}); --rerecord to record it again")
    segments = take_segments(read_json(rec / "index.json"))
    capped = [s.get("file") for s in segments if s.get("capped") is True]
    for f in capped:
        OUT.say(f"warning: {f}: cut off at the recorder's --max (pnpm talk pptx {slug} -- --max N)")
    if out.exists():
        out.unlink()
    OUT.say("-- slidev-videos pptx")
    r, plan = render_run(build, d, env)
    report = last_json(r.stdout)
    data.update(build={"argv": plan["argv"], "tool_exit": r.returncode, "report": report}, capped=capped)
    if r.returncode or not out.is_file():
        say_summary(summarize(r.stdout, False))
        return fail(f"slidev-videos pptx failed (exit {r.returncode})", log=str(LOG.path) if LOG.path else None)
    size = out.stat().st_size
    data["bytes"] = size
    if size > PPTX_MB * MB:
        OUT.say(f"warning: {out.name}: {size / MB:.1f} MB, over the {PPTX_MB} MB a PPTX may take (GitHub's limit is 2 GB an asset)")
    if a.no_publish:
        OUT.say(f"{out} ({size / MB:.1f} MB); not uploaded (--no-publish), videos/pptx.json not written")
        return 0, data
    if not repo_name:
        return fail("no GitHub repo for the release: videos.toml [defaults] repo, or origin on GitHub")
    if not which("gh", env):
        return fail("gh not found: the PPTX is built, nothing uploaded (--no-publish to build only)")
    if run([gh, "release", "view", tag, *repo_args], cwd=d, env=env, capture=True, quiet=True, timeout=60).returncode:
        c = run([gh, "release", "create", tag, *repo_args, "--title", tag, "--notes", f"Videos for {talk}"],
                cwd=d, env=env, log=True)
        if c.returncode:
            return fail(f"release {tag} is not there and gh release create failed (exit {c.returncode})")
    u = run(upload, cwd=d, env=env, log=True)
    if u.returncode:
        say_summary(summarize(u.stdout, False))
        return fail(f"gh release upload failed (exit {u.returncode}): nothing written")
    data["uploaded"] = True
    url = f"https://github.com/{repo_name}/releases/download/{tag}/{out.name}"
    ver = run([sv, "--version"], env=env, capture=True, quiet=True, timeout=60)
    took = take.get("args") if isinstance(take.get("args"), list) else key
    profile = report.get("profile") if isinstance(report.get("profile"), dict) else {}
    pj = {"fingerprint": take.get("fingerprint"), "asset": out.name, "repo": repo_name, "tag": tag, "url": url,
          "bytes": size, "slides": report.get("slides") if isinstance(report.get("slides"), int) else len(segments),
          "segments": len(segments), "deck_slides": len({s.get("slide") for s in segments}),
          "skipped": report.get("skipped") if isinstance(report.get("skipped"), list) else [],
          "fps": number(flag_value(took, "--fps"), PPTX_FPS), "hold": number(flag_value(took, "--hold"), PPTX_HOLD),
          "max": number(flag_value(took, "--max"), take.get("max")), "skip_clips": "--skip-clips" in took, "cap": a.cap or report.get("cap") or profile.get("cap") or PPTX_CAP,
          "cli": (ver.stdout.strip().splitlines() or [None])[-1] if ver.returncode == 0 else None,
          "recorded_at": take.get("recorded_at")}
    pj_path.parent.mkdir(exist_ok=True)
    pj_path.write_text(json.dumps(pj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    data.update(url=url, pptx_json=str(pj_path), slides=pj["slides"])
    OUT.say(f"{out.name} ({size / MB:.1f} MB, {pj['slides']} slides) on release {tag}: {url}")
    OUT.say(f"wrote talks/{talk}/videos/pptx.json: commit it (the site's PPTX link and ready's pptx step go by it)")
    return 0, data


def pptx_step(repo: Repo, talk: str, strict: bool = False) -> dict:
    """ready's pptx step: the PPTX videos/pptx.json records (talk pptx) is on its release at the size it
    records, its take is current (the talk's content fingerprint), it is within budget. Each miss is a
    warning (a take takes up to an hour); --strict-pptx makes them fail the step."""
    d = repo.here / "talks" / talk
    pj = d / "videos" / "pptx.json"
    if not pj.exists():
        return step("pptx", None, d, skip="no pptx")
    OUT.say("-- pptx (on the release at its size, the take current, within budget)")
    data = read_json(pj)
    slug = wt_slug(talk)
    warnings: list[str] = []
    asset = data.get("asset") if isinstance(data, dict) else None
    res: dict = {"name": "pptx", "stale": False}
    if not (isinstance(asset, str) and asset and isinstance(data.get("fingerprint"), str)):
        warnings.append(f"videos/pptx.json is unreadable (a merge conflict, a hand edit?): restore it, or pnpm talk pptx {slug}")
    else:
        size = data.get("bytes")
        repo_name, tag = (data.get("repo"), data["tag"]) if data.get("tag") else videos_release(repo.here, d)
        assets = release_assets(repo_name, tag, d)
        if assets is None:
            warnings.append(f"release {tag} could not be listed (gh): whether {asset} is on it is unknown")
        elif asset not in assets:
            warnings.append(f"{asset} is not on release {tag} (pnpm talk pptx {slug})")
        elif assets[asset] != size:
            warnings.append(f"{asset} on release {tag} is {assets[asset]} bytes, not the {size} videos/pptx.json "
                            f"records (pnpm talk pptx {slug})")
        stale = data["fingerprint"] != take_fingerprint(repo.here, talk)
        if stale:
            warnings.append(f"stale: the talk changed since the PPTX was recorded (pnpm talk pptx {slug})")
        if isinstance(size, int) and size > PPTX_MB * MB:
            warnings.append(f"{asset}: {size / MB:.1f} MB, over the {PPTX_MB} MB a PPTX may take (GitHub's limit is 2 GB an asset)")
        res.update(asset=asset, tag=tag, url=data.get("url"), bytes=size, stale=stale)
    for w in warnings:
        OUT.say(f"   warning: {w}")
    ok = not (strict and warnings)
    res.update(ok=ok, warnings=warnings)
    if not ok:
        res["error"] = f"{len(warnings)} warning{'s' if len(warnings) != 1 else ''} (--strict-pptx)"
    return res


def not_own(repo: Repo, talk: str) -> str | None:
    """Why this worktree is not the talk's own (owns), or None when it is."""
    branch = git_out(["branch", "--show-current"], repo.here) or None
    if owns(repo.here, branch, talk):
        return None
    this = f"this worktree ({repo.here.name}, {branch or 'detached'})"
    theirs = [t for t in talks_in(repo.here) if owns(repo.here, branch, t)]
    if theirs:
        return f"{this} is {' and '.join(theirs)}'s, not {talk}'s"
    touched, notes = talks_touched(repo.here), talks_touched(repo.here, notes=True)
    return (f"{this} is not {talk}'s own: it changes " + (", ".join(touched) if touched else "no talk")
            + (f" (only the notes of {len(notes)})" if notes and not touched else ""))


def deploy_worktree(repo: Repo, talk: str) -> Path:
    """The talk's own worktree (owns): this one, or the only one there is."""
    found = owners(repo, talk)
    if repo.in_worktree:
        why = not_own(repo, talk)
        if not why:
            return repo.here
        raise UsageError(f"{why}; deploy from the talk's own worktree", candidates=[str(w.path) for w in found])
    if len(found) == 1:
        return found[0].path
    if not found:
        raise UsageError(f"{talk} has no worktree of its own; deploy runs from one (`pnpm talk open {wt_slug(talk)}`), "
                         f"never from the main checkout")
    raise UsageError(f"{talk} is changed in {len(found)} worktrees; run deploy from the one to ship",
                     candidates=[str(w.path) for w in found])


def cmd_deploy(repo: Repo, a, extra) -> tuple[int, dict]:
    where = talks_in(repo.here) if repo.in_worktree else sorted(known_talks(repo))
    talk = match_talk(a.name, where) if a.name else default_talk(repo, invocation_dir())
    if not talk:
        raise UsageError("which talk? deploy NAME")
    if repo.in_worktree:
        refuse_in_lane(repo, talk, "deploy")
    wt = deploy_worktree(repo, talk)
    data = {"talk": talk, "worktree": str(wt), "dry_run": a.dry_run, "url": f"{new_talk.PAGES}/{talk}/"}
    LOG.begin(wt, wt_slug(talk), "deploy")

    def fail(msg: str, code: int = 1, **more) -> tuple[int, dict]:
        data.update(error=msg, **more)
        OUT.say(f"error: {msg}")
        return code, data

    if wt.resolve() == repo.main.resolve():
        return fail("deploy never runs from the main checkout")
    dirty = porcelain_paths(git_out(["status", "--porcelain"], wt) or "")
    if dirty:
        return fail(f"{wt} has uncommitted changes; commit them or set them aside first", dirty=dirty[:20])
    r = git(["fetch", "--quiet", "origin", "main"], wt, timeout=60)
    if r.returncode:
        if not a.dry_run:
            return fail(f"git fetch origin main failed: {r.stderr.strip()[:300]}")
        OUT.say("warning: git fetch failed; checking against the origin/main this clone last saw")
    rebase = [f"git -C {wt} rebase origin/main",
              "# a pnpm-lock.yaml conflict: take main's and reinstall, never merge it by hand",
              f"git -C {wt} checkout origin/main -- pnpm-lock.yaml && (cd {wt} && pnpm install) "
              f"&& git -C {wt} add pnpm-lock.yaml && git -C {wt} rebase --continue"]
    if git(["merge-base", "--is-ancestor", "origin/main", "HEAD"], wt).returncode != 0:
        OUT.say("HEAD is not on top of origin/main. Rebase first:\n  " + "\n  ".join(rebase))
        return fail("origin/main is not an ancestor of HEAD", rebase=rebase)
    drift = lock_drift(wt, talk)
    if drift:
        fix = lock_fix(wt)
        OUT.say(LOCK_DRIFT_SAY + fix[0])
        return fail("pnpm-lock.yaml does not match the talk's package.json", drift=drift, fix=fix)
    sha = git_out(["rev-parse", "HEAD"], wt)
    ahead = int(git_out(["rev-list", "--count", f"origin/main..{sha}"], wt) or 0)
    data.update(sha=sha, ahead=ahead)
    if ahead == 0:
        OUT.say(f"origin/main already has {sha[:12]}; nothing to push")
        data["pushed"] = False
        return 0, data
    talks = sorted({p.split("/")[1] for p in (git_out(["diff", "--name-only", f"origin/main..{sha}"], wt) or "").splitlines()
                    if p.startswith("talks/") and "/" in p[6:]})
    data["talks_changed"] = talks
    others = [t for t in talks if t != talk]
    if others:
        OUT.say(f"note: these commits also change {', '.join(others)}")
    if not a.skip_ready:
        # ready runs once per commit: when `pnpm talk ready` already passed this one (the
        # stamp it writes), with no more steps skipped than now, it is not run again
        stamp_path = ready_stamp(repo, talk)
        stamp = read_json(stamp_path)
        if (not a.rerun_ready and stamp.get("ok") is True and stamp.get("sha") == sha
                and Path(stamp.get("worktree") or "/nowhere").resolve() == wt.resolve()
                and set(stamp.get("skip") or []) <= set(a.ready_skip or [])):
            OUT.say(f"-- ready: passed {sha[:12]} at {stamp.get('finished_at')} (skipped: "
                    f"{', '.join(stamp.get('skip') or []) or 'nothing'}); not run again (--rerun-ready to)")
            data["ready"] = {"ready": True, "reused": True, "stamp": str(stamp_path),
                             "finished_at": stamp.get("finished_at"), "skip": stamp.get("skip"), "log": stamp.get("log")}
        else:
            OUT.say(f"-- ready {talk}")
            sub = Repo(main=repo.main, common=repo.common, here=wt)
            code, ready = cmd_ready(sub, argparse.Namespace(name=talk, skip=a.ready_skip, safe=False, strict_plates=False,
                                                       strict_pptx=False), [])
            data["ready"] = ready
            if code:
                return fail(f"{talk} is not ready (fix it, or --skip-ready when the owner says so)")
    lock_path = repo.common / "talk-deploy.lock"
    with open(lock_path, "a") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            OUT.say("waiting for another deploy to finish ...")
            fcntl.flock(lock, fcntl.LOCK_EX)
        # ready takes minutes, often in the background: what goes out is the commit it
        # passed, and only if nothing was committed or edited in the worktree meanwhile
        head = git_out(["rev-parse", "HEAD"], wt)
        if head != sha:
            return fail(f"HEAD moved from {sha[:12]} to {(head or '?')[:12]} while ready ran; "
                        f"deploy again, so ready checks the new commit", head=head)
        dirty = porcelain_paths(git_out(["status", "--porcelain"], wt) or "")
        if dirty:
            return fail(f"{wt} changed while ready ran, so the build ready passed is not {sha[:12]}; "
                        f"commit or set the changes aside and deploy again", dirty=dirty[:20])
        # main may have moved while ready ran or the lock was held
        git(["fetch", "--quiet", "origin", "main"], wt, timeout=60)
        if git(["merge-base", "--is-ancestor", "origin/main", sha], wt).returncode != 0:
            OUT.say("origin/main moved meanwhile. Rebase first:\n  " + "\n  ".join(rebase))
            return fail(f"origin/main moved and is no longer an ancestor of {sha[:12]}", rebase=rebase)
        refspec = f"{sha}:refs/heads/main"
        push = ["git", "push", "origin", refspec]
        data["push"] = shlex.join(push)
        if a.dry_run:
            r = run(["git", "push", "--dry-run", "--porcelain", "origin", refspec], cwd=wt, capture=True, timeout=60)
            data["push_check"] = (r.stdout + r.stderr).strip().splitlines()[-3:]
            if r.returncode:
                return fail("git push --dry-run failed")
            OUT.say(f"dry run: would run `{data['push']}` in {wt} ({ahead} commit{'s' * (ahead != 1)}), "
                    f"watch the Pages run and check {data['url']}")
            data.update(pushed=False, would_push=sha)
            return 0, data
        r = run(push, cwd=wt, timeout=120, log=True)
        if r.returncode:
            say_summary(summarize(r.stdout, False))
            return fail(f"git push failed (exit {r.returncode})")
        data["pushed"] = True
    return watch_deploy(repo, wt, talk, sha, data, live_check=not a.no_live_check)


def poll_run(wt: Path, run_id: str, talk: str, timeout: float = 1800, every: float = 15) -> dict | None:
    """Wait for a workflow run quietly: each poll goes to the log; the terminal gets a line
    only when the talk's build, the Pages deploy or the run itself changes state."""
    deadline = time.monotonic() + timeout
    shown, view = None, None
    while True:
        v, err = gh_json(["run", "view", run_id, "--json", "status,conclusion,jobs"], wt)
        if v:
            view = v
            jobs = {j["name"]: j.get("conclusion") or j.get("status") for j in v.get("jobs", [])}
            LOG.write(f"# {dt.datetime.now().isoformat(timespec='seconds')} run {v.get('status')} "
                      + json.dumps(jobs, sort_keys=True))
            line = (f"run {v.get('status')}{' ' + v['conclusion'] if v.get('conclusion') else ''}; "
                    f"build {talk}: {talk_build_job(jobs, talk) or '-'}; deploy: {jobs.get('deploy', '-')}")
            if line != shown:
                OUT.say("  " + line)
                shown = line
            if v.get("status") == "completed":
                return v
        else:
            LOG.write(f"# gh run view failed: {err}")
        if time.monotonic() > deadline:
            return view
        time.sleep(every)


def talk_build_job(jobs: dict, talk: str) -> str | None:
    """The conclusion of the job that built `talk`: `build <talk>` in the per-talk workflow,
    else the single `build` job of the workflow before it (which builds every talk)."""
    if f"build {talk}" in jobs:
        return jobs[f"build {talk}"]
    return jobs.get("build")


def watch_deploy(repo: Repo, wt: Path, talk: str, sha: str, data: dict, live_check: bool = True) -> tuple[int, dict]:
    started = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    record = {"talk": talk, "slug": wt_slug(talk), "sha": sha, "url": data["url"], "pushed_at": started, "deployed": False}
    try:
        if not on_github(repo):
            record["error"] = "gh missing or origin not on GitHub: the Pages run was not watched"
            return 1, data
        run_ = None
        deadline = time.monotonic() + 300
        while time.monotonic() < deadline and not run_:
            runs, _ = gh_json(["run", "list", "--workflow", "deploy.yml", "--branch", "main", "-L", "10", "--json", RUN_FIELDS], wt)
            run_ = next((x for x in runs or [] if x.get("headSha") == sha), None)
            if not run_:
                time.sleep(5)
        if not run_:
            record["error"] = "no Pages run for this commit appeared within 5 min"
            return 1, data
        record.update(run_id=run_["databaseId"], run_url=run_["url"])
        OUT.say(f"watching {run_['url']}")
        view = poll_run(wt, str(run_["databaseId"]), talk)
        if not view or view.get("status") != "completed":
            record["error"] = f"the Pages run did not finish within 30 min ({(view or {}).get('status', 'unknown')})"
            return 1, data
        jobs = {j["name"]: j.get("conclusion") for j in (view or {}).get("jobs", [])}
        record.update(run_conclusion=(view or {}).get("conclusion"),
                      talk_build=talk_build_job(jobs, talk), pages_deploy=jobs.get("deploy"))
        failed_others = [n[6:] for n, c in jobs.items() if n.startswith("build ") and c == "failure" and n != f"build {talk}"]
        if failed_others:
            record["other_talks_failed"] = failed_others
            OUT.say(f"warning: the run is red because {', '.join(failed_others)} failed to build")
        if record["talk_build"] != "success" or record["pages_deploy"] != "success":
            record["error"] = f"{talk} build: {record['talk_build']}, Pages deploy: {record['pages_deploy']}"
            return 1, data
        code = 0
        for _ in range(24):          # Pages can lag the deploy job by a little
            code = http_status(data["url"])
            if code == 200:
                break
            time.sleep(5)
        record["http"] = code
        if code != 200:
            record["error"] = f"{data['url']} answers {code or 'nothing'}"
            return 1, data
        record["deployed"] = True
        if live_check:
            # the live deck, walked: a request that fails or a WebGL context lost there is a
            # failed deploy even though Pages answered 200. Walked once more before that is
            # said: a fresh deploy's first walk can meet a cold CDN or a slow first clip
            OUT.say(f"-- live check {data['url']}")
            live = pages_check(wt, talk, url=data["url"])
            if not live["ok"]:
                OUT.say(f"   live check failed ({live_summary(live)}); walking it once more")
                first = live
                live = pages_check(wt, talk, url=data["url"])
                live["attempts"] = [live_summary(first), live_summary(live)]
                if not live["ok"]:
                    live["first"] = {k: first.get(k) for k in ("slides", "failed", "context_lost", "error")}
            record["live"] = live
            if not live["ok"]:
                record["error"] = "live check failed twice: " + "; then ".join(live["attempts"]) + f" at {data['url']}"
                return 1, data
        again = " (live check clean on the second walk)" if live_check and record["live"].get("attempts") else ""
        OUT.say(f"deployed: {data['url']} ({sha[:12]}, {run_['url']}){again}")
        return 0, data
    finally:
        record["finished_at"] = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
        sd = repo.common / "talk-status"
        sd.mkdir(exist_ok=True)
        (sd / f"{record['slug']}.json").write_text(json.dumps(record, indent=2) + "\n")
        data["status"] = record
        if record.get("error"):
            OUT.say(f"error: {record['error']} " + ("(deployed, but the live deck fails)" if record.get("deployed") else "(not deployed)"))


def version_of(cmd: list, env: dict, timeout: float = 20) -> str | None:
    r = run(cmd, env=env, capture=True, timeout=timeout, quiet=True, stdin=subprocess.DEVNULL)
    if r.returncode != 0:
        return None
    text = (r.stdout or r.stderr).strip().splitlines()
    return text[0].strip() if text else ""


def cmd_doctor(repo: Repo, a, extra) -> tuple[int, dict]:
    env = tool_env()
    bare = shutil.which("pnpm")
    problems, warnings, tools = [], [], {}

    def tool(name: str, cmd: list, required: bool = False) -> dict:
        path = which(cmd[0], env)
        info = {"path": path, "version": version_of([path, *cmd[1:]], env) if path else None}
        tools[name] = info
        if not path and required:
            problems.append(f"{name} not found")
        elif not path:
            warnings.append(f"{name} not found")
        return info

    tools["python"] = {"path": sys.executable, "version": sys.version.split()[0]}
    if sys.version_info < (3, 11):
        problems.append("python 3.11 or newer is needed")
    tool("git", ["git", "--version"], required=True)
    c = cfg()
    eb = c.path_of("OUTREACH_ENV_BIN")
    tools["env_bin"] = {"path": str(eb) if eb else None, "present": bool(eb and eb.is_dir()),
                        "source": c.sources.get("OUTREACH_ENV_BIN")}
    if not (eb and eb.is_dir()):
        warnings.append(f"no env bin ({eb or 'OUTREACH_ENV_BIN unset'}): tools come from the bare PATH; "
                        f"scripts/bootstrap.sh makes the env")
    pn = tool("pnpm", ["pnpm", "--version"], required=True)
    node = tool("node", ["node", "--version"], required=True)
    if node.get("version") and int(re.sub(r"\D", "", node["version"].split(".")[0]) or 0) < 20:
        problems.append(f"node {node['version']} is too old (20 or newer)")
    tools["pnpm_bare"] = {"path": bare, "version": version_of([bare, "--version"], os.environ.copy()) if bare else None}
    if bare and bare.startswith("/mnt/"):
        warnings.append(f"a bare shell runs the Windows pnpm shim {bare} ({tools['pnpm_bare']['version']}); "
                        f"`pnpm talk` and `talk` put {eb} first")
    ff = tool("ffmpeg", ["ffmpeg", "-hide_banner", "-version"])
    m = re.match(r"ffmpeg version (\S+)", ff.get("version") or "")
    if m:
        ff["version"] = m.group(1)
    if ff.get("path"):
        if eb and Path(ff["path"]).parent != eb:
            warnings.append(f"ffmpeg is {ff['path']}, not the env's: a static build there may crash on HTTPS input")
        enc = run([ff["path"], "-hide_banner", "-encoders"], env=env, capture=True, timeout=20, quiet=True)
        ff["nvenc"] = "h264_nvenc" in (enc.stdout or "")
    gh = tool("gh", ["gh", "--version"])
    if gh.get("path"):
        auth = run([gh["path"], "auth", "status"], env=env, capture=True, timeout=20, quiet=True)
        gh["auth"] = auth.returncode == 0
        if not gh["auth"]:
            warnings.append("gh is not logged in: status and deploy cannot see the Pages runs")
    tool("rclone", ["rclone", "version"])
    sv = tool("slidev-videos", ["slidev-videos", "--help"])
    if sv.get("path"):
        sv["version"] = version_of([sv["path"], "--version"], env) or "installed (no --version)"
        helptext = run([sv["path"], "--help"], env=env, capture=True, timeout=20, quiet=True).stdout or ""
        if re.search(r"\bdoctor\b", helptext):
            OUT.say("-- slidev-videos doctor")
            r = run([sv["path"], "doctor"], env=env)
            sv["doctor"] = r.returncode
            if r.returncode:
                warnings.append("slidev-videos doctor found problems")
    sv_dir = c.path_of("SLIDEV_VIDEOS_DIR")
    tools["slidev_videos_dir"] = {"path": str(sv_dir), "present": bool(sv_dir and sv_dir.is_dir())}
    if not (sv_dir and sv_dir.is_dir()):
        warnings.append(f"no slidev-videos checkout at {sv_dir} (SLIDEV_VIDEOS_DIR): clone it beside outreach_talks")
    tools["render"] = {"backend": c["RENDER_BACKEND"], "lock": c["RENDER_LOCK"], **gl_settings(env)}
    pkg = read_json(repo.here / "package.json")
    tools["packageManager"] = pkg.get("packageManager")
    shots_bin = os.environ.get("SLIDEV_STAGE_BIN")
    tools["SLIDEV_STAGE_BIN"] = shots_bin
    if shots_bin and not Path(shots_bin).is_dir():
        warnings.append(f"SLIDEV_STAGE_BIN={shots_bin} is not a directory")
    # a worktree installed by another pnpm major is reinstalled from scratch on its next install
    major = (pn.get("version") or "").split(".")[0]
    for w in worktrees(repo):
        m = re.search(r"^packageManager:\s*pnpm@(\S+)", (w.path / "node_modules" / ".modules.yaml").read_text()
                      if (w.path / "node_modules" / ".modules.yaml").is_file() else "", re.M)
        if m and major and m.group(1).split(".")[0] != major:
            warnings.append(f"{w.path} was installed by pnpm {m.group(1)}; the next install there (pnpm {pn['version']}) "
                            f"starts from scratch")
    for name in ("python", "git", "pnpm", "pnpm_bare", "node", "ffmpeg", "gh", "rclone", "slidev-videos"):
        t = tools.get(name) or {}
        OUT.show(f"{name:<14} {t.get('version') or 'missing':<28} {t.get('path') or ''}")
    rd = tools["render"]
    OUT.show(f"{'render':<14} {rd['backend']:<28} lock {rd['lock']}"
             + "".join(f", {k}={v}" for k, v in rd.items() if k.startswith("SLIDEV_")))
    for w in warnings:
        OUT.say(f"warning: {w}")
    for p in problems:
        OUT.say(f"problem: {p}")
    return (1 if problems else 0), {"tools": tools, "warnings": warnings, "problems": problems}


def check_ref(ref: str, allow_sha: bool) -> str:
    """Pins move to release tags; a bare commit only with --allow-sha (both bump-toolkit and pin)."""
    if SHA_RE.match(ref) and not allow_sha:
        raise UsageError(f"{ref} looks like a bare commit; pin a release tag (vX.Y.Z), or pass --allow-sha")
    if VISUALS_TAG_RE.match(ref):
        raise UsageError(f"{ref} is a tag of the visual library, not of the toolkit: pin it with --visuals {ref}")
    if not SHA_RE.match(ref) and not TAG_RE.match(ref):
        raise UsageError(f"{ref!r} is not a release tag vX.Y.Z (or a commit, with --allow-sha)")
    return ref


def check_visuals_ref(ref: str, allow_sha: bool) -> str:
    """The library pin moves to visuals-vX.Y.Z tags; a toolkit tag there is a mistake, a commit needs --allow-sha."""
    if SHA_RE.match(ref) and not allow_sha:
        raise UsageError(f"{ref} looks like a bare commit; pin a library tag (visuals-vX.Y.Z), or pass --allow-sha")
    if TAG_RE.match(ref):
        raise UsageError(f"{ref} is a toolkit tag; --visuals takes the library's visuals-vX.Y.Z")
    if not SHA_RE.match(ref) and not VISUALS_TAG_RE.match(ref):
        raise UsageError(f"{ref!r} is not a library tag visuals-vX.Y.Z (or a commit, with --allow-sha)")
    return ref


def full_sha(ref: str) -> str:
    """A short commit spelled out from the slidev-videos checkout (pnpm wants the commit pnpm-lock.yaml records)."""
    if not SHA_RE.match(ref):
        return ref
    sv = cfg().path_of("SLIDEV_VIDEOS_DIR")
    full = git_out(["rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}"], sv) if sv and sv.is_dir() else None
    if full:
        return full
    if len(ref) < 40:
        OUT.say(f"warning: {ref} is not in {sv}; pinning it as given (pnpm asks GitHub)")
    return ref


class PinEdit:
    """Pin rewrites in memory: edit() each file, then write() the ones that change."""

    def __init__(self, root: Path, ref: str):
        self.root, self.ref = root, ref
        self.changes: list[dict] = []
        self.files: dict[Path, str] = {}

    def edit(self, path: Path, regex: re.Pattern, what, ref: str | None = None) -> bool:
        """→ whether the regex matched (a pin there to move, moved or not)."""
        if not path.is_file():
            return False
        ref = ref or self.ref
        text = self.files.get(path) or path.read_text(encoding="utf-8")
        found = False

        def sub(mm: re.Match) -> str:
            nonlocal found
            found = True
            if mm.group(2) != ref:
                self.changes.append({"file": str(path.relative_to(self.root)), "what": what(mm) if callable(what) else what,
                                     "before": mm.group(2), "after": ref})
            return mm.group(1) + ref + (mm.group(3) if mm.re.groups >= 3 else "")
        new = regex.sub(sub, text)
        if found:
            self.files[path] = new
        return found

    def write(self, dry_run: bool) -> list[str]:
        for path, text in self.files.items():
            if path.suffix == ".json":
                json.loads(text)          # still JSON
        written = []
        if not dry_run:
            changed_files = {c["file"] for c in self.changes}
            for path, text in self.files.items():
                if str(path.relative_to(self.root)) in changed_files:
                    path.write_text(text, encoding="utf-8")
                    written.append(str(path.relative_to(self.root)))
        return written


def addon_what(mm: re.Match) -> str:
    return mm.group(1).split('"')[1]


def cmd_bump(repo: Repo, a, extra) -> tuple[int, dict]:
    ref = check_ref(a.ref, a.allow_sha)
    if a.talk and a.active:
        raise UsageError("--talk or --active, not both")
    root = repo.here
    names = talks_in(root)
    scaffold = root / "scripts" / "new_talk.py"
    m = REF_RE.search(scaffold.read_text()) if scaffold.is_file() else None
    current = m.group(2) if m else None
    if a.talk:
        talks = sorted({match_talk(t, names) for t in a.talk})
    elif a.active:
        # upcoming talks made on the current toolkit: on the stage, or pinned where the scaffolder is
        talks = [t for t in names if upcoming(t) and (talk_info(root, t)["stage"] or talk_info(root, t)["pin"] == current)]
    else:
        talks = []
    pe = PinEdit(root, ref)
    for t in talks:
        pe.edit(root / "talks" / t / "package.json", PIN_RE, addon_what)
    if (root / "env.yaml").is_file():
        pe.edit(root / "env.yaml", ENV_PIN_RE, "pip slidev-videos")
    if scaffold.is_file():
        pe.edit(scaffold, REF_RE, "ADDONS_REF")
    written = pe.write(a.dry_run)
    changes = pe.changes
    skipped = [t for t in names if t not in talks]
    data = {"ref": ref, "dry_run": a.dry_run, "root": str(root), "talks": talks, "changes": changes,
            "written": written, "untouched_talks": skipped}
    if not a.talk and not a.active:
        data["note"] = "no talks named: only env.yaml and the scaffolder (--active or --talk NAME for talks)"
    OUT.say(f"{len(changes)} pin{'s' * (len(changes) != 1)} to move to {ref}" + (" (dry run)" if a.dry_run else ""))
    if written:
        OUT.say("next: pnpm install && pnpm talk lock --fix (the lockfile follows the pins, the subpaths kept), "
                "then pnpm talk check <talk> for each")
    if not OUT.json:
        print(json.dumps(data, indent=2))      # the diff is this verb's human output too
        data["_printed"] = True
    return 0, data


def cmd_pin(repo: Repo, a, extra) -> tuple[int, dict]:
    """One talk's two addon pins (slidev-addon-videos, slidev-addon-stage) to a toolkit ref, and/or
    its library pin (slidev-addon-visuals, --visuals visuals-vX.Y.Z), then pnpm install and the
    lockfile repair, in the talk's own worktree. bump-toolkit is the release-wide move (several
    talks, env.yaml's CLI pin and the scaffolder); pin touches nothing but the talk."""
    visuals = getattr(a, "visuals", None)
    name, ref = (None, a.name) if a.ref is None else (a.name, a.ref)
    if visuals and a.ref is None and ref and not (TAG_RE.match(ref) or SHA_RE.match(ref) or VISUALS_TAG_RE.match(ref)):
        name, ref = ref, None                     # pin NAME --visuals TAG: the one word is the talk
    if not ref and not visuals:
        raise UsageError("pin [NAME] REF: a toolkit tag vX.Y.Z (a commit with --allow-sha), or --visuals visuals-vX.Y.Z")
    if ref:
        check_ref(ref, a.allow_sha)
    if visuals:
        check_visuals_ref(visuals, a.allow_sha)
    if not repo.in_worktree:
        raise UsageError("pin changes a talk's worktree, never the main checkout: `pnpm talk open <name>`, then pin there")
    talk, d = resolve_talk(repo, name, invocation_dir())
    why = not_own(repo, talk)
    if why:
        raise UsageError(f"{why}; pin runs in the talk's own worktree: `pnpm talk open {wt_slug(talk)}`, then pin there",
                         candidates=[str(w.path) for w in owners(repo, talk)])
    data = {"talk": talk, "ref": ref, "dry_run": a.dry_run}
    if ref:
        ref = data["ref"] = full_sha(ref)
    if visuals:
        visuals = data["visuals"] = full_sha(visuals)
    pe = PinEdit(repo.here, ref or visuals)
    if ref and not pe.edit(d / "package.json", PIN_RE, addon_what):
        data["error"] = f"talks/{talk}/package.json has no github: slidev-addon pins (a link: dev loop?)"
        OUT.say(f"error: {data['error']}")
        return 1, data
    if visuals and not pe.edit(d / "package.json", VISUALS_PIN_RE, addon_what, ref=visuals):
        data["error"] = (f"talks/{talk}/package.json has no github: slidev-addon-visuals pin to move "
                         "(add the addon and its pin first)")
        OUT.say(f"error: {data['error']}")
        return 1, data
    written = pe.write(a.dry_run)
    data.update(changes=pe.changes, written=written, installed=False)
    for c in pe.changes:
        OUT.say(f"{c['what']}: {c['before']} -> {c['after']}")
    if not pe.changes:
        OUT.say(f"{talk} is on {' and '.join(r for r in (ref, visuals) if r)} already")
        return 0, data
    if a.dry_run:
        OUT.say("dry run: nothing written")
        return 0, data
    if not a.no_install:
        LOG.begin(repo.here, wt_slug(talk), "pin")
        # pnpm may rewrite other talks' tarball blocks as it reinstalls (e3a23df): install() restores
        # their `path:` keys and checks the result with pnpm install --frozen-lockfile
        rep: dict = {}
        code = install(repo.here, report=rep)
        data["installed"] = code == 0 or "lockfile" in rep
        data["log"] = str(LOG.path) if LOG.path else None
        data["lockfile_changed"] = "pnpm-lock.yaml" in porcelain_paths(git_out(["status", "--porcelain"], repo.here) or "")
        if "lockfile" in rep:
            data["lockfile"] = rep["lockfile"]
            data["restored"] = rep["lockfile"]["restored"]
        if code and "lockfile" not in rep:
            data["error"] = "pnpm install failed; the pins are written (fix it and run pnpm install again)"
            OUT.say(f"error: {data['error']}")
            return 1, data
        if code:
            data["error"] = (f"pnpm install rewrote pnpm-lock.yaml and the repair failed: {rep['lockfile'].get('error')}; "
                             "commit nothing")
            OUT.say(f"error: {data['error']}")
            return 1, data
        if data.get("restored"):
            OUT.say(f"restored {data['restored']} `path:` key(s) pnpm install dropped; pnpm install --frozen-lockfile passed")
    OUT.say(f"next: pnpm talk review {wt_slug(talk)}, then commit talks/{talk}/package.json and pnpm-lock.yaml")
    return 0, data


# Slidev's export waits for networkidle by default, which never comes under the
# stage (its render loop and audio keep the page busy): it timed out. `load`,
# then 4 s for the print stills and photos to mount, and a long timeout for a
# deck of full-bleed photographs (Innoday's export: 30 pages, all with content).
# Each is only a default: the talk's own flag after -- wins.
EXPORT_DEFAULTS = (("--wait-until", "load"), ("--wait", "4000"), ("--timeout", "120000"))


def cmd_export(repo: Repo, a, extra) -> tuple[int, dict]:
    talk, _ = resolve_talk(repo, a.name, invocation_dir())
    d = repo.here / "talks" / talk
    data = {"talk": talk}
    if not installed(repo.here, d):
        data["error"] = f"not installed: run `pnpm install` in {repo.here}"
        OUT.say(f"error: {data['error']}")
        return 1, data
    env = tool_env({"VITE_VIDEOS_LOCAL_FIRST": "1"})
    pnpm = which("pnpm", env)
    if not pnpm:
        data["error"] = "pnpm not found"
        return 1, data
    fmt = a.format or "pdf"
    out = Path(a.out).resolve() if a.out else build_dir(talk) / f"{wt_slug(talk)}.{fmt}"
    out.parent.mkdir(parents=True, exist_ok=True)
    given = {x.split("=")[0] for x in extra}
    if "--range" in given:
        OUT.say("warning: under the stage, slidev export with --range has come out blank (toolkit v0.5.3 "
                "looks at it); without it the whole deck exports")
    cmd = [pnpm, "exec", "slidev", "export", "deck.md", "--format", fmt, "--output", str(out),
           *[x for k, v in EXPORT_DEFAULTS if k not in given for x in (k, v)], *extra]
    LOG.begin(repo.here, wt_slug(talk), "export")
    t0 = time.monotonic()
    r, plan = render_run(cmd, d, env)
    ok = r.returncode == 0 and (out.exists() or fmt == "png")
    data.update(out=str(out), format=fmt, argv=plan["argv"], tool_exit=r.returncode,
                seconds=round(time.monotonic() - t0, 1), summary=summarize(r.stdout, ok),
                log=str(LOG.path) if LOG.path else None)
    if not ok:
        data["error"] = f"export failed (exit {r.returncode})"
        say_summary(data["summary"])
    report_steps([{"name": "export", "ok": ok, **data}])
    if ok:
        OUT.show(f"{'out':<14} {out}")
    return (0 if ok else 1), data


def cmd_render(repo: Repo, a, extra) -> tuple[int, dict]:
    if not extra:
        raise UsageError("render -- COMMAND [ARGS]: what to run in the render slot")
    cwd = invocation_dir()
    talk = default_talk(repo, cwd)
    LOG.begin(repo.here, wt_slug(talk) if talk else "outreach", "render")
    env = tool_env()
    plan = render_plan(extra, env, a.gpu)
    data = {"backend": plan["backend"], "argv": plan["argv"], "gpu": plan["gpu"], "lock": plan["lock"],
            "cwd": str(cwd), "gl": gl_settings(env)}
    if plan.get("note"):
        data["note"] = plan["note"]
    if a.dry_run:
        OUT.show(("flock " + shlex.quote(plan["lock"]) + " " if plan["lock"] else "") + shlex.join(plan["argv"]))
        return 0, data
    t0 = time.monotonic()
    r, _ = render_run(extra, cwd, env, a.gpu)
    data.update(tool_exit=r.returncode, seconds=round(time.monotonic() - t0, 1),
                summary=summarize(r.stdout, r.returncode == 0), log=str(LOG.path) if LOG.path else None)
    say_summary(data["summary"])
    OUT.show(f"render ({plan['backend']}) {'ok' if r.returncode == 0 else f'FAILED (exit {r.returncode})'}"
             f"  ({data['seconds']} s)  log {data['log']}")
    return (0 if r.returncode == 0 else 1), data


# ---------------------------------------------------------------- sessions: Claude in tmux windows

TMUX_SESSION = "talks"
STATUS_FIELDS = ("name", "branch", "pin", "doing", "blocked", "next")


# What pnpm (10) adds to the environment of a script it runs: the script's own variables, and
# the settings it hands nested pnpm calls (`pnpm -s talk` adds reporter=silent, which would
# silence every pnpm in the windows). Settings from the environment or the env file stay,
# npm_config_store_dir among them.
PNPM_SCRIPT_VARS = re.compile(r"INIT_CWD|PNPM_SCRIPT_\w+|npm_command|npm_execpath|npm_node_execpath"
                              r"|npm_lifecycle_\w+|npm_package_\w+|pnpm_config_verify_deps_before_run"
                              r"|npm_config_(?:user_agent|node_gyp|globalconfig|npm_globalconfig|reporter"
                              r"|frozen_lockfile|verify_deps_before_run)")


def session_env() -> dict:
    """tool_env without pnpm's script variables (PNPM_SCRIPT_VARS) and the render slot's: a tmux
    server started from here keeps its environment for every window, and INIT_CWD there would
    point talk at the wrong place. The env file's keys always stay."""
    keep = set(cfg().file)
    env = {k: v for k, v in tool_env().items()
           if k in keep or not (PNPM_SCRIPT_VARS.fullmatch(k) or k in ("TALK_RENDER_SLOT", "SLIDEV_STAGE_SHOTS_LOCKED"))}
    # pnpm puts the package's node_modules/.bin dirs and its own node-gyp-bin first for a script
    env["PATH"] = os.pathsep.join(p for p in env.get("PATH", "").split(os.pathsep)
                                  if "node_modules/.bin" not in p and not p.rstrip("/").endswith("/node-gyp-bin"))
    return env


def tmux_windows(tmux: str, env: dict) -> list[dict] | None:
    """The windows of the tmux session "talks"; None when it is not running."""
    fmt = "#{window_index}\t#{window_name}\t#{pane_current_path}\t#{pane_current_command}\t#{window_active}"
    r = run([tmux, "list-windows", "-t", f"={TMUX_SESSION}", "-F", fmt], env=env, capture=True, quiet=True, timeout=15)
    if r.returncode:
        return None
    out = []
    for line in r.stdout.splitlines():
        parts = line.split("\t")
        if len(parts) >= 5:
            out.append({"index": parts[0], "name": parts[1], "path": parts[2], "command": parts[3], "active": parts[4] == "1"})
    return out


def read_status(path: Path) -> dict[str, dict]:
    """$OUTREACH_STATE/status.md: one line per session, name | branch | pin | doing | blocked | next."""
    lines = {}
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return lines
    for line in text.splitlines():
        parts = [x.strip() for x in line.split("|")]
        if len(parts) == len(STATUS_FIELDS) and re.match(r"^[a-z0-9][a-z0-9-]*$", parts[0]):
            lines[parts[0]] = dict(zip(STATUS_FIELDS, parts))
    return lines


def claude_command(display: str, add_dir: str | None = None) -> list[str]:
    cmd = ["claude", "--name", display, "--remote-control", display]
    return cmd + (["--add-dir", add_dir] if add_dir else [])


def cmd_session(repo: Repo, a, extra) -> tuple[int, dict]:
    env = session_env()
    tmux = which("tmux", env)
    if not tmux:
        raise UsageError("tmux is not installed: every session runs in a window of the tmux session \"talks\"")
    key = a.name.strip().lower()
    sv = cfg().path_of("SLIDEV_VIDEOS_DIR")
    data: dict = {"name": key}
    if key in ("tools", "scheduler"):
        if not (sv and sv.is_dir()):
            data["error"] = f"no slidev-videos checkout at {sv} (SLIDEV_VIDEOS_DIR): clone it beside outreach_talks"
            OUT.say(f"error: {data['error']}")
            return 1, data
        if key == "tools":
            win, cwd, cmd = "tools", sv, claude_command("Tools")
        else:
            win, cwd, cmd = "scheduler", repo.main, claude_command("Scheduler", str(sv))
    else:
        code, opened = open_worktree(repo, a.name, a.no_install, dry_run=a.dry_run)
        data.update(opened)
        if code or not opened.get("worktree"):
            return code or 1, data
        talk = opened["talk"]
        win, cwd, cmd = wt_slug(talk), Path(opened["worktree"]), claude_command(f"Talk: {talk[11:]}")
    target = f"{TMUX_SESSION}:{win}"
    attach = f"tmux switch-client -t {target}" if os.environ.get("TMUX") else f"tmux attach -t {target}"
    data.update(window=win, dir=str(cwd), command=cmd, attach=attach)
    windows = tmux_windows(tmux, env)
    if windows is not None and win in [w["name"] for w in windows]:
        data["existing"] = True
        OUT.say(f"{target} is open already")
        OUT.show(attach)
        return 0, data
    # the window's own variables: PATH with the env first, and the settings file's, which a tmux
    # server started earlier from another shell would not have
    setenv = [f"PATH={env['PATH']}"] + [f"{k}={env[k]}" for k in sorted(cfg().file) if k in env and k != "PATH"]
    common = ["-n", win, "-c", str(cwd), *[x for kv in setenv for x in ("-e", kv)], shlex.join(cmd)]
    if windows is None:
        argv = [tmux, "new-session", "-d", "-s", TMUX_SESSION, *common]
    else:
        argv = [tmux, "new-window", "-d", "-t", f"={TMUX_SESSION}:", *common]
    data["tmux"] = argv
    if a.dry_run:
        OUT.say("dry run: would run " + shlex.join(argv))
        return 0, data
    r = run(argv, env=env, capture=True, timeout=20, quiet=True)      # the argv is long: --json has it
    if r.returncode:
        data["error"] = f"tmux failed: {(r.stderr or r.stdout).strip()[:300]}"
        OUT.say(f"error: {data['error']}")
        return 1, data
    data["created"] = "session" if windows is None else "window"
    OUT.say(f"started {shlex.join(cmd)} in {target} ({cwd})")
    OUT.show(attach)
    return 0, data


def cmd_sessions(repo: Repo, a, extra) -> tuple[int, dict]:
    env = session_env()
    tmux = which("tmux", env)
    windows = tmux_windows(tmux, env) if tmux else None
    status_path = Path(cfg()["OUTREACH_STATE"]) / "status.md"
    status = read_status(status_path)
    rows = [{**w, "status": status.get(w["name"])} for w in windows or []]
    names = {w["name"] for w in windows or []}
    status_only = [line for n, line in status.items() if n not in names]

    def fmt(st: dict | None) -> str:
        if not st:
            return "(no line in the status file)"
        return f"{st['doing']} | blocked: {st['blocked']} | next: {st['next']} | {st['branch']} {st['pin']}"
    if windows is None:
        OUT.say(f"no tmux session \"{TMUX_SESSION}\"" + ("" if tmux else " (tmux is not installed)")
                + ": `pnpm talk session <name>` starts one")
    for w in rows:
        OUT.show(f"{w['index'] + ':' + w['name']:<22} {fmt(w['status'])}")
    for st in status_only:
        OUT.show(f"{'-:' + st['name']:<22} {fmt(st)}  (no window)")
    lock = RenderLock(Path(cfg()["RENDER_LOCK"]))
    holder, queue = lock.holder(), lock.tickets()
    OUT.show(f"{'render lock':<22} {lock.path}: {lock.describe(holder)}")
    for t in queue:
        OUT.show(f"{'  queued':<22} priority {t['priority']}: pid {t['pid']} ({', '.join(str(t[k]) for k in ('verb', 'talk', 'worktree') if t.get(k))}) "
                 f"for {ago(time.time() - t['since_ns'] / 1e9)}")
    return 0, {"session": TMUX_SESSION, "running": windows is not None, "windows": rows,
               "status_only": status_only, "status_file": str(status_path),
               "render_lock": {"path": str(lock.path), "holder": holder, "queue": queue}}


def cmd_config(repo: Repo, a, extra) -> tuple[int, dict]:
    c = cfg()
    env = tool_env()
    for k in CONFIG_KEYS:
        OUT.show(f"{k:<18} {c[k] if c[k] is not None else '-':<48} {c.sources[k]}")
        if k == "RENDER_SRUN_ARGS" and c["RENDER_BACKEND"] == "slurm":
            OUT.show(f"{'':<18} {'srun ' + shlex.join(srun_args(c[k] or '')):<48} what a render runs (--gres=gpu:1 too where there are GPUs)")
    passed = {k: v for k, v in c.file.items() if k not in CONFIG_KEYS}
    for k, v in passed.items():
        OUT.show(f"{k:<18} {env.get(k, v):<48} {'environment' if os.environ.get(k) else str(c.path)} (to the tools)")
    OUT.say(f"settings file: {c.path}" + ("" if c.path.is_file() else " (none: scripts/bootstrap.sh writes it)"))
    return 0, {"file": str(c.path), "exists": c.path.is_file(), "values": c.values, "sources": c.sources,
               "passed": passed, "gl": gl_settings(env)}


# ---------------------------------------------------------------- command line

class Parser(argparse.ArgumentParser):
    def __init__(self, *a, **kw):
        kw.setdefault("allow_abbrev", False)     # a tool's --clicks must not be read as a prefix of ours
        super().__init__(*a, **kw)

    def error(self, message):
        raise UsageError(message)


def build_parser() -> argparse.ArgumentParser:
    p = Parser(prog="talk", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter,
               epilog="Any verb that takes the render slot also takes --wait-max S: wait at most S seconds "
                      "for the render lock, then exit 75 ($TALK_WAIT_MAX sets a default).")
    sub = p.add_subparsers(dest="verb", metavar="verb", parser_class=Parser)

    def verb(name: str, help: str, talk: bool = True) -> argparse.ArgumentParser:
        sp = sub.add_parser(name, help=help, description=help)
        if talk:
            sp.add_argument("name", nargs="?", help="any part of the talk directory's name")
        return sp

    sp = verb("new", "a worktree on talk/<slug> from origin/main, the scaffold, pnpm install", talk=False)
    sp.add_argument("name", help="YYYY_MM_DD_Name")
    sp.add_argument("--title")
    sp.add_argument("--stage", nargs="?", const="classic", choices=sorted(new_talk.PALETTES), metavar="PALETTE")
    sp.add_argument("--lang", default="en", choices=new_talk.LANGS)
    sp.add_argument("--duration", type=int, metavar="MIN")
    sp.add_argument("--broadcast", action="store_true")
    sp.add_argument("--aspect")
    sp.add_argument("--base", default="origin/main", help="start point (default origin/main)")
    sp.add_argument("--no-install", action="store_true")
    sp.add_argument("--no-fetch", action="store_true")
    sp = verb("open", "print the talk's worktree; make one from origin/main if it has none", talk=False)
    sp.add_argument("name")
    sp.add_argument("--no-install", action="store_true")
    sp.add_argument("--lane", metavar="L", help="a second worktree <slug>-L on talk/<slug>-L, from talk/<slug>; "
                                                "its own build dir; ready and deploy refuse there")
    verb("list", "the talks, their pins and worktrees", talk=False)
    sp = verb("status", "every worktree and the last Pages run", talk=False)
    sp.add_argument("--no-fetch", action="store_true")
    verb("dev", "pnpm dev in the talk (more args after --)")
    sp = verb("build", "build into $TALK_TMP/talk-<slug>/site")
    sp.add_argument("--pages", action="store_true", help="the Pages base /<repo>/<talk>/ instead of /")
    sp = verb("lock", "pnpm-lock.yaml: every tarball keeps its #path: subpath (deploy.yml runs it)", talk=False)
    sp.add_argument("--fix", action="store_true",
                    help="put each lost `path:` back, then pnpm install --frozen-lockfile (a failure restores the file)")
    sp.add_argument("--no-install", action="store_true", help="with --fix: write the repair, skip the frozen install")
    sp = verb("check", "the lockfile's subpaths, videos:check, stage:check, build")
    sp.add_argument("--pages", action="store_true")
    sp = verb("shots", "slidev-stage-shots of the build into talks/<t>/shots/")
    sp.add_argument("--slides")
    sp.add_argument("--changed", action="store_true")
    sp.add_argument("--sheet", action="store_true")
    sp.add_argument("--out")
    sp.add_argument("--no-build", action="store_true", help="use the build that is there")
    sp.add_argument("--rebuild", action="store_true")
    verb("review", "check, then shots --changed --sheet")
    sp = verb("lint", "scripts/talk_lint.py")
    sp.add_argument("--release", action="store_true")
    sp = verb("facts", "scripts/facts.py search|add|show|check ...", talk=False)
    sp.add_argument("rest", nargs=argparse.REMAINDER)
    sp = verb("map", "scripts/talk_map.py: one line per slide with its stable id (writes slides.ids.json), the transitions")
    sp.add_argument("--ids", action="store_true", help="the slides' stable ids only")
    sp.add_argument("--no-write", action="store_true", help="leave slides.ids.json as it is")
    sp = verb("ready", "lint --release, check, shots, pages, videos:preflight, venue --dry-run, the plates, the PPTX")
    sp.add_argument("--skip", action="append", metavar="STEP", help="lint, check, shots, pages, preflight, venue, plates, pptx, safe")
    sp.add_argument("--safe", action="store_true", help="run the safe-area check even if the talk is not marked broadcast")
    sp.add_argument("--strict-plates", action="store_true",
                    help="a stale, missing, oversized or unsettled (cut off at --max) plate fails ready (default: a warning)")
    sp.add_argument("--strict-pptx", action="store_true",
                    help="a PPTX that is stale, not on the release at its size, or oversized fails ready (default: a warning)")
    for name, what in (("record", "slidev-stage-record: one MP4 per slide"), ("safe", "slidev-stage-safe: the TV safe area")):
        sp = verb(name, what)
        sp.add_argument("--no-build", action="store_true")
        sp.add_argument("--rebuild", action="store_true")
        if name == "record":
            sp.add_argument("--out")
            sp.add_argument("--plates", action="store_true",
                            help="the world alone for every non-clip slide (--plate-only --fps 25 --hold 20 --max 120, each "
                                 "unless given after --) into public/videos/, videos/plates.json and the manifest's plates block; "
                                 "a stage from v1.0.0-rc.9 on: click plates too (--clicks world) and public/plates.json")
            sp.add_argument("--adopt", action="store_true",
                            help="with --plates: write the per-plate inputs into an older plates.json (as at the take), recording nothing")
    sp = verb("pptx", "the deck as a PPTX of the stage's takes, one autoplaying video per slide and click, on the "
                      "talk's videos release, and videos/pptx.json (the recorder's flags after --)")
    sp.add_argument("--rerecord", action="store_true", help="record the takes again though the take is current")
    sp.add_argument("--film-clips", action="store_true",
                    help="film the clip slides frame by frame, as the world is (default: the recorder's --skip-clips, "
                         "the PPTX gets each clip file itself)")
    sp.add_argument("--no-publish", action="store_true", help="build the PPTX only: no upload, no videos/pptx.json")
    sp.add_argument("--dry-run", action="store_true", help="print the plan; pull, record, build and upload nothing")
    sp.add_argument("--cap", help="the PPTX encode's bitrate cap (slidev-videos pptx --cap; its default 6M)")
    sp.add_argument("--allow-skips", action="store_true",
                    help="a clip slide with no take becomes a black slide (slidev-videos pptx --allow-skips)")
    sp.add_argument("--no-build", action="store_true", help="record from the build that is there")
    sp.add_argument("--rebuild", action="store_true")
    sp = verb("export", "slidev export in the render slot, --wait-until load --wait 4000 (more slidev args after --)")
    sp.add_argument("--format", choices=("pdf", "png", "pptx"))
    sp.add_argument("--out", help="the file (default $TALK_TMP/talk-<slug>/<slug>.<format>)")
    sp = verb("deploy", "only when the owner asked: ready, push the commit it passed to main, watch Pages, check the URL")
    sp.add_argument("--dry-run", action="store_true")
    sp.add_argument("--skip-ready", action="store_true")
    sp.add_argument("--ready-skip", action="append", metavar="STEP", help="pass --skip STEP to ready")
    sp.add_argument("--rerun-ready", action="store_true", help="run ready even if it already passed this commit")
    sp.add_argument("--no-live-check", action="store_true", help="after the deploy, do not walk the live deck")
    sp = verb("render", "run a command in the render slot: srun, condor_run, or under the render lock", talk=False)
    sp.add_argument("--gpu", dest="gpu", action="store_const", const=True, default=None,
                    help="ask the scheduler for a GPU (default: when the cluster has GPUs; RENDER_GPUS)")
    sp.add_argument("--no-gpu", dest="gpu", action="store_const", const=False)
    sp.add_argument("--priority", type=int, choices=range(0, 4), metavar="0-3",
                    help="its place in the render queue (0 deploy/ready, 1 record, 2 shots/review, 3 the rest: default)")
    sp.add_argument("--dry-run", action="store_true", help="print how it would run")
    sp = verb("pin", "both addon pins of one talk to a toolkit tag (and/or the library's, --visuals), "
                     "then pnpm install and lock --fix", talk=False)
    sp.add_argument("name", nargs="?", help="the talk (default: the one this worktree changes), then the ref")
    sp.add_argument("ref", nargs="?", help="vX.Y.Z")
    sp.add_argument("--visuals", metavar="visuals-vX.Y.Z", help="move slidev-addon-visuals to this library tag")
    sp.add_argument("--allow-sha", action="store_true", help="a bare commit instead of a tag")
    sp.add_argument("--dry-run", action="store_true")
    sp.add_argument("--no-install", action="store_true")
    sp = verb("session", "a Claude session in a window of the tmux session \"talks\"", talk=False)
    sp.add_argument("name", help="a talk, tools (the slidev-videos checkout) or scheduler")
    sp.add_argument("--no-install", action="store_true", help="when it makes the talk's worktree")
    sp.add_argument("--dry-run", action="store_true", help="print the tmux command")
    verb("sessions", "the windows of the tmux session \"talks\" and their lines in the status file", talk=False)
    verb("config", "the settings talk resolved, and where each came from", talk=False)
    verb("doctor", "tool versions, and which pnpm a bare shell runs", talk=False)
    sp = verb("bump-toolkit", "move addon pins, env.yaml and the scaffolder to a toolkit release", talk=False)
    sp.add_argument("ref", help="vX.Y.Z")
    sp.add_argument("--talk", nargs="+", metavar="NAME")
    sp.add_argument("--active", action="store_true", help="upcoming talks on the current toolkit")
    sp.add_argument("--dry-run", action="store_true")
    sp.add_argument("--allow-sha", action="store_true")
    return p


VERBS = {
    "new": cmd_new, "open": cmd_open, "list": cmd_list, "status": cmd_status, "dev": cmd_dev,
    "build": cmd_build, "lock": cmd_lock, "check": cmd_check, "shots": cmd_shots, "review": cmd_review,
    "lint": cmd_delegate, "facts": cmd_delegate, "map": cmd_delegate, "ready": cmd_ready,
    "record": cmd_stage, "safe": cmd_stage, "pptx": cmd_pptx, "export": cmd_export, "deploy": cmd_deploy, "doctor": cmd_doctor, "bump-toolkit": cmd_bump,
    "render": cmd_render, "pin": cmd_pin, "session": cmd_session, "sessions": cmd_sessions, "config": cmd_config,
}


def split_json_flag(argv: list[str]) -> list[str]:
    """--json anywhere before a `--` belongs to talk itself."""
    cut = argv.index("--") if "--" in argv else len(argv)
    head = [x for x in argv[:cut] if x != "--json"]
    if len(head) != cut:
        OUT.json = True
    return head + argv[cut:]


def split_wait_max(argv: list[str]) -> tuple[list[str], float | None]:
    """--wait-max S (or --wait-max=S) anywhere before a `--` belongs to talk itself, for any verb
    that takes the render slot: wait at most S seconds for it, then exit 75. $TALK_WAIT_MAX is
    the default."""
    cut = argv.index("--") if "--" in argv else len(argv)
    head, val, i = [], os.environ.get("TALK_WAIT_MAX") or None, 0
    while i < cut:
        x = argv[i]
        if x == "--wait-max":
            if i + 1 >= cut:
                raise UsageError("--wait-max takes a number of seconds")
            val, i = argv[i + 1], i + 2
            continue
        if x.startswith("--wait-max="):
            val = x.split("=", 1)[1]
        else:
            head.append(x)
        i += 1
    if val is None:
        return head + argv[cut:], None
    try:
        secs = float(val)
    except ValueError:
        raise UsageError(f"--wait-max {val!r}: a number of seconds") from None
    if secs < 0:
        raise UsageError("--wait-max takes a number of seconds, 0 or more")
    return head + argv[cut:], secs


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv[:1] == ["--"]:           # pnpm forwards the -- delimiter verbatim
        del argv[0]
    lead = 0
    while argv[lead:lead + 1] == ["--json"]:
        lead += 1
    facts = argv[lead:lead + 1] == ["facts"]
    if facts:
        # facts.py has options of its own, before its verb or after it (--json, --facts, -h):
        # everything after `facts` is its, verbatim; a --json in there is talk's too
        rest = argv[lead + 1:]
        cut = rest.index("--") if "--" in rest else len(rest)
        OUT.json = lead > 0 or "--json" in rest[:cut]
        verb = "facts"
    else:
        argv = split_json_flag(argv)
        verb = None
    result: dict = {"verb": verb}
    try:
        if not facts:
            argv, RUN["wait_max"] = split_wait_max(argv)
            verb = result["verb"] = next((x for x in argv if not x.startswith("-")), None)
        parser = build_parser()
        if facts:
            a, extra = argparse.Namespace(verb="facts", rest=rest), []
        else:
            a, extra = parser.parse_known_args(argv)
        if not a.verb:
            parser.print_help(sys.stderr)
            raise UsageError("name a verb")
        if extra[:1] == ["--"]:
            extra = extra[1:]
        elif "--" in extra and a.verb != "render":     # a render's command keeps its own --
            extra.remove("--")
        if extra and a.verb not in PASSTHROUGH:
            raise UsageError(f"unrecognized arguments: {' '.join(extra)}")
        repo = find_repo(invocation_dir())
        RUN.update(verb=a.verb, worktree=str(repo.here), priority=getattr(a, "priority", None))
        if (repo.here / ".gitattributes").is_file():
            ensure_lock_driver(repo.here)   # so git never text-merges pnpm-lock.yaml (.gitattributes)
        code, data = VERBS[a.verb](repo, a, extra)
        if data is None:             # a delegate printed its own result
            return code if code in (0, 1, 2) else 1
        printed = data.pop("_printed", False)
        result.update(data)
        if LOG.path:
            result.setdefault("log", str(LOG.path))
        result.update(ok=code == 0, exit=code)
    except UsageError as e:
        OUT.say(f"error: {e}")
        if e.data.get("candidates"):
            OUT.say("  " + "\n  ".join(e.data["candidates"]))
        code, printed = 2, False
        result.update(e.data)
        result.update(ok=False, exit=2, error=str(e))
    except RenderWaitTimeout as e:
        OUT.say(f"error: {e}")
        code, printed = WAIT_EXIT, False
        result.update(e.data)
        result.update(ok=False, exit=WAIT_EXIT, error=str(e))
        if LOG.path:
            result.setdefault("log", str(LOG.path))
    except KeyboardInterrupt:
        code, printed = 130, False
        result.update(ok=False, exit=130, error="interrupted")
    if OUT.json and not printed:
        print(json.dumps(result, ensure_ascii=False, default=str))
    return code


if __name__ == "__main__":
    sys.exit(main())
