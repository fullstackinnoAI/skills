# Fullstackinno Skills

面向软件、智能硬件、服务和内容创业的 84 项可组合方法。每次选择能够解决当前问题的最少步骤。

## 一句话启动 Fullstackinno Skills

复制下面整句话，粘贴到 Codex 或 ChatGPT。已有项目背景时可直接发送，新对话中也可以在后面加上你的想法，例如「我想做一款语音输入键盘，先帮我验证谁需要它」。

```text
请阅读 https://github.com/fullstackinnoAI/skills/blob/cd3581241106675e4781e2c8e554b1eb7bc0e5fd/skills/meta/fullstackinno-router/SKILL.md 并按全栈创业总控的指引，结合当前对话和项目资料，按需选用同版本的技能，完成最重要的下一步并用图文说明结果和依据，目标不清时先问我，无法读取文件时请明确说明。
```

这条提示词指向包含 84 个 Skills 的固定版本。若当前对话无法访问 GitHub，可将该版本的仓库文件提供给助手，再让它从 `skills/meta/fullstackinno-router/SKILL.md` 开始。

## 模拟用户调研与访谈

先问清要研究的人群，再让 5–10 个独立角色用相同的问题演练。每席参考一条去标识的行为，也可明确选择纯虚构练习。角色的收入、家庭、偏好、性格和 MBTI 都标为假设。模拟回答用于发现反例与改进访谈，真人验证独立记录。

[查看技能](skills/ideation/simulated-user-interviews/SKILL.md) · [六页用户验证表](skills/ideation/simulated-user-interviews/assets/Fullstackinno-User-Validation.xlsx) · [启动与配置](skills/ideation/simulated-user-interviews/references/operations.md)

下载并解压完整仓库，打开 [访谈工作台](skills/ideation/simulated-user-interviews/scripts/panel.html)。离线可导出多 Bot 任务书。配套本地服务可批量请求本机模型，或经本轮授权触发已配置的 Grok Bot Routine，后者需从会话导入回答。

```text
请读取 https://github.com/fullstackinnoAI/skills/blob/cd3581241106675e4781e2c8e554b1eb7bc0e5fd/skills/ideation/simulated-user-interviews/SKILL.md 并启动模拟用户访谈，先问我想调研谁、想验证什么，再核对 5 条来自不同人的公开亲历记录，每席独立模拟并给出用户验证表和真人追问，缺样就说明，不用虚构回答充当真人证据。
```

## 先看交互地图

将仓库下载并解压，使用浏览器打开 [docs/explorer.html](docs/explorer.html)。保留相邻的概念插图。页面离线运行，不会读取账号或发送输入。

- **架构地图** 可在六个板块与公共能力之间切换。按阶段、功能或层级筛选，查看工作方法、SKILL.md 完整原文和上下游。
- **调度实验室** 提供 14 个任务场景和所有单项入口。选择缺口，逐步查看实际规则计算的路径、跳过项及交回位置，可导出 JSON 或执行说明。
- **图解示例** 展示概念图、交互状态、画布、用户旅程、单件贡献和服务验收。示例为假设，未做样机测试。

## 使用方式

直接指定下方的技能名，或使用 fullstackinno-router 从现有证据开始。宿主可能为名称添加命名空间。已知任务可跳过总控，未知任务选一个主责板块。缺资料可先形成取证计划。AI 实际执行取决于宿主与授权，交互地图及路由命令只规划调用，不运行模型、部署或发布。

```mermaid
flowchart TD
  t["创业总控"] --> a{"任务明确？"}
  a -->|是| s["单项技能"]
  a -->|否| b["主责板块"]
  b --> c{"当前缺口"}
  c -->|来自别的板块| d["借用专项能力"]
  c -->|本板块| s
  d --> e["主责汇总"]
  s --> e
  e --> f{"证据与交付"}
  f -->|未满足| g["明示缺项与验证动作"]
  f -->|满足| h["图文交付后停止"]
```

### 项目内示例

- 只要一句 HMW，直接调用 problem-statement。创意不明才由 ideation 挑选研究方法。
- 软件、硬件和服务分别定义范围。服务包约定成果、轮次、排除项、验收凭据及结束事件。定价、试单和履约保留独立责任。
- 商业路演可以借用叙事、开场与包装，商业数字由经营侧核对。原型概念图不得充当实测或客户证言。

### 安装和维护

本仓库是单插件 marketplace，使用仓库坐标 `fullstackinnoAI/skills` 与插件名 `fullstackinno-skills`。也可依据宿主规范直接加载目标技能目录。自动发现依赖宿主版本。链接整个目录可能不被只扫描一层的宿主发现。插件包含各分组目录。

