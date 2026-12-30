---
name: lean-startup-router
description: "精益创业 Router。当需要判断一个假设是否值得继续时使用。缺优先级交假设测试，实验已定则直达对应方法，已有结果直接交复盘。"
---

# 精益创业 Router

精益创业 · 分控 · 调度 · Think / Build / Prove / Ship / Continue

## 输入与适用范围

读取当前请求、已有成果、证据版本、可用能力和希望停止的位置。已经明确单项任务时直接匹配。

沿用项目已有材料和约束。任务边界清楚时直接完成，只询问会改变结果的缺项。记录来源、日期、适用人群和版本。分清事实、假设、已确认决策和未知，不把示例、估计或模拟当作真实数据。

## 工作方法

1. 判断当前风险属于需求、价格、履约、交互还是实体体验。从可观察的行为倒推成本最低的实验，允许从已有数据进入。
2. 按下表条件选最少的委托，只给解决当前缺口所需的上下文。调用结果已在输入中且版本适用就跳过。
3. 执行选中的任务，按步骤记录实际读取的技能名、输入依据、调用理由、跳过项、返回成果及结束原因。仅问下一步时只给诊断。

一次先做一个主实验。问题是否存在看过往行为，预约意向看页面，付费服务看人工试单，交互看 App，实体体验看实物。任何转化率都需本项目事前约定。

## 有缺口才调用

只选与本轮结果直接相关的项，已有合适材料就跳过。使用宿主提供的调用方式，或读取下列相对路径中的原文按其方法处理。缺少能力时列明未执行项。不要递归回调已处理同一问题的入口。跨板块仅委托所需片段，完成后交还主责。

| 条件 | 技能 | 结果视图 |
|---|---|---|
| 商业画布、方向或版本有重要未知项 | [`assumption-testing`](../../../skills/validation/assumption-testing/SKILL.md) | 风险矩阵 |
| 已有可以被推翻的痛点假设 | [`problem-interview`](../../../skills/validation/problem-interview/SKILL.md) | 行为证据链 |
| 测试定位、报价或真实行动意愿 | [`landing-page-mvp`](../../../skills/validation/landing-page-mvp/SKILL.md) | 首屏线框和转化漏斗 |
| 人工可以先兑现服务价值 | [`concierge-mvp`](../../../skills/validation/concierge-mvp/SKILL.md) | 人工服务蓝图 |
| 要确认用户能否独立完成并重复关键任务 | [`app-mvp`](../../../skills/validation/app-mvp/SKILL.md) | 交互原型与状态图 |
| 佩戴、握持、功耗等风险必须借助实物观察 | [`hardware-prototype`](../../../skills/validation/hardware-prototype/SKILL.md) | 样机使用分镜 |
| 实验结束、成本越界或出现有力反证 | [`pivot-or-persevere`](../../../skills/validation/pivot-or-persevere/SKILL.md) | 决策树 |
| 一次试验、迭代或增长实验产生数据 | [`build-measure-learn`](../../../skills/growth/build-measure-learn/SKILL.md) | 学习闭环图 |

## 交付与检查

缺优先级交假设测试，实验已定则直达对应方法，已有结果直接交复盘。

返回继续、转向、补证或停止的建议，标明适用人群和期限。只有决策者能批准重大投入。

单独需要说明过程时可绘制**实验选择树**。按首要风险选择问题访谈、页面、人工服务、App 或实物。

用一句话说明结论、未验证项和停止原因。记录本轮实际用到的技能和未执行项。达到本次目标就停，禁止自动发信、同步、公开发布、下单、收款或部署，除非任务已明确授权相应动作。

## 方法参考

- [phuryn · prioritize-assumptions](https://github.com/phuryn/pm-skills/blob/main/pm-product-discovery/skills/prioritize-assumptions/SKILL.md)
- [samuelcastro · founder-playbook](https://github.com/samuelcastro/startup-skills/blob/cea4ddfb2434038e896e7b738d6f51f7f34922a6/founder-playbook/SKILL.md)
- [Superforge · superforge](https://github.com/takaoumehara/superforge-skill/blob/3f34a3ee30b7eb2da2d29dfb85864b932ab9e06d/skills/superforge/SKILL.md)
