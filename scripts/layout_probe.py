#!/usr/bin/env python3
"""layout_probe.py — 版面骨架量测脚本（ANALYSIS-20261209-01 机制调试段执行件）。

【已退役 2026-12-10】本件为 atlas-playground 自养靶场实验底稿（机制调试段执行件），**已被正式件取代**：
生产通道 = Atlas `scripts/gen_layout_spec.py`（RFC-20261209-02 / D223）。
保留原因 = 实验取证底稿（五判据实测 + 变异 4/4 记录见 atlas `archive/2026-12-09/layout-skeleton-pilot/`）。
**不再维护、不入装配集**；如需复跑实验，直接运行本件（依赖不变）。

独立实验件：**不入装配集、不进契约、不被 atlas_check 消费**（方案 §5.3 硬边界）。
读 `product/layout/*.md` 骨架声明 → 起静态服务 → Playwright 采样 boundingBox →
验区块关系（序关系/包含/不溢出）→ 三类红计数 → JSON 落盘。

三类红口径（方案 §5.2 判据 3，评审 M1）：
  ① judge_defect   判据/脚本缺陷（解析失败、关系词表外、采样不稳）
  ② anchor_missing 锚点缺席（区块绑定的 testid 定位不到 / 零尺寸不可见）
  ③ geometry_fail  几何关系不成立（只有这一类计误红）

用法：
    python3 scripts/layout_probe.py --site site --url-root / --viewport 1280x800
退出码：0 全绿；1 存在③类红；2 ①类错（脚本/判据缺陷）。
"""
from __future__ import annotations

import argparse
import functools
import json
import re
import sys
import time
from dataclasses import dataclass, field
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path

PKG = Path(__file__).resolve().parent.parent
OUT_DIR = PKG / ".adapter-out"
LAST_JSON = OUT_DIR / "layout-probe-last.json"
HIST_JSONL = OUT_DIR / "layout-probe-history.jsonl"

# 关系词表（封闭；陌生词 = ①类错并中止，不静默吸收）
REL_WORDS = {"上方": "above", "下方": "below", "左边": "left-of", "右边": "right-of", "内": "inside"}
BLOCK_RE = re.compile(r"^区块:\s*(\S+)\s*=\s*([A-Za-z0-9_-]+)\s*$")
REL_RE = re.compile(r"^(\S+)\s+在\s+(\S+)\s+(上方|下方|左边|右边|内)$")
LAYOUT_RE = re.compile(r"^layout:\s*(\S+)\s*$")
TOL = 1.0  # 几何容差（px），吸收亚像素舍入


@dataclass
class Skeleton:
    page: str = ""
    blocks: dict[str, str] = field(default_factory=dict)   # 名 -> testid
    relations: list[tuple[str, str, str]] = field(default_factory=list)  # (a, b, 词)


def parse_skeleton(md_path: Path) -> tuple[Skeleton, list[str]]:
    """解析骨架声明。返回 (骨架, ①类错误列表)。代码围栏内行生效，词表外中止。"""
    sk = Skeleton()
    errors: list[str] = []
    in_fence = False
    for raw in md_path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if line.startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence or not line or line.startswith("#") or line.startswith(">"):
            continue
        if m := LAYOUT_RE.match(line):
            sk.page = m.group(1)
            continue
        if m := BLOCK_RE.match(line):
            sk.blocks[m.group(1)] = m.group(2)
            continue
        if m := REL_RE.match(line):
            a, b, w = m.group(1), m.group(2), m.group(3)
            sk.relations.append((a, b, w))
            continue
        errors.append(f"{md_path.name}: 词表外行（中止不静默吸收）: {raw!r}")
    return sk, errors


