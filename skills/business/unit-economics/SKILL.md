---
name: unit-economics
description: "定价约束与单件利润。当确定销售渠道、选方案或报价变化时使用。按净收入减完整变动成本算每件贡献与贡献率，单列固定投入、回本销量和情景。反推目标整机成本。"
---

# 定价约束与单件利润

创业经营 · 主责 · 分析+产出 · Think / Prove / Ship / Continue

## 输入与适用范围

明确计算单位、币种、税费口径、售价、销量、成本与产能。空白项标未知，仅在确认不适用时计零，保留报价日期和来源。

沿用项目已有材料和约束。任务边界清楚时直接完成，只询问会改变结果的缺项。记录来源、日期、适用人群和版本。分清事实、假设、已确认决策和未知，不把示例、估计或模拟当作真实数据。

## 工作方法

1. 从成交额扣除折扣、退款和代收税费得到净收入。按合格出货量分摊物料损耗与组装，另列履约、渠道、保修和服务变动成本。
2. 分别计算毛利与单件贡献，注明成本边界。用总贡献额除以净收入得到贡献率，仅在单件贡献为正时将固定成本除以它并向上取整得保本量。
3. 用基准和不利情景改变售价、良率、退货率和销量，比较保本量与可供产能。分列经营利润、扣除启动投入的累计现金及回本期。

## 有缺口才调用

只选与本轮结果直接相关的项，已有合适材料就跳过。使用宿主提供的调用方式，或读取下列相对路径中的原文按其方法处理。缺少能力时列明未执行项。不要递归回调已处理同一问题的入口。跨板块仅委托所需片段，完成后交还主责。

| 条件 | 技能 | 结果视图 |
|---|---|---|
| 需要验证价格区间、收费单位或套餐 | [`pricing-strategy`](../../../skills/business/pricing-strategy/SKILL.md) | 价格区间图 |
| 硬件打样、备货或已有报价要比选 | [`supplier-sourcing`](../../../skills/business/supplier-sourcing/SKILL.md) | 供应商比较矩阵 |
| 将付定金、尾款、制作费或回款有延迟 | [`cashflow-planning`](../../../skills/business/cashflow-planning/SKILL.md) | 现金流折线图 |
| 承接新项目、长期顾问或月度内容代制前 | [`service-capacity`](../../../skills/business/service-capacity/SKILL.md) | 服务产能图 |

## 交付与检查

按净收入减完整变动成本算每件贡献与贡献率，单列固定投入、回本销量和情景。反推目标整机成本。

核查退款和损耗没有重复扣减，净收入为零时不报贡献率。经营利润为正但累计现金仍为负时，须明确尚未回本。

交付时附上**单件贡献瀑布图**。净收入逐项扣除变动成本，单列贡献、固定投入、保本量与现金流。直接给出可见图形与简短文字说明。流程和结构用 SVG、Mermaid 或可读的图表。数值、文字与标签从证据绘制，标明单位、样本和未知。场景、外观和分镜在图片生成可用时生成并标注为概念示意。无图片能力时绘制线框或结构图，并列出尚未制作的素材。图形不得替代原始凭据或实测。

用一句话说明结论、未验证项和停止原因。记录本轮实际用到的技能和未执行项。达到本次目标就停，禁止自动发信、同步、公开发布、下单、收款或部署，除非任务已明确授权相应动作。

## 方法参考

- [Jakeschincariol · unit_economics.py](https://github.com/Jakeschincariol/founder-skill/blob/fd9385b0cfe1b96bebce3898fbd506d73eff5a9d/skills/founder-cfo/unit_economics.py)
- [Jakeschincariol · compile.py](https://github.com/Jakeschincariol/founder-skill/blob/fd9385b0cfe1b96bebce3898fbd506d73eff5a9d/skills/founder-plan/compile.py)
- [noique · finance-landed-cost-unit-economics.md](https://github.com/noique/cross-border-ecommerce-skills/blob/main/finance/finance-landed-cost-unit-economics.md)
- [samuelcastro · business-model](https://github.com/samuelcastro/startup-skills/blob/cea4ddfb2434038e896e7b738d6f51f7f34922a6/business-model/SKILL.md)
- [samuelcastro · unit-economics.md](https://github.com/samuelcastro/startup-skills/blob/cea4ddfb2434038e896e7b738d6f51f7f34922a6/business-model/references/unit-economics.md)
