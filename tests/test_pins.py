"""`talk bump-toolkit`: the talks' addon pins, env.yaml's pip entry and the
scaffolder's ADDONS_REF move together, and only to release tags."""
from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

from conftest import SHA, seed_tree, sh, talk

# where the scaffolder pins today: a talk pinned there is one --active moves
SCAFFOLD_REF = re.search(r'ADDONS_REF = "([^"]+)"', (Path(__file__).parents[1] / "scripts" / "new_talk.py").read_text()).group(1)

TALKS = {
    "2099_10_00_Stage": (SHA, True),          # upcoming, on the stage: --active
    "2099_11_05_Plain": (SCAFFOLD_REF, False),    # upcoming, pinned where the scaffolder is: --active
    "2099_12_01_Older": ("v0.3.3", False),    # upcoming, but on an older toolkit on purpose
    "2020_01_01_PastStage": (SHA, True),      # delivered: never --active
}


@pytest.fixture
def tree(tmp_path, env):
    root = tmp_path / "tree"
    seed_tree(root, TALKS)
    sh(["git", "init", "-q", "-b", "main"], root, env)
    return root


def pins(root, name):
    deps = json.loads((root / "talks" / name / "package.json").read_text())["devDependencies"]
    return {k: v.split("#", 1)[1] for k, v in deps.items()}


def snapshot(root):
    return {p: p.read_bytes() for p in root.rglob("*") if p.is_file() and ".git" not in p.parts
            and "__pycache__" not in p.parts}


def test_dry_run_prints_the_diff_and_writes_nothing(tree, env):
    before = snapshot(tree)
    code, obj, _ = talk(tree, "bump-toolkit", "v0.6.0", "--active", "--dry-run", env=env)
    assert code == 0 and obj["dry_run"] is True and obj["written"] == []
    assert obj["talks"] == ["2099_10_00_Stage", "2099_11_05_Plain"]
    files = sorted({c["file"] for c in obj["changes"]})
    assert files == ["env.yaml", "scripts/new_talk.py", "talks/2099_10_00_Stage/package.json",
                     "talks/2099_11_05_Plain/package.json"]
    stage = [c for c in obj["changes"] if c["file"] == "talks/2099_10_00_Stage/package.json"]
    assert {(c["what"], c["before"], c["after"]) for c in stage} == {
        ("slidev-addon-videos", SHA, "v0.6.0"), ("slidev-addon-stage", SHA, "v0.6.0")}
    assert snapshot(tree) == before


def test_bump_rewrites_both_pins_env_and_scaffolder(tree, env):
    code, obj, _ = talk(tree, "bump-toolkit", "v0.6.0", "--talk", "stage", env=env)
    assert code == 0 and obj["talks"] == ["2099_10_00_Stage"]
    assert pins(tree, "2099_10_00_Stage") == {"slidev-addon-videos": "v0.6.0", "slidev-addon-stage": "v0.6.0&path:/packages/stage"}
    assert pins(tree, "2020_01_01_PastStage")["slidev-addon-stage"].startswith(SHA)    # untouched
    assert "slidev-videos@v0.6.0" in (tree / "env.yaml").read_text()
    assert 'ADDONS_REF = "v0.6.0"' in (tree / "scripts" / "new_talk.py").read_text()
    assert sorted(obj["written"]) == ["env.yaml", "scripts/new_talk.py", "talks/2099_10_00_Stage/package.json"]
    code, obj, _ = talk(tree, "bump-toolkit", "v0.6.0", "--talk", "stage", env=env)
    assert code == 0 and obj["changes"] == []                                           # idempotent


def test_without_talks_only_env_and_scaffolder_move(tree, env):
    code, obj, _ = talk(tree, "bump-toolkit", "v0.6.0", "--dry-run", env=env)
    assert code == 0 and obj["talks"] == [] and "note" in obj
    assert sorted({c["file"] for c in obj["changes"]}) == ["env.yaml", "scripts/new_talk.py"]


def test_env_pin_with_an_extra_moves_and_keeps_it(tree, env):
    # env.yaml pins the CLI with the pptx extra (python-pptx for `slidev-videos pptx`)
    env_yaml = tree / "env.yaml"
    env_yaml.write_text(env_yaml.read_text().replace("slidev-videos @", "slidev-videos[pptx] @"))
    code, obj, _ = talk(tree, "bump-toolkit", "v0.6.0", env=env)
    assert code == 0 and "env.yaml" in obj["written"]
    assert '"slidev-videos[pptx] @ git+https://github.com/MindaugasSarpis/slidev-videos@v0.6.0"' in env_yaml.read_text()


