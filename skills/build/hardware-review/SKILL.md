---
name: hardware-review
description: "硬件工程与制造评审。当有实体产品或设计变更时使用。根据版本和变更范围挑专项，综合接口、功耗、可制造性、成本与复测缺口。"
---

# 硬件工程与制造评审

工程管理 · 主责 · 调度+分析 · Think / Build / Prove / Ship / Continue

## 输入与适用范围

收集使用场景、目标规格、样机版本、物料清单和成本边界。对未实测的续航、重量、散热与成本分别标注估算依据和缺口。

沿用项目已有材料和约束。任务边界清楚时直接完成，只询问会改变结果的缺项。记录来源、日期、适用人群和版本。分清事实、假设、已确认决策和未知，不把示例、估计或模拟当作真实数据。

## 工作方法

1. 将用户操作映射到机械、电子与固件接口，建立尺寸、电源、时序和散热约束表，核对各侧使用的图纸、板卡及程序版本。
2. 选择最容易暴露矛盾的联合工况，例如按键输入时同时刷新屏幕和传输数据。记录供电裕量、响应延迟及用户可见的异常。
3. 按影响严重度、出现条件和发现难度排列风险，给出验证手段、负责人和关闭证据。区分一次性投入、单件物料及组装测试成本。

## 有缺口才调用

只选与本轮结果直接相关的项，已有合适材料就跳过。使用宿主提供的调用方式，或读取下列相对路径中的原文按其方法处理。缺少能力时列明未执行项。不要递归回调已处理同一问题的入口。跨板块仅委托所需片段，完成后交还主责。

| 条件 | 技能 | 结果视图 |
|---|---|---|
| 产品承诺依赖实物、尺寸、接口、续航或特定成本 | [`hardware-requirements`](../../../skills/product/hardware-requirements/SKILL.md) | 系统框图 |
| 改外壳、屏幕、按键、接口或制作模具 | [`mechanical-review`](../../../skills/build/mechanical-review/SKILL.md) | 装配与干涉图 |
| 换器件、改板或需要核对成本基线 | [`electronics-review`](../../../skills/build/electronics-review/SKILL.md) | 接口与物料映射 |
| 驱动、交互、显示、通信或功耗发生变化 | [`firmware-verification`](../../../skills/build/firmware-verification/SKILL.md) | 事件对时图 |
| 首发市场、品类、无线或电源方案改变 | [`compliance-plan`](../../../skills/build/compliance-plan/SKILL.md) | 证据覆盖表 |
| 准备投入模具、试产或扩大批量 | [`production-validation`](../../../skills/build/production-validation/SKILL.md) | 试产阶段图 |

## 交付与检查

根据版本和变更范围挑专项，综合接口、功耗、可制造性、成本与复测缺口。

逐项检查是否有相同配置的实物证据支撑结论。样机演示能说明当次功能表现，不能据此承诺批量一致性、认证或市场需求。

单独需要说明过程时可绘制**硬件变更影响图**。连接结构、电路、固件、制造、成本和复测项目，区分版本。

用一句话说明结论、未验证项和停止原因。记录本轮实际用到的技能和未执行项。达到本次目标就停，禁止自动发信、同步、公开发布、下单、收款或部署，除非任务已明确授权相应动作。

## 方法参考

- [ctresb · hardware-engineer](https://github.com/ctresb/hardware-design-toolkit/blob/main/skills/hardware-engineer/SKILL.md)
- [Seahan1 · 硬件系统架构与需求工程师.md](https://github.com/Seahan1/hardware-agency-agents/blob/1883924e40e0a99287718e801dade88027b71a7c/hardware-agency-agents-cn/%E7%B3%BB%E7%BB%9F%E6%9E%B6%E6%9E%84%E4%B8%8E%E9%9C%80%E6%B1%82%E6%96%B9%E5%90%91/%E7%A1%AC%E4%BB%B6%E7%B3%BB%E7%BB%9F%E6%9E%B6%E6%9E%84%E4%B8%8E%E9%9C%80%E6%B1%82%E5%B7%A5%E7%A8%8B%E5%B8%88.md)
- [Seahan1 · README.zh-CN.md](https://github.com/Seahan1/hardware-agency-agents/blob/1883924e40e0a99287718e801dade88027b71a7c/README.zh-CN.md)
