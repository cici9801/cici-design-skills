<div align="center">

# 🎨 Cici Design Skills

#### 面向产品设计师的 Agent Skills，覆盖设计工作流、知识构建与可视化理解

![Skills](https://img.shields.io/badge/Skills-4-2563EB?style=for-the-badge)
![Agent Skills](https://img.shields.io/badge/Agent_Skills-Compatible-7C3AED?style=for-the-badge)
![Codex](https://img.shields.io/badge/Codex-Ready-059669?style=for-the-badge&logo=openai&logoColor=white)
[![License](https://img.shields.io/badge/License-MIT-3B82F6?style=for-the-badge)](./LICENSE)

</div>

这里收录我在产品设计工作与日常学习中持续使用的 Agent Skills。

**01 · 设计工作流**  
帮助我更高效地完成设计工作，从需求理解、设计拆解到交互交付。

**02 · 知识构建与可视化**  
帮助我快速进入陌生领域，建立知识体系，理解复杂概念，辅助设计判断与方案表达。

---

## 📋 Skills 目录

### 01 · 设计工作流 Design Workflow

| Skill | 一句话介绍 | 适用场景 |
| --- | --- | --- |
| 🧾 [`design-brief-converter`](#-design-brief-converter) | 将 PRD、需求链接或原始需求整理成结构化设计 Brief | 需求理解、范围拆解、页面与组件清单、设计排期 |
| 🎯 [`figma-to-html-demo`](#-figma-to-html-demo) | 将正式 Figma 的视觉与已确认交互还原为离线 Demo | 高保真页面、可读取的 Figma 备注与原型、项目交互规范、设计评审与开发参考 |

### 02 · 知识构建与可视化 Knowledge & Visualization

| Skill | 一句话介绍 | 适用场景 |
| --- | --- | --- |
| 🗺️ [`knowledge-map`](#knowledge-map) | 从零散线索构建交互知识地图与学习路径 | 行业调研、陌生业务入门、知识查漏补缺 |
| 🧊 [`knowledge-visualization`](#knowledge-visualization) | 用交互图解或三维模型讲清抽象概念 | 技术原理、空间结构、方案讲解 |

---

## 📦 安装方式

### 方式一：让 Agent 自动安装

在 Codex 等支持 Agent Skills 的工具中，直接发送以下提示词。

安装 `design-brief-converter`：

```text
请使用 $skill-installer 安装这个 Skill 到 ~/.agents/skills/：
https://github.com/cici9801/cici-design-skills/tree/master/design-brief-converter
```

安装 `figma-to-html-demo`：

```text
请使用 $skill-installer 安装这个 Skill 到 ~/.agents/skills/：
https://github.com/cici9801/cici-design-skills/tree/master/figma-to-html-demo
```

安装 `knowledge-map`

```text
请使用 $skill-installer 安装这个 Skill 到 ~/.agents/skills/：
https://github.com/cici9801/cici-design-skills/tree/master/knowledge-map
```

安装 `knowledge-visualization`

```text
请使用 $skill-installer 安装这个 Skill 到 ~/.agents/skills/：
https://github.com/cici9801/cici-design-skills/tree/master/knowledge-visualization
```

### 方式二：手动安装到 Codex

克隆仓库后，按需执行对应的复制命令。两种安装方式任选一种即可。

```bash
git clone https://github.com/cici9801/cici-design-skills.git
mkdir -p ~/.agents/skills
cp -R cici-design-skills/design-brief-converter ~/.agents/skills/
cp -R cici-design-skills/figma-to-html-demo ~/.agents/skills/
cp -R cici-design-skills/knowledge-map ~/.agents/skills/
cp -R cici-design-skills/knowledge-visualization ~/.agents/skills/
```

Codex 没有立即识别更新时，重启 Codex 后再检查 Skills 列表。

---

## ✨ 01 · 设计工作流

### 🧾 design-brief-converter

把产品经理提供的 PRD、飞书 / 语雀 / 石墨链接、PDF、DOCX 或原始文字需求，整理成设计师可以继续确认和执行的 `DESIGN_BRIEF.md`。

**它会完成：**

- 提取需求背景、目标用户、范围和功能清单；
- 区分新增页面、改动页面和关键组件；
- 识别设计难点并给出排期估算；
- 将缺失信息区分为必须确认和建议补充；
- 根据端类型与功能，从踩坑知识库匹配设计注意事项；
- 不把未确认信息自行补成产品结论。

**可以这样触发：**

```text
帮我整理一下这个需求
把这个 PRD 转成设计 Brief
帮我拆解这个需求，列出页面和组件
根据这份需求文档生成 DESIGN_BRIEF.md
```

**主要产物：** `DESIGN_BRIEF.md`

→ [查看 SKILL.md](./design-brief-converter/SKILL.md) · [查看设计踩坑知识库](./design-brief-converter/references/design-pitfalls.md)

---

### 🎯 figma-to-html-demo

在不重建项目、不破坏原有功能的前提下，将一个或多个正式、节点级 Figma Frame 的视觉与已确认交互高保真还原为离线 HTML / CSS / JavaScript Demo。Skill 会读取连接器实际返回的画布备注、Design Annotation、variant 和原型信息；Figma 评论区无法读取时，会明确说明并索要补充材料。产物用于设计评审和开发参考。

**它会完成：**

- 先读取现有项目入口、组件、Token、规范和功能；
- 逐个读取目标 Figma 节点，不只凭截图猜测；
- 读取可访问的画布备注、Design Annotation、variant 和原型信息，并说明评论区能力边界；
- 对比 Frame 与 Frame、Figma 与当前 Demo、Figma 与项目规范；
- 建立视觉与交互双覆盖清单，不只修改主要模块或用户点名区域；
- 在修改前集中输出“待确认问题清单”；
- 检查最终计算样式，清除或隔离目标范围内残留的低保真视觉；
- 将多解、破坏性或会改变业务结果的交互先集中建议并确认；
- 通过本地模拟让 Loading、Empty、Error、重试等评审状态真正可操作；
- 已验收且未受影响的内容可按证据和实现基线增量复用，不机械重跑；
- 本地化 Figma 图片、图标和允许使用的字体素材；
- 在目标视口进行截图、计算值量测、行为证据和原功能回归；
- 交付设计师可直接照做的评审演示路径。

**可以这样触发：**

```text
基于现有 Demo，把这个带 node-id 的正式 Figma 页面高保真还原成离线静态 HTML
继续当前项目，对比这两个 Figma Frame，先列待确认问题再修改
严格按正式 Figma 设计稿优化现有页面，并完成截图对照和尺寸量测
结合 Figma 里的交互备注和项目交互规范，把核心评审流程做成可操作的离线 Demo
画板 2 只是在已验收的画板 1 上增加模块，请只复查新增和受影响内容
```

**不适用于：** 没有正式设计稿的低保真、探索稿或单纯功能演示。文件级 Figma 链接缺少具体节点时，应先补充 Frame 节点。

→ [查看 SKILL.md](./figma-to-html-demo/SKILL.md) · [查看 Codex 展示配置](./figma-to-html-demo/agents/openai.yaml)

---

### 🤝 按需联用 Grill Me / Grilling

[Grill Me / Grilling](https://github.com/mattpocock/skills) 是需求评审与设计决策助手，通过分轮提问检验假设、识别冲突和遗漏，辅助确认取舍。

- `design-brief-converter`：先拆解成 Brief 初稿，核查目标用户、范围、主流程、功能、状态、边界、设计难点、页面组件、排期和缺失信息；存在影响需求或设计推进的疑问、矛盾时，按需调用 `grilling`，确认后回写再形成确认版。
- `figma-to-html-demo`：实施前发现页面范围、设计稿与交互规则冲突或关键歧义时，按需调用 `grilling`，确认后再实现受影响部分。
- 信息明确、常规修正与细小方案比较不触发；用户行为推演不能替代真实研究证据。

这是可选协作能力，不是每次任务的硬依赖。缺失时 Agent 应先说明用途并征得用户明确同意，不能自动安装。用户确认后可安装入口和依赖：

```bash
npx skills@latest add mattpocock/skills --skill grill-me --skill grilling -a codex -g -y
```

---

## 🧠 02 · 知识构建与可视化

### knowledge-map

接到陌生行业的设计需求时，可以从几个听过的词开始。地图会标出你提到的概念，区分已掌握的内容和仍需验证的假设。

1. **全局地图**　定位已知线索，了解业务的上下游。
2. **知识清单**　解释各模块的作用，标出容易漏掉的环节。
3. **关联机制**　沿输入、输出和反馈追踪一个具体案例。
4. **行动路径**　按依赖安排练习，给出通过标准和复习入口。

```text
$knowledge-map 我要设计电商售后后台，只知道退款和退货。
请帮我梳理业务全貌，标出需要跟产品经理确认的问题。
```

默认交付可展开节点、勾选进度的 HTML 和可编辑的 Markdown。生成地图需要 Python 3。

[查看技能说明](./knowledge-map/SKILL.md) · [查看 AI 入门示例数据](./knowledge-map/assets/example.json)

### knowledge-visualization

需要看清一个具体机制时，用分步图解展示状态变化，或用可旋转、缩放、切换剖面的三维模型解释空间关系。

```text
$knowledge-visualization 用三维模型展示磷脂双分子层，
让我能分别查看离子通道、钠钾泵和水通道的位置与作用。
```

默认交付可离线打开的单文件 HTML。下方模型示例可下载后用浏览器打开。

[查看技能说明](./knowledge-visualization/SKILL.md) · [查看细胞膜 3D 模型文件](./knowledge-visualization/assets/membrane.html)

### 两个 Skill 如何联用

```text
先用 $knowledge-map 梳理电商售后流程，再用 $knowledge-visualization
把“退货验收”画成交互流程图，对比验收通过和拒收时订单、退款与库存的变化。
请把图解链接放回地图对应节点，标出需要业务方确认的规则。
```

---

## 🔎 搜索与发现

这是一个多 Skill 合集仓库，GitHub 会在仓库搜索结果中显示 `cici-design-skills`，每个 Skill 仍以仓库内独立目录提供。

- [搜索 `design-brief-converter`](https://github.com/search?q=topic%3Adesign-brief-converter&type=repositories)
- [搜索 `figma-to-html-demo`](https://github.com/search?q=topic%3Afigma-to-html-demo&type=repositories)
- [搜索 `knowledge-map`](https://github.com/search?q=topic%3Aknowledge-map&type=repositories)
- [搜索 `knowledge-visualization`](https://github.com/search?q=topic%3Aknowledge-visualization&type=repositories)

新增或重命名 Skill 时，必须同步：

1. 更新本 README 的 Skills 目录、能力介绍、安装链接和触发示例；
2. 在仓库 Topics 添加与 Skill 目录同名的 kebab-case Topic；
3. 确保 Skill 名出现在其 `SKILL.md` 的 `name` 和 `description` 中；
4. 发布后用完整 Skill 名执行 GitHub Repositories 搜索，确认本仓库已出现；
5. 代码搜索尚未建立索引时，记录为 GitHub 索引延迟，不删除已正确发布的 Skill。

GitHub 每个仓库最多支持 20 个 Topics。接近上限时优先保留 Skill 同名 Topic 和必要的通用分类；如果 Skill 数量超过可用 Topic 名额且仍要求每个 Skill 都能在“仓库搜索”中独立命中，则需要拆分仓库；单个合集仓库无法无限扩展同名 Topics。

---

## 🗂️ 仓库结构

```text
cici-design-skills/
├── LICENSE
├── README.md
├── design-brief-converter/
│   ├── SKILL.md
│   └── references/
│       └── design-pitfalls.md
├── figma-to-html-demo/
│   ├── SKILL.md
│   ├── agents/openai.yaml
│   └── references/interaction-fidelity.md
├── knowledge-map/
│   ├── SKILL.md
│   ├── agents/openai.yaml
│   ├── assets/example.json
│   └── scripts/render.py
└── knowledge-visualization/
    ├── SKILL.md
    ├── agents/openai.yaml
    └── assets/membrane.html
```

每个 Skill 的 `SKILL.md` 是执行入口；`references/` 存放按需读取的知识资料；`agents/openai.yaml` 用于配置支持界面的展示名称、简介和默认提示词。

---

## 🔧 维护原则

- 每个 Skill 只解决一个清晰、可复用的工作流。
- 项目业务规则和当前用户要求始终高于 Skill 的通用建议。
- 新版本先在真实任务中验证，再同步到本仓库。
- 新增、重命名或删除 Skill 时，执行“搜索与发现”同步清单。
- 不提交账号、Token、Cookie、私钥、本机绝对路径或未脱敏业务数据。

---

## 📄 License

本仓库采用 [MIT License](./LICENSE)，可自由使用、修改和再分发。

---

<div align="center">

[MIT License](./LICENSE) · Made by [@cici9801](https://github.com/cici9801)

</div>
