"""自動更新のコミットが、サイトの公開まで届くことを守る。

GITHUB_TOKEN で push したコミットは、GitHub の仕様で他のワークフローを起動しない
（例外は workflow_dispatch と repository_dispatch だけ）。build.yml の `paths:` に
data/ のファイルを並べても、それを書き換えるのがボットなら公開は1回も動かない。
2026-12-10 まで614回の公開のうち、自動更新が起動した回は0回だった。
"""
from pathlib import Path

import yaml

WORKFLOWS = Path(__file__).resolve().parent.parent / ".github" / "workflows"
DISPATCH = "gh workflow run build.yml"


def _load(name):
    data = yaml.safe_load((WORKFLOWS / name).read_text(encoding="utf-8"))
    # YAML 1.1 では `on` が真偽値の True として読まれる
    data["on"] = data.pop(True, data.get("on"))
    return data


def _steps(workflow):
    return [s for job in workflow["jobs"].values() for s in job.get("steps", [])]


def _added_paths(workflow):
    """`git add` しているパス（ディレクトリは末尾 `/` のまま）"""
    paths = []
    for step in _steps(workflow):
        for line in step.get("run", "").splitlines():
            if line.strip().startswith("git add "):
                paths += line.split()[2:]
    return paths


def _covers(added, target):
    return added == target or (added.endswith("/") and target.startswith(added))


def _site_data():
    return [p for p in _load("build.yml")["on"]["push"]["paths"] if p.startswith("data/")]


def _writers():
    """サイトに載るデータを書き換えてコミットするワークフロー → そのデータ"""
    found = {}
    for path in sorted(WORKFLOWS.glob("*.yml")):
        added = _added_paths(_load(path.name))
        hits = [t for t in _site_data() if any(_covers(a, t) for a in added)]
        if hits:
            found[path.name] = hits
    return found


def test_サイトに載るデータを書くワークフローを見つけられている():
    assert _writers() == {
        "tracker.yml": ["data/tracker/news.json", "data/tracker/media_news.json"],
        "videos.yml": ["data/videos/videos.json"],
    }


def test_公開のワークフローは呼び出しで起動できる():
    assert "workflow_dispatch" in _load("build.yml")["on"]


def test_データを書き換えたワークフローは公開を呼び出す():
    for name, data in _writers().items():
        workflow = _load(name)
        assert workflow["permissions"].get("actions") == "write", f"{name}: 呼び出す権限が無い"

        steps = _steps(workflow)
        commit = next(i for i, s in enumerate(steps) if "git push" in s.get("run", ""))
        calls = [i for i, s in enumerate(steps) if DISPATCH in s.get("run", "")]
        assert calls, f"{name}: 公開を呼び出していない"
        # push の前に呼ぶと、古い中身のまま公開される
        assert calls[0] > commit, f"{name}: 公開の呼び出しが push より前にある"

        call = steps[calls[0]]
        assert "GH_TOKEN" in call.get("env", {}), f"{name}: gh に渡すトークンが無い"
        # 呼び出しに失敗したら赤くする。黙って通すと「公開だけ止まる」に戻る
        assert not call.get("continue-on-error"), f"{name}: 失敗を握り潰している"

        # サイトに載るデータが全部、公開するかどうかの判定に入っている
        assert call["if"] == f"steps.{steps[commit]['id']}.outputs.site_changed == 'true'"
        for target in data:
            assert target in steps[commit]["run"], f"{name}: {target} の変化を見ていない"
