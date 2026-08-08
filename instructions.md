# 微信公众号运营 · 目录导航

> 本目录是你的公众号「医生学习博主」的完整运营工作区。
> 基于 [jiji262/wechat-publisher](https://github.com/jiji262/wechat-publisher)（MIT）定制改造。

## 目录结构

```
微信公众号运营/
├── instructions.md           ← 本文件：目录导航
├── 工作流.md                  ← 核心：半自动运营流水线（先读这个）
├── 排版风格规范.md            ← 排版视觉基准（清新自然风 + 模块化）
├── 配置指南.md                ← 微信 API 凭证配置步骤
├── wechat-publisher.yaml     ← 账号配置 + voice 人格（含密钥，勿提交）
├── scripts/                  ← Python 脚本（from wechat-publisher）
│   ├── publish.py            ← 一键发布：Markdown → 草稿箱
│   ├── html_converter.py     ← Markdown → 微信 HTML（多主题）
│   ├── ai_score.py           ← 反 AI 检测打分
│   ├── card_render.py        ← 排版卡渲染（Windows 版，本工作流新增）
│   ├── image_handler.py      ← 图片上传微信 CDN
│   └── ...（其余从原项目复制的依赖）
├── assets/
│   ├── themes/               ← 15 套排版主题 + doctor-learn（专属）
│   └── cards/                ← 排版卡模板（quote/bullets/cover）+ 输出
├── 文章/                     ← 成稿目录
│   └── <YYYY-MM-DD>-<slug>/
│       ├── brief.md          ← 选题需求
│       ├── research.md       ← 搜索素材
│       ├── article.md        ← 最终发布源（Markdown）
│       ├── article.html      ← 转换后的微信 HTML
│       ├── images/           ← 排版卡配图
│       ├── cover.jpg         ← 封面图
│       └── ai_score.json     ← AI 味检测报告
├── 素材库/
│   ├── 选题池.md              ← 选题池（灵感暂存）
│   └── 复用的wiki素材/        ← 从 wiki 摘出的素材
└── 复盘/                     ← 发布后数据复盘
```

## 核心命令速查

```bash
# 进入工作目录
cd "D:/obsidian/我的学习仓库/微信公众号运营"

# 模块卡（推荐）：直接在 Markdown 里写 ::: 语法，转换时自动生成 HTML 组件
#   :::hero  :::verdict  :::metrics  :::checklist  :::cta
# 详见 工作流.md 第 5 步

# 封面/头像（图片，微信封面必须是图片）
python scripts/card_render.py --template cover     --title "封面标题" --sub "副标题"
python scripts/card_render.py --template avatar    --title "阿金" --text "AI 学习成长"

# Markdown → 微信 HTML（预览排版，:: 模块卡自动转 HTML 组件）
python scripts/html_converter.py 文章/<slug>/article.md --theme doctor-learn -o 文章/<slug>/article.html

# 微信合规校验（ERROR=0 才可发布）
python scripts/validate_gzh_html.py 文章/<slug>/article.html

# AI 味检测
python scripts/ai_score.py 文章/<slug>/article.md --threshold 45

# 一键发布到草稿箱（含 AI 味 gate）
python scripts/publish.py --account main --input 文章/<slug>/article.md \
  --cover 文章/<slug>/cover.jpg --title "标题" --digest "摘要"
```

## 你的专属「医生学习博主」配置

- **主题**：`doctor-learn`（医学青绿 + 暖橙，温暖专业）
- **作者**：阿金
- **voice 人格**：见 `wechat-publisher.yaml` 的 `main` 账号

## 依赖

- Python 3.11（用 `python` 命令，**不要用 `python3`**，后者缺 pyyaml）
- `pip install requests pyyaml`
- Chrome（无头截图出排版卡）

---
*基于 wechat-publisher（MIT）· 医生学习博主定制版 · 2026-08*
