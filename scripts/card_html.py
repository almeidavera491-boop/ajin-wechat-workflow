# -*- coding: utf-8 -*-
"""
card_html.py — 模块卡 HTML 组件生成器

把 hero/verdict/metrics/checklist/cta 等「模块卡」生成为**内联 HTML 片段**，
而非 PNG 图片。这样：
  - 不经过图片转码 → 彻底解决英文乱码
  - 文字可复制、可编辑
  - 粘贴进微信编辑器不掉格式

关键规则（来自微信平台红线 + gzh-design-skill 经验）：
  - 样式全部内联 style
  - 所有文字节点用 <span leaf="">文字</span> 包裹（否则粘贴后样式丢失）
  - 不用 <style>/<script>/<div>/class/id/position:fixed/absolute/grid
  - 可用 <section>/<p>/<span>/<strong>/<img>/display:flex/linear-gradient

用法（在 python 里调用）：
    from card_html import hero_card, verdict_card, metrics_card, checklist_card, cta_card
    html = verdict_card("质疑 AI，不是保守，而是责任")
"""
import html as _html


def _w(text: str, style: str) -> str:
    """包一个 span leaf 文本节点。"""
    return f'<span style="{style}"><span leaf="">{_html.escape(text)}</span></span>'


def hero_card(title: str, subtitle: str = "", eyebrow: str = "阿金 · 深度笔记") -> str:
    """开篇卡：暖橙标签 + 大标题 + 副标题。"""
    parts = [
        f'<section style="margin:24px 0;border-radius:16px;'
        f'background:linear-gradient(160deg,#eaf4f0 0%,#f7fbf9 100%);'
        f'padding:32px 28px;position:relative;overflow:hidden;">',
        f'<span style="display:inline-block;background:#e08a3c;color:#ffffff;'
        f'font-size:13px;font-weight:700;letter-spacing:2px;padding:4px 14px;'
        f'border-radius:6px;margin-bottom:16px;"><span leaf="">{_html.escape(eyebrow)}</span></span>',
        f'<p style="margin:0;font-size:22px;font-weight:800;color:#12372a;'
        f'line-height:1.45;letter-spacing:1px;"><span leaf="">{_html.escape(title)}</span></p>',
    ]
    if subtitle:
        parts.append(
            f'<p style="margin:12px 0 0;font-size:15px;font-weight:500;color:#5a756b;'
            f'line-height:1.6;"><span leaf="">{_html.escape(subtitle)}</span></p>'
        )
    parts.append('</section>')
    return "".join(parts)


def verdict_card(text: str, label: str = "我的判断") -> str:
    """判断卡：深青底 + 标签 + 金句。"""
    return (
        f'<section style="margin:24px 0;border-radius:14px;'
        f'background:linear-gradient(135deg,#12372a 0%,#1f6f5f 100%);'
        f'padding:28px 26px;position:relative;overflow:hidden;">'
        f'<span style="display:inline-block;width:36px;height:4px;'
        f'background:#e08a3c;border-radius:2px;margin-bottom:14px;"></span>'
        f'<p style="margin:0 0 10px;font-size:12px;font-weight:700;color:rgba(255,255,255,0.75);'
        f'letter-spacing:3px;"><span leaf="">{_html.escape(label)}</span></p>'
        f'<p style="margin:0;font-size:20px;font-weight:800;color:#ffffff;'
        f'line-height:1.5;text-shadow:0 2px 10px rgba(0,0,0,0.12);">'
        f'<span leaf="">{_html.escape(text)}</span></p>'
        f'</section>'
    )


def metrics_card(title: str, rows: list) -> str:
    """数据卡：标题 + 多行「数字 | 说明」。rows 是 (number, desc) 元组列表。"""
    parts = [
        f'<section style="margin:24px 0;border-radius:14px;'
        f'background:linear-gradient(160deg,#f7fbf9 0%,#eaf4f0 100%);'
        f'padding:26px 26px;border:1px solid #dcebe4;">',
        f'<p style="margin:0;font-size:16px;font-weight:800;color:#12372a;">'
        f'<span leaf="">{_html.escape(title)}</span></p>',
        f'<span style="display:inline-block;width:40px;height:3px;'
        f'background:#e08a3c;border-radius:2px;margin:12px 0 18px;"></span>',
    ]
    for num, desc in rows:
        parts.append(
            f'<section style="display:flex;align-items:baseline;padding:14px 0;'
            f'border-bottom:1px solid #dcebe4;">'
            f'<span style="font-size:30px;font-weight:800;color:#1f6f5f;'
            f'font-variant-numeric:tabular-nums;min-width:110px;line-height:1;">'
            f'<span leaf="">{_html.escape(num)}</span></span>'
            f'<span style="font-size:15px;color:#3d5a4e;margin-left:16px;line-height:1.5;">'
            f'<span leaf="">{_html.escape(desc)}</span></span>'
            f'</section>'
        )
    parts.append('</section>')
    return "".join(parts)


