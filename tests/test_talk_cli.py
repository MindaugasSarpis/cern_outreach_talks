"""scripts/talk.py: name matching, the --json contract, exit codes, worktrees, deploy refusals.

Run with pytest from the repo root (`python3 -m pytest tests`). Everything
happens in throwaway repos under pytest's tmp_path; deploy is only ever run
with --dry-run, against a bare origin on disk.
"""
from __future__ import annotations

import importlib.util
import json
import os
import re
import shutil
import types
import subprocess
import sys
import tempfile
import time
import tomllib
from pathlib import Path

import pytest

from conftest import ROOT, fake_bin, sh, talk

spec = importlib.util.spec_from_file_location("talk_cli", ROOT / "scripts" / "talk.py")
talk_cli = importlib.util.module_from_spec(spec)
sys.path.insert(0, str(ROOT / "scripts"))
sys.modules["talk_cli"] = talk_cli          # dataclasses look the module up while it loads
spec.loader.exec_module(talk_cli)

NAMES = ["2026_04_28_editAI", "2026_10_00_Innoday", "2026_10_00_OpenData", "2027_03_01_InnodayRetro"]


# ---------------------------------------------------------------- matching

@pytest.mark.parametrize("query, want", [
    ("opendata", "2026_10_00_OpenData"),
    ("OPEN", "2026_10_00_OpenData"),
    ("open-data", "2026_10_00_OpenData"),        # - and _ do not count
    ("edit", "2026_04_28_editAI"),
    ("innoday", "2026_10_00_Innoday"),           # the exact name part beats InnodayRetro
    ("retro", "2027_03_01_InnodayRetro"),
    ("2026_10_00_OpenData", "2026_10_00_OpenData"),
])
def test_match_talk(query, want):
    assert talk_cli.match_talk(query, NAMES) == want


def test_match_talk_ambiguous_lists_candidates():
    with pytest.raises(talk_cli.UsageError) as e:
        talk_cli.match_talk("2026_10", NAMES)
    assert e.value.data["candidates"] == ["2026_10_00_Innoday", "2026_10_00_OpenData"]


def test_match_talk_none():
    with pytest.raises(talk_cli.UsageError, match="no talk matches"):
        talk_cli.match_talk("zzz", NAMES)


def test_upcoming():
    import datetime as dt
    today = dt.date(2026, 10, 8)
    assert talk_cli.upcoming("2026_10_26_UzsikraukKarjerai", today)
    assert talk_cli.upcoming("2026_10_00_OpenData", today)          # not dated yet
    assert not talk_cli.upcoming("2026_09_10_WorldOfParticles", today)


# ---------------------------------------------------------------- the --json contract and exit codes

def test_list_is_one_json_object(repo, env):
    code, obj, _ = talk(repo, "list", env=env)
    assert code == 0
    assert obj["verb"] == "list" and obj["ok"] is True and obj["exit"] == 0
    assert [t["name"] for t in obj["talks"]] == ["2026_04_28_editAI", "2026_10_00_Innoday", "2026_10_00_OpenData"]
    od = next(t for t in obj["talks"] if t["slug"] == "opendata")
    assert od["stage"] is True and od["pin"].startswith("640eaa5")


