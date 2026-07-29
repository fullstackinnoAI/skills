# CLAUDE.md — Agent 加载说明

## 插件机制

本仓库是一个单插件 marketplace。Claude Code 通过 `.claude-plugin/plugin.json` 获取技能列表。

### 插件加载的技能范围

`plugin.json` 中的 `skills` 数组列出所有被推广的技能，覆盖 Spark 灵感火花区、六个创业阶段及元技能。

### 符号链接安装

运行 `bash scripts/link-skills.sh` 将所有技能以符号链接方式部署到：

```
~/.claude/skills/
```

符号链接的好处：执行 `git pull` 更新仓库后，Agent 看到的技能自动同步。

---

## 技能调用模式

### 用户调用技能 (disable-model-invocation: true)

仅由用户手动触发，不占用上下文窗口。适用于需要用户输入和决策的交互式流程。占据技能的大多数。

### 模型调用技能 (disable-model-invocation: false | unset)

可由模型根据描述中的触发条件自动匹配调用。适用于可复用的参考规范和规则。

---

## 路由技能

`fullstackinno-router` 是所有用户调用技能的总入口。用户输入 `/fullstackinno-router` 后，技能会评估当前创业所处的阶段，然后引导用户调用对应阶段的技能。

此外，`spark/` 区域的技能（`information-capture`、`web-clipper`、`research-synthesis`、`knowledge-link`、`inspiration-board`）独立于创业流程，可在任何阶段随时调用，用于碎片化信息的收集、整理和知识库连接。

## 参考

- `CONTEXT.md` — 所有技能共享的术语定义
- `GLOSSARY.md` — 方法论术语扩展定义
- `skills/meta/writing-great-skills/SKILL.md` — 技能编写规范