def checklist_card(title: str, items: list) -> str:
    """清单卡：标题 + 绿勾选框行动项。items 是字符串列表。"""
    parts = [
        f'<section style="margin:24px 0;border-radius:14px;'
        f'background:linear-gradient(160deg,#f7fbf9 0%,#eaf4f0 100%);'
        f'padding:26px 26px;border:1px solid #dcebe4;">',
        f'<p style="margin:0;font-size:16px;font-weight:800;color:#12372a;">'
        f'<span leaf="">{_html.escape(title)}</span></p>',
        f'<span style="display:inline-block;width:40px;height:3px;'
        f'background:#e08a3c;border-radius:2px;margin:12px 0 18px;"></span>',
    ]
    for i, item in enumerate(items, 1):
        parts.append(
            f'<section style="display:flex;align-items:flex-start;margin:14px 0;">'
            f'<span style="width:24px;height:24px;border-radius:6px;background:#1f6f5f;'
            f'color:#fff;font-size:14px;font-weight:800;display:flex;align-items:center;'
            f'justify-content:center;flex-shrink:0;margin-right:12px;margin-top:2px;">'
            f'<span leaf="">{_html.escape(str(i))}</span></span>'
            f'<span style="font-size:15px;color:#27473c;line-height:1.55;">'
            f'<span leaf="">{_html.escape(item)}</span></span>'
            f'</section>'
        )
    parts.append('</section>')
    return "".join(parts)


def cta_card(title: str, subtitle: str = "") -> str:
    """行动卡：深青底 + 号召语 + 点赞/收藏/转发。"""
    actions = ""
    actions_html = (
        f'<span style="display:inline-block;background:#ffffff;color:#1f6f5f;'
        f'font-size:12px;font-weight:700;padding:5px 16px;border-radius:20px;'
        f'margin-right:8px;margin-top:14px;"><span leaf="">点赞</span></span>'
        f'<span style="display:inline-block;background:#ffffff;color:#1f6f5f;'
        f'font-size:12px;font-weight:700;padding:5px 16px;border-radius:20px;'
        f'margin-right:8px;margin-top:14px;"><span leaf="">收藏</span></span>'
        f'<span style="display:inline-block;background:rgba(255,255,255,0.15);color:#ffffff;'
        f'font-size:12px;font-weight:700;padding:5px 16px;border-radius:20px;'
        f'margin-top:14px;"><span leaf="">转发</span></span>'
    )
    sub = ""
    if subtitle:
        sub = (
            f'<p style="margin:10px 0 0;font-size:14px;color:rgba(255,255,255,0.82);">'
            f'<span leaf="">{_html.escape(subtitle)}</span></p>'
        )
    return (
        f'<section style="margin:24px 0;border-radius:14px;'
        f'background:linear-gradient(135deg,#1f6f5f 0%,#2e8a74 100%);'
        f'padding:26px 26px;position:relative;overflow:hidden;text-align:center;">'
        f'<p style="margin:0;font-size:20px;font-weight:800;color:#ffffff;line-height:1.4;'
        f'text-shadow:0 2px 10px rgba(0,0,0,0.12);"><span leaf="">{_html.escape(title)}</span></p>'
        f'{sub}{actions_html}'
        f'</section>'
    )


# ---- 命令行入口：把模块卡转成 HTML 片段，方便单独调试 ----
def _main():
    import argparse
    p = argparse.ArgumentParser(description="模块卡 HTML 组件生成")
    p.add_argument("--type", choices=["hero", "verdict", "metrics", "checklist", "cta"], required=True)
    p.add_argument("--title", default="")
    p.add_argument("--text", default="")
    p.add_argument("--sub", default="")
    p.add_argument("--out", default="", help="输出 html 文件路径（默认打印）")
    args = p.parse_args()

    if args.type == "hero":
        out = hero_card(args.title, args.text, args.sub or "阿金 · 深度笔记")
    elif args.type == "verdict":
        out = verdict_card(args.text or args.title)
    elif args.type == "metrics":
        rows = []
        for item in args.text.split("|"):
            item = item.strip()
            if not item:
                continue
            parts = item.split(" ", 1) if " " in item else item.split(" ", 0)
            if len(parts) == 2:
                rows.append((parts[0], parts[1]))
            else:
                rows.append((parts[0], ""))
        out = metrics_card(args.title, rows)
    elif args.type == "checklist":
        items = [x.strip() for x in args.text.split("|") if x.strip()]
        out = checklist_card(args.title, items)
    else:
        out = cta_card(args.title, args.text)

    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(out)
        print(f"OK, html saved: {args.out}")
    else:
        print(out)


if __name__ == "__main__":
    _main()