@pytest.mark.parametrize("ref", [SHA, SHA[:7]])
def test_bare_shas_need_allow_sha(tree, env, ref):
    code, obj, _ = talk(tree, "bump-toolkit", ref, "--active", "--dry-run", env=env)
    assert code == 2 and "--allow-sha" in obj["error"]
    code, obj, _ = talk(tree, "bump-toolkit", ref, "--active", "--dry-run", "--allow-sha", env=env)
    assert code == 0 and obj["changes"]


@pytest.mark.parametrize("ref", ["latest", "0.6.0", "v0.6"])
def test_refs_that_are_not_tags(tree, env, ref):
    code, obj, _ = talk(tree, "bump-toolkit", ref, "--dry-run", env=env)
    assert code == 2 and "vX.Y.Z" in obj["error"]


def test_talk_and_active_together(tree, env):
    code, obj, _ = talk(tree, "bump-toolkit", "v0.6.0", "--talk", "stage", "--active", env=env)
    assert code == 2


# ---- pin --visuals: the library's own pin and tags (T2 of the LPPM harvest)

VISUALS = "github:MindaugasSarpis/slidev-videos#visuals-v0.8.1&path:/packages/visuals"


@pytest.fixture
def od_visuals(repo, env):
    code, obj, err = talk(repo, "open", "opendata", "--no-install", env=env)
    assert code == 0, err
    wt = repo / ".claude" / "worktrees" / "opendata"
    pkg_path = wt / "talks" / "2026_10_00_OpenData" / "package.json"
    pkg = json.loads(pkg_path.read_text())
    pkg["devDependencies"]["slidev-addon-visuals"] = VISUALS
    pkg_path.write_text(json.dumps(pkg, indent=2) + "\n")
    sh(["git", "commit", "-q", "-am", "the library"], wt, env)
    return wt, pkg_path


def test_pin_visuals_moves_only_slidev_addon_visuals(od_visuals, env):
    wt, pkg_path = od_visuals
    before = json.loads(pkg_path.read_text())["devDependencies"]
    code, obj, err = talk(wt, "pin", "opendata", "--visuals", "visuals-v0.9.0", "--no-install", cwd=wt, env=env)
    assert code == 0, err
    after = json.loads(pkg_path.read_text())["devDependencies"]
    assert after["slidev-addon-visuals"] == VISUALS.replace("visuals-v0.8.1", "visuals-v0.9.0")
    assert after["slidev-addon-stage"] == before["slidev-addon-stage"] and after["slidev-addon-videos"] == before["slidev-addon-videos"]
    assert [(c["what"], c["before"], c["after"]) for c in obj["changes"]] == [("slidev-addon-visuals", "visuals-v0.8.1", "visuals-v0.9.0")]
    # the default talk, and both moves in one go
    code, obj, err = talk(wt, "pin", "v0.6.0", "--visuals", "visuals-v0.9.1", "--no-install", cwd=wt, env=env)
    assert code == 0, err
    assert {c["what"]: c["after"] for c in obj["changes"]} == {"slidev-addon-videos": "v0.6.0", "slidev-addon-stage": "v0.6.0",
                                                               "slidev-addon-visuals": "visuals-v0.9.1"}


def test_a_visuals_tag_is_refused_for_the_stage_pin(od_visuals, env):
    wt, pkg_path = od_visuals
    before = pkg_path.read_bytes()
    code, obj, _ = talk(wt, "pin", "opendata", "visuals-v0.9.0", "--no-install", cwd=wt, env=env)
    assert code == 2 and "--visuals visuals-v0.9.0" in obj["error"]
    code, obj, _ = talk(wt, "pin", "opendata", "--visuals", "v0.9.0", "--no-install", cwd=wt, env=env)
    assert code == 2 and "toolkit tag" in obj["error"]
    code, obj, _ = talk(wt, "pin", "opendata", "--visuals", "0.9.0", "--no-install", cwd=wt, env=env)
    assert code == 2 and "visuals-vX.Y.Z" in obj["error"]
    assert pkg_path.read_bytes() == before


def test_pin_visuals_needs_a_visuals_pin(repo, env):
    code, obj, err = talk(repo, "open", "opendata", "--no-install", env=env)
    wt = repo / ".claude" / "worktrees" / "opendata"
    code, obj, _ = talk(wt, "pin", "opendata", "--visuals", "visuals-v0.9.0", "--no-install", cwd=wt, env=env)
    assert code == 1 and "no github: slidev-addon-visuals pin" in obj["error"]
