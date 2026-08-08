# -*- coding: utf-8 -*-
"""
card_render.py — 排版卡渲染工具（Windows）
把一句话 / 几个要点 / 封面标题，渲染成微信文章配图 PNG。

不依赖付费 AI 生图 API：手写 HTML 模板 + 无头 Chrome 截图，文字精确、颜色统一。

用法示例（在 微信公众号运营/ 目录下运行）:
    # 金句卡（文内配图）
    python scripts/card_render.py --template quote --title "医生的成长，靠的不是经验堆砌" \
        --text "而是学习方法本身。" --sub "阿金 · 学习笔记"

    # 要点卡（3-5 条要点）
    python scripts/card_render.py --template bullets --title "本周 3 条学习收获" \
        --text "第一条|第二条|第三条"

    # 封面卡（900x383，微信封面比例 2.35:1）
    python scripts/card_render.py --template cover --title "心内科医生，都在偷偷学什么？"

    # 上传到微信 CDN（返回图片 URL，可放进 Markdown）
    python scripts/image_handler.py upload output/quote-01.png
"""
import argparse
import html
import subprocess
import sys
import uuid
from pathlib import Path

TEMPLATES_DIR = Path(__file__).parent.parent / "assets" / "cards"
OUTPUT_DIR = Path(__file__).parent.parent / "assets" / "cards" / "output"

# 候选 Chrome 路径（Windows 常见位置）
CHROME_CANDIDATES = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    str(Path.home() / "AppData" / "Local" / "Google" / "Chrome" / "Application" / "chrome.exe"),
    # Edge 作为兜底（同为 Chromium 内核）
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
]


def find_chrome() -> str:
    """定位本机可用的 Chrome/Edge 可执行文件。"""
    for p in CHROME_CANDIDATES:
        if Path(p).exists():
            return p
    # 兜底：试试系统 PATH
    import shutil
    for name in ("chrome", "msedge", "chromium"):
        found = shutil.which(name)
        if found:
            return found
    raise FileNotFoundError(
        "未找到 Chrome。请安装 Chrome，或修改 scripts/card_render.py 里的 CHROME_CANDIDATES。"
    )


def load_template(name: str) -> str:
    """加载卡片 HTML 模板。"""
    path = TEMPLATES_DIR / f"{name}.html"
    if not path.exists():
        raise FileNotFoundError(f"模板不存在: {path}")
    return path.read_text(encoding="utf-8")


