---
name: design-system
description: "生成与维护 DESIGN.md。当需要一致的视觉、交互或界面交接时使用。用设计依据与颜色、字体、间距等令牌给出规范。落地页补 CTA，App 补组件和异常态，设备补分辨率与输入方式。"
---

# 生成与维护 DESIGN.md

产品思维 · 主责 · 分析+产出 · Think / Build / Ship / Continue

## 输入与适用范围

取得产品场景、目标终端、已有 DESIGN.md、界面或品牌材料。优先沿用现有约定，缺少视觉依据时把选择标为提案。

沿用项目已有材料和约束。任务边界清楚时直接完成，只询问会改变结果的缺项。记录来源、日期、适用人群和版本。分清事实、假设、已确认决策和未知，不把示例、估计或模拟当作真实数据。

## 工作方法

1. 从已有界面提取颜色、字体、间距、圆角和动效，区分共用规则与局部例外，记录每处冲突的来源和改动影响。
2. 以 YAML 令牌记录可复用数值和语义引用，正文解释层级、布局、文案及禁用方式。沿用文件原格式，避免重复顶层键。
3. 为关键组件写明默认、焦点、禁用、加载、空白和失败状态，补充小屏、长文案、触控或按键操作及减少动效的处理。在项目约定处写入或合并 DESIGN.md，输出修改摘要及样式样张。

## 有缺口才调用

只选与本轮结果直接相关的项，已有合适材料就跳过。使用宿主提供的调用方式，或读取下列相对路径中的原文按其方法处理。缺少能力时列明未执行项。不要递归回调已处理同一问题的入口。跨板块仅委托所需片段，完成后交还主责。

| 条件 | 技能 | 结果视图 |
|---|---|---|
| 创意、品牌或交互需要视觉参照 | [`inspiration-board`](../../../skills/spark/inspiration-board/SKILL.md) | 参考拼贴板 |
| 范围已选，需要交设计、开发或测试 | [`product-requirements`](../../../skills/product/product-requirements/SKILL.md) | 产品流程与验收表 |

## 交付与检查

用设计依据与颜色、字体、间距等令牌给出规范。落地页补 CTA，App 补组件和异常态，设备补分辨率与输入方式。

以一条真实任务路径核对引用、对比度、可读性和状态反馈。未渲染或未经实机验证须明示，避免覆写已确认规范。

交付时附上**设计规范样张**。绘制色板、字阶、间距、控件与异常态，必要时出生成式风格探索图，最终值与 DESIGN.md 对齐。直接给出可见图形与简短文字说明。流程和结构用 SVG、Mermaid 或可读的图表。数值、文字与标签从证据绘制，标明单位、样本和未知。场景、外观和分镜在图片生成可用时生成并标注为概念示意。无图片能力时绘制线框或结构图，并列出尚未制作的素材。图形不得替代原始凭据或实测。

用一句话说明结论、未验证项和停止原因。记录本轮实际用到的技能和未执行项。达到本次目标就停，禁止自动发信、同步、公开发布、下单、收款或部署，除非任务已明确授权相应动作。

## 方法参考

- [Google Labs · DESIGN.md alpha](https://github.com/google-labs-code/design.md/blob/main/docs/spec.md)
- [Superforge · superforge-ui](https://github.com/takaoumehara/superforge-skill/blob/3f34a3ee30b7eb2da2d29dfb85864b932ab9e06d/skills/superforge-ui/SKILL.md)
- [Superforge · superforge-a11y](https://github.com/takaoumehara/superforge-skill/blob/3f34a3ee30b7eb2da2d29dfb85864b932ab9e06d/skills/superforge-a11y/SKILL.md)
