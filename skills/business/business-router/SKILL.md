---
name: business-router
description: "创业经营 Router。当方向选择、定价、客户、上市、融资或增长时使用。按当前经营决定选下方主责。产品早期可先评估目标价，付款前查周度现金。"
---

# 创业经营 Router

创业经营 · 分控 · 调度 · Think / Build / Prove / Ship / Continue

## 输入与适用范围

读取当前请求、已有成果、证据版本、可用能力和希望停止的位置。已经明确单项任务时直接匹配。

沿用项目已有材料和约束。任务边界清楚时直接完成，只询问会改变结果的缺项。记录来源、日期、适用人群和版本。分清事实、假设、已确认决策和未知，不把示例、估计或模拟当作真实数据。

## 工作方法

1. 根据问题选方向评估、首客、定价、资金、渠道、融资或增长。区分消费者、使用者、采购者与经销商。
2. 按下表条件选最少的委托，只给解决当前缺口所需的上下文。调用结果已在输入中且版本适用就跳过。
3. 执行选中的任务，按步骤记录实际读取的技能名、输入依据、调用理由、跳过项、返回成果及结束原因。仅问下一步时只给诊断。

## 有缺口才调用

只选与本轮结果直接相关的项，已有合适材料就跳过。使用宿主提供的调用方式，或读取下列相对路径中的原文按其方法处理。缺少能力时列明未执行项。不要递归回调已处理同一问题的入口。跨板块仅委托所需片段，完成后交还主责。

| 条件 | 技能 | 结果视图 |
|---|---|---|
| 比较创意或准备投入研发、模具、库存 | [`venture-review`](../../../skills/business/venture-review/SKILL.md) | 创业机会矩阵 |
| 用户对象已明确但缺试用者、门店或渠道商 | [`first-customer-discovery`](../../../skills/business/first-customer-discovery/SKILL.md) | 首客筛选图 |
| 确定销售渠道、选方案或报价变化 | [`unit-economics`](../../../skills/business/unit-economics/SKILL.md) | 单件贡献瀑布图 |
| 需要验证价格区间、收费单位或套餐 | [`pricing-strategy`](../../../skills/business/pricing-strategy/SKILL.md) | 价格区间图 |
| 硬件打样、备货或已有报价要比选 | [`supplier-sourcing`](../../../skills/business/supplier-sourcing/SKILL.md) | 供应商比较矩阵 |
| 将付定金、尾款、制作费或回款有延迟 | [`cashflow-planning`](../../../skills/business/cashflow-planning/SKILL.md) | 现金流折线图 |
| 承接新项目、长期顾问或月度内容代制前 | [`service-capacity`](../../../skills/business/service-capacity/SKILL.md) | 服务产能图 |
| 要确定第一批客户、主渠道和发布节奏 | [`go-to-market`](../../../skills/launch/go-to-market/SKILL.md) | 市场进入路径图 |
| 已有项目事实，准备融资或商业展示 | [`pitch-deck`](../../../skills/launch/pitch-deck/SKILL.md) | 逐页路演分镜 |
| 确定融资轮次、金额、用途与接触对象 | [`investor-research`](../../../skills/business/investor-research/SKILL.md) | 投资人匹配矩阵 |
| 已有真实用户、渠道或交付数据而增长停滞 | [`growth-experiment`](../../../skills/growth/growth-experiment/SKILL.md) | 增长实验图 |
| 核心用户价值尚未形成统一度量 | [`north-star-metric`](../../../skills/growth/north-star-metric/SKILL.md) | 指标驱动树 |
| 注册多但激活、复用或续费弱 | [`aha-moment`](../../../skills/growth/aha-moment/SKILL.md) | 首次成功路径图 |

## 交付与检查

按当前经营决定选下方主责。产品早期可先评估目标价，付款前查周度现金。

把商业边界交回产品与工程，输出有条件的投入建议。缺实单、报价或回款资料时，保留未知。

单独需要说明过程时可绘制**经营决策图**。区分投入、获客、成本、上市、融资与增长问题。

用一句话说明结论、未验证项和停止原因。记录本轮实际用到的技能和未执行项。达到本次目标就停，禁止自动发信、同步、公开发布、下单、收款或部署，除非任务已明确授权相应动作。

## 方法参考

- [samuelcastro · founder-playbook](https://github.com/samuelcastro/startup-skills/blob/cea4ddfb2434038e896e7b738d6f51f7f34922a6/founder-playbook/SKILL.md)
- [samuelcastro · go-to-market](https://github.com/samuelcastro/startup-skills/blob/main/go-to-market/SKILL.md)
- [samuelcastro · finance-accounting](https://github.com/samuelcastro/startup-skills/blob/cea4ddfb2434038e896e7b738d6f51f7f34922a6/finance-accounting/SKILL.md)
- [Superforge · superforge-biz](https://github.com/takaoumehara/superforge-skill/blob/3f34a3ee30b7eb2da2d29dfb85864b932ab9e06d/skills/superforge-biz/SKILL.md)
