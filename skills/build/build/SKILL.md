---
name: build
description: "构建与缺陷修复。当要实现或修复一个已有验收条件的版本时使用。功能按最小端到端增量交付。缺陷先复现再定位根因、最小修复、同路径复测，交变更证据。"
---

# 构建与缺陷修复

工程管理 · 主责 · 调度+产出 · Build / Prove / Continue

## 输入与适用范围

读取已确认的用户任务、范围边界、现有实现和验收条件。缺少目标设备或数据样本时，先标明可模拟部分与待实测部分。

沿用项目已有材料和约束。任务边界清楚时直接完成，只询问会改变结果的缺项。记录来源、日期、适用人群和版本。分清事实、假设、已确认决策和未知，不把示例、估计或模拟当作真实数据。

## 工作方法

1. 沿真实入口追到用户看得见的结果，选出能独立交付的最小改动。列明涉及的模块、状态变化和保持原样的行为。
2. 先记录原行为和复现条件，再按输入、状态处理、结果呈现打通一条完整路径。优先复用已有接口，隔离临时模拟数据。
3. 逐项交付改动清单、版本、验证记录和撤回办法。若证据否定原假设，去掉仅为该假设增加的处理，重新定位原因。

## 有缺口才调用

只选与本轮结果直接相关的项，已有合适材料就跳过。使用宿主提供的调用方式，或读取下列相对路径中的原文按其方法处理。缺少能力时列明未执行项。不要递归回调已处理同一问题的入口。跨板块仅委托所需片段，完成后交还主责。

| 条件 | 技能 | 结果视图 |
|---|---|---|
| 接口、状态、性能或跨模块变更 | [`architecture-review`](../../../skills/build/architecture-review/SKILL.md) | 架构依赖图 |
| 新项目首次启动或更换技术栈 | [`sprint-zero`](../../../skills/build/sprint-zero/SKILL.md) | 启动依赖图 |
| 工作跨多人或多个交付周期 | [`sprint-planning`](../../../skills/build/sprint-planning/SKILL.md) | 任务依赖图 |
| 团队协作存在阻碍或交接 | [`daily-standup`](../../../skills/build/daily-standup/SKILL.md) | 阻塞看板 |
| 需要证明实现或修复满足要求 | [`verification`](../../../skills/build/verification/SKILL.md) | 验证矩阵 |
| 项目开始交付、收到额外修改要求或进入结项 | [`service-delivery`](../../../skills/build/service-delivery/SKILL.md) | 交付验收时间轴 |
| 需要一致的视觉、交互或界面交接 | [`design-system`](../../../skills/product/design-system/SKILL.md) | 设计规范样张 |

## 交付与检查

功能按最小端到端增量交付。缺陷先复现再定位根因、最小修复、同路径复测，交变更证据。

用相同条件对照改动前后，覆盖正常操作、一次失败和恢复。仅有编译成功或静态截图时，保留运行结果未验证的标记。

交付时附上**改动前后对照**。展示原始路径、改动边界、复测与撤回路径，界面改动配同条件截图或标注为示意。直接给出可见图形与简短文字说明。流程和结构用 SVG、Mermaid 或可读的图表。数值、文字与标签从证据绘制，标明单位、样本和未知。场景、外观和分镜在图片生成可用时生成并标注为概念示意。无图片能力时绘制线框或结构图，并列出尚未制作的素材。图形不得替代原始凭据或实测。

用一句话说明结论、未验证项和停止原因。记录本轮实际用到的技能和未执行项。达到本次目标就停，禁止自动发信、同步、公开发布、下单、收款或部署，除非任务已明确授权相应动作。

## 方法参考

- [cursor · bug-fix.md](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/bug-fix.md)
- [cursor · feature.md](https://github.com/cursor/plugins/blob/af458a9b16b38f5777f6961c27cd628910380dfa/pstack/skills/poteto-mode/playbooks/feature.md)
- [cursor · swarm](https://github.com/cursor/plugins/blob/af458a9b16b38f5777f6961c27cd628910380dfa/pstack/skills/swarm/SKILL.md)
- [Superforge · superforge-dev](https://github.com/takaoumehara/superforge-skill/blob/3f34a3ee30b7eb2da2d29dfb85864b932ab9e06d/skills/superforge-dev/SKILL.md)
- [Superforge · superforge-debug](https://github.com/takaoumehara/superforge-skill/blob/3f34a3ee30b7eb2da2d29dfb85864b932ab9e06d/skills/superforge-debug/SKILL.md)
