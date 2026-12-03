"""動画ツールの検査（ffmpeg・読み上げ・ネット不要）。

render.py は読み込むと描画が始まるので import しない。ソースを解析し、台本・設定・トークン・ロゴの対応を確かめる。
色は dist/tokens.json（`node scripts/build-tokens.mjs` で作る）を使う。CI はテストの前に作る。
通しの確認は `RVG_PREVIEW=1 video/run.sh`（場面ごとに PNG を1枚）で、CI は全ブランド・全テーマで実行する。
"""

import ast
import json
import re
from pathlib import Path

import pytest

VIDEO = Path(__file__).resolve().parents[1]
ROOT = VIDEO.parent
CONFIGS = sorted(VIDEO.glob("config*.json"))
CFG = json.loads((VIDEO / "config.json").read_text(encoding="utf-8"))

# 場面の種類ごとの必須項目（どの場面にも "lines" が要る）
SCENES = {
    "title": ["title"],
    "flow": ["title", "rows"],
    "step": ["step", "title"],
    "shot": ["img", "tag", "title"],
    "end": [],
}


@pytest.fixture(scope="module")
def dist():
    path = VIDEO / CFG["tokens"]
    if not path.exists():
        pytest.fail(f"{path} がありません。先に `node scripts/build-tokens.mjs` を実行してください")
    return json.loads(path.read_text(encoding="utf-8"))


def test_scripts_parse():
    for name in ["render.py", "tts.py", "tts_silent.py"]:
        ast.parse((VIDEO / name).read_text(encoding="utf-8"))


def test_render_knows_every_scene():
    src = (VIDEO / "render.py").read_text(encoding="utf-8")
    m = re.search(r"SC\s*=\s*dict\((.*?)\)", src, re.S)
    assert m, "scene table SC=dict(...) not found"
    assert set(re.findall(r"(\w+)\s*=\s*sc_", m.group(1))) == set(SCENES)


def test_render_roles_exist_in_every_theme(dist):
    """render.py が使う {theme.x} は、全ブランド・全テーマで単色（#RRGGBB）として存在する。"""
    src = (VIDEO / "render.py").read_text(encoding="utf-8")
    used = set(re.findall(r'"\{theme\.([\w-]+)\}"', src))
    assert used, "no theme roles found in render.py"
    for slug, brand in dist["brands"].items():
        for theme in ("light", "dark"):
            tokens = brand["themes"][theme]["tokens"]
            for name in used:
                assert re.fullmatch(r"#[0-9A-Fa-f]{6}", tokens.get(name, "")), (slug, theme, name)


def colour_ok(value, brand, theme):
    if isinstance(value, list):
        return len(value) == 3
    m = re.fullmatch(r"\{(theme|palette)\.([\w-]+)\}", value)
    if not m:
        return re.fullmatch(r"#[0-9A-Fa-f]{6}", value) is not None
    if m.group(1) == "palette":
        return m.group(2) in brand["palette"]
    return re.fullmatch(r"#[0-9A-Fa-f]{6}", brand["themes"][theme]["tokens"].get(m.group(2), "")) is not None


@pytest.mark.parametrize("path", CONFIGS, ids=lambda p: p.name)
def test_config_colours_resolve_for_every_brand(path, dist):
    """設定の色は、RVG_BRAND / RVG_THEME でどのブランド・テーマに切り替えても解決できる。"""
    cfg = json.loads(path.read_text(encoding="utf-8"))
    assert cfg.get("brand", "robo-coop") in dist["brands"]
    assert cfg.get("theme", "light") in ("light", "dark")
    colours = [st["color"] for st in cfg.get("statuses", {}).values()] + list(cfg.get("colors", {}).values())
    for st in cfg.get("statuses", {}).values():
        assert st["label"]
    for slug, brand in dist["brands"].items():
        for theme in ("light", "dark"):
            for v in colours:
                assert colour_ok(v, brand, theme), (path.name, slug, theme, v)


def test_every_brand_has_the_logo_lockup(dist):
    manifest = json.loads((VIDEO / CFG["logos"]).read_text(encoding="utf-8"))
    lockup = CFG.get("logo_lockup", "horizontal")
    for slug in dist["brands"]:
        entry = manifest["brands"][slug]["lockups"][lockup]
        for side in ("onLight", "onDark"):
            assert (ROOT / entry[side]).exists(), (slug, side)


@pytest.mark.parametrize("path", CONFIGS, ids=lambda p: p.name)
def test_config_paths_and_format(path):
    cfg = json.loads(path.read_text(encoding="utf-8"))
    assert cfg.get("format", "portrait") in ("portrait", "landscape")
    assert (VIDEO / cfg["script"]).exists()
    assert (VIDEO / cfg["logos"]).exists()
    assert (ROOT / "scripts" / "build-tokens.mjs").exists()


def test_formats():
    src = (VIDEO / "render.py").read_text(encoding="utf-8")
    assert '"portrait": (720, 1280)' in src and '"landscape": (1280, 720)' in src


@pytest.mark.parametrize("path", sorted((VIDEO / "examples").glob("*.json")), ids=lambda p: p.name)
def test_examples_match_scenes(path):
    script = json.loads(path.read_text(encoding="utf-8"))
    assert script
    for i, sc in enumerate(script):
        where = f"{path.name}[{i}]"
        assert sc["scene"] in SCENES, where
        for k in SCENES[sc["scene"]] + ["lines"]:
            assert k in sc, (where, k)
        assert sc["lines"] and all(l["sub"] for l in sc["lines"]), where
        used = [sc.get("status")] + sc.get("statuses", []) + [r.get("status") for r in sc.get("rows", [])]
        for s in filter(None, used):
            assert s in CFG["statuses"], (where, s)
        if sc["scene"] == "end":
            assert all(r.get("status") for r in sc.get("rows", [])), where
        if "box" in sc:
            x0, y0, x1, y1 = sc["box"]
            assert x0 < x1 and y0 < y1, where