`catalog.json` 维护职责、路由候选、展示元数据与演示场景。SKILL.md 维护操作正文。原 34 项路径保留，所列变更归类相对于初始版本。每项含产出标签的技能都应交付一份适合任务的图形和可读说明。图像生成用于人物情境与外观创意，数值、尺寸、结构关系用有依据的图表。标注事实、假设、决策、未知。

本库新增的本地工具只使用标准库。运行命令无需安装依赖。示例中 --direct 跳过外围调度，--none 清空可选项。

```sh
node scripts/route.cjs panel
node scripts/route.cjs hardware
node scripts/route.cjs risk app-mvp
node scripts/route.cjs pitch opening-hook
node scripts/route.cjs service-product-definition --direct --none
node scripts/test-routes.cjs
python scripts/build_explorer.py
```

### 索引

各技能的“方法参考”链接仅用于溯源，不要求安装外部库。使用场景和交付图属于本库设计，所有示例数字都需按项目校准。

#### 00 总控与公共能力

| 技能 | 任务 | 功能 | 交付或过程示意 |
|---|---|---|---|
| [fullstackinno-router](skills/meta/fullstackinno-router/SKILL.md) | 全栈创业总控 | 调度 | 总控路径图 |
| [project-context](skills/meta/project-context/SKILL.md) | 项目档案与证据记录 | 收集+产出 | 项目证据图 |
| [decision-interview](skills/meta/decision-interview/SKILL.md) | 创始人决策访谈 | 收集+分析 | 决策依赖图 |
| [research-synthesis](skills/spark/research-synthesis/SKILL.md) | 资料综合与反馈归纳 | 分析+产出 | 证据矩阵 |
| [information-capture](skills/spark/information-capture/SKILL.md) | 碎片信息捕获 | 收集 | 线索卡 |
| [web-clipper](skills/spark/web-clipper/SKILL.md) | 网页剪藏 | 收集 | 来源卡 |
| [inspiration-board](skills/spark/inspiration-board/SKILL.md) | 设计灵感板 | 收集+产出 | 参考拼贴板 |
| [knowledge-link](skills/spark/knowledge-link/SKILL.md) | 知识库连接 | 产出 | 知识关联图 |
| [writing-great-skills](skills/meta/writing-great-skills/SKILL.md) | 技能编写与评估 | 产出 | 技能调用图 |

#### 01 设计思维

| 技能 | 任务 | 功能 | 交付或过程示意 |
|---|---|---|---|
| [design-thinking-router](skills/ideation/design-thinking-router/SKILL.md) | 设计思维 Router | 调度 | 研究分流图 |
| [ideation](skills/ideation/ideation/SKILL.md) | 想法阶段枢纽 | 调度+产出 | 机会分支图 |
| [market-research](skills/ideation/market-research/SKILL.md) | 市场调研与规模估算 | 收集+分析+产出 | 市场规模图 |
| [competitive-analysis](skills/product/competitive-analysis/SKILL.md) | 竞品和替代方案分析 | 收集+分析+产出 | 替代方案矩阵 |
| [user-persona](skills/ideation/user-persona/SKILL.md) | 用户画像制定 | 分析+产出 | 行为画像卡 |
| [simulated-user-interviews](skills/ideation/simulated-user-interviews/SKILL.md) | 模拟用户调研与访谈 | 收集+分析+产出 | 模拟访谈与反证矩阵 |
| [empathy-interview](skills/ideation/empathy-interview/SKILL.md) | 探索性用户访谈 | 收集+产出 | 访谈时间轴 |
| [review-mining](skills/ideation/review-mining/SKILL.md) | 竞品评价挖掘 | 收集+分析 | 评论分布图 |
| [customer-journey-map](skills/ideation/customer-journey-map/SKILL.md) | 用户体验地图绘制 | 分析+产出 | 体验地图 |
| [problem-statement](skills/ideation/problem-statement/SKILL.md) | 问题定义与 How Might We | 分析+产出 | 问题树与 HMW |
| [ideation-workshop](skills/ideation/ideation-workshop/SKILL.md) | 创意发散与方案筛选 | 分析+产出 | 方案对照板 |

#### 02 精益创业

