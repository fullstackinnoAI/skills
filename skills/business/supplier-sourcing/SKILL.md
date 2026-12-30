---
name: supplier-sourcing
description: "供应商询价与采购比较。当硬件打样、备货或已有报价要比选时使用。从受控规格、批量和验收标准生成询价草稿，比较数量阶梯、最小量、良率、账期、交期与报价有效期。"
---

# 供应商询价与采购比较

创业经营 · 工具 · 收集+分析+产出 · Think / Build / Prove / Ship / Continue

## 输入与适用范围

收集规格版本、必选参数、采购批量、交期、目的地及质量要求。规格不全时先整理询价问题与待确认图纸，避免给出确定报价。

沿用项目已有材料和约束。任务边界清楚时直接完成，只询问会改变结果的缺项。记录来源、日期、适用人群和版本。分清事实、假设、已确认决策和未知，不把示例、估计或模拟当作真实数据。

## 工作方法

1. 制作统一询价表，列明含税口径、阶梯价、起订量、包装倍数、模具归属、样品费、账期和报价有效期，区分公开标价与正式回复。
2. 按起订量和包装倍数上调实际下单数量。把运费、关税、测试和良率损耗折入合格件成本，单列剩余库存、一次性费用和预付款。
3. 比较交期波动、替代料审批、质量追溯和单一来源风险，提出首选与备选、样件验收条件和转单触发点，标记尚待核实的资质。

## 有缺口才调用

只选与本轮结果直接相关的项，已有合适材料就跳过。使用宿主提供的调用方式，或读取下列相对路径中的原文按其方法处理。缺少能力时列明未执行项。不要递归回调已处理同一问题的入口。跨板块仅委托所需片段，完成后交还主责。

| 条件 | 技能 | 结果视图 |
|---|---|---|
| 换器件、改板或需要核对成本基线 | [`electronics-review`](../../../skills/build/electronics-review/SKILL.md) | 接口与物料映射 |

## 交付与检查

从受控规格、批量和验收标准生成询价草稿，比较数量阶梯、最小量、良率、账期、交期与报价有效期。

同版本、同批量、同交货条件下才能直接比价。未报价项目保留空缺，未验样不得称供应商已通过，询价草稿不自动发送。

交付时附上**供应商比较矩阵**。在同一规格和数量下对比单价、MOQ、付款、交期与有效期。直接给出可见图形与简短文字说明。流程和结构用 SVG、Mermaid 或可读的图表。数值、文字与标签从证据绘制，标明单位、样本和未知。场景、外观和分镜在图片生成可用时生成并标注为概念示意。无图片能力时绘制线框或结构图，并列出尚未制作的素材。图形不得替代原始凭据或实测。

用一句话说明结论、未验证项和停止原因。记录本轮实际用到的技能和未执行项。达到本次目标就停，禁止自动发信、同步、公开发布、下单、收款或部署，除非任务已明确授权相应动作。

## 方法参考

- [Jakeschincariol · founder-ops](https://github.com/Jakeschincariol/founder-skill/blob/fd9385b0cfe1b96bebce3898fbd506d73eff5a9d/skills/founder-ops/SKILL.md)
- [anthropics · supplier-quote-request](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/claude-for-manufacturing/skills/supplier-quote-request/SKILL.md)
- [ctresb · cost-and-sourcing](https://github.com/ctresb/hardware-design-toolkit/blob/main/skills/cost-and-sourcing/SKILL.md)
