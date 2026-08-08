# 阿金的AI学习 · 公众号自动运营工作流

> 一个「医生 + AI 学习成长」主题公众号的**半自动运营工作流**：基于 [jiji262/wechat-publisher](https://github.com/jiji262/wechat-publisher)（MIT）定制，在 Windows + Obsidian 环境本地运行。
>
> 从选题、写作、排版到自动进微信草稿箱，全流程半自动化；排版采用**内联 HTML 组件**方案（借鉴 [gzh-design-skill](https://github.com/isjiamu/gzh-design-skill)，2915★），彻底规避微信端图片转码乱码问题。

## ✨ 核心能力

| 能力 | 说明 |
|---|---|
| 📝 一键发布 | Markdown → 自动排版 → 微信草稿箱（个人订阅号可发草稿，人工确认后群发） |
| 🎨 模块化排版 | 5 种模块卡（hero/verdict/metrics/checklist/cta）用 `:::` 语法生成**内联 HTML 组件**，无乱码、可编辑 |
| 🧬 专属主题 | `doctor-learn` 清新自然风（医学青绿 + 暖橙） |
| 🤖 反 AI 味检测 | 自动打分，>45 分拦截重写 |
| ✅ 微信合规校验 | 强制检查禁 div/style/class/id/position 等，ERROR=0 才可发布 |
| 🎭 人格化 voice | 统一署名「阿金」，隐私铁律（不露真实姓名/单位） |

## 🚀 快速开始

### 依赖
- Python 3.11（用 `python` 命令，勿用 `python3`，后者缺 pyyaml）
- `pip install requests pyyaml pillow`
- Chrome（用于封面卡截图）
- 微信公众号（订阅号即可，无需认证）

### 安装
```bash
git clone https://github.com/almeidavera491-boop/ajin-wechat-workflow.git
cd ajin-wechat-workflow
pip install requests pyyaml pillow
```

### 配置
1. 复制示例配置并填入公众号凭证：
   ```bash
   cp wechat-publisher.yaml.example wechat-publisher.yaml
   ```
2. 在公众号后台（mp.weixin.qq.com → 设置与开发 → 基本配置）获取 AppID / AppSecret，填入 yaml
3. 把本机公网 IP 加入公众号 IP 白名单（`curl ifconfig.me`）
4. 详见 [配置指南.md](配置指南.md)

## 📖 使用流程（核心是 `工作流.md`）

```
① 读素材/选题 → ② 写 Markdown（:::模块卡语法 + 行内标色）
→ ③ 反AI检测 → ④ html_converter 转换（模块卡自动变HTML组件）
→ ⑤ validate_gzh_html 校验 → ⑥ 发布草稿箱 → ⑦ 人工预览后群发
```

### 模块卡语法（写进 Markdown 即自动排版）
```markdown
:::hero
title: 主标题
subtitle: 副标题
eyebrow: 阿金 · 深度笔记
:::

:::verdict
text: 核心判断一句话
:::

:::metrics
title: 标题
rows: 40份 | 说明|10分钟 | 说明
:::

:::checklist
title: 这周能做的事
items: 行动一|行动二|行动三
:::

:::cta
title: 号召语
subtitle: 补充说明
:::
```

### 核心命令
```bash
# 转换 Markdown → 微信 HTML（:::模块卡自动变 HTML 组件）
python scripts/html_converter.py 文章/<slug>/article.md --theme doctor-learn -o article.html

# 微信合规校验（ERROR=0 才可发布）
python scripts/validate_gzh_html.py article.html

# 反 AI 味检测
python scripts/ai_score.py 文章/<slug>/article.md --threshold 45

# 发布到草稿箱
python scripts/publish.py --account main --input 文章/<slug>/article.md \
  --cover cover.png --title "标题" --digest "摘要"

# 封面卡（图片，微信封面要求）
python scripts/card_render.py --template cover --title "标题" --sub "副标题"
```

## 📁 目录结构

```
├── instructions.md          ← 目录导航
├── 工作流.md                 ← 核心：半自动运营流水线
├── 排版风格规范.md           ← 视觉基准（清新自然风 + 模块化）
├── 配置指南.md               ← 微信 API 凭证配置
├── 公众号基础设置方案.md      ← 头像/简介/自动回复方案
├── wechat-publisher.yaml.example ← 配置示例（真实 yaml 已 gitignore）
├── scripts/                 ← Python 脚本
│   ├── publish.py           ← 一键发布到草稿箱
│   ├── html_converter.py    ← Markdown → 微信 HTML（:::模块卡语法）
│   ├── card_html.py         ← 模块卡 HTML 组件生成器（v2，无乱码）
│   ├── card_render.py       ← 封面/头像图渲染（Chrome 截图）
│   ├── ai_score.py          ← 反 AI 味检测
│   ├── validate_gzh_html.py ← 微信合规校验
│   └── ...（wechat API 封装等）
└── assets/
    ├── themes/              ← 排版主题（doctor-learn 专属）
    └── cards/               ← 卡片模板
```

## 🔒 安全与隐私

- **`wechat-publisher.yaml`（含 AppSecret）已被 `.gitignore` 排除，绝不上传**
- 文章内容、素材库不在此仓库（仅工具 + 文档）
- 署名统一「阿金」，不出现真实姓名/单位

## 📰 相关文章

> 这套工作流的**使用介绍推文**（由本系统自己完成排版、检测与发布）：

**《我用 AI，给自己造了一条公众号自动运营流水线》**
- 从「手动排版 2 小时」到「一条命令进草稿箱」的完整拆解
- 模块化排版方案、反 AI 味检测、人机协作思维模型
- 发布在公众号「阿金的AI学习」

## 🙏 致谢

- [wechat-publisher](https://github.com/jiji262/wechat-publisher)（MIT）— 基础脚本与发布能力
- [gzh-design-skill](https://github.com/isjiamu/gzh-design-skill)（AGPL）— 排版理念与微信合规经验

## 📄 License

MIT（本项目）· 基础脚本沿用 wechat-publisher 的 MIT · 排版理念借鉴 gzh-design-skill 的 AGPL 设计（代码独立实现）