def test_status_json_is_the_object_alone(repo, env):
    r = subprocess.run([sys.executable, repo / "scripts" / "talk.py", "status", "--no-fetch", "--json"],
                       cwd=repo, env=env, capture_output=True, text=True)
    assert json.loads(r.stdout)["verb"] == "status"     # stdout is exactly one object
    assert "main checkout" not in r.stderr              # the table is the object's human form: not printed
    # a shell that merges stderr into stdout (agents' tools do) still reads one object
    m = subprocess.run([sys.executable, repo / "scripts" / "talk.py", "status", "--no-fetch", "--json"],
                       cwd=repo, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    assert json.loads(m.stdout)["worktrees"][0]["main_checkout"] is True


def test_status_without_json_prints_the_table(repo, env):
    r = subprocess.run([sys.executable, repo / "scripts" / "talk.py", "status", "--no-fetch"],
                       cwd=repo, env=env, capture_output=True, text=True)
    assert "main checkout" in r.stdout and not r.stdout.lstrip().startswith("{")


@pytest.mark.parametrize("args, needle", [
    (["nosuchverb"], "invalid choice"),
    (["status", "--bogus"], "unrecognized arguments"),
    (["new", "badname"], "YYYY_MM_DD_Name"),
    (["map", "2026_10"], "matches 2 talks"),
    (["map", "zzz"], "no talk matches"),
    (["lint", "opendata"], "not installed on this branch"),
    (["facts", "search", "lhcb"], "not installed on this branch"),
    (["bump-toolkit", "640eaa5"], "bare commit"),
])
def test_usage_errors_exit_2(repo, env, args, needle):
    code, obj, _ = talk(repo, *args, env=env)
    assert code == 2
    assert obj["ok"] is False and obj["exit"] == 2 and needle in obj["error"]


@pytest.mark.parametrize("args, want", [
    (["facts", "--json", "search", "x"], ["--json", "search", "x"]),
    (["facts", "--facts", "/tmp/x.jsonl", "search", "y"], ["--facts", "/tmp/x.jsonl", "search", "y"]),
    (["facts", "--facts=/tmp/x.jsonl", "search", "y"], ["--facts=/tmp/x.jsonl", "search", "y"]),
    (["facts", "-h"], ["-h"]),
    (["facts", "search", "x", "--json"], ["search", "x", "--json"]),
    (["--json", "facts", "search", "x"], ["search", "x", "--json"]),
    (["--", "facts", "--limit", "3", "search", "x"], ["--limit", "3", "search", "x"]),
    (["--json", "facts", "search", "--", "-x"], ["search", "--json", "--", "-x"]),
])
def test_facts_passes_everything_through(repo, env, args, want):
    (repo / "scripts" / "facts.py").write_text("import json, sys\nprint(json.dumps({'argv': sys.argv[1:]}))\n")
    r = subprocess.run([sys.executable, repo / "scripts" / "talk.py", *args], cwd=repo, env=env,
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert json.loads(r.stdout) == {"argv": want}         # facts.py's own object, alone on stdout


def test_ambiguous_name_lists_candidates(repo, env):
    _, obj, _ = talk(repo, "map", "2026_10", env=env)
    assert obj["candidates"] == ["2026_10_00_Innoday", "2026_10_00_OpenData"]


def test_leading_double_dash_from_pnpm(repo, env):
    r = subprocess.run([sys.executable, repo / "scripts" / "talk.py", "--", "list", "--json"],
                       cwd=repo, env=env, capture_output=True, text=True)
    assert r.returncode == 0 and json.loads(r.stdout)["verb"] == "list"


def test_status_flags_main_checkout_off_main(repo, env):
    code, obj, _ = talk(repo, "status", "--no-fetch", env=env)
    assert code == 0
    main = next(w for w in obj["worktrees"] if w["main_checkout"])
    assert main["branch"] == "main" and main["ahead"] == 0 and main["behind"] == 0
    sh(["git", "checkout", "-q", "-b", "wandered"], repo, env)
    code, obj, _ = talk(repo, "status", "--no-fetch", env=env)
    assert code == 1 and "stays on main" in obj["problems"][0]


# ---------------------------------------------------------------- new and open

def test_new_makes_a_worktree_with_the_scaffold(repo, env):
    code, obj, err = talk(repo, "new", "2099_01_01_Scratch", "--stage", "blue", "--lang", "lt", "--broadcast",
                          "--duration", "12", "--no-install", "--no-fetch", env=env)
    assert code == 0, err
    wt = repo / ".claude" / "worktrees" / "scratch"
    assert obj["worktree"] == str(wt) and obj["branch"] == "talk/scratch"
    assert sh(["git", "branch", "--show-current"], wt, env).stdout.strip() == "talk/scratch"
    upstream = sh(["git", "rev-parse", "--abbrev-ref", "talk/scratch@{upstream}"], wt, env, check=False)
    assert upstream.returncode != 0                 # --no-track: a bare `git push` cannot reach main
    d = wt / "talks" / "2099_01_01_Scratch"
    notes = (d / "CLAUDE.md").read_text()
    for section in ("Brief", "Status", "Arc", "Figures", "Talk-owned code", "Decisions", "Verify"):
        assert f"\n## {section}\n" in notes
    deck = (d / "deck.md").read_text()
    for line in ("lang: lt", "duration: 12min", "halo: false", "grain: 0", "aberration: 0", "flight: [2.5, 5]"):
        assert line in deck
    assert (d / "setup" / "main.ts").is_file() and (d / ".gitignore").read_text().count("/\n") == 3
    pkg = json.loads((d / "package.json").read_text())
    assert pkg["scripts"]["build:portable"].startswith("VITE_VIDEOS_LOCAL_FIRST=1 ")
    assert sh(["git", "status", "--porcelain"], repo, env).stdout == ""   # the main checkout is untouched
    code, obj, _ = talk(repo, "new", "2099_01_01_Scratch", "--no-install", "--no-fetch", env=env)
    assert code == 1 and "exists" in obj["error"]


def test_new_refuses_a_talk_that_exists(repo, env):
    code, obj, _ = talk(repo, "new", "2026_10_00_OpenData", "--no-install", "--no-fetch", env=env)
    assert code == 1 and "already exists" in obj["error"]


def test_open_creates_then_finds_the_worktree(repo, env):
    code, obj, _ = talk(repo, "open", "opendata", "--no-install", env=env)
    assert code == 0 and obj["created"] is True and obj["branch"] == "talk/opendata"
    code, obj, _ = talk(repo, "open", "opendata", "--no-install", env=env)
    assert code == 0 and obj["created"] is False and obj["worktree"].endswith("/worktrees/opendata")


# ---------------------------------------------------------------- deploy --dry-run refusals

@pytest.fixture
def od_worktree(repo, env):
    code, obj, err = talk(repo, "open", "opendata", "--no-install", env=env)
    assert code == 0, err
    return repo / ".claude" / "worktrees" / "opendata"


def commit_change(wt, env, text="# changed\n"):
    deck = wt / "talks" / "2026_10_00_OpenData" / "deck.md"
    deck.write_text(deck.read_text() + text)
    sh(["git", "commit", "-q", "-am", "change"], wt, env)


def origin_main(repo, env):
    return sh(["git", "rev-parse", "main"], repo.parent / "origin.git", env).stdout.strip()


def test_deploy_dry_run_refuses_a_dirty_tree(od_worktree, env):
    deck = od_worktree / "talks" / "2026_10_00_OpenData" / "deck.md"
    deck.write_text(deck.read_text() + "uncommitted\n")
    code, obj, _ = talk(od_worktree, "deploy", "opendata", "--dry-run", "--skip-ready", cwd=od_worktree, env=env)
    assert code == 1 and "uncommitted" in obj["error"]
    assert obj["dirty"] == ["talks/2026_10_00_OpenData/deck.md"]


def test_deploy_dry_run_refuses_head_not_on_origin_main(repo, od_worktree, env, tmp_path):
    commit_change(od_worktree, env)
    other = tmp_path / "other"
    sh(["git", "clone", "-q", tmp_path / "origin.git", other], tmp_path, env)
    (other / "README.md").write_text("someone else deployed\n")
    sh(["git", "add", "README.md"], other, env)
    sh(["git", "commit", "-q", "-m", "elsewhere"], other, env)
    sh(["git", "push", "-q", "origin", "main"], other, env)
    before = origin_main(repo, env)
    code, obj, err = talk(od_worktree, "deploy", "opendata", "--dry-run", "--skip-ready", cwd=od_worktree, env=env)
    assert code == 1 and "not an ancestor" in obj["error"]
    assert any("rebase origin/main" in line for line in obj["rebase"]) and "Rebase first" in err
    assert origin_main(repo, env) == before


def test_deploy_dry_run_passes_and_pushes_nothing(repo, od_worktree, env):
    commit_change(od_worktree, env)
    before = origin_main(repo, env)
    head = sh(["git", "rev-parse", "HEAD"], od_worktree, env).stdout.strip()
    code, obj, err = talk(od_worktree, "deploy", "opendata", "--dry-run", "--skip-ready", cwd=od_worktree, env=env)
    assert code == 0, err
    assert obj["would_push"] == head and obj["pushed"] is False and obj["ahead"] == 1
    assert obj["push"] == f"git push origin {head}:refs/heads/main"      # the commit itself, not HEAD
    assert origin_main(repo, env) == before
    assert not (repo / ".git" / "talk-status").exists()      # a dry run records nothing


# A lint step that does what a session working beside a background deploy might:
# commit, or leave an edit, while ready runs.
MEANWHILE = """import json, pathlib, subprocess, sys
if {mode!r} == "commit":
    subprocess.run(["git", "commit", "-q", "--allow-empty", "-m", "meanwhile"], check=True)
else:
    pathlib.Path(sys.argv[1], "deck.md").open("a").write("meanwhile\\n")
print(json.dumps({{"ok": True}}))
"""


@pytest.mark.parametrize("mode, needle", [("commit", "HEAD moved"), ("edit", "changed while ready ran")])
def test_deploy_refuses_what_changed_while_ready_ran(repo, od_worktree, env, mode, needle):
    (od_worktree / "scripts" / "talk_lint.py").write_text(MEANWHILE.format(mode=mode))
    sh(["git", "add", "scripts/talk_lint.py"], od_worktree, env)
    commit_change(od_worktree, env)
    head = sh(["git", "rev-parse", "HEAD"], od_worktree, env).stdout.strip()
    before = origin_main(repo, env)
    code, obj, err = talk(od_worktree, "deploy", "opendata", "--dry-run", "--ready-skip", "check",
                          "--ready-skip", "shots", "--ready-skip", "pages", cwd=od_worktree, env=env)
    assert code == 1, err
    assert obj["ready"]["ready"] is True and obj["sha"] == head
    assert needle in obj["error"] and "would_push" not in obj
    assert origin_main(repo, env) == before


def test_deploy_needs_the_talks_own_worktree(repo, od_worktree, env):
    code, obj, _ = talk(repo, "deploy", "innoday", "--dry-run", "--skip-ready", env=env)
    assert code == 2 and "no worktree of its own" in obj["error"]
    code, obj, _ = talk(od_worktree, "deploy", "innoday", "--dry-run", "--skip-ready", cwd=od_worktree, env=env)
    assert code == 2 and "is 2026_10_00_OpenData's, not 2026_10_00_Innoday's" in obj["error"]


def other_worktree(repo, env, name, branch, edits: dict[str, str]):
    """A linked worktree `name` on `branch` from origin/main, with `edits` (path: text) committed."""
    wt = repo / ".claude" / "worktrees" / name
    sh(["git", "worktree", "add", "-q", wt, "-b", branch, "origin/main", "--no-track"], repo, env)
    for path, text in edits.items():
        (wt / path).parent.mkdir(parents=True, exist_ok=True)
        (wt / path).write_text(text)
    if edits:
        sh(["git", "add", *edits], wt, env)
        sh(["git", "commit", "-q", "-m", f"{name}: edits"], wt, env)
    return wt


ALL_TALKS = ["2026_04_28_editAI", "2026_10_00_Innoday", "2026_10_00_OpenData"]


def test_a_branch_changing_several_talks_is_none_of_theirs(repo, env, tmp_path):
    # tooling that gives every talk its notes file (on top of origin/main, so deploy would pass
    # the rebase check), and a branch that changes two talks' decks
    tools = other_worktree(repo, env, "tools-branch", "chore/tools", {f"talks/{t}/CLAUDE.md": "# notes\n" for t in ALL_TALKS})
    both = other_worktree(repo, env, "both", "feat/both", {f"talks/{t}/deck.md": "# changed\n" for t in ALL_TALKS[1:]})
    code, obj, _ = talk(repo, "status", "--no-fetch", env=env)
    rows = {Path(r["path"]).name: r for r in obj["worktrees"]}
    assert rows["tools-branch"]["talks"] == [] and rows["tools-branch"]["notes"] == ALL_TALKS
    assert rows["both"]["talks"] == ALL_TALKS[1:]
    code, obj, _ = talk(repo, "deploy", "opendata", "--dry-run", "--skip-ready", env=env)
    assert code == 2 and "no worktree of its own" in obj["error"]
    code, obj, _ = talk(tools, "deploy", "editai", "--dry-run", "--skip-ready", cwd=tools, env=env)
    assert code == 2 and "is not 2026_04_28_editAI's own: it changes no talk (only the notes of 3)" in obj["error"]
    code, obj, _ = talk(both, "deploy", "innoday", "--dry-run", "--skip-ready", cwd=both, env=env)
    assert code == 2 and "it changes 2026_10_00_Innoday, 2026_10_00_OpenData" in obj["error"]
    code, obj, _ = talk(repo, "open", "opendata", "--no-install", env=env)
    assert code == 0 and obj["created"] is True and obj["worktree"] == str(repo / ".claude" / "worktrees" / "opendata")
    code, obj, _ = talk(repo, "list", env=env)
    assert {t["slug"]: [Path(w).name for w in t["worktrees"]] for t in obj["talks"]} == \
        {"editai": [], "innoday": [], "opendata": ["opendata"]}
    # a worktree not named after the talk is its own when it changes that talk alone, or is on talk/<slug>
    # (or, with nothing else changed, the notes of that talk alone)
    other_worktree(repo, env, "inno-work", "feat/inno", {"talks/2026_10_00_Innoday/deck.md": "# mine\n"})
    other_worktree(repo, env, "inno-notes", "docs/inno", {"talks/2026_10_00_Innoday/CLAUDE.md": "# notes\n"})
    other_worktree(repo, env, "edit-work", "talk/editai", {})
    code, obj, _ = talk(repo, "list", env=env)
    assert {t["slug"]: sorted(Path(w).name for w in t["worktrees"]) for t in obj["talks"]} == \
        {"editai": ["edit-work"], "innoday": ["inno-notes", "inno-work"], "opendata": ["opendata"]}


def test_session_never_opens_a_tooling_worktree(repo, tmux):
    env, calls, _ = tmux
    other_worktree(repo, env, "tools-branch", "chore/tools", {f"talks/{t}/CLAUDE.md": "# notes\n" for t in ALL_TALKS})
    code, obj, err = talk(repo, "session", "editai", "--no-install", "--dry-run", env=env)
    assert code == 0, err
    assert obj["dir"] == str(repo / ".claude" / "worktrees" / "editai") and obj["would_create"] is True


def test_deploy_with_nothing_new(od_worktree, env):
    code, obj, _ = talk(od_worktree, "deploy", "opendata", "--dry-run", "--skip-ready", cwd=od_worktree, env=env)
    assert code == 0 and obj["ahead"] == 0 and obj["pushed"] is False


def test_bump_toolkit_dry_run_writes_nothing(repo, env):
    pkg = repo / "talks" / "2026_10_00_OpenData" / "package.json"
    before = pkg.read_bytes()
    code, obj, _ = talk(repo, "bump-toolkit", "v0.6.0", "--active", "--dry-run", env=env)
    assert code == 0 and obj["dry_run"] is True and obj["written"] == []
    assert {c["file"] for c in obj["changes"]} >= {"talks/2026_10_00_OpenData/package.json", "env.yaml"}
    assert pkg.read_bytes() == before


# ---------------------------------------------------------------- settings: environment > env file > defaults

def test_config_defaults(tmp_path, monkeypatch):
    monkeypatch.setattr(talk_cli, "TOOLKIT_LOCK", tmp_path / "no-toolkit.lock")
    main = tmp_path / "root" / "outreach_talks"
    c = talk_cli.resolve_config({"HOME": str(tmp_path / "home"), "PATH": ""}, main)
    assert c["OUTREACH_ROOT"] == str(tmp_path / "root")
    assert c["SLIDEV_VIDEOS_DIR"] == str(tmp_path / "root" / "slidev-videos")
    assert c["OUTREACH_STATE"] == str(tmp_path / "home" / ".local" / "state" / "outreach_talks")
    assert c["RENDER_LOCK"] == str(tmp_path / "home" / ".local" / "state" / "outreach_talks" / "render.lock")
    assert c["RENDER_BACKEND"] == "local" and c["OUTREACH_ENV_BIN"] is None
    assert c.path == tmp_path / "home" / ".config" / "outreach_talks" / "env"
    assert all(not v.startswith(("environment", str(c.path))) for v in c.sources.values())


def test_config_file_under_the_environment(tmp_path):
    f = tmp_path / "env"
    f.write_text("# written by bootstrap\n"
                 "export OUTREACH_STATE='/srv/state'\n"
                 "RENDER_BACKEND=slurm   # a comment\n"
                 'SLIDEV_VIDEOS_DIR="~/sv"\n'
                 "RENDER_SRUN_ARGS='-p gpu --time=30'\n"
                 "SLIDEV_STAGE_GL=d3d12\n")
    environ = {"HOME": str(tmp_path), "PATH": "", "OUTREACH_CONFIG": str(f), "OUTREACH_STATE": "/from/env"}
    c = talk_cli.resolve_config(environ, tmp_path / "ot")
    assert c["OUTREACH_STATE"] == "/from/env" and c.sources["OUTREACH_STATE"] == "environment"
    assert c["RENDER_BACKEND"] == "slurm" and c.sources["RENDER_BACKEND"] == str(f)
    assert c["SLIDEV_VIDEOS_DIR"] == str(tmp_path / "sv")            # "..." expands ~
    assert c["RENDER_SRUN_ARGS"] == "-p gpu --time=30"               # '...' is literal
    assert c.file["SLIDEV_STAGE_GL"] == "d3d12"
    # on a cluster the builds go where the compute nodes see them
    assert c["TALK_TMP"] == str(tmp_path / ".cache" / "talk-builds")


def test_config_env_bin_and_the_shared_lock(tmp_path, monkeypatch):
    lock = tmp_path / "slidev-stage-shots.lock"
    lock.touch()
    monkeypatch.setattr(talk_cli, "TOOLKIT_LOCK", lock)
    conda = tmp_path / "conda"
    (conda / "bin").mkdir(parents=True)
    (conda / "bin" / "pnpm").touch()
    c = talk_cli.resolve_config({"HOME": str(tmp_path), "PATH": "", "CONDA_PREFIX": str(conda)}, tmp_path / "ot")
    assert c["OUTREACH_ENV_BIN"] == str(conda / "bin")
    assert c["RENDER_LOCK"] == str(lock)              # where the stage tools' lock exists, one queue
    mm = tmp_path / "micromamba" / "envs" / "outreach_talks" / "bin"
    mm.mkdir(parents=True)
    c = talk_cli.resolve_config({"HOME": str(tmp_path), "PATH": ""}, tmp_path / "ot")
    assert c["OUTREACH_ENV_BIN"] == str(mm)


def test_config_verb_reports_sources_and_passes_the_file_on(repo, env, tmp_path):
    cf = tmp_path / "config" / "env"
    cf.parent.mkdir()
    cf.write_text("RENDER_BACKEND=condor\nSLIDEV_STAGE_GL=llvmpipe\nPLAYWRIGHT_BROWSERS_PATH=/big/disk/pw\n")
    env = dict(env)
    del env["RENDER_BACKEND"]
    code, obj, _ = talk(repo, "config", env=env)
    assert code == 0 and obj["exists"] is True
    assert obj["values"]["RENDER_BACKEND"] == "condor" and obj["sources"]["RENDER_BACKEND"] == str(cf)
    assert obj["values"]["OUTREACH_STATE"] == env["OUTREACH_STATE"]
    assert obj["passed"] == {"SLIDEV_STAGE_GL": "llvmpipe", "PLAYWRIGHT_BROWSERS_PATH": "/big/disk/pw"}
    assert obj["gl"] == {"SLIDEV_STAGE_GL": "llvmpipe"}


# ---------------------------------------------------------------- render: srun, condor_run, or the lock

# The system's own tools, without its job schedulers: a test fakes the
# scheduler it is about, and a cluster with a real sbatch in /usr/bin (gluon)
# must not answer for it.
SCHEDULER_TOOLS = re.compile(r"^(sbatch|srun|sinfo|squeue|scancel|salloc|condor_\w+)$")
_SYSTEM_BIN = None


def system_bin():
    global _SYSTEM_BIN
    if _SYSTEM_BIN is None:
        d = Path(tempfile.mkdtemp(prefix="talk-test-sysbin-"))
        for src in (Path("/usr/bin"), Path("/bin")):
            for f in src.iterdir() if src.is_dir() else ():
                link = d / f.name
                if not SCHEDULER_TOOLS.match(f.name) and not os.path.lexists(link):   # /bin is /usr/bin; a dangling link is still a link
                    link.symlink_to(f)
        _SYSTEM_BIN = str(d)
    return _SYSTEM_BIN


def path_with(d, env):
    return {**env, "PATH": f"{d}:{system_bin()}"}


@pytest.mark.parametrize("bins, want", [({"sbatch"}, "slurm"), ({"condor_submit"}, "condor"),
                                        ({"sbatch", "condor_submit"}, "slurm"), (set(), "local")])
def test_detect_backend(tmp_path, bins, want):
    for b in bins:
        fake_bin(tmp_path / "bin", b, "exit 0\n")
    (tmp_path / "bin").mkdir(exist_ok=True)
    assert talk_cli.detect_backend({"PATH": str(tmp_path / "bin")}) == want


@pytest.mark.parametrize("sinfo, gres", [("gpu:a100:4\n(null)\n", ["--gres=gpu:1"]), ("(null)\n", [])])
def test_render_on_slurm(repo, env, tmp_path, sinfo, gres):
    b = tmp_path / "bin"
    fake_bin(b, "sbatch", "exit 0\n")
    fake_bin(b, "sinfo", f"printf '{sinfo}'\n")
    e = path_with(b, env)
    del e["RENDER_BACKEND"]                      # detected from sbatch on PATH
    e["RENDER_SRUN_ARGS"] = "-p render --time=20"
    code, obj, _ = talk(repo, "render", "--dry-run", "--", "pnpm", "videos:encode", "--", "--only", "a.mp4", env=e)
    assert code == 0 and obj["backend"] == "slurm" and obj["lock"] is None
    assert obj["argv"] == ["srun", *gres, "--ntasks=1", "-p", "render", "--time=20", "pnpm", "videos:encode", "--", "--only", "a.mp4"]
    code, obj, _ = talk(repo, "render", "--dry-run", "--no-gpu", "--", "true", env=e)
    assert obj["argv"] == ["srun", "--ntasks=1", "-p", "render", "--time=20", "true"]


@pytest.mark.parametrize("args, want", [("-n 2 -p x", ["-n", "2", "-p", "x"]), ("--ntasks=3", ["--ntasks=3"]),
                                        ("-n4", ["-n4"]), ("-c 16", ["--ntasks=1", "-c", "16"]), ("", ["--ntasks=1"])])
def test_srun_always_asks_for_one_task_unless_told(args, want):
    # srun -c 16 alone started two recorders on photon, writing the same files
    assert talk_cli.srun_args(args) == want


@pytest.mark.parametrize("photon, gluon, want", [
    ("idle", "idle", talk_cli.PHOTON_SRUN_ARGS),
    ("mix", "idle", talk_cli.PHOTON_SRUN_ARGS),
    ("alloc", "idle", talk_cli.PHOTON_SRUN_ARGS),          # busy, but takes jobs: they queue for it
    ("drng", "idle", talk_cli.GLUON_SRUN_ARGS),             # draining, as photon was on 2026-10-08
    ("drain", "mix", talk_cli.GLUON_SRUN_ARGS),
    ("down*", "idle", talk_cli.GLUON_SRUN_ARGS),
    ("", "idle", talk_cli.GLUON_SRUN_ARGS),                 # no photon partition
    ("drng", "down", ""),                                   # neither: srun's own default
    ("", "", ""),                                           # another cluster
])
def test_slurm_renders_default_to_photon_else_gluon(repo, env, tmp_path, photon, gluon, want):
    b = tmp_path / "bin"
    fake_bin(b, "sbatch", "exit 0\n")
    # sinfo -h -p <part> -o %t prints the node state; the gres query says no GPUs
    fake_bin(b, "sinfo", f'case "$*" in *photon_primary*) printf \'{photon}\' ;; *gluon_primary*) printf \'{gluon}\' ;; *) printf \'(null)\\n\' ;; esac\n')
    e = path_with(b, env)
    del e["RENDER_BACKEND"]
    e.pop("RENDER_SRUN_ARGS", None)
    code, obj, _ = talk(repo, "render", "--dry-run", "--", "true", env=e)
    assert code == 0 and obj["argv"] == ["srun", "--ntasks=1", *want.split(), "true"]


def test_playwright_dirs_and_the_local_browsers_prelude(tmp_path):
    pw = tmp_path / "node_modules/.pnpm/playwright-core@1.59.1/node_modules/playwright-core"
    pw.mkdir(parents=True)
    (pw / "browsers.json").write_text(json.dumps({"browsers": [
        {"name": "chromium", "revision": "1217"}, {"name": "chromium-headless-shell", "revision": "1217"},
        {"name": "ffmpeg", "revision": "1011"}, {"name": "firefox", "revision": "1511"}]}))
    dirs = talk_cli.playwright_dirs(tmp_path)
    assert dirs == ["chromium-1217", "chromium_headless_shell-1217", "ffmpeg-1011"]
    local = tmp_path / "local"
    prelude = ["sh", "-c", talk_cli.BROWSERS_PRELUDE, "talk-render", str(local), *dirs, "--",
               "sh", "-c", 'echo "${PLAYWRIGHT_BROWSERS_PATH:-unset}"']
    clean = {k: v for k, v in os.environ.items() if k != "PLAYWRIGHT_BROWSERS_PATH"}
    # a node without all of them keeps Playwright's own path
    for d in dirs[:2]:
        (local / d).mkdir(parents=True)
        (local / d / "INSTALLATION_COMPLETE").touch()
    assert subprocess.run(prelude, capture_output=True, text=True, env=clean).stdout.strip() == "unset"
    (local / dirs[2]).mkdir()
    (local / dirs[2] / "INSTALLATION_COMPLETE").touch()
    assert subprocess.run(prelude, capture_output=True, text=True, env=clean).stdout.strip() == str(local)


def test_render_on_htcondor(repo, env, tmp_path):
    b = tmp_path / "bin"
    fake_bin(b, "condor_submit", "exit 0\n")
    fake_bin(b, "condor_status", "printf '0\\n2\\n'\n")
    e = path_with(b, env)
    del e["RENDER_BACKEND"]
    code, obj, _ = talk(repo, "render", "--dry-run", "--", "node", "shots.mjs", "a b", env=e)
    assert code == 0 and obj["backend"] == "condor"
    assert obj["argv"] == ["condor_run", "-a", "request_gpus = 1", "-a", "getenv = True", "node shots.mjs 'a b'"]


def test_render_runs_the_job_and_logs_it(repo, env, tmp_path):
    b = tmp_path / "bin"
    fake_bin(b, "sbatch", "exit 0\n")
    fake_bin(b, "sinfo", "exit 1\n")
    # srun: drop its own options, run the rest; say which slot the job saw
    fake_bin(b, "srun", 'while [ "${1#-}" != "$1" ]; do shift; done\necho "slot=$TALK_RENDER_SLOT"\nexec "$@"\n')
    e = path_with(b, env)
    del e["RENDER_BACKEND"]
    code, obj, err = talk(repo, "render", "--", "sh", "-c", "for i in $(seq 300); do echo line $i; done; echo 'error: boom'; exit 3",
                          env=e)
    assert code == 1 and obj["tool_exit"] == 3 and obj["backend"] == "slurm"
    log = (tmp_path / "state" / "logs").glob("outreach-render-*.log")
    text = next(log).read_text()
    assert "slot=slurm" in text and "line 300" in text and "error: boom" in text
    assert obj["log"].endswith(".log") and obj["summary"]["error_lines"] == 1
    assert "line 150" not in err and len(err) < 3000          # the terminal gets a summary


def test_render_local_holds_the_lock(repo, env, tmp_path):
    lock = tmp_path / "render.lock"
    probe = ("import fcntl, os\nf = open(os.environ['SLIDEV_STAGE_SHOTS_LOCKED'], 'a')\n"
             "print('slot', os.environ['TALK_RENDER_SLOT'])\n"
             "try:\n    fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB); print('lock FREE')\n"
             "except BlockingIOError:\n    print('lock HELD')\n")
    code, obj, _ = talk(repo, "render", "--", sys.executable, "-c", probe, env=env)
    assert code == 0 and obj["backend"] == "local" and obj["lock"] == str(lock)
    lines = next((tmp_path / "state" / "logs").glob("outreach-render-*.log")).read_text().splitlines()
    assert "slot local" in lines and "lock HELD" in lines
    # inside the slot already (talk render calling talk): no second lock, no srun
    code, obj, _ = talk(repo, "render", "--dry-run", "--", "true", env={**env, "TALK_RENDER_SLOT": "local"})
    assert obj["argv"] == ["true"] and obj["lock"] is None and "already in" in obj["note"]


def test_two_renders_at_one_commit_keep_their_own_logs(repo, env, tmp_path):
    """A takes the slot and holds it until B is queued behind it; then both finish."""
    logs, go = tmp_path / "state" / "logs", tmp_path / "go"
    cmd = [sys.executable, repo / "scripts" / "talk.py", "--json", "render", "--", "sh", "-c"]

    def start(script):
        return subprocess.Popen([*cmd, script], cwd=repo, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    a = start(f"echo A start; while [ ! -e {go} ]; do sleep 0.1; done; echo A end")
    try:
        for _ in range(300):                # A is in the slot: its log says so
            if any("A start" in p.read_text() for p in logs.glob("*.log")):
                break
            time.sleep(0.1)
        b = start("echo B start; echo B end")
        queued = False
        for line in b.stderr:               # B waits for A's lock (or B ended: the loop stops at EOF)
            if "waiting for" in line:
                queued = True
                break
    finally:
        go.touch()
    a, b = json.loads(a.communicate(timeout=60)[0]), json.loads(b.communicate(timeout=60)[0])
    assert queued and a["exit"] == 0 and b["exit"] == 0
    assert a["log"] != b["log"] and sorted(str(p) for p in logs.glob("outreach-render-*.log")) == sorted([a["log"], b["log"]])
    a_text, b_text = open(a["log"]).read(), open(b["log"]).read()
    assert "A start" in a_text and "A end" in a_text and "B start" not in a_text
    assert "B start" in b_text and "A start" not in b_text
    assert a["summary"]["lines"] == 2 and b["summary"]["lines"] == 2


# ---------------------------------------------------------------- the render lock: holder, queue, --wait-max (T4)

def wait_for(pred, timeout=30.0):
    t0 = time.time()
    while time.time() - t0 < timeout:
        if pred():
            return True
        time.sleep(0.05)
    return False


def render_proc(repo, env, script, *flags):
    return subprocess.Popen([sys.executable, repo / "scripts" / "talk.py", "--json", *flags, "render", "--", "sh", "-c", script],
                            cwd=repo, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)


def test_render_lock_writes_and_clears_its_holder(repo, env, tmp_path):
    lock = tmp_path / "render.lock"
    code, obj, err = talk(repo, "render", "--", "sh", "-c", f'cat "{lock}.who"', env=env)
    assert code == 0, err
    text = next((tmp_path / "state" / "logs").glob("outreach-render-*.log")).read_text()
    who = json.loads(next(l for l in text.splitlines() if l.startswith("{")))
    assert who["verb"] == "render" and who["worktree"] == str(repo) and who["priority"] == 3
    assert isinstance(who["pid"], int) and who["started"] and who["talk"] == "outreach"
    assert not Path(f"{lock}.who").exists()                       # cleared on release


def test_a_waiter_reports_the_holder_and_gives_up_after_wait_max(repo, env, tmp_path):
    lock, go = tmp_path / "render.lock", tmp_path / "go"
    a = render_proc(repo, env, f"while [ ! -e {go} ]; do sleep 0.05; done")
    try:
        assert wait_for(lambda: Path(f"{lock}.who").exists())
        holder = json.loads(Path(f"{lock}.who").read_text())
        t0 = time.time()
        code, obj, err = talk(repo, "--wait-max", "1", "render", "--", "true", env=env)
        assert code == 75 and obj["exit"] == 75 and 0.9 < time.time() - t0 < 15
        assert f"held by pid {holder['pid']} (render, outreach, {repo})" in err and "giving up after 1 s" in err
        assert "--wait-max 1" in obj["error"] and obj["holder"]["pid"] == holder["pid"]
        assert not any(Path(f"{lock}.q").glob("*.json"))          # its ticket went with it
        log = Path(obj["log"]).read_text()                         # the wait is in the log, not only on stderr
        assert "waiting for" in log and f"held by pid {holder['pid']}" in log and "# render wait: gave up after" in log
        code, obj, err = talk(repo, "render", "--wait-max=0", "--", "true", env={**env})
        assert code == 75
        code, obj, err = talk(repo, "render", "--", "true", env={**env, "TALK_WAIT_MAX": "0.3"})
        assert code == 75
    finally:
        go.touch()
        a.communicate(timeout=60)
    code, obj, err = talk(repo, "--wait-max", "1", "render", "--", "true", env=env)
    assert code == 0, err


def test_render_tickets_run_in_priority_order(repo, env, tmp_path):
    lock, go, order = tmp_path / "render.lock", tmp_path / "go", tmp_path / "order"
    a = render_proc(repo, env, f"while [ ! -e {go} ]; do sleep 0.05; done")
    waiters = []
    try:
        assert wait_for(lambda: Path(f"{lock}.who").exists())
        q = Path(f"{lock}.q")
        for name, prio in (("rest", "3"), ("shots", "2"), ("deploy", "0")):     # queued in this order
            waiters.append(subprocess.Popen([sys.executable, repo / "scripts" / "talk.py", "--json", "render", "--priority", prio,
                                             "--", "sh", "-c", f"echo {name} >> {order}"],
                                            cwd=repo, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True))
            assert wait_for(lambda n=len(waiters): len(list(q.glob("*.json"))) == n)
        assert sorted(p.name[0] for p in q.glob("*.json")) == ["0", "2", "3"]
    finally:
        go.touch()
        a.communicate(timeout=60)
    for w in waiters:
        w.communicate(timeout=60)
    assert order.read_text().split() == ["deploy", "shots", "rest"]


def test_a_stale_ticket_of_a_dead_pid_is_cleaned(repo, env, tmp_path):
    q = Path(f"{tmp_path / 'render.lock'}.q")
    q.mkdir(parents=True)
    dead = subprocess.Popen(["true"])
    dead.wait()
    stale = q / f"0-{time.time_ns():020d}-{dead.pid}.json"
    stale.write_text("{}")
    code, obj, err = talk(repo, "--wait-max", "5", "render", "--", "true", env=env)
    assert code == 0, err
    assert not stale.exists()


def test_a_bare_flock_by_hand_still_excludes_and_is_named(repo, env, tmp_path):
    # a session that takes `flock <lock> cmd` by hand: no ticket, no holder record, the flock itself excludes
    lock, go = tmp_path / "render.lock", tmp_path / "go"
    hold = ("import fcntl, os, sys, time\nf = open(sys.argv[1], 'a')\nfcntl.flock(f, fcntl.LOCK_EX)\nprint('held', flush=True)\n"
            "while not os.path.exists(sys.argv[2]): time.sleep(0.05)\n")
    bare = subprocess.Popen([sys.executable, "-c", hold, lock, go], stdout=subprocess.PIPE, text=True)
    try:
        assert bare.stdout.readline().strip() == "held"
        code, obj, err = talk(repo, "--wait-max", "0.5", "render", "--", "true", env=env)
        assert code == 75
        assert f"held by pid {bare.pid}" in err and "no holder record: a hand-run flock?" in err
        assert obj["holder"]["bare"] is True
        # and a run of ours excludes the hand-run flock in turn
    finally:
        go.touch()
        bare.wait(timeout=30)
    probe = ("import fcntl, sys\nf = open(sys.argv[1], 'a')\n"
             "try:\n    fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB); print('FREE')\nexcept BlockingIOError:\n    print('HELD')\n")
    hold_ours = render_proc(repo, env, f"while [ ! -e {go}2 ]; do sleep 0.05; done")
    try:
        assert wait_for(lambda: Path(f"{lock}.who").exists())
        r = subprocess.run([sys.executable, "-c", probe, lock], capture_output=True, text=True)
        assert r.stdout.strip() == "HELD"
    finally:
        Path(f"{go}2").touch()
        hold_ours.communicate(timeout=60)


def test_sessions_shows_the_render_holder_and_queue(repo, env, tmp_path):
    lock, go = tmp_path / "render.lock", tmp_path / "go"
    a = render_proc(repo, env, f"while [ ! -e {go} ]; do sleep 0.05; done")
    w = None
    try:
        assert wait_for(lambda: Path(f"{lock}.who").exists())
        w = subprocess.Popen([sys.executable, repo / "scripts" / "talk.py", "--json", "render", "--priority", "1", "--", "true"],
                             cwd=repo, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        assert wait_for(lambda: any(Path(f"{lock}.q").glob("*.json")))
        only_git = tmp_path / "only-git"                     # no tmux: the owner's own tmux server is never asked
        only_git.mkdir()
        (only_git / "git").symlink_to(shutil.which("git"))
        code, obj, err = talk(repo, "sessions", env={**env, "PATH": str(only_git)})
        rl = obj["render_lock"]
        assert rl["holder"]["verb"] == "render" and [t["priority"] for t in rl["queue"]] == [1]
        assert "render lock" in err and "held by pid" in err and "priority 1" in err
    finally:
        go.touch()
        a.communicate(timeout=60)
        if w:
            w.communicate(timeout=60)


# ---------------------------------------------------------------- the stage tools get the GL settings

def test_stage_tools_get_the_gl_settings(repo, env, tmp_path):
    b = tmp_path / "bin"
    fake_bin(b, "node", 'env | grep -E "^(SLIDEV_STAGE_|TALK_RENDER_SLOT|PLAYWRIGHT)" | sort > "$NODE_ENV_OUT"\n'
                        'echo "renderer: ANGLE (fake)"\n')
    stage = tmp_path / "stage-bin"
    fake_bin(stage, "slidev-stage-record", "\n")
    site = tmp_path / "tmp" / "talk-opendata" / "site"
    site.mkdir(parents=True)
    (site / "index.html").write_text("<html></html>\n")
    cf = tmp_path / "config" / "env"
    cf.parent.mkdir()
    cf.write_text("SLIDEV_STAGE_GL=d3d12\nSLIDEV_STAGE_MESA_D3D12='/opt/mesa'\nSLIDEV_STAGE_CHROMIUM_ARGS=--from-file\n")
    e = {**path_with(b, env), "SLIDEV_STAGE_BIN": str(stage), "SLIDEV_STAGE_CHROMIUM_ARGS": "--use-angle=gl --x",
         "SLIDEV_STAGE_CHROMIUM_ENV": "MESA_D3D12_DEFAULT_ADAPTER_NAME=NVIDIA", "NODE_ENV_OUT": str(tmp_path / "node.env")}
    code, obj, _ = talk(repo, "record", "opendata", "--no-build", env=e)
    assert code == 0, obj
    seen = dict(l.split("=", 1) for l in (tmp_path / "node.env").read_text().splitlines())
    assert seen["SLIDEV_STAGE_GL"] == "d3d12" and seen["SLIDEV_STAGE_MESA_D3D12"] == "/opt/mesa"
    assert seen["SLIDEV_STAGE_CHROMIUM_ARGS"] == "--use-angle=gl --x"          # the environment wins
    assert seen["SLIDEV_STAGE_CHROMIUM_ENV"] == "MESA_D3D12_DEFAULT_ADAPTER_NAME=NVIDIA"
    assert seen["TALK_RENDER_SLOT"] == "local" and seen["SLIDEV_STAGE_SHOTS_LOCKED"] == str(tmp_path / "render.lock")
    assert obj["gl"]["SLIDEV_STAGE_GL"] == "d3d12" and obj["render"]["backend"] == "local"
    assert obj["summary"]["first"] == ["renderer: ANGLE (fake)"]


# ---------------------------------------------------------------- logs: the terminal gets a summary

def test_summarize():
    text = "\x1b[32mvite v6\x1b[0m\n" + "".join(f"chunk {i}\n" for i in range(50)) + \
        "(!) Some chunks are larger than 500 kB\n0 errors so far\nError: Cannot find module 'x'\n"
    s = talk_cli.summarize(text, ok=False, tail=3)
    assert s["lines"] == 54 and s["error_lines"] == 1 and s["warning_lines"] == 1
    assert s["first"] == ["Error: Cannot find module 'x'", "(!) Some chunks are larger than 500 kB"]
    assert s["tail"] == ["(!) Some chunks are larger than 500 kB", "0 errors so far", "Error: Cannot find module 'x'"]
    assert "tail" not in talk_cli.summarize(text, ok=True)


def installed_tree(repo):
    (repo / "node_modules").mkdir(exist_ok=True)
    (repo / "talks" / "2026_10_00_OpenData" / "node_modules").mkdir(exist_ok=True)


def test_build_output_goes_to_the_log(repo, env, tmp_path):
    installed_tree(repo)
    b = tmp_path / "bin"
    fake_bin(b, "pnpm", 'for i in $(seq 400); do echo "transforming module $i"; done\n'
                        'echo "warning: a big chunk" >&2\necho "error: [vite] could not resolve ./x.js" >&2\nexit 1\n')
    code, obj, err = talk(repo, "build", "opendata", env=path_with(b, env))
    assert code == 1 and obj["error"].startswith("build failed")
    sha = sh(["git", "rev-parse", "--short=12", "HEAD"], repo, env).stdout.strip()
    log = Path(obj["log"])
    assert re.fullmatch(rf"opendata-build-{sha}-\d{{8}}-\d{{6}}\.log", log.name)
    assert log.parent == tmp_path / "state" / "logs" and "transforming module 400" in log.read_text()
    assert obj["summary"]["error_lines"] == 1 and obj["summary"]["warning_lines"] == 1
    assert obj["summary"]["first"][0] == "error: [vite] could not resolve ./x.js"
    assert "transforming module 200" not in err and str(log) in err



def test_export_waits_for_load_in_the_render_slot(repo, env, tmp_path):
    # networkidle never comes under the stage, so slidev export timed out on every slide
    installed_tree(repo)
    b = tmp_path / "bin"
    fake_bin(b, "pnpm", 'echo "$PWD $*" > "$PNPM_ARGS_OUT"\nwhile [ "$1" != --output ]; do shift; done\n'
                        'echo "%PDF" > "$2"\necho "slot=$TALK_RENDER_SLOT"\n')
    e = {**path_with(b, env), "PNPM_ARGS_OUT": str(tmp_path / "pnpm.args")}
    code, obj, err = talk(repo, "export", "opendata", env=e)
    assert code == 0, obj
    cwd, args = (tmp_path / "pnpm.args").read_text().split(" ", 1)
    out = tmp_path / "tmp" / "talk-opendata" / "opendata.pdf"
    assert cwd == str(repo / "talks" / "2026_10_00_OpenData")
    assert args.split() == ["exec", "slidev", "export", "deck.md", "--format", "pdf", "--output", str(out),
                            "--wait-until", "load", "--wait", "4000", "--timeout", "120000"]
    assert obj["out"] == str(out) and out.exists() and str(out) in err
    assert "slot=local" in Path(obj["log"]).read_text()
    # the talk's own --wait-until and further slidev args win and pass through
    code, obj, _ = talk(repo, "export", "opendata", "--format", "png", "--out", str(tmp_path / "x"), "--",
                        "--wait-until", "domcontentloaded", "--range", "1-3", env=e)
    args = (tmp_path / "pnpm.args").read_text().split(" ", 1)[1].split()
    assert code == 0 and args[-4:] == ["--wait-until", "domcontentloaded", "--range", "1-3"] and args.count("--wait-until") == 1
    assert args[-8:-4] == ["--wait", "4000", "--timeout", "120000"]


def test_the_render_slot_line_is_what_srun_runs(repo, env, tmp_path):
    # it printed RENDER_SRUN_ARGS alone, so sessions added --ntasks=1 by hand
    b = tmp_path / "bin"
    fake_bin(b, "sbatch", "exit 0\n")
    fake_bin(b, "sinfo", "printf '(null)\\n'\n")
    fake_bin(b, "srun", 'while [ "${1#-}" != "$1" ]; do shift; done\nexec "$@"\n')
    e = path_with(b, env)
    del e["RENDER_BACKEND"]
    e["RENDER_SRUN_ARGS"] = "--partition=photon_primary --cpus-per-task=16"
    code, obj, err = talk(repo, "render", "--", "true", env=e)
    assert code == 0
    assert "render slot: srun --ntasks=1 --partition=photon_primary --cpus-per-task=16 (RENDER_SRUN_ARGS: environment)" in err
    code, obj, err = talk(repo, "config", env=e)
    assert "srun --ntasks=1 --partition=photon_primary --cpus-per-task=16" in err


LINT_FAKE = """import json, sys
findings = [{"code": "W%d" % i, "severity": "warning", "message": "warn %d" % i, "file": "deck.md", "line": i, "slide": 1}
            for i in range(40)]
findings.append({"code": "NO-SRC", "severity": "error", "message": "a number with no source", "file": "deck.md",
                 "line": 99, "slide": 7})
print("\\n".join("human report line %d" % i for i in range(120)), file=sys.stderr)
print(json.dumps({"ok": False, "errors": 1, "warnings": 40, "counts": {"NO-SRC": 1, "W": 40}, "findings": findings}))
sys.exit(1)
"""


def test_lint_prints_counts_and_the_first_findings(repo, env, tmp_path):
    (repo / "scripts" / "talk_lint.py").write_text(LINT_FAKE)
    r = subprocess.run([sys.executable, repo / "scripts" / "talk.py", "lint", "opendata"], cwd=repo, env=env,
                       capture_output=True, text=True)
    assert r.returncode == 1
    out = r.stdout.splitlines()
    assert out[0].startswith("deck.md:99 slide 7 E NO-SRC")              # errors first
    assert len(out) == 17 and "1 error(s), 40 warning(s)" in out[-2] and "26 more" in out[-1]
    assert "human report line" not in r.stdout + r.stderr
    code, obj, _ = talk(repo, "lint", "opendata", env=env)
    assert code == 1 and len(obj["findings"]) == 41 and obj["log"].endswith(".log")   # the delegate's object, + log
    assert "human report line 119" in open(obj["log"]).read()


# ---------------------------------------------------------------- deploy runs ready once

COUNTING_LINT = """import json, os, sys
open(os.environ["LINT_COUNT"], "a").write("x")
print(json.dumps({"ok": True, "errors": 0, "warnings": 0, "counts": {}, "findings": []}))
"""


@pytest.fixture
def counted(od_worktree, env, tmp_path):
    (od_worktree / "scripts" / "talk_lint.py").write_text(COUNTING_LINT)
    sh(["git", "add", "scripts/talk_lint.py"], od_worktree, env)
    commit_change(od_worktree, env)
    count = tmp_path / "lint.count"
    return {**env, "LINT_COUNT": str(count)}, (lambda: len(count.read_text()) if count.exists() else 0)


SKIPS = ["--skip", "check", "--skip", "shots", "--skip", "pages"]
READY_SKIPS = ["--ready-skip", "check", "--ready-skip", "shots", "--ready-skip", "pages"]


def test_deploy_reuses_the_ready_that_passed_this_commit(od_worktree, counted):
    env, runs = counted
    code, obj, err = talk(od_worktree, "ready", "opendata", *SKIPS, cwd=od_worktree, env=env)
    assert code == 0 and runs() == 1, err
    stamp = json.loads(open(obj["stamp"]).read())
    assert stamp["ok"] is True and stamp["skip"] == ["check", "pages", "shots"]
    code, obj, err = talk(od_worktree, "deploy", "opendata", "--dry-run", *READY_SKIPS, cwd=od_worktree, env=env)
    assert code == 0 and runs() == 1, err                 # not run a second time
    assert obj["ready"]["reused"] is True and obj["would_push"] == stamp["sha"]
    code, obj, _ = talk(od_worktree, "deploy", "opendata", "--dry-run", *READY_SKIPS, "--rerun-ready",
                        cwd=od_worktree, env=env)
    assert code == 0 and runs() == 2
    code, obj, _ = talk(od_worktree, "status", "--no-fetch", cwd=od_worktree, env=env)
    assert obj["deploys"] == [] and [r["sha"] for r in obj["ready"]] == [stamp["sha"]]


def test_deploy_runs_ready_once_without_a_stamp(od_worktree, counted):
    env, runs = counted
    code, obj, err = talk(od_worktree, "deploy", "opendata", "--dry-run", *READY_SKIPS, cwd=od_worktree, env=env)
    assert code == 0 and runs() == 1, err
    assert obj["ready"]["ready"] is True and "reused" not in obj["ready"]


RESTORING_LINT = """import json, os, subprocess, sys
open(os.environ["LINT_COUNT"], "a").write("x")
subprocess.run(["git", "checkout", "--", "deck.md"], cwd=sys.argv[1], check=True)      # the edit is gone
print(json.dumps({"ok": True, "errors": 0, "warnings": 0, "counts": {}, "findings": []}))
"""


def test_ready_does_not_stamp_edits_dropped_while_it_ran(od_worktree, counted):
    env, runs = counted
    (od_worktree / "scripts" / "talk_lint.py").write_text(RESTORING_LINT)
    sh(["git", "commit", "-q", "-am", "a lint that restores deck.md"], od_worktree, env)
    deck = od_worktree / "talks" / "2026_10_00_OpenData" / "deck.md"
    deck.write_text(deck.read_text() + "uncommitted, checked, then dropped\n")
    code, obj, err = talk(od_worktree, "ready", "opendata", *SKIPS, cwd=od_worktree, env=env)
    assert code == 0 and obj["ready"] is True and runs() == 1, err
    assert "stamp" not in obj and obj["not_stamped"] == "uncommitted changes when ready started"
    assert "not stamped" in err and not list((od_worktree.parent.parent.parent / ".git" / "talk-status").glob("*"))
    assert sh(["git", "status", "--porcelain"], od_worktree, env).stdout == ""      # clean now, at the same HEAD
    code, obj, err = talk(od_worktree, "deploy", "opendata", "--dry-run", *READY_SKIPS, cwd=od_worktree, env=env)
    assert code == 0 and runs() == 2 and "reused" not in obj["ready"], err        # so deploy runs ready itself
    code, obj, _ = talk(od_worktree, "ready", "opendata", *SKIPS, cwd=od_worktree, env=env)
    assert code == 0 and obj["stamp"]                                               # clean at both ends: stamped


def test_deploy_does_not_trust_a_weaker_or_older_stamp(od_worktree, counted):
    env, runs = counted
    talk(od_worktree, "ready", "opendata", *SKIPS, "--skip", "preflight", cwd=od_worktree, env=env)
    assert runs() == 1
    talk(od_worktree, "deploy", "opendata", "--dry-run", *READY_SKIPS, cwd=od_worktree, env=env)
    assert runs() == 2                                     # the stamp skipped more than deploy does
    commit_change(od_worktree, env, "# again\n")
    talk(od_worktree, "deploy", "opendata", "--dry-run", *READY_SKIPS, cwd=od_worktree, env=env)
    assert runs() == 3                                     # a new commit is checked again


# ---------------------------------------------------------------- pin: one talk, both addons

def test_pin_moves_both_addon_pins_of_one_talk(repo, od_worktree, env):
    code, obj, _ = talk(od_worktree, "pin", "v0.6.0", "--no-install", cwd=od_worktree, env=env)
    assert code == 0 and obj["talk"] == "2026_10_00_OpenData"
    pkg = json.loads((od_worktree / "talks" / "2026_10_00_OpenData" / "package.json").read_text())["devDependencies"]
    assert pkg["slidev-addon-videos"].endswith("#v0.6.0")
    assert pkg["slidev-addon-stage"].endswith("#v0.6.0&path:/packages/stage")
    assert "v0.4.0" in (od_worktree / "env.yaml").read_text()           # the CLI pin is bump-toolkit's
    assert {c["what"] for c in obj["changes"]} == {"slidev-addon-videos", "slidev-addon-stage"}
    code, obj, _ = talk(od_worktree, "pin", "opendata", "640eaa5", cwd=od_worktree, env=env)
    assert code == 2 and "bare commit" in obj["error"]
    code, obj, _ = talk(repo, "pin", "opendata", "v0.6.0", env=env)
    assert code == 2 and "never the main checkout" in obj["error"]


def test_pin_runs_only_in_the_talks_own_worktree(repo, od_worktree, env):
    inno = repo / "talks" / "2026_10_00_Innoday" / "package.json"
    before = inno.read_bytes()
    other = other_worktree(repo, env, "other", "feat/other", {"README.md": "no talk here\n"})
    code, obj, _ = talk(other, "pin", "opendata", "v0.6.0", "--dry-run", cwd=other, env=env)
    assert code == 2 and "(other, feat/other) is not 2026_10_00_OpenData's own: it changes no talk" in obj["error"]
    assert "pnpm talk open opendata" in obj["error"] and obj["candidates"] == [str(od_worktree)]
    code, obj, _ = talk(od_worktree, "pin", "innoday", "v0.6.0", "--dry-run", cwd=od_worktree, env=env)
    assert code == 2 and "is 2026_10_00_OpenData's, not 2026_10_00_Innoday's" in obj["error"]
    assert "pnpm talk open innoday" in obj["error"]
    assert inno.read_bytes() == before
    assert (od_worktree / "talks" / "2026_10_00_Innoday" / "package.json").read_bytes() == before


# a pnpm-lock.yaml block of the stage tarball without its subpath, as pnpm 10.33 rewrote it (e3a23df)
LOCK_NO_SUBPATH = """lockfileVersion: '9.0'

packages:

  slidev-addon-stage@https://codeload.github.com/MindaugasSarpis/slidev-videos/tar.gz/8ecddb80f92b287a2d9b9496d91858168e913180#path:/packages/stage:
    resolution: {integrity: sha512-x, tarball: https://codeload.github.com/MindaugasSarpis/slidev-videos/tar.gz/8ecddb80f92b287a2d9b9496d91858168e913180}
    version: 0.6.0
"""


def pnpm_dropping_subpaths(tmp_path, frozen_exit=0):
    """A pnpm whose plain install writes the lockfile pnpm 10.33 wrote (the stage tarball without its
    path), and whose --frozen-lockfile install exits frozen_exit; both log their args."""
    b = tmp_path / "bin"
    (tmp_path / "lock.yaml").write_text(LOCK_NO_SUBPATH)
    fake_bin(b, "pnpm", f'echo "$*" >> "{tmp_path / "pnpm.log"}"\n'
                        f'case "$*" in *--frozen-lockfile*) exit {frozen_exit};; esac\n'
                        f'cp "{tmp_path / "lock.yaml"}" pnpm-lock.yaml\n')
    return b


def test_pin_reports_restored_keys_and_runs_frozen_lockfile(od_worktree, env, tmp_path):
    b = pnpm_dropping_subpaths(tmp_path)
    code, obj, err = talk(od_worktree, "pin", "v0.6.0", cwd=od_worktree, env=path_with(b, env))
    assert code == 0, err
    assert obj["installed"] is True and obj["restored"] == 1 and obj["lockfile"]["ok"] is True
    assert "path: /packages/stage, tarball:" in (od_worktree / "pnpm-lock.yaml").read_text()
    assert [l.split()[:2] for l in (tmp_path / "pnpm.log").read_text().splitlines()] == [["install", "--config.confirm-modules-purge=false"],
                                                                                    ["install", "--frozen-lockfile"]]
    assert "restored 1 `path:` key(s)" in err


def test_pin_fails_when_the_repaired_lockfile_does_not_install_frozen(od_worktree, env, tmp_path):
    b = pnpm_dropping_subpaths(tmp_path, frozen_exit=1)
    code, obj, err = talk(od_worktree, "pin", "v0.6.0", cwd=od_worktree, env=path_with(b, env))
    assert code == 1 and obj["installed"] is True and obj["lockfile"]["ok"] is False
    assert "repair failed" in obj["error"] and "commit nothing" in obj["error"]
    assert (od_worktree / "pnpm-lock.yaml").read_text() == LOCK_NO_SUBPATH        # put back as the install left it


def test_check_reads_the_lockfile_first(repo, env, tmp_path):
    installed_tree(repo)
    (repo / "pnpm-lock.yaml").write_text(LOCK_NO_SUBPATH)
    b = tmp_path / "bin"
    fake_bin(b, "pnpm", "exit 0\n")
    fake_bin(b, "slidev-videos", "exit 0\n")
    code, obj, err = talk(repo, "check", "opendata", env=path_with(b, env))
    assert code == 1
    first = obj["steps"][0]
    assert first["name"] == "lockfile" and first["ok"] is False
    assert first["problems"][0]["package"].endswith("#path:/packages/stage")
    assert "path: /packages/stage" in err


# ---------------------------------------------------------------- session and sessions, with a fake tmux

FAKE_TMUX = """import json, os, sys
a = sys.argv[1:]
with open(os.environ["TMUX_LOG"], "a") as f:
    f.write(json.dumps({"argv": a, "INIT_CWD": os.environ.get("INIT_CWD"),
                        "npm": {k: v for k, v in os.environ.items() if k.startswith(("npm_", "PNPM_SCRIPT"))}}) + "\\n")
if a[0] == "list-windows":
    w = os.environ.get("TMUX_WINDOWS")
    if not w or not os.path.exists(w):
        print("can't find session: talks", file=sys.stderr)
        sys.exit(1)
    print(open(w).read(), end="")
"""


@pytest.fixture
def tmux(env, tmp_path):
    b = tmp_path / "bin"
    fake_bin(b, "tmux", f'exec {sys.executable} {tmp_path / "fake_tmux.py"} "$@"\n')
    (tmp_path / "fake_tmux.py").write_text(FAKE_TMUX)
    log = tmp_path / "tmux.log"
    # what `pnpm -s talk session` runs with: pnpm's script variables, one npm setting of the
    # owner's own, and the settings file bootstrap wrote with the store it chose
    pnpm_vars = {"INIT_CWD": "/somewhere", "PNPM_SCRIPT_SRC_DIR": "/somewhere", "npm_lifecycle_event": "talk",
                 "npm_package_name": "outreach-talks", "npm_execpath": "/env/pnpm.cjs", "npm_command": "run-script",
                 "npm_config_user_agent": "pnpm/10.33.2", "npm_config_reporter": "silent",
                 "npm_config_frozen_lockfile": "", "npm_config_cache": "/big/npm-cache"}
    e = {**path_with(b, env), "TMUX_LOG": str(log), "TMUX_WINDOWS": str(tmp_path / "windows"),
         "SLIDEV_VIDEOS_DIR": str(tmp_path / "slidev-videos"), **pnpm_vars}
    (tmp_path / "config").mkdir(exist_ok=True)
    (tmp_path / "config" / "env").write_text("npm_config_store_dir='/big/disk/pnpm-store'\n"
                                             "PLAYWRIGHT_BROWSERS_PATH='/big/disk/pw'\n")
    (tmp_path / "slidev-videos").mkdir()

    def calls():
        return [json.loads(l) for l in log.read_text().splitlines()] if log.exists() else []
    return e, calls, tmp_path / "windows"


def test_session_for_a_talk_starts_the_tmux_session(repo, tmux):
    env, calls, _ = tmux
    # pnpm's PATH for a script: the package's node_modules/.bin and its node-gyp-bin first
    env = {**env, "INIT_CWD": str(repo), "PATH": f"/env/lib/node_modules/pnpm/dist/node-gyp-bin:{repo}/node_modules/.bin:{env['PATH']}"}
    code, obj, err = talk(repo, "session", "opendata", "--no-install", env=env)
    assert code == 0, err
    wt = repo / ".claude" / "worktrees" / "opendata"
    assert obj["created"] == "session" and obj["window"] == "opendata" and obj["dir"] == str(wt)
    assert obj["command"] == ["claude", "--name", "Talk: OpenData", "--remote-control", "Talk: OpenData"]
    new = calls()[-1]
    a = new["argv"]
    assert a[:7] == ["new-session", "-d", "-s", "talks", "-n", "opendata", "-c"] and a[7] == str(wt)
    assert a[8] == "-e" and a[9].startswith("PATH=") and "node-gyp-bin" not in a[9] and "node_modules" not in a[9]
    assert a[-1] == "claude --name 'Talk: OpenData' --remote-control 'Talk: OpenData'"
    # pnpm's script variables stay out of tmux; the owner's npm setting and the settings file's stay,
    # and the file's go to the window itself too, for a tmux server started from another shell
    assert new["INIT_CWD"] is None
    assert new["npm"] == {"npm_config_cache": "/big/npm-cache", "npm_config_store_dir": "/big/disk/pnpm-store"}
    assert a[10:-1] == ["-e", "PLAYWRIGHT_BROWSERS_PATH=/big/disk/pw", "-e", "npm_config_store_dir=/big/disk/pnpm-store"]
    assert obj["attach"] == "tmux attach -t talks:opendata" and wt.is_dir()


def test_session_tools_and_scheduler_add_windows(repo, tmux, tmp_path):
    env, calls, windows = tmux
    windows.write_text("0\topendata\t/x\tclaude\t1\n")
    code, obj, _ = talk(repo, "session", "tools", env=env)
    assert code == 0 and obj["created"] == "window"
    a = calls()[-1]["argv"]
    assert a[:6] == ["new-window", "-d", "-t", "=talks:", "-n", "tools"] and a[7] == str(tmp_path / "slidev-videos")
    assert a[-1] == "claude --name Tools --remote-control Tools"
    code, obj, _ = talk(repo, "session", "scheduler", env=env)
    a = calls()[-1]["argv"]
    assert a[5] == "scheduler" and a[7] == str(repo)
    assert a[-1] == f"claude --name Scheduler --remote-control Scheduler --add-dir {tmp_path / 'slidev-videos'}"


def test_session_already_open_prints_the_attach_command(repo, tmux):
    env, calls, windows = tmux
    windows.write_text("0\tscheduler\t/x\tclaude\t1\n1\ttools\t/y\tclaude\t0\n")
    r = subprocess.run([sys.executable, repo / "scripts" / "talk.py", "session", "tools"], cwd=repo, env=env,
                       capture_output=True, text=True)
    assert r.returncode == 0 and r.stdout.strip() == "tmux attach -t talks:tools"
    assert [c["argv"][0] for c in calls()] == ["list-windows"]          # nothing started
    code, obj, _ = talk(repo, "session", "tools", env={**env, "TMUX": "/tmp/tmux-1/default,1,0"})
    assert obj["existing"] is True and obj["attach"] == "tmux switch-client -t talks:tools"


def test_sessions_lists_windows_with_their_status_lines(repo, tmux, tmp_path):
    env, _, windows = tmux
    windows.write_text("0\tscheduler\t/x\tclaude\t1\n1\topendata\t/y\tclaude\t0\n")
    (tmp_path / "state").mkdir(exist_ok=True)
    (tmp_path / "state" / "status.md").write_text(
        "# status\n"
        "opendata | talk/opendata | 640eaa5 | review round 2 | - | pnpm talk ready opendata\n"
        "innoday | talk/innoday | v0.5.0 | parked | owner: the date | pnpm talk session innoday\n")
    code, obj, err = talk(repo, "sessions", env=env)
    assert code == 0 and obj["running"] is True
    rows = {w["name"]: w for w in obj["windows"]}
    assert rows["opendata"]["status"]["doing"] == "review round 2" and rows["scheduler"]["status"] is None
    assert [s["name"] for s in obj["status_only"]] == ["innoday"]
    windows.unlink()
    code, obj, err = talk(repo, "sessions", env=env)
    assert code == 0 and obj["running"] is False and 'no tmux session "talks"' in err


# ---------------------------------------------------------------- scripts/bootstrap.sh: what it detects and writes

BOOT = ROOT / "scripts" / "bootstrap.sh"


@pytest.fixture
def boot(tmp_path):
    """Run bootstrap.sh against tmp: its own HOME, settings file, prefix and repos root; no /dev/dxg, no X."""
    (tmp_path / "root" / "slidev-videos" / ".git").mkdir(parents=True)
    conf = tmp_path / "home" / ".config" / "outreach_talks" / "env"

    def run(*args, bins=(), extra=None, dry=True):
        b = tmp_path / "bin"
        b.mkdir(exist_ok=True)
        for name, body in bins:
            fake_bin(b, name, body)
        env = {"HOME": str(tmp_path / "home"), "PATH": f"{b}:{system_bin()}", "OUTREACH_ROOT": str(tmp_path / "root"),
               "BOOTSTRAP_DXG": str(tmp_path / "no-dxg"), "BOOTSTRAP_X0": str(tmp_path / "no-x0"), **(extra or {})}
        r = subprocess.run(["bash", BOOT, *(["--dry-run"] if dry else []), "--no-env", "--no-install",
                            "--prefix", tmp_path / "mm", "--config", conf, *args], env=env, capture_output=True, text=True)
        written = dict(re.findall(r"^     \| (\w+)='(.*)'$", r.stdout, re.M))
        return r, written
    return run, conf


SBATCH = ("sbatch", "exit 0\n")
NVIDIA_SMI = ("nvidia-smi", "echo 'GPU 0: NVIDIA (fake)'\n")


@pytest.mark.parametrize("bins, want", [
    ([SBATCH, ("sinfo", "printf 'gpu:a100:4\\n(null)\\n'\n")],
     {"RENDER_BACKEND": "slurm", "RENDER_GPUS": "1", "SLIDEV_STAGE_GL": "auto"}),
    ([SBATCH, ("sinfo", "echo '(null)'\n")], {"RENDER_BACKEND": "slurm", "RENDER_GPUS": "0"}),
    ([("condor_submit", "exit 0\n"), ("condor_status", "printf '0\\n2\\n'\n")],
     {"RENDER_BACKEND": "condor", "RENDER_GPUS": "1", "SLIDEV_STAGE_GL": "auto"}),
    ([NVIDIA_SMI], {"RENDER_BACKEND": "local", "SLIDEV_STAGE_GL": "gpu-nvidia"}),
    ([], {"RENDER_BACKEND": "local", "SLIDEV_STAGE_GL": "auto"}),        # no GPU, no X display
])
def test_bootstrap_detects_the_render_backend(boot, bins, want):
    run, conf = boot
    r, written = run(bins=bins)
    assert r.returncode == 0, r.stdout + r.stderr
    assert {k: written.get(k) for k in want} == want
    assert "RENDER_GPUS" in written or want["RENDER_BACKEND"] == "local"
    assert "dry run: nothing was changed" in r.stdout and not conf.exists()


def test_bootstrap_on_wsl_takes_d3d12_only_with_the_mesa_prefix(boot, tmp_path):
    run, _ = boot
    (tmp_path / "dxg").touch()
    (tmp_path / "x0").touch()
    wsl = {"BOOTSTRAP_DXG": str(tmp_path / "dxg"), "BOOTSTRAP_X0": str(tmp_path / "x0")}
    r, written = run(bins=[NVIDIA_SMI], extra=wsl)
    assert written["SLIDEV_STAGE_GL"] == "llvmpipe" and "--mesa-d3d12" in r.stdout
    mesa = tmp_path / "mesa"
    (mesa / "root" / "usr" / "lib64" / "dri").mkdir(parents=True)
    (mesa / "root" / "usr" / "lib64" / "dri" / "d3d12_dri.so").touch()
    r, written = run(bins=[NVIDIA_SMI], extra={**wsl, "SLIDEV_STAGE_MESA_D3D12": str(mesa)})
    assert written["SLIDEV_STAGE_GL"] == "d3d12" and written["SLIDEV_STAGE_MESA_D3D12"] == str(mesa)
    assert written["SLIDEV_STAGE_CHROMIUM_ENV"] == "MESA_D3D12_DEFAULT_ADAPTER_NAME=NVIDIA"


def test_bootstrap_writes_once_and_keeps_the_owners_values(boot, tmp_path):
    run, conf = boot
    r, _ = run(dry=False)
    assert r.returncode == 0, r.stdout + r.stderr
    first = conf.read_text()
    assert f"OUTREACH_ROOT='{tmp_path / 'root'}'" in first and "RENDER_BACKEND='local'" in first
    assert (tmp_path / "home" / ".local" / "state" / "outreach_talks" / "logs").is_dir()
    assert not (tmp_path / "home" / ".claude").exists()                    # never settings or hooks
    assert "permissions" in r.stdout and "pnpm talk session scheduler" in r.stdout
    r, _ = run(dry=False)
    assert "unchanged" in r.stdout and conf.read_text() == first           # idempotent
    conf.write_text(first.replace("SLIDEV_STAGE_GL='auto'", "SLIDEV_STAGE_GL='swiftshader'") + "MY_OWN=1\n")
    r, _ = run(dry=False, bins=[NVIDIA_SMI])
    text = conf.read_text()
    assert "SLIDEV_STAGE_GL='swiftshader'" in text and "MY_OWN=1" in text and "--redetect" in r.stdout
    r, _ = run("--redetect", dry=False, bins=[NVIDIA_SMI])
    assert "SLIDEV_STAGE_GL='gpu-nvidia'" in conf.read_text()
    c = talk_cli.resolve_config({"HOME": str(tmp_path / "home"), "PATH": ""}, tmp_path / "root" / "outreach_talks")
    assert c["OUTREACH_ROOT"] == str(tmp_path / "root") and c.file["SLIDEV_STAGE_GL"] == "gpu-nvidia"


FAKE_PNPM = """echo "$* store=${npm_config_store_dir:-unset}" >> "$PNPM_LOG"
case "$1 $2" in
  "config get") cat "$PNPM_GLOBAL" 2>/dev/null || echo undefined ;;
  "config set") echo "$4" > "$PNPM_GLOBAL" ;;
esac
"""


def test_bootstrap_gives_plain_pnpm_the_store(boot, tmp_path):
    run, conf = boot
    envbin = tmp_path / "envbin"
    fake_bin(envbin, "pnpm", FAKE_PNPM)
    log, glob = tmp_path / "pnpm.log", tmp_path / "pnpm-global"
    extra = {"OUTREACH_ENV_BIN": str(envbin), "npm_config_store_dir": "/big/disk/pnpm-store",
             "PNPM_LOG": str(log), "PNPM_GLOBAL": str(glob)}
    r, written = run(extra=extra)
    assert written["npm_config_store_dir"] == "/big/disk/pnpm-store"
    assert "would run: env -u npm_config_store_dir" in r.stdout and "set store-dir /big/disk/pnpm-store --location=global" in r.stdout
    assert not glob.exists()                                                # a dry run sets nothing
    r, _ = run(dry=False, extra=extra)
    assert r.returncode == 0, r.stdout + r.stderr
    assert glob.read_text() == "/big/disk/pnpm-store\n"
    assert "config set store-dir /big/disk/pnpm-store --location=global store=unset" in log.read_text().splitlines()
    r, _ = run(dry=False, extra=extra)
    assert "pnpm's global store-dir: /big/disk/pnpm-store" in r.stdout
    assert sum("config set" in l for l in log.read_text().splitlines()) == 1     # once
    glob.write_text("/elsewhere\n")
    r, _ = run(dry=False, extra=extra)
    assert "is /elsewhere, not /big/disk/pnpm-store" in r.stdout and glob.read_text() == "/elsewhere\n"


@pytest.mark.parametrize("raw, want", [
    ("stage:\n  options: { grain: 0 }", True),
    ("stage:\n  options: { grain: 0.0, bloom: 1 }", True),
    ("stage:\n  options:\n    grain: 0", True),
    ("stage:\n  options: { nebula: 0.12, grain: 0.012, aberration: 0 }", False),   # Innoday: a projector deck
    ("stage:\n  look: broadcast", True),
    ("broadcast: true", True),
    ("stage:\n  palette: { base: blue }", False),
])
def test_broadcast_reads_the_headmatter_not_the_text(raw, want, monkeypatch):
    assert talk_cli.is_broadcast(raw) is want
    # without talk_deck.py (an older branch) the text fallback agrees
    monkeypatch.setitem(sys.modules, "talk_deck", None)
    assert talk_cli.is_broadcast(raw) is want


@pytest.mark.parametrize("jobs, want", [
    ({"build": "success", "deploy": "success"}, "success"),                      # one build job (main's workflow before the split)
    ({"plan": "success", "build 2026_10_00_Innoday": "success", "build 2026_10_00_OpenData": "failure",
      "assemble": "success", "deploy": "success"}, "success"),                   # one job per talk
    ({"plan": "success", "build 2026_10_00_Innoday": "failure", "deploy": "success"}, "failure"),
    ({"plan": "success", "deploy": "success"}, None),                            # the talk was not built in this run
])
def test_deploy_finds_the_talks_build_job_in_either_workflow(jobs, want):
    # Innoday's deploy (run 37815139786: build success, deploy success) was reported
    # "build: None ... (not deployed)" because only `build <talk>` was looked for
    assert talk_cli.talk_build_job(jobs, "2026_10_00_Innoday") == want


LOCK = """lockfileVersion: '9.0'

importers:

  .:
    devDependencies:
      pyright:
        specifier: ^1.1.0
        version: 1.1.0

  talks/2026_10_00_Innoday:
    dependencies:
      '@slidev/cli':
        specifier: ^52.14.2
        version: 52.14.2
    devDependencies:
      slidev-addon-videos:
        specifier: github:MindaugasSarpis/slidev-videos#v0.5.1
        version: https://codeload.github.com/x

packages:

  '@slidev/cli@52.14.2':
    resolution: {integrity: sha512-x}
"""


def test_lock_specifiers_reads_one_importer():
    assert talk_cli.lock_specifiers(LOCK, "talks/2026_10_00_Innoday") == {
        "@slidev/cli": "^52.14.2", "slidev-addon-videos": "github:MindaugasSarpis/slidev-videos#v0.5.1"}
    assert talk_cli.lock_specifiers(LOCK, "talks/nope") == {}


def test_lock_drift_names_pins_the_lockfile_does_not_record(tmp_path):
    (tmp_path / "talks/2026_10_00_Innoday").mkdir(parents=True)
    (tmp_path / "pnpm-lock.yaml").write_text(LOCK)
    pkg = tmp_path / "talks/2026_10_00_Innoday/package.json"
    pkg.write_text(json.dumps({"dependencies": {"@slidev/cli": "^52.14.2"},
                               "devDependencies": {"slidev-addon-videos": "github:MindaugasSarpis/slidev-videos#v0.5.1"}}))
    assert talk_cli.lock_drift(tmp_path, "2026_10_00_Innoday") == []
    pkg.write_text(json.dumps({"dependencies": {"@slidev/cli": "^52.14.2"},
                               "devDependencies": {"slidev-addon-videos": "github:MindaugasSarpis/slidev-videos#v0.5.2"}}))
    assert talk_cli.lock_drift(tmp_path, "2026_10_00_Innoday") == [
        "slidev-addon-videos: package.json github:MindaugasSarpis/slidev-videos#v0.5.2, lockfile github:MindaugasSarpis/slidev-videos#v0.5.1"]


def test_the_lockfile_is_never_merged_as_text(tmp_path):
    # main and a talk branch both change pnpm-lock.yaml; merging main takes main's
    env = {**os.environ, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1",
           "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t"}
    g = lambda *a: subprocess.run(["git", "-C", str(tmp_path), *a], env=env, capture_output=True, text=True, check=True)
    g("init", "-q", "-b", "main")
    (tmp_path / "scripts").mkdir()
    (tmp_path / "scripts/lockfile-merge.sh").write_text((ROOT / "scripts/lockfile-merge.sh").read_text())
    (tmp_path / ".gitattributes").write_text((ROOT / ".gitattributes").read_text())
    (tmp_path / "pnpm-lock.yaml").write_text("a: 1\nb: 1\nc: 1\n")
    g("add", "."); g("commit", "-q", "-m", "base")
    g("checkout", "-q", "-b", "talk")
    (tmp_path / "pnpm-lock.yaml").write_text("a: 1\nb: 1\nc: talk\n")
    g("commit", "-qam", "talk pins")
    g("checkout", "-q", "main")
    (tmp_path / "pnpm-lock.yaml").write_text("a: main\nb: 1\nc: 1\n")
    g("commit", "-qam", "main moves")
    g("update-ref", "refs/remotes/origin/main", "main")
    talk_cli.ensure_lock_driver(tmp_path)
    assert g("config", "--get", "merge.pnpm-lock.driver").stdout.strip() == talk_cli.LOCK_DRIVER[1]
    g("checkout", "-q", "talk")
    g("merge", "-q", "--no-edit", "main")
    # a text merge would have given "a: main / c: talk"; the driver takes main's whole
    assert (tmp_path / "pnpm-lock.yaml").read_text() == "a: main\nb: 1\nc: 1\n"


def test_a_merge_that_moves_the_lockfile_reinstalls(tmp_path):
    # the driver takes main's lockfile; the post-merge hook talk.py installs runs pnpm install
    env = {**os.environ, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1",
           "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t"}
    repo, bin_ = tmp_path / "repo", tmp_path / "bin"
    repo.mkdir(); bin_.mkdir()
    # a pnpm that records its run and writes the branch's pins into the lockfile, as a real install would
    (bin_ / "pnpm").write_text('#!/bin/sh\necho "$@" >> "$PNPM_LOG"\nprintf "a: main\\nb: 1\\nc: talk\\n" > pnpm-lock.yaml\n')
    (bin_ / "pnpm").chmod(0o755)
    env = {**env, "PATH": f"{bin_}:{env['PATH']}", "PNPM_LOG": str(tmp_path / "pnpm.log")}
    g = lambda *a: subprocess.run(["git", "-C", str(repo), *a], env=env, capture_output=True, text=True, check=True)
    g("init", "-q", "-b", "main")
    (repo / "scripts").mkdir()
    for f in ("lockfile-merge.sh", "post-merge.sh"):
        (repo / "scripts" / f).write_text((ROOT / "scripts" / f).read_text())
    (repo / ".gitattributes").write_text((ROOT / ".gitattributes").read_text())
    (repo / "pnpm-lock.yaml").write_text("a: 1\nb: 1\nc: 1\n")
    (repo / "deck.md").write_text("x\n")
    g("add", "."); g("commit", "-q", "-m", "base")
    g("checkout", "-q", "-b", "talk")
    (repo / "pnpm-lock.yaml").write_text("a: 1\nb: 1\nc: talk\n")
    g("commit", "-qam", "talk pins")
    g("checkout", "-q", "main")
    (repo / "pnpm-lock.yaml").write_text("a: main\nb: 1\nc: 1\n")
    g("commit", "-qam", "main moves")
    g("update-ref", "refs/remotes/origin/main", "main")
    talk_cli.ensure_lock_driver(repo)
    hook = repo / ".git" / "hooks" / "post-merge"
    assert talk_cli.HOOK_MARK in hook.read_text() and os.access(hook, os.X_OK)
    assert (repo / ".git" / "hooks" / "post-rewrite").read_text() == talk_cli.HOOK_BODY
    g("checkout", "-q", "talk")
    out = g("merge", "-q", "--no-edit", "main")
    assert (tmp_path / "pnpm.log").read_text().strip() == "install"
    assert "commit it" in out.stderr
    assert (repo / "pnpm-lock.yaml").read_text() == "a: main\nb: 1\nc: talk\n"     # reinstalled, left to commit
    # a merge that touches neither the lockfile nor a package.json does not reinstall
    g("commit", "-qam", "reinstalled")
    g("checkout", "-q", "main"); (repo / "deck.md").write_text("y\n"); g("commit", "-qam", "deck")
    g("checkout", "-q", "talk"); g("merge", "-q", "--no-edit", "main")
    assert (tmp_path / "pnpm.log").read_text().strip() == "install"


def test_the_post_merge_hook_restores_the_subpaths_after_its_install(tmp_path):
    # the hook's plain pnpm install drops the stage tarball's path; talk.py lock --fix puts it back
    env = {**os.environ, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1", "TALK_TMP": str(tmp_path / "tmp"),
           "OUTREACH_STATE": str(tmp_path / "state"), "OUTREACH_CONFIG": str(tmp_path / "cfg" / "env"),
           "OUTREACH_ENV_BIN": str(tmp_path / "no-env"),
           "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t"}
    repo = tmp_path / "repo"
    repo.mkdir()
    b = pnpm_dropping_subpaths(tmp_path)
    env["PATH"] = f"{b}:{env['PATH']}"
    g = lambda *a: subprocess.run(["git", "-C", str(repo), *a], env=env, capture_output=True, text=True, check=True)
    g("init", "-q", "-b", "main")
    (repo / "scripts").mkdir()
    for f in ("lockfile-merge.sh", "post-merge.sh", "talk.py", "new_talk.py"):
        shutil.copy(ROOT / "scripts" / f, repo / "scripts" / f)
    (repo / ".gitattributes").write_text((ROOT / ".gitattributes").read_text())
    good = LOCK_NO_SUBPATH.replace("{integrity: sha512-x, tarball:", "{integrity: sha512-x, path: /packages/stage, tarball:")
    (repo / "pnpm-lock.yaml").write_text(good)
    g("add", "."); g("commit", "-q", "-m", "base")
    g("checkout", "-q", "-b", "talk"); (repo / "a.txt").write_text("talk\n"); g("add", "."); g("commit", "-qm", "talk")
    g("checkout", "-q", "main"); (repo / "package.json").write_text("{}\n"); g("add", "."); g("commit", "-qm", "main")
    g("update-ref", "refs/remotes/origin/main", "main")
    talk_cli.ensure_lock_driver(repo)
    g("checkout", "-q", "talk")
    out = g("merge", "-q", "--no-edit", "main")
    assert (repo / "pnpm-lock.yaml").read_text() == good, out.stderr
    calls = [l.split()[:2] for l in (tmp_path / "pnpm.log").read_text().splitlines()]
    assert calls[0] == ["install"] and calls[-1] == ["install", "--frozen-lockfile"]


def test_someone_elses_hook_is_left_alone(tmp_path):
    env = {**os.environ, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"}
    subprocess.run(["git", "init", "-q", str(tmp_path)], env=env, check=True)
    (tmp_path / "scripts").mkdir()
    (tmp_path / "scripts" / "post-merge.sh").write_text("exit 0\n")
    mine = tmp_path / ".git" / "hooks" / "post-merge"
    mine.write_text("#!/bin/sh\necho mine\n")
    talk_cli.ensure_lock_driver(tmp_path)
    assert mine.read_text() == "#!/bin/sh\necho mine\n"
    assert talk_cli.HOOK_MARK in (tmp_path / ".git" / "hooks" / "post-rewrite").read_text()


def test_ready_fails_first_on_a_lockfile_that_does_not_record_the_pins(od_worktree, counted):
    env, runs = counted
    (od_worktree / "pnpm-lock.yaml").write_text("lockfileVersion: '9.0'\n\nimporters:\n\n  talks/other:\n    dependencies: {}\n")
    code, obj, err = talk(od_worktree, "ready", "opendata", *SKIPS, cwd=od_worktree, env=env)
    assert code == 1 and obj["ready"] is False and runs() == 0, err        # lint never ran
    assert obj["drift"] == ["talks/2026_10_00_OpenData is not in pnpm-lock.yaml"]
    assert "pnpm install" in obj["fix"][0] and "does not record this talk's pins" in err


FAKE_PAGES = """const a = process.argv.slice(2), at = (k) => a[a.indexOf(k) + 1]
const fail = process.env.PAGES_FAIL === '1';
require('fs').writeFileSync(at('--json'), JSON.stringify({ ok: !fail, where: at('--url') || at('--prefix'), slides: 3, tier: 0,
  failed: fail ? [{ slide: 2, request: '404 /figures/x.jpg' }] : [], context_lost: fail ? [{ slide: 3, text: 'stage: fallback — context-lost' }] : [] }))
process.exit(fail ? 1 : 0)
"""


@pytest.mark.skipif(not shutil.which("node"), reason="needs node")
def test_pages_check_reads_the_walk(tmp_path, monkeypatch):
    (tmp_path / "scripts").mkdir()
    (tmp_path / "scripts" / "pages_check.mjs").write_text(FAKE_PAGES.replace("require('fs')", "(await import('node:fs'))"))
    monkeypatch.setattr(talk_cli, "build_dir", lambda talk: tmp_path / "build")
    calls = []

    def local(cmd, cwd, env, gpu=None):
        calls.append([str(c) for c in cmd])
        return subprocess.run([str(c) for c in cmd], cwd=cwd, env=env, capture_output=True, text=True), {}
    monkeypatch.setattr(talk_cli, "render_run", local)
    ok = talk_cli.pages_check(tmp_path, "2026_10_00_OpenData", site="/x/site", prefix="/cern_outreach_talks/2026_10_00_OpenData/")
    assert ok["ok"] is True and ok["slides"] == 3 and ok["failed"] == [], ok
    assert calls[-1][2:6] == ["--site", "/x/site", "--prefix", "/cern_outreach_talks/2026_10_00_OpenData/"]
    monkeypatch.setenv("PAGES_FAIL", "1")
    bad = talk_cli.pages_check(tmp_path, "2026_10_00_OpenData", url="https://example.org/t/")
    assert bad["ok"] is False and calls[-1][2:4] == ["--url", "https://example.org/t/"]
    assert bad["failed"] == [{"slide": 2, "request": "404 /figures/x.jpg"}]
    assert bad["context_lost"][0]["text"].endswith("context-lost")
    assert bad["report"].endswith("pages-live.json")


@pytest.mark.parametrize("walks, rc, error", [
    ([{"ok": True, "slides": 30}], 0, None),
    ([{"ok": False, "slides": 3, "error": "slide 4 of 30 did not appear"}, {"ok": True, "slides": 30}], 0, None),
    ([{"ok": False, "slides": 3, "error": "slide 4 of 30 did not appear"},
      {"ok": False, "slides": 30, "failed": [{"slide": 9, "request": "404 /x.jpg"}]}], 1,
     "live check failed twice: 0 failed request(s), 0 lost context(s), 3 slide(s) walked, slide 4 of 30 did not appear; "
     "then 1 failed request(s), 0 lost context(s), 30 slide(s) walked at https://example.org/t/"),
])
def test_deploy_walks_the_live_deck_once_more_before_it_fails(tmp_path, monkeypatch, walks, rc, error):
    left = list(walks)
    monkeypatch.setattr(talk_cli, "pages_check", lambda root, talk, url=None, **k: dict(left.pop(0)))
    monkeypatch.setattr(talk_cli, "on_github", lambda repo: True)
    monkeypatch.setattr(talk_cli, "gh_json", lambda args, cwd: ([{"headSha": "abc", "databaseId": 7, "url": "https://gh/run/7"}], None))
    monkeypatch.setattr(talk_cli, "poll_run", lambda wt, rid, talk: {"status": "completed", "conclusion": "success",
                                                                     "jobs": [{"name": "deploy", "conclusion": "success"}]})
    monkeypatch.setattr(talk_cli, "talk_build_job", lambda jobs, talk: "success")
    monkeypatch.setattr(talk_cli, "http_status", lambda url: 200)
    repo = types.SimpleNamespace(common=tmp_path, here=tmp_path)
    code, data = talk_cli.watch_deploy(repo, tmp_path, "2026_10_00_OpenData", "abc", {"url": "https://example.org/t/"})
    assert code == rc and not left
    assert data["status"].get("error") == error
    assert data["status"]["deployed"] is True
    if len(walks) == 2:
        assert len(data["status"]["live"]["attempts"]) == 2


# ---------------------------------------------------------------- plates: the recorded worlds the live fallback plays

TALK = "2026_10_00_OpenData"
# node <slidev-stage-record> <site> <out> args...: what talk passed, and a plate per slide ($REC_PLATES, else 03 and 04).
# index.json as the recorder writes it: a segment per plate, settled at 12.5 s, or cut off unsettled at --max
# for the slides $REC_CAPPED names; $REC_INDEX=plain: the empty index of a recorder before the settle report
FAKE_RECORDER = ('echo "$*" > "$REC_ARGS_OUT"\nout="$3"\nmkdir -p "$out"\nsegs=""\n'
                 'for n in ${REC_PLATES:-03 04}; do printf "plate $n" > "$out/$n-plate.mp4"\n'
                 '  case " ${REC_CAPPED:-} " in *" $n "*) s=\'"settle": null, "capped": true\';; *) s=\'"settle": 12.5, "capped": false\';; esac\n'
                 '  segs="$segs${segs:+, }{\\"slide\\": ${n#0}, \\"clicks\\": 0, \\"file\\": null, \\"plate\\": \\"$n-plate.mp4\\", $s}"\ndone\n'
                 'if [ "${REC_INDEX:-segments}" = plain ]; then echo "{}" > "$out/index.json"\n'
                 'else echo "{\\"segments\\": [$segs]}" > "$out/index.json"; fi\necho "2 file(s)"\n')


# the stage's recorder of the release with the live fallback: supports() reads the flags off the file
STAGE_RECORD_WITH_PLATES = "# else if (a === '--plate-only') ...; else if (a === '--clicks') ...\n"
# the videos CLI's `check --json` answer, from a CLI that knows generated entries and from one that does not
CHECK_KNOWS_GENERATED = ('echo "$*" > "$SV_ARGS_OUT"\n'
                         'echo \'{"command": "check", "ok": true, "exit": 0, "problems": [], "generated": ["03-plate.mp4"]}\'\n')
CHECK_UNUSED_MANIFEST = ('echo "$*" > "$SV_ARGS_OUT"\n'
                         'echo \'{"command": "check", "ok": false, "exit": 1, "problems": [{"kind": "UNUSED MANIFEST", '
                         '"name": "03-plate.mp4", "detail": ""}]}\'\nexit 1\n')


@pytest.fixture
def recorder(repo, env, tmp_path):
    b = tmp_path / "bin"
    fake_bin(b, "node", FAKE_RECORDER)
    fake_bin(b, "slidev-videos", CHECK_KNOWS_GENERATED)
    stage = tmp_path / "stage-bin"
    fake_bin(stage, "slidev-stage-record", STAGE_RECORD_WITH_PLATES)
    site = tmp_path / "tmp" / "talk-opendata" / "site"
    site.mkdir(parents=True)
    (site / "index.html").write_text("<html></html>\n")
    return {**path_with(b, env), "SLIDEV_STAGE_BIN": str(stage), "REC_ARGS_OUT": str(tmp_path / "rec.args"),
            "SV_ARGS_OUT": str(tmp_path / "sv.args")}


def test_record_plates_records_the_world_alone_and_copies_the_plates_in(repo, recorder, tmp_path):
    talkdir = repo / "talks" / TALK
    (talkdir / "videos").mkdir()
    own = '[defaults]\nmax_size_mb = 320\n\n[[videos]]\nname = "a.mp4"\nprofile = "remux"\nused_in = ["deck"]\n'
    (talkdir / "videos" / "manifest.toml").write_text(own)
    (talkdir / "public" / "videos").mkdir(parents=True)
    (talkdir / "public" / "videos" / "09-plate.mp4").write_text("an old take")       # a slide that is gone
    code, obj, err = talk(repo, "record", "opendata", "--plates", "--no-build", env=recorder)
    assert code == 0, err
    site, out = tmp_path / "tmp" / "talk-opendata" / "site", tmp_path / "tmp" / "talk-opendata" / "plates"
    assert (tmp_path / "rec.args").read_text().split()[1:] == [str(site), str(out), "--plate-only", "--fps", "25", "--hold", "20",
                                                               "--max", "120", "--clicks", "none"]   # a close settles late; never a click's plate
    probe = (tmp_path / "sv.args").read_text().split()         # the CLI was asked, on a scratch project, before anything ran
    assert probe[:3] == ["check", "--json", "--project"] and not Path(probe[3]).exists() and probe[3] != str(talkdir)
    assert (talkdir / "public" / "videos" / "03-plate.mp4").read_text() == "plate 03"
    assert (talkdir / "public" / "videos" / "04-plate.mp4").read_text() == "plate 04"
    assert not (talkdir / "public" / "videos" / "09-plate.mp4").exists()            # a full take replaces them all
    plates = json.loads((talkdir / "videos" / "plates.json").read_text())
    assert plates.pop("inputs") == {"v": 1, "slides": {}}           # the fixture deck has one slide: plates 3 and 4 draw none of it
    assert plates.pop("max") == 120
    assert plates == {"fingerprint": talk_cli.plates_fingerprint(repo, TALK), "fps": 25, "hold": 20,
                      "slides": [3, 4], "bytes": {"03-plate.mp4": 8, "04-plate.mp4": 8},
                      "settle": {"03-plate.mp4": 12.5, "04-plate.mp4": 12.5}, "capped": {"03-plate.mp4": False, "04-plate.mp4": False}}
    assert obj["publish"] == "pnpm videos:publish --only 03-plate.mp4 04-plate.mp4" and obj["publish"] in err
    assert obj["plates"] == ["03-plate.mp4", "04-plate.mp4"] and obj["out"] == str(out)
    manifest = (talkdir / "videos" / "manifest.toml").read_text()
    assert manifest.startswith(own)                                                  # the talk's own entries stay
    entries = tomllib.loads(manifest)["videos"]
    assert [e["name"] for e in entries] == ["a.mp4", "03-plate.mp4", "04-plate.mp4"]
    assert all(e.get("generated") is True and e["profile"] == "remux" for e in entries[1:])
    assert "generated" not in entries[0]
    # a second take replaces the block, never adds another
    code, obj, _ = talk(repo, "record", "opendata", "--plates", "--no-build", env=recorder)
    assert code == 0 and (talkdir / "videos" / "manifest.toml").read_text() == manifest


def test_record_plates_lets_the_recorders_own_flags_through(repo, recorder, tmp_path):
    code, obj, err = talk(repo, "record", "opendata", "--plates", "--no-build", "--out", str(tmp_path / "take"),
                          "--", "--hold", "8", "--fps=50", "--slides", "3-4", "--clicks", "all", "--max", "90", env=recorder)
    assert code == 0, err
    args = (tmp_path / "rec.args").read_text().split()
    assert args[2:] == [str(tmp_path / "take"), "--plate-only", "--hold", "8", "--fps=50", "--slides", "3-4", "--clicks", "all", "--max", "90"]
    plates = json.loads((repo / "talks" / TALK / "videos" / "plates.json").read_text())
    assert (plates["fps"], plates["hold"], plates["slides"]) == (50, 8, [3, 4])
    # without --plates the verb is what it was: the recorder on shots/record, no plate flags
    code, obj, _ = talk(repo, "record", "opendata", "--no-build", env=recorder)
    assert code == 0 and (tmp_path / "rec.args").read_text().split()[2:] == [str(repo / "talks" / TALK / "shots" / "record")]


def test_record_plates_refuses_tools_that_do_not_know_the_plates(repo, recorder, tmp_path):
    talkdir = repo / "talks" / TALK
    # the recorder the talks pinned before the live fallback: no --plate-only (it would exit 2 on the flag, an hour in)
    fake_bin(tmp_path / "stage-bin", "slidev-stage-record", "# else if (a === '--plate') ...\n")
    code, obj, _ = talk(repo, "record", "opendata", "--plates", "--no-build", env=recorder)
    assert code == 2 and "no --plate-only" in obj["error"] and "pnpm talk pin opendata" in obj["error"]
    assert not (tmp_path / "rec.args").exists()
    # the videos CLI on the machine (the env's editable install) whose check does not know generated entries:
    # it would report the plates block UNUSED MANIFEST and fail ready and deploy
    fake_bin(tmp_path / "stage-bin", "slidev-stage-record", STAGE_RECORD_WITH_PLATES)
    fake_bin(tmp_path / "bin", "slidev-videos", CHECK_UNUSED_MANIFEST)
    code, obj, _ = talk(repo, "record", "opendata", "--plates", "--no-build", env=recorder)
    assert code == 2 and "does not know generated" in obj["error"] and "SLIDEV_VIDEOS_DIR" in obj["error"]
    assert not (tmp_path / "rec.args").exists() and not (talkdir / "videos" / "plates.json").exists()
    # no CLI at all: nothing could publish or pull the plates
    (tmp_path / "bin" / "slidev-videos").unlink()
    code, obj, _ = talk(repo, "record", "opendata", "--plates", "--no-build", env=recorder)
    assert code == 2 and "slidev-videos is not installed" in obj["error"]


def test_record_plates_partial_take_keeps_the_earlier_plates(repo, recorder, tmp_path):
    talkdir = repo / "talks" / TALK
    code, obj, err = talk(repo, "record", "opendata", "--plates", "--no-build", env=recorder)
    assert code == 0, err
    # a reboot emptied $TALK_TMP, one slide changed: a one-slide take into a fresh out dir must not
    # shrink plates.json and the manifest block to that slide (pull, venue and the publish line go by them)
    env = {**recorder, "REC_PLATES": "05", "REC_CAPPED": "05"}       # and this one the recorder cut off at its --max
    code, obj, err = talk(repo, "record", "opendata", "--plates", "--no-build", "--out", str(tmp_path / "take2"),
                          "--", "--slides", "5-5", env=env)
    assert code == 0, err
    assert sorted(p.name for p in (talkdir / "public" / "videos").glob("*-plate.mp4")) == ["03-plate.mp4", "04-plate.mp4", "05-plate.mp4"]
    plates = json.loads((talkdir / "videos" / "plates.json").read_text())
    assert plates["slides"] == [3, 4, 5] and plates["bytes"] == {f"{n:02d}-plate.mp4": 8 for n in (3, 4, 5)}
    # the earlier plates keep what their take's index said; this take's entry comes from the new index
    assert plates["settle"] == {"03-plate.mp4": 12.5, "04-plate.mp4": 12.5, "05-plate.mp4": None}
    assert plates["capped"] == {"03-plate.mp4": False, "04-plate.mp4": False, "05-plate.mp4": True}
    assert obj["capped"] == ["05-plate.mp4"] and "05-plate.mp4: cut off unsettled" in err
    entries = tomllib.loads((talkdir / "videos" / "manifest.toml").read_text())["videos"]
    assert [e["name"] for e in entries] == ["03-plate.mp4", "04-plate.mp4", "05-plate.mp4"]
    assert obj["plates"] == ["03-plate.mp4", "04-plate.mp4", "05-plate.mp4"] and obj["taken"] == ["05-plate.mp4"]
    assert obj["publish"] == "pnpm videos:publish --only 05-plate.mp4" and obj["bytes"] == 24


def test_record_plates_takes_a_recorder_without_a_settle_report(repo, recorder, tmp_path):
    # an index.json with no segments (an older recorder): nothing known about the settle, nothing capped
    code, obj, err = talk(repo, "record", "opendata", "--plates", "--no-build", env={**recorder, "REC_INDEX": "plain"})
    assert code == 0, err
    plates = json.loads((repo / "talks" / TALK / "videos" / "plates.json").read_text())
    assert plates["settle"] == {"03-plate.mp4": None, "04-plate.mp4": None}
    assert plates["capped"] == {"03-plate.mp4": False, "04-plate.mp4": False} and obj["capped"] == []


def plates_json(wt, slides, **over):
    talkdir = wt / "talks" / TALK
    (talkdir / "videos").mkdir(exist_ok=True)
    data = {"fingerprint": talk_cli.plates_fingerprint(wt, TALK), "fps": 25, "hold": 20, "slides": slides,
            "bytes": {f"{n:02d}-plate.mp4": 8 for n in slides}, **over}
    (talkdir / "videos" / "plates.json").write_text(json.dumps(data))
    return talkdir


def local_plates(talkdir, *slides, size=5):
    (talkdir / "public" / "videos").mkdir(parents=True, exist_ok=True)
    for n in slides:
        with open(talkdir / "public" / "videos" / f"{n:02d}-plate.mp4", "wb") as f:
            f.truncate(size)


def ready_plates(wt, env, *more):
    code, obj, err = talk(wt, "ready", "opendata", *SKIPS, "--skip", "preflight", "--skip", "venue", *more, cwd=wt, env=env)
    return code, next(s for s in obj["steps"] if s["name"] == "plates"), err


def gh_listing(tmp_path, env, *names, size=7):
    """A gh whose `release view` lists these assets (the machine's own gh must never answer for the
    release); the env, and the assets file to rewrite for another listing."""
    b = tmp_path / "bin"
    fake_bin(b, "gh", 'echo "$*" > "$GH_ARGS_OUT"\ncat "$GH_ASSETS"\n')
    assets = tmp_path / "assets.json"
    assets.write_text(json.dumps({"assets": [{"name": n, "size": size} for n in names]}))
    return {**path_with(b, env), "GH_ARGS_OUT": str(tmp_path / "gh.args"), "GH_ASSETS": str(assets)}, assets


def test_ready_plates_step_is_skipped_without_plates(od_worktree, counted):
    env, _ = counted
    code, step, _ = ready_plates(od_worktree, env)
    assert code == 0 and step == {"name": "plates", "ok": True, "skipped": "no plates"}


def test_ready_checks_every_plate_is_local_or_released(od_worktree, counted, tmp_path):
    env, _ = counted
    (od_worktree / "videos.toml").write_text('[defaults]\nrepo = "o/r"\n')
    (od_worktree / "talks" / TALK / "videos.toml").write_text('[defaults]\nrelease_tag = "videos-t"\n')
    talkdir = plates_json(od_worktree, [3, 4, 5])          # after the files the fingerprint counts
    local_plates(talkdir, 3)
    env, assets = gh_listing(tmp_path, env, "04-plate.mp4")
    code, step, err = ready_plates(od_worktree, env)
    assert code == 0, err                                      # 05 is missing: a warning, a re-record takes an hour
    assert (tmp_path / "gh.args").read_text().split() == ["release", "view", "videos-t", "--repo", "o/r", "--json", "assets"]
    assert step["ok"] is True and (step["slides"], step["local"], step["released"]) == (3, 1, 1)
    assert step["warnings"] == ["03-plate.mp4: local only, not on release videos-t (pnpm videos:publish --only 03-plate.mp4)",
                                "05-plate.mp4: not local, not on release videos-t (pnpm talk record opendata --plates, then publish)"]
    assert step["publish"] == "pnpm videos:publish --only 03-plate.mp4"
    assert step["bytes"] == {"03-plate.mp4": 5, "04-plate.mp4": 7, "05-plate.mp4": 8}
    code, step, _ = ready_plates(od_worktree, env, "--strict-plates")
    assert code == 1 and step["ok"] is False and step["error"] == "2 warnings (--strict-plates)"
    assets.write_text(json.dumps({"assets": [{"name": "04-plate.mp4", "size": 7}, {"name": "05-plate.mp4", "size": 8}]}))
    code, step, _ = ready_plates(od_worktree, env, "--strict-plates")
    assert code == 1 and step["warnings"] == ["03-plate.mp4: local only, not on release videos-t (pnpm videos:publish --only 03-plate.mp4)"]
    assets.write_text(json.dumps({"assets": [{"name": f"{n:02d}-plate.mp4", "size": 8} for n in (3, 4, 5)]}))
    code, step, _ = ready_plates(od_worktree, env, "--strict-plates")
    assert code == 0 and step["warnings"] == [] and step["released"] == 2 and "publish" not in step


def test_ready_warns_on_a_take_that_is_local_but_not_published(od_worktree, counted, tmp_path):
    # record --plates copies the plates in; the owner skips the publish line; deploy would ship a
    # Pages build whose stage finds no plate (public/videos is not in it) and shows the living still
    env, _ = counted
    (od_worktree / "talks" / TALK / "videos.toml").write_text('[defaults]\nrelease_tag = "videos-t"\n')
    talkdir = plates_json(od_worktree, [3, 4])
    local_plates(talkdir, 3, 4)
    env, _ = gh_listing(tmp_path, env)                        # the release has nothing yet
    code, step, err = ready_plates(od_worktree, env)
    assert code == 0, err
    assert (tmp_path / "gh.args").read_text().split() == ["release", "view", "videos-t", "--json", "assets"]
    assert step["ok"] is True and (step["slides"], step["local"], step["released"]) == (2, 2, 0)
    assert step["warnings"] == ["03-plate.mp4: local only, not on release videos-t (pnpm videos:publish --only 03-plate.mp4)",
                                "04-plate.mp4: local only, not on release videos-t (pnpm videos:publish --only 04-plate.mp4)"]
    assert step["publish"] == "pnpm videos:publish --only 03-plate.mp4 04-plate.mp4" and step["publish"] in err
    code, step, _ = ready_plates(od_worktree, env, "--strict-plates")
    assert code == 1 and step["ok"] is False
    # a gh that cannot list the release (not logged in, offline): one warning, still a warning
    fake_bin(tmp_path / "bin", "gh", 'echo "gh: not logged in" >&2\nexit 1\n')
    code, step, _ = ready_plates(od_worktree, env)
    assert code == 0 and step["warnings"] == ["release videos-t could not be listed (gh): whether the 2 local plate(s) are on it is unknown"]


def test_ready_warns_when_the_talk_changed_since_the_plates(od_worktree, counted, tmp_path):
    env, _ = counted
    talkdir = plates_json(od_worktree, [3])
    local_plates(talkdir, 3)
    env, _ = gh_listing(tmp_path, env, "03-plate.mp4")
    deck = talkdir / "deck.md"
    deck.write_text(deck.read_text() + "\n---\n\n# one more slide\n")
    code, step, _ = ready_plates(od_worktree, env)
    assert code == 0 and step["ok"] is True and step["stale"] is True
    assert step["warnings"] == ["stale: the talk changed since the plates were recorded (pnpm talk record opendata --plates)"]
    code, step, _ = ready_plates(od_worktree, env, "--strict-plates")
    assert code == 1 and step["ok"] is False


def test_plates_fingerprint_goes_by_content_not_mtime(repo):
    talkdir = repo / "talks" / TALK
    deck = talkdir / "deck.md"
    before, build = talk_cli.plates_fingerprint(repo, TALK), talk_cli.fingerprint(repo, TALK)
    t = time.time() + 100
    for f in (deck, talkdir / "package.json", repo / "package.json"):     # another checkout, a merge, a pull: new mtimes, same bytes
        os.utime(f, (t, t))
    assert talk_cli.plates_fingerprint(repo, TALK) == before
    assert talk_cli.fingerprint(repo, TALK) != build                         # the build cache still goes by mtime (same machine, same checkout)
    clips = talkdir / "public" / "videos"
    clips.mkdir(parents=True)
    (clips / "a_clip.mp4").write_text("a clip pulled later")
    (clips / "03-plate.mp4").write_text("a plate")
    (talkdir / "videos").mkdir()
    (talkdir / "videos" / "plates.json").write_text("{}")
    assert talk_cli.plates_fingerprint(repo, TALK) == before                 # the plates depend on none of these
    (talkdir / "public" / "stills").mkdir()
    (talkdir / "public" / "stills" / "03.jpg").write_bytes(b"a poster")
    assert talk_cli.plates_fingerprint(repo, TALK) != before                 # a still is what a plate drifts over
    after = talk_cli.plates_fingerprint(repo, TALK)
    deck.write_text(deck.read_text() + "\n---\n\n# one more slide\n")
    assert talk_cli.plates_fingerprint(repo, TALK) not in (before, after)


def test_ready_keeps_the_plates_current_when_only_mtimes_changed(od_worktree, counted, tmp_path):
    env, _ = counted
    talkdir = plates_json(od_worktree, [3])
    local_plates(talkdir, 3)
    env, _ = gh_listing(tmp_path, env, "03-plate.mp4")
    t = time.time() + 100
    for f in (talkdir / "deck.md", talkdir / "package.json", od_worktree / "pnpm-lock.yaml" if (od_worktree / "pnpm-lock.yaml").exists() else od_worktree / "package.json"):
        os.utime(f, (t, t))                                                  # the plates were recorded in another checkout
    code, step, _ = ready_plates(od_worktree, env, "--strict-plates")
    assert code == 0 and step["stale"] is False and step["warnings"] == []


def test_ready_warns_on_a_plate_or_a_deck_over_budget(od_worktree, counted, tmp_path):
    env, _ = counted
    talkdir = plates_json(od_worktree, list(range(3, 34)))             # 31 plates (sparse files: no bytes written)
    local_plates(talkdir, 3, size=41 * 1024 * 1024)
    local_plates(talkdir, *range(4, 34), size=19 * 1024 * 1024)
    env, _ = gh_listing(tmp_path, env, *(f"{n:02d}-plate.mp4" for n in range(3, 34)))
    code, step, _ = ready_plates(od_worktree, env)
    assert code == 0 and step["stale"] is False
    assert step["warnings"] == ["03-plate.mp4: 41.0 MB, over the 40 MB a plate may take",
                                "611.0 MB of plates, over the 600 MB a deck may take"]


def test_ready_warns_on_a_plate_the_recorder_cut_off_unsettled(od_worktree, counted, tmp_path):
    # the close of a deck can take 50 s to settle: at the recorder's --max it stops, the plate ends mid-flight
    env, _ = counted
    talkdir = plates_json(od_worktree, [3, 30], settle={"03-plate.mp4": 12.5, "30-plate.mp4": None},
                          capped={"03-plate.mp4": False, "30-plate.mp4": True})
    local_plates(talkdir, 3, 30)
    env, _ = gh_listing(tmp_path, env, "03-plate.mp4", "30-plate.mp4")
    code, step, err = ready_plates(od_worktree, env)
    assert code == 0, err
    assert step["ok"] is True and step["capped"] == ["30-plate.mp4"]
    assert step["warnings"] == ["30-plate.mp4: cut off unsettled at the recorder's --max "
                                "(re-record: pnpm talk record opendata --plates -- --max N)"]
    code, step, _ = ready_plates(od_worktree, env, "--strict-plates")
    assert code == 1 and step["ok"] is False and step["error"] == "1 warning (--strict-plates)"
    # a take from before the settle report: nothing known, nothing warned
    plates_json(od_worktree, [3, 30])
    code, step, _ = ready_plates(od_worktree, env, "--strict-plates")
    assert code == 0 and step["warnings"] == [] and step["capped"] == []


def test_ready_warns_on_an_unreadable_plates_json(od_worktree, counted):
    env, _ = counted
    talkdir = plates_json(od_worktree, [3])
    local_plates(talkdir, 3)
    (talkdir / "videos" / "plates.json").write_text('<<<<<<< HEAD\n{"slides": [3]}\n=======\n')     # a merge left its markers
    code, step, _ = ready_plates(od_worktree, env)
    assert code == 0 and step["ok"] is True and (step["slides"], step["local"], step["stale"]) == (0, 0, False)
    assert step["warnings"] == ["videos/plates.json is unreadable or lists no slides (a merge conflict, a hand edit?): "
                                "restore it from the last take, or pnpm talk record opendata --plates"]
    code, step, _ = ready_plates(od_worktree, env, "--strict-plates")
    assert code == 1 and step["ok"] is False and step["error"] == "1 warning (--strict-plates)"


def test_ready_can_skip_the_plates(od_worktree, counted):
    env, _ = counted
    plates_json(od_worktree, [3])
    code, step, _ = ready_plates(od_worktree, env, "--skip", "plates")
    assert code == 0 and step == {"name": "plates", "ok": True, "skipped": "--skip plates"}


# ---------------------------------------------------------------- open --lane: a second worktree per talk (T5)

def test_open_lane_makes_a_second_worktree_on_its_own_branch(repo, od_worktree, env):
    commit_change(od_worktree, env, "# on the talk's branch\n")
    code, obj, err = talk(repo, "open", "opendata", "--lane", "globe", "--no-install", env=env)
    assert code == 0, err
    lane = repo / ".claude" / "worktrees" / "opendata-globe"
    assert obj["created"] is True and obj["branch"] == "talk/opendata-globe" and obj["worktree"] == str(lane)
    assert obj["base"] == "talk/opendata"
    assert "# on the talk's branch" in (lane / "talks" / TALK / "deck.md").read_text()    # from talk/<slug>, not main
    assert sh(["git", "branch", "--show-current"], lane, env).stdout.strip() == "talk/opendata-globe"
    # found again, and plain open still gives the talk's own worktree, never the lane
    code, obj, _ = talk(repo, "open", "opendata", "--lane", "globe", "--no-install", env=env)
    assert code == 0 and obj["created"] is False and obj["worktree"] == str(lane)
    code, obj, _ = talk(repo, "open", "opendata", "--no-install", env=env)
    assert code == 0 and obj["worktree"] == str(od_worktree) and obj["others"] == []
    code, obj, _ = talk(repo, "open", "opendata", "--lane", "Bad_Name", "--no-install", env=env)
    assert code == 2 and "--lane" in obj["error"]


def test_two_lanes_have_two_build_dirs(repo, od_worktree, env, monkeypatch):
    for lane in ("a", "b"):
        code, _, err = talk(repo, "open", "opendata", "--lane", lane, "--no-install", env=env)
        assert code == 0, err
    monkeypatch.setattr(talk_cli, "cfg", lambda: {"TALK_TMP": env["TALK_TMP"]})
    dirs = {}
    for name in ("opendata", "opendata-a", "opendata-b"):
        talk_cli.lane_of.cache_clear()
        monkeypatch.setitem(talk_cli.RUN, "worktree", str(repo / ".claude" / "worktrees" / name))
        dirs[name] = talk_cli.build_dir(TALK)
    assert dirs == {"opendata": Path(env["TALK_TMP"]) / "talk-opendata", "opendata-a": Path(env["TALK_TMP"]) / "talk-opendata-a",
                    "opendata-b": Path(env["TALK_TMP"]) / "talk-opendata-b"}


def test_ready_and_deploy_refuse_in_a_lane(repo, od_worktree, env):
    code, obj, err = talk(repo, "open", "opendata", "--lane", "globe", "--no-install", env=env)
    lane = Path(obj["worktree"])
    code, obj, _ = talk(lane, "ready", "opendata", cwd=lane, env=env)
    assert code == 2 and "lane globe" in obj["error"] and "never in a lane" in obj["error"]
    assert obj["candidates"] == [str(od_worktree)]
    code, obj, _ = talk(lane, "ready", cwd=lane, env=env)            # the lane's talk is the default one
    assert code == 2 and obj["lane"] == "globe"
    code, obj, _ = talk(lane, "deploy", "opendata", "--dry-run", cwd=lane, env=env)
    assert code == 2 and "deploy runs in the talk's own worktree" in obj["error"]
    # a lane made by hand (no marker) is a lane by its name and branch
    sh(["git", "worktree", "add", "-q", repo / ".claude" / "worktrees" / "opendata-s1-7", "-b", "talk/opendata-s1-7", "origin/main"],
       repo, env)
    hand = repo / ".claude" / "worktrees" / "opendata-s1-7"
    code, obj, _ = talk(hand, "ready", "opendata", cwd=hand, env=env)
    assert code == 2 and "lane s1-7" in obj["error"]


# ---------------------------------------------------------------- a plate's fingerprint: what the plate draws (T3)

STAGE_DECK = """---
theme: ../../theme
title: A stage talk
stage:
  space: data/space.json
transition: fade
space: { at: [0, 0, 0], dist: 10 }
---

# Cover

<!-- the cover's notes -->

---
space: { at: [1, 0, 0], dist: 8 }
---

# Two

<!-- notes two -->

---
space: { at: [2, 0, 0], dist: 8 }
---

# Three

<Foo :n="3" />

<!-- facts: a-fact -->

<!-- notes three -->

---
space: { at: [3, 0, 0], dist: 8 }
---

# Four
"""


def stage_talk(wt, env):
    """OpenData as a stage deck of four slides: a space per slide, setup/, data naming a model, a shared
    component on slide 3 that imports a helper; committed."""
    talkdir = wt / "talks" / TALK
    (talkdir / "deck.md").write_text(STAGE_DECK)
    (talkdir / "setup").mkdir(exist_ok=True)
    (talkdir / "setup" / "main.ts").write_text("export default {}\n")
    (talkdir / "public" / "data").mkdir(parents=True, exist_ok=True)
    (talkdir / "public" / "data" / "space.json").write_text('{"objects": [{"type": "glb", "src": "models/a.glb"}]}\n')
    (talkdir / "public" / "models").mkdir(exist_ok=True)
    (talkdir / "public" / "models" / "a.glb").write_bytes(b"glb one")
    (talkdir / "CLAUDE.md").write_text("# notes\n")
    (wt / "components" / "foo").mkdir(parents=True, exist_ok=True)
    (wt / "components" / "Foo.vue").write_text("<script setup>\nimport h from './foo/helper.js'\n</script>\n")
    (wt / "components" / "foo" / "helper.js").write_text("export default 1\n")
    (wt / "theme").mkdir(exist_ok=True)
    (wt / "theme" / "style.css").write_text("h1 { color: white }\n")
    sh(["git", "add", "-A"], wt, env)
    sh(["git", "commit", "-q", "-m", "a stage deck"], wt, env)
    return talkdir


def inputs_now(wt):
    return talk_cli.plate_inputs(talk_cli.FsTree(wt), TALK)


def plates_with_inputs(wt, slides, inputs=None):
    talkdir = plates_json(wt, slides)
    take = json.loads((talkdir / "videos" / "plates.json").read_text())
    take["inputs"] = inputs or inputs_now(wt)
    (talkdir / "videos" / "plates.json").write_text(json.dumps(take))
    local_plates(talkdir, *slides)
    return talkdir


def stale_of(wt, env):
    code, step, err = ready_plates(wt, env)
    assert code == 0, err
    return step


def test_plates_not_stale_after_a_notes_or_claude_md_edit(od_worktree, counted, tmp_path):
    env, _ = counted
    talkdir = stage_talk(od_worktree, env)
    plates_with_inputs(od_worktree, [1, 2, 3, 4])
    env, _ = gh_listing(tmp_path, env, *(f"{n:02d}-plate.mp4" for n in (1, 2, 3, 4)), size=5)
    deck = talkdir / "deck.md"
    deck.write_text(deck.read_text().replace("notes three", "notes three, rewritten").replace("a-fact", "another-fact"))
    (talkdir / "CLAUDE.md").write_text("# notes, more of them\n")
    (od_worktree / "theme" / "style.css").write_text("h1 { color: lightblue }\n")
    (od_worktree / "components" / "Unused.vue").write_text("<template>x</template>\n")      # main's new component
    (od_worktree / "talks" / "2026_10_00_Innoday" / "package.json").write_text('{"name": "another pin"}\n')
    step = stale_of(od_worktree, env)
    assert step["stale"] is False and step["stale_slides"] == [] and step["inputs"] == "recorded"
    assert not any("stale" in w for w in step["warnings"])
    # the old whole-take rule would have called all of that a change
    assert json.loads((talkdir / "videos" / "plates.json").read_text())["fingerprint"] != talk_cli.plates_fingerprint(od_worktree, TALK)
    # what a used component imports is an input of its slide alone
    (od_worktree / "components" / "foo" / "helper.js").write_text("export default 2\n")
    step = stale_of(od_worktree, env)
    assert step["stale_slides"] == [3] and "03: slide 3 changed" in step["warnings"][0]


def test_a_slides_space_edit_stales_that_plate_and_the_next(od_worktree, counted, tmp_path):
    env, _ = counted
    talkdir = stage_talk(od_worktree, env)
    plates_with_inputs(od_worktree, [1, 2, 3, 4])
    env, _ = gh_listing(tmp_path, env, *(f"{n:02d}-plate.mp4" for n in (1, 2, 3, 4)), size=5)
    deck = talkdir / "deck.md"
    deck.write_text(deck.read_text().replace("at: [2, 0, 0], dist: 8", "at: [2, 0, 0], dist: 6"))
    step = stale_of(od_worktree, env)
    assert step["stale"] is True and step["stale_slides"] == [3, 4]
    ids = talk_cli.slide_ids_of(talkdir)
    assert ids[3].startswith("three-") and ids[4].startswith("four-")
    assert step["warnings"] == [f"stale: 03 [{ids[3]}], 04 [{ids[4]}] (03: slide 3 changed; 04: slide 3's world changed) "
                                "(pnpm talk record opendata --plates -- --slides 3-4)"]
    # a text edit on slide 2 is slide 2's alone: the next plate arrives from slide 2's world, not its words
    deck.write_text(deck.read_text().replace("# Two", "# Two, retitled"))
    assert stale_of(od_worktree, env)["stale_slides"] == [2, 3, 4]


@pytest.mark.parametrize("edit", ["pin", "data", "setup", "headmatter"])
def test_a_stage_pin_move_or_a_world_input_stales_all(od_worktree, counted, tmp_path, edit):
    env, _ = counted
    talkdir = stage_talk(od_worktree, env)
    plates_with_inputs(od_worktree, [1, 2, 3, 4])
    env, _ = gh_listing(tmp_path, env, *(f"{n:02d}-plate.mp4" for n in (1, 2, 3, 4)), size=5)
    if edit == "pin":
        pkg = talkdir / "package.json"
        pkg.write_text(pkg.read_text().replace("#640eaa57fbe882a7f995379c25fa86b85c8a4e2d&path", "#v1.0.0-rc.8&path"))
    elif edit == "data":
        (talkdir / "public" / "models" / "a.glb").write_bytes(b"glb two")         # a file the space names
    elif edit == "setup":
        (talkdir / "setup" / "main.ts").write_text("export default { more: 1 }\n")
    else:
        deck = talkdir / "deck.md"
        deck.write_text(deck.read_text().replace("transition: fade", "transition: none"))
    step = stale_of(od_worktree, env)
    assert step["stale_slides"] == [1, 2, 3, 4] and "the world" in step["warnings"][0]


def test_a_partial_take_keeps_the_others_inputs(repo, recorder, tmp_path, env):
    talkdir = stage_talk(repo, env)
    code, obj, err = talk(repo, "record", "opendata", "--plates", "--no-build", env={**recorder, "REC_PLATES": "01 02 03 04"})
    assert code == 0, err
    take = json.loads((talkdir / "videos" / "plates.json").read_text())
    assert take["inputs"] == inputs_now(repo) and sorted(take["inputs"]["slides"]) == ["1", "2", "3", "4"]
    deck = talkdir / "deck.md"
    deck.write_text(deck.read_text().replace("# Two", "# Two, retitled").replace("# Four", "# Four, retitled"))
    code, obj, err = talk(repo, "record", "opendata", "--plates", "--no-build", "--out", tmp_path / "take2",
                          "--", "--slides", "2-2", env={**recorder, "REC_PLATES": "02"})
    assert code == 0, err
    take = json.loads((talkdir / "videos" / "plates.json").read_text())
    now = inputs_now(repo)["slides"]
    assert take["inputs"]["slides"]["2"] == now["2"] and take["inputs"]["slides"]["4"] != now["4"]
    assert talk_cli.stale_plates(take["inputs"], inputs_now(repo), [1, 2, 3, 4]) == {4: "slide 4 changed"}


def test_an_old_plates_json_is_read_against_the_commit_it_was_recorded_at(od_worktree, counted, tmp_path):
    env, _ = counted
    talkdir = stage_talk(od_worktree, env)
    plates_json(od_worktree, [1, 2, 3, 4])                  # the whole-take fingerprint alone, as every talk has today
    local_plates(talkdir, 1, 2, 3, 4)
    sh(["git", "add", "-A"], od_worktree, env)
    sh(["git", "commit", "-q", "-m", "plates"], od_worktree, env)
    env, _ = gh_listing(tmp_path, env, *(f"{n:02d}-plate.mp4" for n in (1, 2, 3, 4)), size=5)
    step = stale_of(od_worktree, env)
    assert step["stale"] is False and step["inputs"] == "current" and "--adopt" in step["info"][0]
    (talkdir / "CLAUDE.md").write_text("# notes after the take\n")          # the old rule: every plate stale
    sh(["git", "commit", "-q", "-am", "notes"], od_worktree, env)
    step = stale_of(od_worktree, env)
    assert step["stale"] is False and step["inputs"].startswith("commit ") and "approximately" not in step["inputs"]
    deck = talkdir / "deck.md"
    deck.write_text(deck.read_text().replace("# Three", "# Three, retitled"))
    step = stale_of(od_worktree, env)
    assert step["stale_slides"] == [3]
    # the migration: --adopt writes the inputs as at the take; slide 3 stays stale, the rest are current
    code, obj, err = talk(od_worktree, "record", "opendata", "--plates", "--adopt", cwd=od_worktree, env=env)
    assert code == 0 and obj["stale_slides"] == [3] and obj["basis"].startswith("commit "), err
    take = json.loads((talkdir / "videos" / "plates.json").read_text())
    assert sorted(take["inputs"]["slides"]) == ["1", "2", "3", "4"] and take["inputs_from"].startswith("commit ")
    step = stale_of(od_worktree, env)
    assert step["inputs"] == "recorded" and step["stale_slides"] == [3] and "info" not in step
    code, obj, _ = talk(od_worktree, "record", "opendata", "--adopt", cwd=od_worktree, env=env)
    assert code == 2 and "--adopt goes with --plates" in obj["error"]


def test_an_old_plates_json_without_history_keeps_the_whole_take_rule(od_worktree, counted, tmp_path):
    env, _ = counted
    talkdir = stage_talk(od_worktree, env)
    plates_json(od_worktree, [1, 2])          # never committed: no commit to read it against
    local_plates(talkdir, 1, 2)
    env, _ = gh_listing(tmp_path, env, "01-plate.mp4", "02-plate.mp4", size=5)
    (talkdir / "CLAUDE.md").write_text("# changed\n")
    step = stale_of(od_worktree, env)
    assert step["stale"] is True and "stale_slides" not in step
    assert step["warnings"] == ["stale: the talk changed since the plates were recorded (pnpm talk record opendata --plates)"]
    code, obj, _ = talk(od_worktree, "record", "opendata", "--plates", "--adopt", cwd=od_worktree, env=env)
    assert code == 1 and "unknown" in obj["error"]


# ---------------------------------------------------------------- click plates, once the talk pins a stage that has them

STAGE_RECORD_WITH_INDEX = "# else if (a === '--plate-only') ...; '--clicks'; else if (a === '--plate-index') ...\n"


def pin_stage(talkdir, tag):
    pkg = talkdir / "package.json"
    pkg.write_text(re.sub(r"(slidev-addon-stage\": \"[^#]+#)[^&]+", rf"\g<1>{tag}", pkg.read_text()))


@pytest.mark.parametrize("v, on", [("v1.0.0-rc.8", False), ("v1.0.0-rc.9", True), ("v1.0.0-rc.10", True), ("v1.0.0", True),
                                    ("v0.9.4", False)])
def test_click_plates_are_on_from_the_stage_that_has_them(repo, v, on):
    talkdir = repo / "talks" / TALK
    pin_stage(talkdir, v)
    assert talk_cli.click_plates_on(talkdir) is on


def test_record_plates_takes_click_plates_on_a_stage_that_has_them(repo, recorder, tmp_path, env):
    talkdir = stage_talk(repo, env)
    fake_bin(tmp_path / "stage-bin", "slidev-stage-record", STAGE_RECORD_WITH_INDEX)
    rec = {**recorder, "REC_PLATES": "01 02 03 04 04-c1"}
    # pinned at rc.8: one plate a slide, --clicks none, no index; the click's file the recorder left is not taken
    pin_stage(talkdir, "v1.0.0-rc.8")
    code, obj, err = talk(repo, "record", "opendata", "--plates", "--no-build", env=rec)
    assert code == 0, err
    args = (tmp_path / "rec.args").read_text().split()
    assert args[args.index("--clicks") + 1] == "none" and "--plate-index" not in args
    assert obj["plates"] == [f"{n:02d}-plate.mp4" for n in (1, 2, 3, 4)] and obj["click_plates"] is False
    assert "clicks" not in json.loads((talkdir / "videos" / "plates.json").read_text())
    # pinned at rc.9: --clicks world, the index beside the deck, each slide's inputs as its fingerprint
    pin_stage(talkdir, "v1.0.0-rc.9")
    code, obj, err = talk(repo, "record", "opendata", "--plates", "--no-build", env=rec)
    assert code == 0, err
    args = (tmp_path / "rec.args").read_text().split()
    assert args[args.index("--clicks") + 1] == "world"
    assert args[args.index("--plate-index") + 1] == str(talkdir / "public" / "plates.json")
    fps = json.loads(args[args.index("--fingerprint") + 1])
    assert fps == {n: talk_cli.plate_key(v) for n, v in inputs_now(repo)["slides"].items()}
    assert obj["plates"] == ["01-plate.mp4", "02-plate.mp4", "03-plate.mp4", "04-plate.mp4", "04-c1-plate.mp4"]
    assert (talkdir / "public" / "videos" / "04-c1-plate.mp4").read_text() == "plate 04-c1"
    take = json.loads((talkdir / "videos" / "plates.json").read_text())
    assert take["slides"] == [1, 2, 3, 4] and take["clicks"] == {"4": [1]} and take["index"] == "public/plates.json"
    assert "04-c1-plate.mp4" in take["bytes"]
    entries = tomllib.loads((talkdir / "videos" / "manifest.toml").read_text())["videos"]
    assert [e["name"] for e in entries][-1] == "04-c1-plate.mp4" and "after its click 1" in entries[-1]["notes"]
    assert talk_cli.take_names(take)[-1] == "04-c1-plate.mp4"
    # a recorder without the index under such a pin is refused before anything runs
    fake_bin(tmp_path / "stage-bin", "slidev-stage-record", STAGE_RECORD_WITH_PLATES)
    (tmp_path / "rec.args").unlink()
    code, obj, _ = talk(repo, "record", "opendata", "--plates", "--no-build", env=rec)
    assert code == 2 and "--plate-index" in obj["error"] and not (tmp_path / "rec.args").exists()


def test_ready_counts_click_plates_and_wants_the_index(od_worktree, counted, tmp_path):
    env, _ = counted
    talkdir = stage_talk(od_worktree, env)
    plates_with_inputs(od_worktree, [1, 2])
    take = json.loads((talkdir / "videos" / "plates.json").read_text())
    take.update(clicks={"2": [1]}, index="public/plates.json")
    take["bytes"]["02-c1-plate.mp4"] = 8
    (talkdir / "videos" / "plates.json").write_text(json.dumps(take))
    local_plates(talkdir, 1, 2)
    env, _ = gh_listing(tmp_path, env, "01-plate.mp4", "02-plate.mp4", "02-c1-plate.mp4", size=5)
    step = stale_of(od_worktree, env)
    assert step["slides"] == 3 and step["bytes"]["02-c1-plate.mp4"] == 5
    assert any("public/plates.json (the stage's plate index) is missing" in w for w in step["warnings"])
    (talkdir / "public" / "plates.json").write_text('{"version": 1, "plates": []}\n')
    assert stale_of(od_worktree, env)["warnings"] == []


# ---------------------------------------------------------------- a cut the talk asked for is info (T7)

@pytest.mark.parametrize("space, want", [
    ({"path": [[0, {"at": [0, 0, 0], "dist": 30, "yaw": 0, "pitch": 0}], [10, {"at": [0, 0, 0], "dist": 14, "yaw": 0, "pitch": 0}],
               [300, {"at": [0, 0, 0], "dist": 13.9, "yaw": 2, "pitch": 0}]]}, 10.0),
    ({"path": [[0, {"at": [0, 0, 0], "dist": 30}], [60, {"at": [20, 0, 0], "dist": 30}]]}, 60.0),
    ({"arrive": 7, "path": []}, 7.0),
    ({"at": "rings", "dist": 8}, None),
    ({"path": [[0, {"at": "rings"}]]}, None),
])
def test_arrival_is_the_first_key_after_which_the_camera_stays_within_5_percent(space, want):
    assert talk_cli.arrival_seconds(space) == want


def test_capped_after_arrival_at_the_asked_max_is_info(od_worktree, counted, tmp_path):
    env, _ = counted
    talkdir = od_worktree / "talks" / TALK
    (talkdir / "deck.md").write_text(
        "---\ntitle: T\nspace:\n  path:\n    - [0, { at: [0, 0, 0], dist: 30, yaw: 0, pitch: 0 }]\n"
        "    - [10, { at: [0, 0, 0], dist: 14, yaw: 0, pitch: 0 }]\n    - [300, { at: [0, 0, 0], dist: 13.9, yaw: 1, pitch: 0 }]\n---\n\n# One\n\n"
        "---\nspace:\n  path:\n    - [0, { at: [0, 0, 0], dist: 30 }]\n    - [60, { at: [40, 0, 0], dist: 30 }]\n---\n\n# Two\n")
    plates_json(od_worktree, [1, 2], max=30, capped={"01-plate.mp4": True, "02-plate.mp4": True},
                settle={"01-plate.mp4": None, "02-plate.mp4": None})
    local_plates(talkdir, 1, 2)
    env, _ = gh_listing(tmp_path, env, "01-plate.mp4", "02-plate.mp4", size=5)
    code, step, err = ready_plates(od_worktree, env, "--strict-plates")
    assert code == 1                                                  # slide 2 arrives at 60 s, after the 30 s cut
    ids = talk_cli.slide_ids_of(talkdir)
    assert step["warnings"] == [talk_cli.capped_warning(TALK, "02-plate.mp4", ids)] and f"02-plate.mp4 [{ids[2]}]" in step["warnings"][0]
    assert step["info"][-1] == f"01-plate.mp4 [{ids[1]}]: cut at the asked --max 30 s, after the camera arrived at 10 s (the drift goes on past the cut)"
    assert "info: 01-plate.mp4" in err
    # a take that did not record its --max: both are warnings, as before
    plates_json(od_worktree, [1, 2], capped={"01-plate.mp4": True, "02-plate.mp4": True})
    code, step, _ = ready_plates(od_worktree, env)
    assert len([w for w in step["warnings"] if "cut off unsettled" in w]) == 2


# ---------------------------------------------------------------- a black plate over a lit still (T11)

# ffmpeg -i <src> ... -f rawvideo -: 576 grey bytes; a plate is black (0) unless $FF_LIT, a still is lit (80)
FAKE_FFMPEG = ('while [ $# -gt 0 ]; do [ "$1" = "-i" ] && in="$2"; shift; done\n'
               'case "$in" in *-plate.mp4) [ -n "${FF_LIT:-}" ] && c=P || c=Z;; *) c=P;; esac\n'
               'if [ "$c" = Z ]; then head -c 576 /dev/zero; else head -c 576 /dev/zero | tr "\\000" "P"; fi\n')


def test_a_black_plate_over_a_lit_still_fails_record(repo, recorder, tmp_path):
    talkdir = repo / "talks" / TALK
    fake_bin(tmp_path / "bin", "ffmpeg", FAKE_FFMPEG)
    (talkdir / "public" / "stills").mkdir(parents=True)
    (talkdir / "public" / "stills" / "03.jpg").write_bytes(b"a lit still")      # 04 has no still: not judged
    code, obj, err = talk(repo, "record", "opendata", "--plates", "--no-build", env=recorder)
    assert code == 1 and [b["plate"] for b in obj["black"]] == ["03-plate.mp4"]
    assert obj["black"][0]["luma"] == 0 and obj["black"][0]["still_luma"] == 80
    assert "--slides 3" in obj["error"] and "03-plate.mp4: its last frame is black" in err
    assert not (talkdir / "public" / "videos" / "03-plate.mp4").exists()          # nothing copied in
    assert not (talkdir / "videos" / "plates.json").exists()
    code, obj, err = talk(repo, "record", "opendata", "--plates", "--no-build", env={**recorder, "FF_LIT": "1"})
    assert code == 0 and "black" not in obj, err


# ---------------------------------------------------------------- renders through the toolkit's queue

FAKE_QUEUE = r'''#!PYTHON
import json, os, subprocess, sys, time
a = sys.argv[1:]
state = os.environ["Q_STATE"]
if a[:1] != ["queue"] or os.environ.get("Q_NONE"):
    print("slidev-videos: no such command", file=sys.stderr); sys.exit(2)
if a[1] == "status":
    recent = json.load(open(state)) if os.path.exists(state) else []
    print(json.dumps({"lock": os.environ.get("SLIDEV_RENDER_LOCK", "/tmp/x.lock"), "jobs": [], "recent": recent}))
    sys.exit(0)
assert a[1] == "run"
with open(os.environ["Q_ARGS"], "w") as f:
    json.dump({"argv": a, "locked": os.environ.get("SLIDEV_STAGE_SHOTS_LOCKED")}, f)
cut = a.index("--")
name = a[a.index("--name") + 1]
if "--wait-max" in a[:cut]:
    print(f"queue: q7 did not start within --wait-max {a[a.index('--wait-max') + 1]} s (render lock pid 9); cancelled", file=sys.stderr)
    sys.exit(75)
print("queue: q7 queued, 1 ahead; render lock pid 9 (record, lppm) for 2m00s", file=sys.stderr)
env = dict(os.environ, **dict(x.split("=", 1) for x in [a[i + 1] for i, v in enumerate(a[:cut]) if v == "--env"]),
           SLIDEV_STAGE_SHOTS_LOCKED="/tmp/x.lock")
sub = time.time_ns()
code = subprocess.run(a[cut + 1:], env=env).returncode
json.dump([{"id": "q7", "name": name, "state": "done", "submitted_ns": sub, "start_ts": sub / 1e9 + 2.0,
            "end_ts": sub / 1e9 + 3.5}], open(state, "w"))
sys.exit(code)
'''


@pytest.fixture
def queue_env(env, tmp_path):
    b = tmp_path / "qbin"
    fake_bin(b, "slidev-videos", "")
    (b / "slidev-videos").write_text(FAKE_QUEUE.replace("#!PYTHON", "#!" + sys.executable))
    return {**path_with(b, env), "RENDER_QUEUE": "auto", "Q_STATE": str(tmp_path / "q.json"), "Q_ARGS": str(tmp_path / "q.args")}


def test_a_local_render_goes_through_the_queue_and_logs_its_wait(repo, queue_env, tmp_path):
    code, obj, err = talk(repo, "render", "--priority", "1", "--",
                          "sh", "-c", 'echo "slot=$TALK_RENDER_SLOT locked=$SLIDEV_STAGE_SHOTS_LOCKED"', env=queue_env)
    assert code == 0, err
    q = json.loads((tmp_path / "q.args").read_text())
    assert q["argv"][:8] == ["queue", "run", "--name", "render outreach", "--priority", "1", "--env", "TALK_RENDER_SLOT=local"]
    assert q["locked"] is None                                  # the submitter does not carry the slot's variable
    assert obj["lock"] is None and obj["argv"][1:3] == ["queue", "run"]
    log = Path(obj["log"]).read_text()
    assert "slot=local locked=/tmp/x.lock" in log                # the job ran in the slot the worker holds
    assert "queue: q7 queued, 1 ahead" in log                    # the queue's wait lines reach the log, not only stderr
    assert "# render wait: 2.0 s in the queue before job q7 started; it ran 1.5 s" in log


def test_the_queues_wait_max_exits_75(repo, queue_env):
    code, obj, err = talk(repo, "--wait-max", "5", "render", "--", "true", env=queue_env)
    assert code == 75 and "did not start the job within --wait-max 5 s" in obj["error"]


def test_without_a_queue_verb_the_render_lock_runs_it(repo, queue_env, tmp_path):
    for e in ({**queue_env, "Q_NONE": "1"}, {**queue_env, "RENDER_QUEUE": "0"}):
        code, obj, err = talk(repo, "render", "--", "true", env=e)
        assert code == 0 and obj["lock"] == str(tmp_path / "render.lock"), err
        assert "# render wait: 0 s, the slot" in Path(obj["log"]).read_text()
    assert not (tmp_path / "q.args").exists()


def test_talk_map_ids_writes_the_ids_file(repo, env):
    shutil.copy(ROOT / "scripts" / "talk_map.py", repo / "scripts" / "talk_map.py")
    r = subprocess.run([sys.executable, repo / "scripts" / "talk.py", "map", "opendata", "--ids"], cwd=repo, env=env,
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    ids = json.loads((repo / "talks" / TALK / "slides.ids.json").read_text())["slides"]
    assert len(ids) == 1 and ids[0]["id"].startswith("opendata-") and ids[0]["id"] in r.stdout