def judge(a: dict, b: dict, rel: str) -> tuple[bool, str]:
    """几何关系判定。a/b 为 boundingBox dict。返回 (成立?, 说明)。"""
    kind = REL_WORDS[rel]
    if kind == "above":
        ok = a["y"] + a["height"] <= b["y"] + TOL
    elif kind == "below":
        ok = a["y"] >= b["y"] + b["height"] - TOL
    elif kind == "left-of":
        ok = a["x"] + a["width"] <= b["x"] + TOL
    elif kind == "right-of":
        ok = a["x"] >= b["x"] + b["width"] - TOL
    elif kind == "inside":
        ok = (a["x"] >= b["x"] - TOL and a["y"] >= b["y"] - TOL
              and a["x"] + a["width"] <= b["x"] + b["width"] + TOL
              and a["y"] + a["height"] <= b["y"] + b["height"] + TOL)
    else:  # 词表守卫，理论不可达
        return False, f"未知关系 {rel}"
    return ok, f"a={a} b={b}"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--layout-dir", default=str(PKG / "product" / "layout"))
    ap.add_argument("--site", default=str(PKG / "site"), help="静态站点根")
    ap.add_argument("--url-root", default="/", help="站点内被测页路径")
    ap.add_argument("--viewport", default="1280x800")
    args = ap.parse_args()

    from playwright.sync_api import sync_playwright  # 全局 Python Playwright

    vw, vh = (int(n) for n in args.viewport.split("x"))
    report: dict = {"viewport": [vw, vh], "pages": [], "counts": {k: 0 for k in
                    ("judge_defect", "anchor_missing", "geometry_fail", "passed")}}

    md_files = sorted(p for p in Path(args.layout_dir).glob("*.md") if p.name != "README.md")  # README=协议文档，显式豁免非静默
    if not md_files:
        print(f"FAIL①: {args.layout_dir} 无骨架声明", file=sys.stderr)
        return 2

    handler = functools.partial(SimpleHTTPRequestHandler, directory=args.site)
    server = HTTPServer(("127.0.0.1", 0), handler)
    port = server.server_address[1]
    import threading as _threading
    _threading.Thread(target=server.serve_forever, daemon=True).start()

    with sync_playwright() as pw:
        launch_kw: dict = {}
        try:
            pw.chromium.launch(headless=True).close()
        except Exception:
            # Python 包自带浏览器二进制缺失 ⇒ 兜底用缓存中已有版本（atlas E2E Node 侧装的）
            import glob as _glob
            hits = sorted(_glob.glob(str(Path.home() / "Library/Caches/ms-playwright/chromium-*/chrome-mac*/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing")))
            if not hits:
                raise
            launch_kw["executable_path"] = hits[-1]
        browser = pw.chromium.launch(headless=True, **launch_kw)
        page = browser.new_page(viewport={"width": vw, "height": vh})
        try:
            for md in md_files:
                sk, perr = parse_skeleton(md)
                if not sk.page and not sk.blocks:
                    perr = perr or [f"{md.name}: 无骨架声明（非消费文件混入声明目录?）"]
                entry: dict = {"page": sk.page or md.stem, "relations": [], "blocks": len(sk.blocks)}
                if perr:
                    for e in perr:
                        entry.setdefault("judge_defects", []).append(e)
                    report["counts"]["judge_defect"] += len(perr)
                    report["pages"].append(entry)
                    continue

                # 页面路由：骨架 page 名 → /<page>.html；home/索引页走 --url-root（兼容单 index 形态）
                url_path = args.url_root if sk.page in ("", "home", "index") else f"/{sk.page}.html"
                page.goto(f"http://127.0.0.1:{port}{url_path}", wait_until="networkidle")
                page.wait_for_timeout(300)

                # 稳定采样：连续两次全量 boundingBox 一致才算稳定（动画/懒加载防线）
                def snapshot() -> dict:
                    return page.evaluate("""(tids) => Object.fromEntries(tids.map(t => {
                        const el = document.querySelector(`[data-testid="${t}"]`);
                        if (!el) return [t, null];
                        const r = el.getBoundingClientRect();
                        return [t, {x: r.x, y: r.y, width: r.width, height: r.height}];
                    }))""", list(sk.blocks.values()))

                boxes = snapshot()
                stable = False
                for _ in range(10):  # 至多 10 轮 ×300ms
                    page.wait_for_timeout(300)
                    nxt = snapshot()
                    if nxt == boxes:
                        stable = True
                        break
                    boxes = nxt
                if not stable:
                    entry["judge_defects"] = ["连续 10 轮采样几何不稳定"]
                    report["counts"]["judge_defect"] += 1
                    report["pages"].append(entry)
                    continue

                by_tid = {tid: name for name, tid in sk.blocks.items()}

                # ② 锚点缺席：定位不到 / 零尺寸（含 display:none / hidden）
                for name, tid in sk.blocks.items():
                    box = boxes.get(tid)
                    if box is None or box["width"] <= 0 or box["height"] <= 0:
                        entry.setdefault("anchor_missing", []).append(f"{name}={tid}")
                        report["counts"]["anchor_missing"] += 1
                    elif box["x"] + box["width"] > vw + TOL:
                        # 隐式检查：水平溢出视口（垂直方向页面可滚动，不查）
                        entry.setdefault("anchor_missing", []).append(
                            f"{name}={tid} (水平溢出: right={box['x'] + box['width']:.0f} > {vw})")
                        report["counts"]["anchor_missing"] += 1

                # ③ 几何关系判定（只对两侧锚点均健康的关系统计）
                for a_name, b_name, rel in sk.relations:
                    a_tid, b_tid = sk.blocks.get(a_name), sk.blocks.get(b_name)
                    if a_tid is None or b_tid is None:
                        continue  # 关系引用未声明区块 = 解析期已漏，补①计数
                    a_box, b_box = boxes.get(a_tid), boxes.get(b_tid)
                    missing = [n for n, t, bx in ((a_name, a_tid, a_box), (b_name, b_tid, b_box))
                               if bx is None or bx["width"] <= 0 or bx["height"] <= 0]
                    if missing:
                        continue  # ②已计，③不计（M1：只有几何本身不成立才计误红）
                    ok, detail = judge(a_box, b_box, rel)
                    entry["relations"].append(
                        {"rel": f"{a_name} 在 {b_name} {rel}", "ok": ok,
                         "detail": None if ok else detail})
                    report["counts"]["passed" if ok else "geometry_fail"] += 1

                report["pages"].append(entry)
        finally:
            browser.close()
            server.server_close()

    OUT_DIR.mkdir(exist_ok=True)
    LAST_JSON.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    with HIST_JSONL.open("a", encoding="utf-8") as f:
        f.write(json.dumps({"ts": time.strftime("%Y-%m-%dT%H:%M:%S"), **report}, ensure_ascii=False) + "\n")

    c = report["counts"]
    print(f"blocks/pass/②锚缺/③几何红/①缺陷 = "
          f"{sum(len(p.get('anchor_missing', [])) for p in report['pages'])}锚缺 {c['passed']}绿 "
          f"{c['anchor_missing']} {c['geometry_fail']} {c['judge_defect']}")
    for p in report["pages"]:
        for r in p.get("relations", []):
            if not r["ok"]:
                print(f"  红: [{p['page']}] {r['rel']}")
        for m in p.get("anchor_missing", []):
            print(f"  锚缺: [{p['page']}] {m}")
        for d in p.get("judge_defects", []):
            print(f"  ①: {d}")
    # 红信号 = ③几何不成立 ∪ ②锚点缺席/溢出（变异检出要求任一类见红都算红，机制段实测修订）
    return 1 if (c["geometry_fail"] or c["anchor_missing"]) else (2 if c["judge_defect"] else 0)


if __name__ == "__main__":
    sys.exit(main())
