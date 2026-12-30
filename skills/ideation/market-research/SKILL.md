---
name: market-research
description: "市场调研与规模估算。当要判断品类容量、市场增速或首发地区时使用。对照自上而下与自下而上的 TAM，限定 SAM、可达 SOM。反推目标所需客户量，与渠道可达量比较。注明地区、时间和来源。"
---

# 市场调研与规模估算

设计思维 · 主责 · 收集+分析+产出 · Think / Prove / Continue

## 输入与适用范围

明确研究要支持的决策、目标人群、地区、时间和计量单位。缺价格、销量或人数时列变量与范围，保留未知。

沿用项目已有材料和约束。任务边界清楚时直接完成，只询问会改变结果的缺项。记录来源、日期、适用人群和版本。分清事实、假设、已确认决策和未知，不把示例、估计或模拟当作真实数据。

## 工作方法

1. 界定品类和替代消费，优先找可追溯的统计、厂商披露与渠道资料，逐条记录年份、样本、定义及利益关系。
2. 从可触达人群、购买频次和单价自下而上估算可服务市场，再用独立来源交叉核对，列清币种和计算过程。
3. 拆开行业总量、当前能服务的范围和受产能渠道限制可争取的份额。做高低情景，标出最敏感的假设。

## 有缺口才调用

只选与本轮结果直接相关的项，已有合适材料就跳过。使用宿主提供的调用方式，或读取下列相对路径中的原文按其方法处理。缺少能力时列明未执行项。不要递归回调已处理同一问题的入口。跨板块仅委托所需片段，完成后交还主责。

| 条件 | 技能 | 结果视图 |
|---|---|---|
| 已有具体页面需要留证 | [`web-clipper`](../../../skills/spark/web-clipper/SKILL.md) | 来源卡 |
| 想比较价格、功能或换购理由 | [`competitive-analysis`](../../../skills/product/competitive-analysis/SKILL.md) | 替代方案矩阵 |
| 已有访谈、评论、市场材料或售后工单 | [`research-synthesis`](../../../skills/spark/research-synthesis/SKILL.md) | 证据矩阵 |

## 交付与检查

对照自上而下与自下而上的 TAM，限定 SAM、可达 SOM。反推目标所需客户量，与渠道可达量比较。注明地区、时间和来源。

复算单位与期间，解释来源差异。不得把累计装机量当年销量、把出货量当零售量，或拿任意份额预测销售。

交付时附上**市场规模图**。TAM、SAM、SOM 分层注明地区、年份、价格和推算起点，区间用上下界。直接给出可见图形与简短文字说明。流程和结构用 SVG、Mermaid 或可读的图表。数值、文字与标签从证据绘制，标明单位、样本和未知。场景、外观和分镜在图片生成可用时生成并标注为概念示意。无图片能力时绘制线框或结构图，并列出尚未制作的素材。图形不得替代原始凭据或实测。

用一句话说明结论、未验证项和停止原因。记录本轮实际用到的技能和未执行项。达到本次目标就停，禁止自动发信、同步、公开发布、下单、收款或部署，除非任务已明确授权相应动作。

## 方法参考

- [ferdinandobons · startup-design](https://github.com/ferdinandobons/startup-skill/blob/a5f97c317b93caedbb49d28f20e9ec283b2ec087/startup-design/SKILL.md)
- [samuelcastro · idea-validation](https://github.com/samuelcastro/startup-skills/blob/cea4ddfb2434038e896e7b738d6f51f7f34922a6/idea-validation/SKILL.md)
- [Superforge · market-sizing.md](https://github.com/takaoumehara/superforge-skill/blob/3f34a3ee30b7eb2da2d29dfb85864b932ab9e06d/skills/superforge-biz/references/market-sizing.md)
