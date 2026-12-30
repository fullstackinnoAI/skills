---
name: engineering-router
description: "工程管理 Router。当收到实现、缺陷、工程审查或实物问题时使用。只查原因走只读分析，改行为交 Build，已有版本走验证，实物改动交硬件分支。"
---

# 工程管理 Router

工程管理 · 分控 · 调度 · Think / Build / Prove / Ship / Continue

## 输入与适用范围

读取当前请求、已有成果、证据版本、可用能力和希望停止的位置。已经明确单项任务时直接匹配。

沿用项目已有材料和约束。任务边界清楚时直接完成，只询问会改变结果的缺项。记录来源、日期、适用人群和版本。分清事实、假设、已确认决策和未知，不把示例、估计或模拟当作真实数据。

## 工作方法

1. 区分只读调查、方案选择、功能构建、修复与验收。先识别软件、固件与实物边界，按风险和依赖挑工作方法。
2. 按下表条件选最少的委托，只给解决当前缺口所需的上下文。调用结果已在输入中且版本适用就跳过。
3. 执行选中的任务，按步骤记录实际读取的技能名、输入依据、调用理由、跳过项、返回成果及结束原因。仅问下一步时只给诊断。

## 有缺口才调用

只选与本轮结果直接相关的项，已有合适材料就跳过。使用宿主提供的调用方式，或读取下列相对路径中的原文按其方法处理。缺少能力时列明未执行项。不要递归回调已处理同一问题的入口。跨板块仅委托所需片段，完成后交还主责。

| 条件 | 技能 | 结果视图 |
|---|---|---|
| 要实现或修复一个已有验收条件的版本 | [`build`](../../../skills/build/build/SKILL.md) | 改动前后对照 |
| 接口、状态、性能或跨模块变更 | [`architecture-review`](../../../skills/build/architecture-review/SKILL.md) | 架构依赖图 |
| 新项目首次启动或更换技术栈 | [`sprint-zero`](../../../skills/build/sprint-zero/SKILL.md) | 启动依赖图 |
| 工作跨多人或多个交付周期 | [`sprint-planning`](../../../skills/build/sprint-planning/SKILL.md) | 任务依赖图 |
| 团队协作存在阻碍或交接 | [`daily-standup`](../../../skills/build/daily-standup/SKILL.md) | 阻塞看板 |
| 需要证明实现或修复满足要求 | [`verification`](../../../skills/build/verification/SKILL.md) | 验证矩阵 |
| 已有可演示成果，需要反馈 | [`sprint-review`](../../../skills/build/sprint-review/SKILL.md) | 演示反馈板 |
| 迭代结束或问题重复出现 | [`retrospective`](../../../skills/build/retrospective/SKILL.md) | 复发预防图 |
| 软件首发、硬件首批或版本升级 | [`launch-checklist`](../../../skills/launch/launch-checklist/SKILL.md) | 发布就绪图 |
| 项目开始交付、收到额外修改要求或进入结项 | [`service-delivery`](../../../skills/build/service-delivery/SKILL.md) | 交付验收时间轴 |
| 有实体产品或设计变更 | [`hardware-review`](../../../skills/build/hardware-review/SKILL.md) | 硬件变更影响图 |
| 改外壳、屏幕、按键、接口或制作模具 | [`mechanical-review`](../../../skills/build/mechanical-review/SKILL.md) | 装配与干涉图 |
| 换器件、改板或需要核对成本基线 | [`electronics-review`](../../../skills/build/electronics-review/SKILL.md) | 接口与物料映射 |
| 驱动、交互、显示、通信或功耗发生变化 | [`firmware-verification`](../../../skills/build/firmware-verification/SKILL.md) | 事件对时图 |
| 首发市场、品类、无线或电源方案改变 | [`compliance-plan`](../../../skills/build/compliance-plan/SKILL.md) | 证据覆盖表 |
| 准备投入模具、试产或扩大批量 | [`production-validation`](../../../skills/build/production-validation/SKILL.md) | 试产阶段图 |

## 交付与检查

只查原因走只读分析，改行为交 Build，已有版本走验证，实物改动交硬件分支。

返回可检查的版本、测试记录、风险和缺项。工程合格不自动批准备货、发售或扩大批量。

单独需要说明过程时可绘制**工程路径图**。区分只读分析、构建、验证、硬件评审和服务结项。

用一句话说明结论、未验证项和停止原因。记录本轮实际用到的技能和未执行项。达到本次目标就停，禁止自动发信、同步、公开发布、下单、收款或部署，除非任务已明确授权相应动作。

## 方法参考

- [cursor · poteto-mode](https://github.com/cursor/plugins/blob/af458a9b16b38f5777f6961c27cd628910380dfa/pstack/skills/poteto-mode/SKILL.md)
- [Superforge · superforge](https://github.com/takaoumehara/superforge-skill/blob/3f34a3ee30b7eb2da2d29dfb85864b932ab9e06d/skills/superforge/SKILL.md)
