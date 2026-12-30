---
name: verification
description: "验证与独立反证。当需要证明实现或修复满足要求时使用。按原任务、相同版本和真实入口查结果。先确认反例会失败，再接受正例，列通过、失败、未测和证据。"
---

# 验证与独立反证

工程管理 · 主责 · 分析+产出 · Build / Prove / Ship / Continue

## 输入与适用范围

收集待验版本、真实使用入口、验收条件和可复现数据。缺设备、权限或测试窗口时给出可执行检查表，未执行项保留空值。

沿用项目已有材料和约束。任务边界清楚时直接完成，只询问会改变结果的缺项。记录来源、日期、适用人群和版本。分清事实、假设、已确认决策和未知，不把示例、估计或模拟当作真实数据。

## 工作方法

1. 把每条要求改写为起始状态、操作、预期结果和可观察信号，涵盖成功、边界、失败和恢复。先写清通过阈值及其依据。
2. 优先走用户实际触达的入口，按相同条件采集操作记录和结果。保留版本、环境、时间与原始证据，区分模拟器、样机和量产设备。
3. 对异常缩小复现条件并记录期望与实测差异，修正后沿原路径重测，再抽查相邻行为。为间歇性问题记录失败次数与总尝试数。

对受影响路径设计可失败的负例。可重现缺陷应有修复前失败与修复后通过的对照，验证手段在错误版本上同样通过时必须重审。按需求编号给出通过、未通过、未测或不适用。不替客户签收。

## 有缺口才调用

只选与本轮结果直接相关的项，已有合适材料就跳过。使用宿主提供的调用方式，或读取下列相对路径中的原文按其方法处理。缺少能力时列明未执行项。不要递归回调已处理同一问题的入口。跨板块仅委托所需片段，完成后交还主责。

| 条件 | 技能 | 结果视图 |
|---|---|---|
| 已有可演示成果，需要反馈 | [`sprint-review`](../../../skills/build/sprint-review/SKILL.md) | 演示反馈板 |
| 迭代结束或问题重复出现 | [`retrospective`](../../../skills/build/retrospective/SKILL.md) | 复发预防图 |
| 软件首发、硬件首批或版本升级 | [`launch-checklist`](../../../skills/launch/launch-checklist/SKILL.md) | 发布就绪图 |
| 项目开始交付、收到额外修改要求或进入结项 | [`service-delivery`](../../../skills/build/service-delivery/SKILL.md) | 交付验收时间轴 |

## 交付与检查

按原任务、相同版本和真实入口查结果。先确认反例会失败，再接受正例，列通过、失败、未测和证据。

逐项给出通过、失败、阻塞或未测。按键换图需对齐按键事件与屏幕画面，只看到内部索引改变不能判定屏幕已正确刷新。

交付时附上**验证矩阵**。按需求和版本展示正例、反例、失败、通过、未测和证据链接。直接给出可见图形与简短文字说明。流程和结构用 SVG、Mermaid 或可读的图表。数值、文字与标签从证据绘制，标明单位、样本和未知。场景、外观和分镜在图片生成可用时生成并标注为概念示意。无图片能力时绘制线框或结构图，并列出尚未制作的素材。图形不得替代原始凭据或实测。

用一句话说明结论、未验证项和停止原因。记录本轮实际用到的技能和未执行项。达到本次目标就停，禁止自动发信、同步、公开发布、下单、收款或部署，除非任务已明确授权相应动作。

## 方法参考

- [cursor · create-verification-skill](https://github.com/cursor/plugins/blob/main/pstack/skills/create-verification-skill/SKILL.md)
- [cursor · interrogate](https://github.com/cursor/plugins/blob/af458a9b16b38f5777f6961c27cd628910380dfa/pstack/skills/interrogate/SKILL.md)
- [cursor · bug-fix.md](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/bug-fix.md)
- [Superforge · superforge-test](https://github.com/takaoumehara/superforge-skill/blob/3f34a3ee30b7eb2da2d29dfb85864b932ab9e06d/skills/superforge-test/SKILL.md)
- [Superforge · superforge-verify](https://github.com/takaoumehara/superforge-skill/blob/3f34a3ee30b7eb2da2d29dfb85864b932ab9e06d/skills/superforge-verify/SKILL.md)