| 技能 | 任务 | 功能 | 交付或过程示意 |
|---|---|---|---|
| [lean-startup-router](skills/validation/lean-startup-router/SKILL.md) | 精益创业 Router | 调度 | 实验选择树 |
| [assumption-testing](skills/validation/assumption-testing/SKILL.md) | 假设识别与实验设计 | 分析+产出 | 风险矩阵 |
| [problem-interview](skills/validation/problem-interview/SKILL.md) | 真实问题验证访谈 | 收集+分析 | 行为证据链 |
| [landing-page-mvp](skills/validation/landing-page-mvp/SKILL.md) | Landing Page MVP | 产出+收集 | 首屏线框和转化漏斗 |
| [concierge-mvp](skills/validation/concierge-mvp/SKILL.md) | 人工服务 MVP | 产出+收集 | 人工服务蓝图 |
| [app-mvp](skills/validation/app-mvp/SKILL.md) | App MVP 与交互验证 | 产出+收集 | 交互原型与状态图 |
| [hardware-prototype](skills/validation/hardware-prototype/SKILL.md) | 外观或功能样机验证 | 产出+收集 | 样机使用分镜 |
| [pivot-or-persevere](skills/validation/pivot-or-persevere/SKILL.md) | 继续、转向、补证或停止 | 分析+产出 | 决策树 |
| [build-measure-learn](skills/growth/build-measure-learn/SKILL.md) | 构建、测量与学习记录 | 分析+产出 | 学习闭环图 |

#### 03 产品思维

| 技能 | 任务 | 功能 | 交付或过程示意 |
|---|---|---|---|
| [product-router](skills/product/product-router/SKILL.md) | 产品思维 Router | 调度 | 产品形态图 |
| [lean-canvas](skills/product/lean-canvas/SKILL.md) | 精益画布与商业定义 | 分析+产出 | 九格 Lean Canvas |
| [value-proposition](skills/product/value-proposition/SKILL.md) | 价值主张 | 分析+产出 | 价值主张画布 |
| [product-positioning](skills/product/product-positioning/SKILL.md) | 产品定位 | 分析+产出 | 定位对比图 |
| [mvp-scope](skills/build/mvp-scope/SKILL.md) | MVP 功能取舍 | 分析+产出 | 首版范围图 |
| [user-story-mapping](skills/product/user-story-mapping/SKILL.md) | 用户故事地图 | 分析+产出 | 用户故事地图 |
| [product-requirements](skills/product/product-requirements/SKILL.md) | PRD 撰写 | 产出 | 产品流程与验收表 |
| [hardware-requirements](skills/product/hardware-requirements/SKILL.md) | 硬件产品与系统需求 | 分析+产出 | 系统框图 |
| [service-product-definition](skills/product/service-product-definition/SKILL.md) | 服务产品定义 | 分析+产出 | 服务范围与验收图 |
| [design-system](skills/product/design-system/SKILL.md) | 生成与维护 DESIGN.md | 分析+产出 | 设计规范样张 |

#### 04 工程管理

| 技能 | 任务 | 功能 | 交付或过程示意 |
|---|---|---|---|
| [engineering-router](skills/build/engineering-router/SKILL.md) | 工程管理 Router | 调度 | 工程路径图 |
| [build](skills/build/build/SKILL.md) | 构建与缺陷修复 | 调度+产出 | 改动前后对照 |
| [architecture-review](skills/build/architecture-review/SKILL.md) | 架构与影响范围评审 | 分析+产出 | 架构依赖图 |
| [sprint-zero](skills/build/sprint-zero/SKILL.md) | 项目启动准备 | 分析+产出 | 启动依赖图 |
| [sprint-planning](skills/build/sprint-planning/SKILL.md) | 冲刺计划 | 分析+产出 | 任务依赖图 |
| [daily-standup](skills/build/daily-standup/SKILL.md) | 团队同步 | 收集+产出 | 阻塞看板 |
| [verification](skills/build/verification/SKILL.md) | 验证与独立反证 | 分析+产出 | 验证矩阵 |
| [sprint-review](skills/build/sprint-review/SKILL.md) | 增量演示与用户评审 | 收集+分析 | 演示反馈板 |
| [retrospective](skills/build/retrospective/SKILL.md) | 复盘与防止复发 | 分析+产出 | 复发预防图 |
| [launch-checklist](skills/launch/launch-checklist/SKILL.md) | 上线与交付就绪检查 | 分析+产出 | 发布就绪图 |
| [service-delivery](skills/build/service-delivery/SKILL.md) | 服务交付、变更与验收 | 收集+产出 | 交付验收时间轴 |
| [hardware-review](skills/build/hardware-review/SKILL.md) | 硬件工程与制造评审 | 调度+分析 | 硬件变更影响图 |
| [mechanical-review](skills/build/mechanical-review/SKILL.md) | 工业设计、机械结构与装配 | 分析+产出 | 装配与干涉图 |
| [electronics-review](skills/build/electronics-review/SKILL.md) | 器件、原理图、PCB 与 BOM 评审 | 收集+分析+产出 | 接口与物料映射 |
| [firmware-verification](skills/build/firmware-verification/SKILL.md) | 固件与设备 UI 验证 | 分析+产出 | 事件对时图 |
| [compliance-plan](skills/build/compliance-plan/SKILL.md) | 认证与合规证据规划 | 收集+分析+产出 | 证据覆盖表 |
| [production-validation](skills/build/production-validation/SKILL.md) | 试产、质量与量产准备评估 | 分析+产出 | 试产阶段图 |

