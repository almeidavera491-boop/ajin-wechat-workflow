# -*- coding: utf-8 -*-
"""
validate_gzh_html.py — 微信公众号 HTML 合规校验

检查生成的 HTML 是否包含微信编辑器会过滤/导致样式丢失的元素。
借鉴 gzh-design-skill 的 validate_gzh_html.py 核心规则。

校验项：
  1. 禁用标签: style / script / div / link / meta / iframe
  2. 禁用属性: class / id（非 leaf 场景）
  3. 禁用 CSS: position:fixed/absolute/sticky / float / grid / @media / @keyframes
  4. 所有文字必须用 <span leaf=""> 包裹（否则粘贴后样式丢失）
  5. 半角标点警告（正文中除代码/URL外的半角 , . ! ? : ; 与英文直引号）

用法：
    python scripts/validate_gzh_html.py <生成的.html>
"""
import re
import sys
from pathlib import Path

# 禁用标签（公众号编辑器会丢弃或干扰）
FORBIDDEN_TAGS = ["style", "script", "div", "link", "meta", "iframe", "form", "input"]

# 禁用属性
FORBIDDEN_ATTRS = ["class", "id"]

# 禁用 CSS 模式（出现在 style 属性值里）
FORBIDDEN_CSS = [
    (r"position\s*:\s*(fixed|absolute|sticky)", "position:fixed/absolute/sticky"),
    (r"\bfloat\s*:", "float"),
    (r"display\s*:\s*grid", "display:grid"),
    (r"@media", "@media"),
    (r"@keyframes", "@keyframes"),
    (r"\bvar\(--", "CSS 变量"),
]

# 需要 <span leaf=""> 包裹的文本标签
LEAF_TAGS = ["p", "span", "strong", "em", "h3", "li", "a", "blockquote"]


def check_html(html: str) -> dict:
    errors = []
    warnings = []

    # 1. 禁用标签
    for tag in FORBIDDEN_TAGS:
        pattern = re.compile(rf"<{tag}[ >]", re.IGNORECASE)
        if pattern.search(html):
            errors.append(f"禁用标签 <{tag}>")

    # 2. 禁用属性
    for attr in FORBIDDEN_ATTRS:
        pattern = re.compile(rf"\s{attr}\s*=", re.IGNORECASE)
        if pattern.search(html):
            errors.append(f"禁用属性 {attr}=（应改为内联 style）")

    # 3. 禁用 CSS
    for pattern_str, desc in FORBIDDEN_CSS:
        if re.search(pattern_str, html, re.IGNORECASE):
            errors.append(f"禁用 CSS: {desc}")

    # 4. leaf 包裹检查：所有文字标签里直接出现的非空文本必须被 span leaf 包裹
    # 简化版：检查 p/strong/em 等标签内是否直接出现裸文本（没有 leaf）
    leaf_re = re.compile(
        r"<(p|span|strong|em|h3|li|a)[^>]*>((?:(?!</\1>).)*)</\1>",
        re.DOTALL,
    )
    for m in leaf_re.finditer(html):
        tag, inner = m.group(1), m.group(2)
        # 内层文本：去掉可能的嵌套标签后剩裸文字
        inner_text = re.sub(r"<[^>]+>", "", inner).strip()
        if inner_text and "<span leaf" not in inner and tag != "a":
            # 允许装饰性 span 或 img
            if tag == "span" and "<img" in inner:
                continue
            warnings.append(f"未包裹 leaf 的文本: <{tag}>&#39;{inner_text[:20]}&#39;")

    # 5. 半角标点警告（正文）
    body_text = re.sub(r"<[^>]+>", "", html)
    halfwidth = re.findall(r"[,\\.!?;:](?=\s|[^a-zA-Z0-9])", body_text)
    if halfwidth:
        warnings.append(f"半角标点 {len(halfwidth)} 处（正文建议用全角）")

    return {"errors": errors, "warnings": warnings}


def main():
    # Windows 控制台用 GBK 打印 emoji 会报错，强制 UTF-8 输出
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    if len(sys.argv) < 2:
        print("用法: python validate_gzh_html.py <file.html>")
        sys.exit(1)
    path = Path(sys.argv[1])
    if not path.exists():
        print(f"文件不存在: {path}")
        sys.exit(1)
    html = path.read_text(encoding="utf-8")
    result = check_html(html)

    print("=" * 50)
    print("WeChat HTML compliance check")
    print("=" * 50)
    for err in result["errors"]:
        print(f"  [ERROR] {err}")
    for warn in result["warnings"]:
        print(f"  [WARN]  {warn}")
    print("-" * 50)
    if not result["errors"]:
        print("  [PASS] ERROR 0, OK")
    else:
        print(f"  [FAIL] ERROR {len(result['errors'])}, must fix")
    if result["warnings"]:
        print(f"  [WARN] WARNING {len(result['warnings'])}, recommended to fix")
    else:
        print("  [PASS] WARNING 0")
    sys.exit(1 if result["errors"] else 0)


if __name__ == "__main__":
    main()