def render_card(template_name: str, values: dict, out_path: Path, width: int, height: int) -> Path:
    """填充模板占位符 → 无头 Chrome 截图 → 输出 PNG。"""
    tpl = load_template(template_name)
    for key, val in values.items():
        safe = html.escape(str(val or ""))
        tpl = tpl.replace("{{" + key + "}}", safe)
    # 检查是否有未替换的占位符（防漏）
    leftovers = [k for k in values if "{{" + k + "}}" in tpl]
    if leftovers:
        print(f"  ⚠️ 提醒: 这些占位符没有在模板中找到: {leftovers}")

    html_path = OUTPUT_DIR / f"_card_{uuid.uuid4().hex[:8]}.html"
    html_path.write_text(tpl, encoding="utf-8")

    chrome = find_chrome()
    url = html_path.resolve().as_uri()  # Windows file:/// 路径
    cmd = [
        chrome,
        "--headless=new",
        "--lang=zh-CN",  # 强制中文语言环境，确保中英文字体正确选择
        "--hide-scrollbars",
        "--force-device-scale-factor=2",  # 2x 保证清晰度
        f"--window-size={width},{height}",
        f"--screenshot={out_path.resolve()}",
        url,
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if result.returncode != 0:
        html_path.unlink(missing_ok=True)
        raise RuntimeError(f"Chrome 截图失败: {result.stderr[:300]}")
    html_path.unlink(missing_ok=True)
    return out_path


def main():
    parser = argparse.ArgumentParser(description="排版卡渲染：HTML 模板 → 无头 Chrome 截图 → PNG")
    parser.add_argument("--template", choices=["quote", "bullets", "cover", "avatar",
                                              "hero", "verdict", "metrics", "checklist", "cta"],
                        default="quote",
                        help="卡片类型: quote=金句, bullets=要点, cover=封面, avatar=头像, "
                             "hero=开篇卡, verdict=判断卡, metrics=数据卡, checklist=清单卡, cta=行动卡")
    parser.add_argument("--title", default="", help="标题/主字段")
    parser.add_argument("--text", default="", help="正文/副字段。列表类用 | 分隔多条")
    parser.add_argument("--sub", default="", help="副标题/落款/脚注")
    parser.add_argument("--out", default="", help="输出 PNG 路径（默认 output/<template>-<随机>.png）")
    args = parser.parse_args()

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    if args.out:
        out_path = Path(args.out)
    else:
        out_path = OUTPUT_DIR / f"{args.template}-{uuid.uuid4().hex[:6]}.png"

    if args.template == "quote":
        values = {"TITLE": args.title, "QUOTE": args.text, "SUB": args.sub}
        render_card("quote", values, out_path, width=750, height=1000)
    elif args.template == "bullets":
        items = [x.strip() for x in args.text.split("|") if x.strip()]
        items_html = "\n".join(
            f'<li style="display:flex;align-items:flex-start;margin:26px 0;">'
            f'<span style="color:#e08a3c;font-weight:800;margin-right:18px;font-size:34px;'
            f'line-height:1;">✦</span>'
            f'<span style="font-size:31px;line-height:1.55;color:#27473c;font-weight:500;">{html.escape(x)}</span>'
            f'</li>' for x in items
        )
        values = {"TITLE": args.title, "ITEMS": items_html, "SUB": args.sub}
        render_card("bullets", values, out_path, width=750, height=1000)
    elif args.template == "cover":
        values = {"TITLE": args.title, "SUB": args.sub}
        render_card("cover", values, out_path, width=900, height=383)
    elif args.template == "avatar":
        values = {"NAME": args.title or "阿金", "TAGLINE": args.text or "AI 学习成长"}
        render_card("avatar", values, out_path, width=500, height=500)
    elif args.template == "hero":
        values = {"EYEBROW": args.sub or "阿金 · 深度笔记",
                  "TITLE": args.title, "SUBTITLE": args.text}
        render_card("hero", values, out_path, width=750, height=900)
    elif args.template == "verdict":
        values = {"VERDICT": args.text or args.title}
        render_card("verdict", values, out_path, width=750, height=560)
    elif args.template == "metrics":
        rows = [x.strip() for x in args.text.split("|") if x.strip()]
        rows_html = "\n".join(
            f'<div class="metric-row">'
            f'<span class="number">{html.escape(part)}</span>'
            f'<span class="desc">{html.escape(desc)}</span>'
            f'</div>'
            for part, desc in (_parse_metric(r) for r in rows)
        )
        values = {"TITLE": args.title, "METRICS": rows_html}
        render_card("metrics", values, out_path, width=750, height=720)
    elif args.template == "checklist":
        items = [x.strip() for x in args.text.split("|") if x.strip()]
        items_html = "\n".join(
            f'<div class="item">'
            f'<div class="check">✓</div>'
            f'<div class="text">{html.escape(x)}</div>'
            f'</div>' for x in items
        )
        values = {"TITLE": args.title, "ITEMS": items_html}
        render_card("checklist", values, out_path, width=750, height=860)
    elif args.template == "cta":
        values = {"TITLE": args.title, "SUBTITLE": args.text}
        render_card("cta", values, out_path, width=750, height=480)

    print(f"OK, card saved: {out_path}")


def _parse_metric(text: str):
    """解析数据卡条目。格式：'数字 单位 | 说明' 或 '数字|说明'。"""
    parts = text.split("|")
    if len(parts) == 2:
        return parts[0].strip(), parts[1].strip()
    # 单条：数字在前说明在后
    return parts[0].strip(), ""


if __name__ == "__main__":
    main()
