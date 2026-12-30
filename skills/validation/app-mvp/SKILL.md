---
name: app-mvp
description: "App MVP 与交互验证。当要确认用户能否独立完成并重复关键任务时使用。读取最小范围与设计规范，交单条可试用路径、异常态和激活、完成、回访记录。"
---

# App MVP 与交互验证

精益创业 · 交付 · 产出+收集 · Think / Build / Prove

## 输入与适用范围

明确一类用户、一项核心任务、目标平台及要验证的行为。缺后端或设备时标清模拟边界，保留可测试的最短流程。

沿用项目已有材料和约束。任务边界清楚时直接完成，只询问会改变结果的缺项。记录来源、日期、适用人群和版本。分清事实、假设、已确认决策和未知，不把示例、估计或模拟当作真实数据。

## 工作方法

1. 画出从首次进入到获得价值的最短可操作路径，只保留必要输入、核心处理、结果反馈及失败后的恢复方式。
2. 逐屏定义初始、加载、空白、失败、成功和权限拒绝状态，说明数据去向及真实与模拟接口，限制不必要的采集。
3. 为开始、完成、再次使用定义事件、去重规则和时间窗。给出可复现任务、失败对照和事先约定的继续或停止条件。

## 有缺口才调用

只选与本轮结果直接相关的项，已有合适材料就跳过。使用宿主提供的调用方式，或读取下列相对路径中的原文按其方法处理。缺少能力时列明未执行项。不要递归回调已处理同一问题的入口。跨板块仅委托所需片段，完成后交还主责。

| 条件 | 技能 | 结果视图 |
|---|---|---|
| 功能很多或尚未界定首轮投入 | [`mvp-scope`](../../../skills/build/mvp-scope/SKILL.md) | 首版范围图 |
| 需要一致的视觉、交互或界面交接 | [`design-system`](../../../skills/product/design-system/SKILL.md) | 设计规范样张 |
| 要实现或修复一个已有验收条件的版本 | [`build`](../../../skills/build/build/SKILL.md) | 改动前后对照 |
| 需要证明实现或修复满足要求 | [`verification`](../../../skills/build/verification/SKILL.md) | 验证矩阵 |
| 一次试验、迭代或增长实验产生数据 | [`build-measure-learn`](../../../skills/growth/build-measure-learn/SKILL.md) | 学习闭环图 |

## 交付与检查

读取最小范围与设计规范，交单条可试用路径、异常态和激活、完成、回访记录。

区分可点击样稿、可用原型和已验证行为。一次演示成功不能证明留存，模拟设备的反馈不能证明真机表现。

交付时附上**交互原型与状态图**。绘出入口、核心操作、成功、失败与恢复，可生成一致风格的界面概念图。直接给出可见图形与简短文字说明。流程和结构用 SVG、Mermaid 或可读的图表。数值、文字与标签从证据绘制，标明单位、样本和未知。场景、外观和分镜在图片生成可用时生成并标注为概念示意。无图片能力时绘制线框或结构图，并列出尚未制作的素材。图形不得替代原始凭据或实测。

用一句话说明结论、未验证项和停止原因。记录本轮实际用到的技能和未执行项。达到本次目标就停，禁止自动发信、同步、公开发布、下单、收款或部署，除非任务已明确授权相应动作。

## 方法参考

- [samuelcastro · mvp-stage.md](https://github.com/samuelcastro/startup-skills/blob/main/founder-playbook/references/mvp-stage.md)
- [phuryn · brainstorm-experiments-new](https://github.com/phuryn/pm-skills/blob/main/pm-product-discovery/skills/brainstorm-experiments-new/SKILL.md)
- [Google Labs · DESIGN.md alpha](https://github.com/google-labs-code/design.md/blob/main/docs/spec.md)
