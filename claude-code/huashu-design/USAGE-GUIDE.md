# Huashu Design 技能使用完全指南

> 本文档是对 huashu-design（花叔Design）技能的详细拆解与使用说明，帮助你快速理解并上手使用。

---

## 目录

1. [技能定位与核心理念](#1-技能定位与核心理念)
2. [安装方式](#2-安装方式)
3. [六大能力模块详解](#3-六大能力模块详解)
4. [完整工作流程（10 步标准流）](#4-完整工作流程10-步标准流)
5. [核心机制深度解析](#5-核心机制深度解析)
6. [Starter Components 组件库](#6-starter-components-组件库)
7. [References 路由表——按任务读什么](#7-references-路由表按任务读什么)
8. [实战 Prompt 示例](#8-实战-prompt-示例)
9. [异常处理速查表](#9-异常处理速查表)
10. [技术红线与注意事项](#10-技术红线与注意事项)
11. [和 Claude Design 的对比](#11-和-claude-design-的对比)
12. [局限性](#12-局限性)
13. [仓库文件结构全览](#13-仓库文件结构全览)

---

## 1. 技能定位与核心理念

### 一句话定位

> 在 AI Agent 里打一句话，拿回一份**能交付的设计作品**。

huashu-design 是一个「用 HTML 做高保真设计」的 Agent Skill。它不是前端开发工具，而是让 AI Agent 扮演你的**设计师**——根据任务类型自动切换身份（UX 设计师 / 动画师 / 幻灯片设计师 / 原型师），产出可交付级别的视觉作品。

### 核心设计理念

| 理念 | 说明 |
|------|------|
| **从已有上下文出发** | 好的设计一定从已有品牌/设计系统长出来，凭空做是 last resort |
| **Junior Designer 模式** | 先展示假设和占位，理解错了早改比晚改便宜 100 倍 |
| **给变体，不给「最终答案」** | 3+ 种方案并排对比，让用户 mix and match |
| **Placeholder > 烂实现** | 诚实的灰色方块比拙劣的 SVG 插画好 10 倍 |
| **反 AI Slop** | 杜绝紫渐变、emoji 图标、圆角+左 border 等 AI 默认审美 |
| **品牌资产 > 品牌规范** | Logo/产品图/UI 截图是一等公民，色值只是辅助 |

---

## 2. 安装方式

### 一条命令安装

```bash
npx skills add alchaincyf/huashu-design
```

### 兼容的 Agent 环境

| Agent | 支持状态 |
|-------|---------|
| Claude Code | ✅ 完全兼容 |
| Cursor | ✅ 完全兼容 |
| Codex | ✅ 完全兼容 |
| OpenClaw | ✅ 完全兼容 |
| Hermes | ✅ 完全兼容 |
| 其他 markdown-based skill 兼容 agent | ✅ 可用 |

安装后，在 Agent 里直接用自然语言下达设计任务即可触发。

### 触发关键词

以下关键词会激活此技能：

> 做原型、设计 Demo、交互原型、HTML 演示、动画 Demo、设计变体、hi-fi 设计、UI mockup、prototype、设计探索、做个 HTML 页面、做个可视化、app 原型、iOS 原型、移动应用 mockup、导出 MP4、导出 GIF、60fps 视频、设计风格、设计方向、设计哲学、配色方案、视觉风格、推荐风格、选个风格、做个好看的、评审、好不好看、review this design

---

## 3. 六大能力模块详解

### 3.1 交互原型（App / Web）

**交付物**：单文件 HTML，真 iPhone bezel，可点击，Playwright 验证
**典型耗时**：10–15 分钟

- 默认使用 `assets/ios_frame.jsx`（iPhone 15 Pro 精确规格）
- 支持两种交付形态：
  - **Overview 平铺**：所有屏并排静态展示，用于设计走查
  - **Flow demo 单机**：单台 iPhone，内嵌状态管理器，可点击交互
- 真图从 Wikimedia / Met Museum / Unsplash 获取（不用 placeholder 敷衍）
- 交付前跑 Playwright 点击测试

**Prompt 示例**：
```
做个 AI 番茄钟 iOS 原型，4 个核心屏幕要真能点击
```

### 3.2 演讲幻灯片

**交付物**：HTML deck（浏览器演讲）+ 可编辑 PPTX（文本框保留）+ PDF
**典型耗时**：15–25 分钟

- 两种架构可选：
  - **多文件架构**（默认，≥10 页）：每页独立 HTML + `deck_index.html` 拼接器
  - **单文件架构**（≤10 页）：`deck_stage.js` web component
- 支持导出：
  - PDF 矢量（`export_deck_pdf.mjs`）
  - 可编辑 PPTX（`html2pptx.js` 逐元素翻译成 PowerPoint 对象）
  - 图片铺底 PPTX（视觉 100% 保真但文字不可编辑）

**关键注意**：如果最终要导出可编辑 PPTX，**必须在开工前确认**，从第一行 HTML 就按 4 条硬约束写（详见 `references/editable-pptx.md`）。事后补救代价 = 2-3 小时返工。

**Prompt 示例**：
```
做一份 AI 心理学的演讲 PPT，推荐 3 个风格方向让我选
```

### 3.3 时间轴动画 / Motion Design

**交付物**：MP4（25fps / 60fps 插帧）+ GIF（palette 优化）+ BGM + SFX
**典型耗时**：8–12 分钟

- 核心引擎：`assets/animations.jsx` 提供 Stage + Sprite + `useTime` / `useSprite` / `interpolate` / `Easing` 四 API
- 导出工具链：
  1. `render-video.js` → HTML 录制为 25fps MP4
  2. `convert-formats.sh` → 60fps 插帧 + GIF palette 优化
  3. `add-music.sh` → 混入 BGM（6 首场景化配乐可选）
- SFX 音效：37 个预制音效资源，按 4 种密度配方选择
- 默认交付形态是**带音频的 MP4**（无声版本 = 半成品）

**Prompt 示例**：
```
把这段逻辑做成 60 秒动画，导出 MP4 和 GIF
```

### 3.4 设计变体探索

**交付物**：3+ 方向并排对比 + Tweaks 实时调参
**典型耗时**：10 分钟

- 纯视觉对比 → `design_canvas.jsx` 并排展示
- 交互差异 → 完整原型 + Tweaks 切换
- Tweaks 系统：纯前端 `localStorage` 持久化，刷新不丢
- 默认每个设计加 2-3 个 tweaks（配色/字号/layout）

**Prompt 示例**：
```
我想做一个 SaaS 产品的登录页面，给我 3 个风格方向对比看看
```

### 3.5 信息图 / 数据可视化

**交付物**：印刷级排版，可导 PDF / PNG / SVG
**典型耗时**：10 分钟

- CSS Grid 精准分栏 + `text-wrap: pretty` 排印细节
- 真数据驱动（不编造装饰性 stats）
- 支持竖版（1080×1920）和横版格式

**Prompt 示例**：
```
做一份 AI 发展时间线的竖版信息图
```

### 3.6 设计方向顾问（Fallback 模式）

**交付物**：3 个差异化方向推荐 + 24 个预制 Showcase 画廊 + 并行生成 3 个 Demo
**典型耗时**：5 分钟

当需求模糊时自动触发（如「做个好看的页面」），从 **5 大流派 × 20 种设计哲学** 里推荐 3 个方向：

| 流派 | 视觉气质 | 包含风格 |
|------|---------|---------|
| 信息建筑派（01-04） | 理性、数据驱动、克制 | Pentagram、Stamen Design、Information Architects、Fathom |
| 运动诗学派（05-08） | 动感、沉浸、技术美学 | Locomotive、Active Theory、Field.io、Resn |
| 极简主义派（09-12） | 秩序、留白、精致 | Experimental Jetset、Müller-Brockmann、Build、Sagmeister & Walsh |
| 实验先锋派（13-16） | 先锋、生成艺术、视觉冲击 | Zach Lieberman、Raven Kwok、Ash Thorp、Territory Studio |
| 东方哲学派（17-20） | 温润、诗意、思辨 | Takram、Kenya Hara、Irma Boom、Neo Shen |

**关键规则**：推荐的 3 个方向**必须来自 3 个不同流派**，形成明显视觉反差。

配合 24 个预制 Showcase（8 场景 × 3 风格：Pentagram / Build / Takram），直接看效果再选。

---

## 4. 完整工作流程（10 步标准流）

### 流程总览

```
事实验证 → 理解需求 → 探索资源 → 四问定位 → 构建结构 → Junior Pass → Full Pass → 验证 → 导出 → 评审
```

### 详细步骤

#### Step 1 · 事实验证（涉及具体产品/技术时，优先级最高）

**触发条件**：任务涉及具体产品名（如「大疆 Pocket 4」「Gemini 3 Pro」）、版本号、规格参数。

**硬流程**：
1. `WebSearch` 产品名 + 最新时间词
2. 读 1-3 条权威结果，确认存在性/发布状态/版本号/关键规格
3. 事实写进 `product-facts.md`
4. 搜不到 → 问用户，不自行假设

**为什么这步最重要**：凭记忆断言「Pocket 4 还没发布」→ 实际已发布 → 基于错误假设做设计 → 返工 1-2 小时。WebSearch 10 秒 vs 返工 2 小时。

#### Step 2 · 理解需求 + 问 Clarifying Questions

**必问 5 类问题**（一次性列完让用户批量答）：

| 类别 | 核心问题 |
|------|---------|
| **Design Context** | 有设计系统/UI kit/品牌规范吗？有参考截图吗？ |
| **Variations** | 想要几种变体？在哪些维度上变？ |
| **Fidelity & Scope** | 线框图/半成品/full hi-fi？一屏/一个 flow/整个产品？ |
| **Tweaks** | 希望做完后能实时调哪些参数？ |
| **任务专属** | 至少 4 个针对性问题（如做动画要问时长/用途/节奏） |

**需求模糊时**：不凭通用直觉硬做 → 进入「设计方向顾问 Fallback」流程。

**幻灯片任务额外必问**：最终交付格式（浏览器演讲 / PDF / 可编辑 PPTX）。

#### Step 3 · 探索资源 + 核心资产协议

涉及具体品牌时，必走 **5 步核心资产协议**（详见下方 §5.1）：
1. 问（一次问全资产清单）
2. 搜官方渠道（按资产类型搜索）
3. 下载资产（三条兜底路径）
4. 验证 + 提取色值
5. 固化为 `brand-spec.md`

#### Step 4 · 四问定位（每个页面/屏幕必答）

| 问题 | 决定什么 |
|------|---------|
| **叙事角色**：hero / 过渡 / 数据 / 引语 / 结尾？ | 元素优先级 |
| **观众距离**：10cm 手机 / 1m 笔记本 / 10m 投屏？ | 字号和信息密度 |
| **视觉温度**：安静 / 兴奋 / 权威 / 温柔？ | 配色和节奏 |
| **容量估算**：内容塞得下吗？ | 防溢出/防挤压 |

四问答完再设计系统（色彩/字型/layout 节奏）——**系统服务于答案，不是先选系统再塞内容**。

🛑 **检查点**：四问答案 + 系统口头说出来等用户点头，再动手。

#### Step 5 · 构建文件夹结构

`项目名/` 下放主 HTML + 需要的 assets 拷贝。不要 bulk copy >20 个文件。

#### Step 6 · Junior Pass（先展示假设）

HTML 里先写 assumptions + placeholders + reasoning comments：

```html
<!--
我的假设：
- 这是给XX受众看的
- 整体 tone 理解为XX
- 主要 flow 是 A→B→C
- 色彩想用品牌蓝+暖灰

未解的问题：
- 第3步数据从哪来？先用 placeholder
- 背景图用抽象几何还是真照片？先占位
-->
```

🛑 **检查点**：尽早 show 给用户（哪怕只是灰色方块），等反馈再写组件。

#### Step 7 · Full Pass（填充内容 + 变体 + Tweaks）

用户确认方向后：
- 写 React 组件替换 placeholder
- 做 3+ variations（用 `design_canvas` 或 Tweaks）
- 做到一半再 show 一次

#### Step 8 · 验证

- Playwright 截图检查布局
- 控制台 0 error
- 交付前自己肉眼过一遍浏览器

```bash
python scripts/verify.py path/to/design.html
```

#### Step 9 · 导出（动画类默认带音频）

动画 HTML 的**默认交付是带 BGM + SFX 的 MP4**：

```bash
# 1. 录制 25fps MP4
node scripts/render-video.js <html>
# 2. 生成 60fps + GIF
bash scripts/convert-formats.sh <mp4>
# 3. 加 BGM
bash scripts/add-music.sh <mp4> --mood=tech
```

| BGM mood | 风格 | 适配场景 |
|----------|------|---------|
| `tech` | Apple Silicon 极简合成器 | 产品发布、AI 工具 |
| `ad` | 广告大片感 | 品牌宣传 |
| `educational` | 轻松教学 | 科普、教程 |
| `tutorial` | 温和引导 | 操作演示 |
| `tech-alt` | tech 变体 | 备选 |
| `ad-alt` | ad 变体 | 备选 |

#### Step 10 · 专家评审（可选）

5 维度评审打分：

| 维度 | 评分项 |
|------|--------|
| 哲学一致性 | 是否体现选定哲学的核心精神 |
| 视觉层级 | 用户视线是否自然流动 |
| 细节执行 | 像素级对齐、间距统一、颜色系统化 |
| 功能性 | 交互可用、信息可读 |
| 创新性 | 有没有令人惊喜的设计决策 |

各项 0-10 分，输出 Keep（做得好的）/ Fix（需修复的）/ Quick Wins（5 分钟能做的前 3 件事）。

**触发方式**：说「评审」「好不好看」「review」「打分」。

---

## 5. 核心机制深度解析

### 5.1 核心资产协议（涉及具体品牌时强制执行）

这是 huashu-design 的**生命线级规则**。决定输出质量是 40 分还是 90 分。

#### 核心理念：资产 > 规范

品牌的本质是「它被认出来」。按识别度排序：

| 资产类型 | 识别度 | 必需性 |
|---------|--------|--------|
| **Logo** | 最高 | 任何品牌都必须有 |
| **产品图/渲染图** | 极高 | 实体产品必须有 |
| **UI 截图/界面素材** | 极高 | 数字产品必须有 |
| 色值 | 中 | 辅助 |
| 字体 | 低 | 辅助 |

#### 5 步硬流程

**Step 1 · 问**（按清单逐项问用户）：
- Logo（SVG/高清 PNG）
- 产品图/官方渲染图
- UI 截图/界面素材
- 色值清单
- 字体清单
- Brand guidelines

**Step 2 · 搜官方渠道**：
- Logo → `<brand>.com/brand`、`<brand>.com/press`
- 产品图 → 产品详情页 hero image、launch video 截帧
- UI 截图 → App Store / Google Play 产品页
- 色值 → 官网 inline CSS

**Step 3 · 下载资产**（每类三条兜底路径）：
- Logo：独立文件 → 官网 HTML 提取 inline SVG → 社交媒体 avatar
- 产品图：官网 hero image → press kit → launch video 截帧
- UI 截图：App Store 截图 → 官网 screenshots → 演示视频截帧

**Step 4 · 验证 + 提取**：
- 文件可打开 + 分辨率达标 + 色值 grep 排序

**Step 5 · 固化为 `brand-spec.md`**：
- 所有资产路径 + CSS 变量 → HTML 只用 `var(--brand-*)`

#### 素材质量门槛「5-10-2-8」原则

| 维度 | 标准 |
|------|------|
| **5 轮搜索** | 多渠道交叉搜（官网/press kit/社媒/YouTube/Wikimedia） |
| **10 个候选** | 至少凑 10 个备选才开始筛 |
| **选 2 个好的** | 从 10 个里精选 2 个 |
| **每个 8/10 分以上** | 不够 8 分宁可不用 |

### 5.2 反 AI Slop 规则

**什么是 AI Slop？** AI 训练语料里最常见的「视觉最大公约数」，不携带任何品牌信息。

| 要规避的 | 为什么 | 什么时候可以用 |
|---------|--------|--------------|
| 激进紫色渐变 | AI「科技感」万能公式 | 品牌本身用紫渐变 |
| Emoji 作图标 | 不够专业的凑数 | 品牌本身用 emoji |
| 圆角卡片+左 border accent | 2020-2024 的烂大街组合 | 品牌 spec 里保留 |
| SVG 画人脸/场景 | 五官永远错位 | 几乎没有 |
| CSS 剪影代替真实产品图 | 品牌识别度归零 | 几乎没有 |
| Inter/Roboto 做 display | 太像默认，没风格 | 品牌 spec 明确用 |

**正向做什么**：
- ✅ `text-wrap: pretty` + CSS Grid
- ✅ `oklch()` 色彩或 spec 已有色
- ✅ 配图优先 AI 生成（非 SVG 手画）
- ✅ 文案用「」引号
- ✅ 一个细节做到 120%，其他做到 80%

### 5.3 Junior Designer 模式

**核心逻辑**：理解错了早改比晚改便宜 100 倍。

```
Pass 1 → 假设 + 占位符 → show 用户
Pass 2 → 真实组件 + 变体 → show 用户
Pass 3 → 细节打磨
Pass 4 → 验证交付
```

每个 Pass 之间都有检查点（🛑），必须等用户确认才进入下一步。

### 5.4 设计方向顾问（完整 8 Phase 流程）

| Phase | 动作 |
|-------|------|
| 1 · 深度理解 | 提问目标受众/核心信息/情感基调（最多 3 个问题） |
| 2 · 顾问式重述 | 100-200 字重述需求本质 |
| 3 · 推荐 3 套哲学 | 必须来自 3 个不同流派，含设计师名+50-100 字解释+标志性视觉特征 |
| 4 · 展示 Showcase | 检查 24 个预制样例是否有匹配，并排展示 |
| 5 · 生成 3 个 Demo | 为每个方向生成可视 HTML Demo，用户真实内容 |
| 6 · 用户选择 | 选一个/混合/微调/重来 |
| 7 · 生成提示词 | `[哲学约束] + [内容描述] + [技术参数]` |
| 8 · 进入主干 | 回到 Junior Designer 工作流 |

---

## 6. Starter Components 组件库

所有组件在 `assets/` 目录下，用法是 Read 文件内容 → inline 进 HTML `<script>` 标签。

| 组件文件 | 用途 | 关键能力 |
|---------|------|---------|
| `ios_frame.jsx` | iOS App 原型 | iPhone 15 Pro 精确 bezel + Dynamic Island + 状态栏 |
| `android_frame.jsx` | Android App 原型 | Android 设备框 |
| `macos_window.jsx` | 桌面 App 原型 | macOS 窗口 chrome + 红绿灯 |
| `browser_window.jsx` | 网页展示 | URL bar + tab bar |
| `deck_index.html` | 幻灯片（多文件） | iframe 拼接 + 键盘导航 + scale + 打印合并 |
| `deck_stage.js` | 幻灯片（单文件） | web component + auto-scale + localStorage |
| `design_canvas.jsx` | 变体并排 | 带 label 的网格布局 |
| `animations.jsx` | 动画引擎 | Stage + Sprite + useTime + Easing + interpolate |

### 导出脚本

| 脚本 | 功能 | 依赖 |
|------|------|------|
| `scripts/render-video.js` | HTML → 25fps MP4 | playwright |
| `scripts/convert-formats.sh` | MP4 → 60fps + GIF | ffmpeg |
| `scripts/add-music.sh` | MP4 + BGM → 成片 | ffmpeg |
| `scripts/export_deck_pdf.mjs` | HTML deck → PDF（多文件） | playwright, pdf-lib |
| `scripts/export_deck_stage_pdf.mjs` | HTML deck → PDF（单文件） | playwright |
| `scripts/export_deck_pptx.mjs` | HTML deck → PPTX | playwright, pptxgenjs |
| `scripts/html2pptx.js` | DOM → PowerPoint 对象翻译器 | pptxgenjs |
| `scripts/verify.py` | HTML 验证（截图+控制台检查） | playwright |

---

## 7. References 路由表——按任务读什么

| 你要做什么 | 读哪个文件 |
|-----------|-----------|
| 开工前问问题、定方向 | `references/workflow.md` |
| 反 AI slop、内容规范 | `references/content-guidelines.md` |
| React+Babel 项目 setup | `references/react-setup.md` |
| 做幻灯片 | `references/slide-decks.md` |
| 导出可编辑 PPTX | `references/editable-pptx.md` |
| 做动画（先读 pitfalls） | `references/animation-pitfalls.md` + `references/animations.md` |
| 动画正向设计语法 | `references/animation-best-practices.md` |
| 做 Tweaks 实时调参 | `references/tweaks-system.md` |
| 没有 design context | `references/design-context.md` 或 `references/design-styles.md` |
| 需求模糊要推荐风格 | `references/design-styles.md` + `assets/showcases/INDEX.md` |
| 按场景查模板 | `references/scene-templates.md` |
| 输出验证 | `references/verification.md` |
| 设计评审/打分 | `references/critique-guide.md` |
| 导出 MP4/GIF/加 BGM | `references/video-export.md` |
| 音效 SFX | `references/sfx-library.md` |
| 音频配置规则 | `references/audio-design-rules.md` |
| Apple 画廊展示风格 | `references/apple-gallery-showcase.md` |
| Gallery Ripple 场景哲学 | `references/hero-animation-case-study.md` |

---

## 8. 实战 Prompt 示例

### 基础用法

```
做一份 AI 心理学的演讲 PPT，推荐 3 个风格方向让我选
```

```
做个 AI 番茄钟 iOS 原型，4 个核心屏幕要真能点击
```

```
把这段逻辑做成 60 秒动画，导出 MP4 和 GIF
```

```
帮我对这个设计做一个 5 维度评审
```

### 进阶用法

```
给 DJI Pocket 4 做一个产品发布动画，苹果发布会风格，60 秒，导出 MP4 带 BGM
```
→ 会触发：事实验证（WebSearch DJI Pocket 4）→ 核心资产协议（下载 logo + 产品图）→ 动画制作 → 视频导出 + BGM

```
做一个读书笔记 App 原型，overview 平铺展示所有页面
```
→ 会触发：ios_frame.jsx + overview 形态 + 真图获取 + 5-7 屏并排

```
我想做一个 SaaS 产品的登录页面，给我 3 个风格方向对比看看
```
→ 会触发：设计方向顾问 → 3 流派推荐 → 展示 Showcase → 生成 3 个 Demo

```
做个 30 秒的 HTML 动画，讲神经网络怎么工作
```
→ 会触发：animations.jsx + Stage + Sprite + 时间轴分 phase + 导出视频

---

## 9. 异常处理速查表

| 场景 | 处理方式 |
|------|---------|
| **需求模糊到无法着手** | 列 3 个可能方向让用户选，不问 10 个问题 |
| **用户拒绝回答问题** | 尊重节奏，用 best judgment 做 1 主方案 + 1 变体，标注 assumption |
| **Design context 矛盾** | 停下指出矛盾，让用户选一个 |
| **Starter component 加载失败** | 先查 `react-setup.md` 常见报错；降级纯 HTML+CSS |
| **时间紧迫** | 跳过 Junior pass 直接 Full pass，标注「未经 early validation」 |
| **HTML 超 1000 行** | 拆成多 jsx 文件 + `Object.assign(window, {...})` 共享 |
| **克制原则 vs 产品需要高密度** | 走高密度型：每屏 ≥ 3 处产品差异化信息，但装饰性 icon 仍然禁止 |

**原则**：异常时先告诉用户发生了什么（1 句话），再按表处理。不静默决策。

---

## 10. 技术红线与注意事项

### React + Babel 三条铁律

1. **styles 对象必须用唯一命名**：`const terminalStyles = {...}` 而非 `const styles = {...}`
2. **scope 不共享**：多个 `<script type="text/babel">` 之间用 `Object.assign(window, {...})` 导出
3. **禁用 `scrollIntoView`**：会搞坏容器滚动

### iOS 原型铁律

- **必须用 `assets/ios_frame.jsx`**，禁止手写 Dynamic Island / 状态栏 / Home Indicator
- 引用本地图片必须 base64 内嵌 data URL（`file://` 协议无法加载外部资源）
- 默认单文件 inline React（双击就能开）

### 幻灯片铁律

- 开工前**必须确认交付格式**
- 要可编辑 PPTX → 从第一行 HTML 按 4 条硬约束写
- 固定尺寸内容必须自己实现 JS 缩放（auto-scale + letterboxing）

### 动画铁律

- 开工前**必读 `references/animation-pitfalls.md`**（14 条坑，每条来自真实失败）
- 手写 Stage/Sprite 时必须实现：(a) tick 第一帧设 `window.__ready = true` (b) 检测 `window.__recording === true` 时强制 `loop=false`
- 默认交付带 BGM + SFX 双轨音频

### 品牌设计铁律

- 只抽色值 + 字体、不找 logo / 产品图 → **违反核心资产协议**
- 用 CSS 剪影代替真实产品图 → **违反核心资产协议**
- 找不到资产不告诉用户，硬做 → **违反核心资产协议**

---

## 11. 和 Claude Design 的对比

| 维度 | Claude Design | huashu-design |
|------|--------------|---------------|
| **形态** | 网页产品（浏览器里用） | Skill（Agent 里用） |
| **配额** | 订阅 quota | API 消耗，并行 agent 不受限 |
| **交付物** | 画布内 + 可导 Figma | HTML / MP4 / GIF / PPTX / PDF |
| **操作方式** | GUI（点、拖、改） | 对话（说话，等 agent 做完） |
| **复杂动画** | 有限 | Stage + Sprite 时间轴，60fps 导出 |
| **跨 Agent** | 专属 Claude.ai | 任意 skill 兼容 agent |

**总结**：Claude Design 是更好的图形工具，huashu-design 是让图形工具这层消失。

---

## 12. 局限性

- **不支持图层级可编辑的 PPTX 到 Figma**：产出 HTML，可截图/录屏/导图，但不能拖进 Keynote 改文字位置
- **Framer Motion 级别的复杂动画不行**：3D、物理模拟、粒子系统超出 skill 边界
- **完全空白品牌从零设计质量会掉到 60-65 分**：凭空画 hi-fi 本来就是 last resort
- **不适用场景**：生产级 Web App、SEO 网站、需要后端的动态系统

> 这是一个 80 分的 skill，不是 100 分的产品。对不愿意打开图形界面的人，80 分的 skill 比 100 分的产品好用。

---

## 13. 仓库文件结构全览

```
huashu-design/
├── SKILL.md                   # 主文档（Agent 读取的核心指令）
├── README.md                  # 项目介绍（面向用户）
├── USAGE-GUIDE.md             # 本文件（详细使用说明）
├── test-prompts.json          # 6 个测试 Prompt + 期望输出
│
├── assets/                    # Starter Components
│   ├── animations.jsx         # Stage + Sprite + Easing + interpolate（动画引擎）
│   ├── ios_frame.jsx          # iPhone 15 Pro bezel（iOS 原型必用）
│   ├── android_frame.jsx      # Android 设备框
│   ├── macos_window.jsx       # macOS 窗口 chrome
│   ├── browser_window.jsx     # 浏览器窗口
│   ├── deck_stage.js          # HTML 幻灯片引擎（单文件架构）
│   ├── deck_index.html        # 多文件 deck 拼接器
│   ├── design_canvas.jsx      # 并排变体展示
│   ├── banner.svg             # 项目 banner
│   ├── personal-asset-index.example.json  # 个人资产索引模板
│   └── showcases/             # 24 个预制设计样例（8 场景 × 3 风格）
│       ├── INDEX.md           # 样例索引
│       ├── cover/             # 公众号封面
│       ├── ppt/               # PPT 数据页
│       ├── infographic/       # 竖版信息图
│       ├── website-homepage/  # 个人主页
│       ├── website-ai-nav/    # AI 导航站
│       ├── website-ai-writing/# AI 写作工具
│       ├── website-saas/      # SaaS 落地页
│       └── website-devdocs/   # 开发者文档
│
├── references/                # 按任务深入读的子文档
│   ├── workflow.md            # 从接到任务到交付的完整流程
│   ├── content-guidelines.md  # 反 AI slop + 内容准则
│   ├── react-setup.md         # React+Babel 技术规范
│   ├── slide-decks.md         # 幻灯片制作规范
│   ├── editable-pptx.md       # 可编辑 PPTX 4 条硬约束
│   ├── animation-pitfalls.md  # 动画踩坑 14 条规则
│   ├── animation-best-practices.md  # 动画正向设计语法
│   ├── animations.md          # 动画技术文档
│   ├── tweaks-system.md       # Tweaks 实时调参系统
│   ├── design-context.md      # 缺乏设计上下文时的 fallback
│   ├── design-styles.md       # 20 种设计哲学详细库
│   ├── scene-templates.md     # 按输出类型的场景模板
│   ├── verification.md        # 输出验证流程
│   ├── critique-guide.md      # 5 维度评审深度指南
│   ├── video-export.md        # 视频导出完整流程
│   ├── sfx-library.md         # 37 个预制音效资源
│   ├── audio-design-rules.md  # SFX+BGM 双轨制音频规则
│   ├── apple-gallery-showcase.md  # Apple 画廊展示风格
│   └── hero-animation-case-study.md # Gallery Ripple 场景哲学
│
├── scripts/                   # 导出工具链
│   ├── render-video.js        # HTML → MP4
│   ├── convert-formats.sh     # MP4 → 60fps + GIF
│   ├── add-music.sh           # MP4 + BGM
│   ├── export_deck_pdf.mjs    # HTML deck → PDF（多文件架构）
│   ├── export_deck_stage_pdf.mjs # HTML deck → PDF（单文件架构）
│   ├── export_deck_pptx.mjs   # HTML deck → PPTX
│   ├── html2pptx.js           # DOM → PowerPoint 翻译器
│   └── verify.py              # Playwright 验证脚本
│
└── demos/                     # 9 个能力演示（c*/w*），中英双版
    ├── c1-ios-prototype.html / c1-ios-prototype-en.html
    ├── c2-slides-pptx.html / c2-slides-pptx-en.html
    ├── c3-motion-design.html / c3-motion-design-en.html
    ├── c4-tweaks.html / c4-tweaks-en.html
    ├── c5-infographic.html / c5-infographic-en.html
    ├── c6-expert-review.html / c6-expert-review-en.html
    ├── w1-brand-protocol.html / w1-brand-protocol-en.html
    ├── w2-junior-designer.html / w2-junior-designer-en.html
    ├── w3-fallback-advisor.html / w3-fallback-advisor-en.html
    └── hero-animation-v10-en.html
```

---

## 快速开始 Checklist

- [ ] 运行 `npx skills add alchaincyf/huashu-design` 安装技能
- [ ] 在 Agent 中用自然语言描述设计需求
- [ ] 按 Agent 的提问回答 clarifying questions
- [ ] 在 Junior Pass 阶段确认设计方向
- [ ] 浏览器打开 HTML 验证效果
- [ ] 按需导出（MP4 / GIF / PDF / PPTX）

---

> **文档版本**：v1.0
> **基于仓库版本**：huashu-design-master
> **生成日期**：2026-04-21