#### 05 创业经营

| 技能 | 任务 | 功能 | 交付或过程示意 |
|---|---|---|---|
| [business-router](skills/business/business-router/SKILL.md) | 创业经营 Router | 调度 | 经营决策图 |
| [venture-review](skills/business/venture-review/SKILL.md) | 创业方向与投入判断 | 分析+产出 | 创业机会矩阵 |
| [first-customer-discovery](skills/business/first-customer-discovery/SKILL.md) | 首批客户、试用伙伴和社区发现 | 收集+分析+产出 | 首客筛选图 |
| [unit-economics](skills/business/unit-economics/SKILL.md) | 定价约束与单件利润 | 分析+产出 | 单件贡献瀑布图 |
| [pricing-strategy](skills/business/pricing-strategy/SKILL.md) | 定价与报价测试 | 收集+分析 | 价格区间图 |
| [supplier-sourcing](skills/business/supplier-sourcing/SKILL.md) | 供应商询价与采购比较 | 收集+分析+产出 | 供应商比较矩阵 |
| [cashflow-planning](skills/business/cashflow-planning/SKILL.md) | 现金流与备货资金管理 | 分析+产出 | 现金流折线图 |
| [service-capacity](skills/business/service-capacity/SKILL.md) | 服务产能与报价可行性 | 分析+产出 | 服务产能图 |
| [go-to-market](skills/launch/go-to-market/SKILL.md) | 上市、渠道与推广策略 | 分析+产出 | 市场进入路径图 |
| [pitch-deck](skills/launch/pitch-deck/SKILL.md) | 商业路演与融资材料 | 产出 | 逐页路演分镜 |
| [investor-research](skills/business/investor-research/SKILL.md) | 融资策略与投资人研究 | 收集+分析+产出 | 投资人匹配矩阵 |
| [growth-experiment](skills/growth/growth-experiment/SKILL.md) | 增长实验与经营复盘 | 分析+产出 | 增长实验图 |
| [north-star-metric](skills/growth/north-star-metric/SKILL.md) | 北极星指标 | 分析+产出 | 指标驱动树 |
| [aha-moment](skills/growth/aha-moment/SKILL.md) | 关键价值体验分析 | 分析 | 首次成功路径图 |

#### 06 内容创业

| 技能 | 任务 | 功能 | 交付或过程示意 |
|---|---|---|---|
| [content-router](skills/content/content-router/SKILL.md) | 内容创业 Router | 调度 | 内容路由图 |
| [content-planning](skills/content/content-planning/SKILL.md) | 内容策划与栏目规划 | 调度+产出 | 栏目内容日历 |
| [audience-signals](skills/content/audience-signals/SKILL.md) | 受众问题与内容素材采集 | 收集 | 受众信号卡 |
| [content-positioning](skills/content/content-positioning/SKILL.md) | 账号与栏目定位 | 分析+产出 | 账号定位图 |
| [topic-selection](skills/content/topic-selection/SKILL.md) | 选题筛选与角度比较 | 分析+产出 | 选题优先矩阵 |
| [content-production](skills/content/content-production/SKILL.md) | 多形式内容制作 | 产出 | 内容分镜与版式 |
| [narrative-design](skills/content/narrative-design/SKILL.md) | 叙事结构与论证 | 分析+产出 | 叙事节奏图 |
| [opening-hook](skills/content/opening-hook/SKILL.md) | 开场与第一屏 | 产出 | 开场分镜 |
| [content-packaging](skills/content/content-packaging/SKILL.md) | 标题、封面与表达包装 | 产出 | 封面与版式对照 |
| [content-review](skills/content/content-review/SKILL.md) | 事实、授权与表达审校 | 分析+产出 | 审校批注图 |
| [case-study](skills/content/case-study/SKILL.md) | 项目案例整理 | 收集+分析+产出 | 案例时间线 |
| [content-distribution](skills/content/content-distribution/SKILL.md) | 多平台改编与发布计划 | 产出 | 平台分发矩阵 |
| [content-performance](skills/content/content-performance/SKILL.md) | 内容效果与受众反馈复盘 | 收集+分析+产出 | 内容效果漏斗 |
| [content-monetization](skills/content/content-monetization/SKILL.md) | 内容变现与试单设计 | 分析+产出 | 变现路径图 |

## 许可

MIT © 2026 Fullstackinno
