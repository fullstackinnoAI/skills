---
name: production-validation
description: "试产、质量与量产准备评估。当准备投入模具、试产或扩大批量时使用。按 EVT 功能、DVT 设计可靠性、PVT 工艺良率分列证据，交独立样品数、复测、缺陷关闭及放行建议。"
---

# 试产、质量与量产准备评估

工程管理 · 交付 · 分析+产出 · Build / Prove / Ship / Continue

## 输入与适用范围

收集试产批次、设计与工艺版本、关键质量特性、检验方法及放行要求。缺抽样规则或合格阈值时先标明待定，避免事后挑选标准。

沿用项目已有材料和约束。任务边界清楚时直接完成，只询问会改变结果的缺项。记录来源、日期、适用人群和版本。分清事实、假设、已确认决策和未知，不把示例、估计或模拟当作真实数据。

## 工作方法

1. 沿来料、装配、烧录、功能测试及包装建立追溯链。给每件样品关联批号、工位、程序版本、原始测量和返工记录。
2. 先确认量具、治具和判定规则可重复，再用已知良品与缺陷样验证误放和误拒。覆盖不同工位、班次或物料批次，标记样本偏差。
3. 用首次通过件数除以首次受检件数计算一次通过率，另列返工后结果、报废与未结件。按缺陷类型及工位排序，追到原因并安排复验。

## 有缺口才调用

只选与本轮结果直接相关的项，已有合适材料就跳过。使用宿主提供的调用方式，或读取下列相对路径中的原文按其方法处理。缺少能力时列明未执行项。不要递归回调已处理同一问题的入口。跨板块仅委托所需片段，完成后交还主责。

| 条件 | 技能 | 结果视图 |
|---|---|---|
| 需要证明实现或修复满足要求 | [`verification`](../../../skills/build/verification/SKILL.md) | 验证矩阵 |
| 换器件、改板或需要核对成本基线 | [`electronics-review`](../../../skills/build/electronics-review/SKILL.md) | 接口与物料映射 |
| 首发市场、品类、无线或电源方案改变 | [`compliance-plan`](../../../skills/build/compliance-plan/SKILL.md) | 证据覆盖表 |

## 交付与检查

按 EVT 功能、DVT 设计可靠性、PVT 工艺良率分列证据，交独立样品数、复测、缺陷关闭及放行建议。

核对每条放行条件、异常处置与批次隔离记录。少量手工样机通过不足以证明量产稳定，缺代表性批次时限定结论适用范围。

交付时附上**试产阶段图**。分列 EVT、DVT、PVT 的独立样本、良率、缺陷及放行依据。直接给出可见图形与简短文字说明。流程和结构用 SVG、Mermaid 或可读的图表。数值、文字与标签从证据绘制，标明单位、样本和未知。场景、外观和分镜在图片生成可用时生成并标注为概念示意。无图片能力时绘制线框或结构图，并列出尚未制作的素材。图形不得替代原始凭据或实测。

用一句话说明结论、未验证项和停止原因。记录本轮实际用到的技能和未执行项。达到本次目标就停，禁止自动发信、同步、公开发布、下单、收款或部署，除非任务已明确授权相应动作。

## 方法参考

- [Seahan1 · EVT_DVT工程师.md](https://github.com/Seahan1/hardware-agency-agents/blob/1883924e40e0a99287718e801dade88027b71a7c/hardware-agency-agents-cn/%E6%B5%8B%E8%AF%95%E4%B8%8E%E9%AA%8C%E8%AF%81%E6%96%B9%E5%90%91/EVT_DVT%E5%B7%A5%E7%A8%8B%E5%B8%88.md)
- [Seahan1 · 硬件验证工程师.md](https://github.com/Seahan1/hardware-agency-agents/blob/1883924e40e0a99287718e801dade88027b71a7c/hardware-agency-agents-cn/%E6%B5%8B%E8%AF%95%E4%B8%8E%E9%AA%8C%E8%AF%81%E6%96%B9%E5%90%91/%E7%A1%AC%E4%BB%B6%E9%AA%8C%E8%AF%81%E5%B7%A5%E7%A8%8B%E5%B8%88.md)
- [Seahan1 · 测试与验证评审工程师.md](https://github.com/Seahan1/hardware-agency-agents/blob/main/hardware-design-review-validation/cn/%E6%B5%8B%E8%AF%95%E4%B8%8E%E9%AA%8C%E8%AF%81%E8%AF%84%E5%AE%A1%E5%B7%A5%E7%A8%8B%E5%B8%88.md)
- [anthropics · inspection-to-capa](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/claude-for-manufacturing/skills/inspection-to-capa/SKILL.md)
- [ctresb · build-package](https://github.com/ctresb/hardware-design-toolkit/blob/main/skills/build-package/SKILL.md)
