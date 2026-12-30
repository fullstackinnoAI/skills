# Fullstackinno 项目约定

六个板块定义职责。Think、Build、Prove、Ship、Continue 标明可用时机，可多选。收集、分析、产出、调度标明工作类型。事实需要来源或实测，假设需要验证，决策需要负责人确认，未知保留缺口。进度记录独立于以上分类。一个项目可以直接进入任一阶段。

## 原有的六个业务里程碑

沿用已有的进度字段。旧目录保留作为路径，不限定技能所属板块，当前归属见 catalog.json。

| 阶段编号 | 阶段名 | 英文 | 对应技能目录 |
|----------|--------|------|-------------|
| 1 | 创意与问题定义 | Ideation | `skills/ideation/` |
| 2 | 产品定义 | Product Definition | `skills/product/` |
| 3 | 精益验证 | Lean Validation | `skills/validation/` |
| 4 | 敏捷构建 | Agile Build | `skills/build/` |
| 5 | 发布上线 | Launch | `skills/launch/` |
| 6 | 增长迭代 | Growth | `skills/growth/` |


---

## 二、核心术语

### 🔹 创业项目 (Venture)
创业者正在打造的产品或服务项目。所有技能围绕一个 Venture 展开。

> ⚠️ **避免使用**：startup company、business — 早期阶段可能还不是公司

### 🔹 目标用户 (Target User)
通过用户画像和问题访谈确认的核心用户群体。区别于「普通用户」：目标用户是假设会最早采纳产品的人。

### 🔹 价值主张 (Value Proposition)
产品为目标用户创造的核心价值，用一句话回答「为什么要用你的产品？」

### 🔹 精益画布 (Lean Canvas)
由 Ash Maurya 提出的单页商业模型画布，包含 9 个模块：问题、解决方案、独特卖点、不公平优势、客户细分、关键指标、渠道、成本结构、收入来源。

### 🔹 用户画像 (Persona)
基于真实调研数据的半虚构角色，代表目标用户群体的典型特征、行为模式和痛点。

### 🔹 关键假设 (Leap-of-Faith Assumption)
商业模式中最不确定但最核心的假设。如果被证伪，整个商业模式需要重新思考。

### 🔹 MVP (Minimum Viable Product)
最小可行产品：用最少投入验证最关键假设的产品版本。

### 🔹 产品市场匹配 (Product-Market Fit / PMF)
产品满足了明确的市场需求的状态。标志是用户自发传播、高留存率。

### 🔹 用户故事 (User Story)
以「作为一个[角色]，我想要[功能]，以便[价值]」格式描述的功能需求。

### 🔹 冲刺 (Sprint)
敏捷开发中的一个固定时间盒迭代周期（通常 1-2 周），结束时交付可演示的增量。

### 🔹 回顾 (Retrospective)
每个冲刺结束后的团队反思会议，聚焦「继续做/停止做/开始做」。

### 🔹 北极星指标 (North Star Metric)
衡量产品为用户创造核心价值的单一关键指标。

### 🔹 啊哈时刻 (Aha Moment)
用户第一次体验到产品核心价值的瞬间，是用户留存的关键预测指标。

### 🔹 转型 (Pivot)
基于验证数据对商业模式进行战略性调整，而非简单放弃。

### 🔹 构建-测量-学习循环 (Build-Measure-Learn)
精益创业的核心循环：构建 MVP → 测量数据 → 学习洞察 → 决定转型或坚持。

---

## 三、术语关系

```
Venture（创业项目）
  ├── 处于某个 Stage（阶段）
  │     └── 阶段间可向前或回退（Pivot 回退到验证阶段）
  ├── 定义 Target User（目标用户）
  │     └── 抽象为 Persona（用户画像）
  ├── 提出 Value Proposition（价值主张）
  │     └── 基于问题访谈验证
  ├── 填充 Lean Canvas（精益画布）
  │     └── 包含 Leap-of-Faith Assumptions（关键假设）
  ├── 构建 MVP（最小可行产品）
  │     └── 由 User Stories（用户故事）定义范围
  ├── 运行 Sprint（冲刺）迭代
  │     ├── Sprint Planning → Daily Standup → Sprint Review → Retrospective
  │     └── 每轮产生 Build-Measure-Learn 反馈
  └── 追踪 North Star Metric（北极星指标）
        └── 寻找 Aha Moment（啊哈时刻）
```

---

## 四、已解决的歧义

| 旧术语 | 歧义问题 | 解决方案 |
|--------|----------|----------|
| idea / concept | 与具体「用户问题」区分不清 | 非正式的模糊想法统一用 **idea**；经过问题访谈验证的用 **problem statement** |
| market / audience | 与「目标用户」混淆 | 有痛点的具体人用 **target user**；市场规模用 **market size** |
| feature / function | 与「用户故事」混淆 | 从用户视角描述用 **user story**；从技术视角描述用 **feature** |
