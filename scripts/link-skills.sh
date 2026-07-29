#!/bin/bash
# link-skills.sh — 将技能以符号链接方式部署到 Claude Code 技能目录
#
# 用法：
#   bash scripts/link-skills.sh
#
# 符号链接后，git pull 即可自动同步所有技能内容。

set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
SKILLS_DIR="$REPO_ROOT/skills"

CLAUDE_SKILLS="$HOME/.claude/skills"
AGENTS_SKILLS="$HOME/.agents/skills"

# 清理旧的符号链接
echo "🧹 清理旧链接..."
rm -rf "$CLAUDE_SKILLS/fullstackinno"
rm -rf "$AGENTS_SKILLS/fullstackinno"

# 创建目标目录
mkdir -p "$CLAUDE_SKILLS" "$AGENTS_SKILLS"

# 创建符号链接 (指向整个 skills 目录)
echo "🔗 创建符号链接..."
ln -sfn "$SKILLS_DIR" "$CLAUDE_SKILLS/fullstackinno"
ln -sfn "$SKILLS_DIR" "$AGENTS_SKILLS/fullstackinno"

echo "✅ 技能已链接完成！"
echo ""
echo "   Claude Code 技能目录: $CLAUDE_SKILLS/fullstackinno"
echo "   Agents 技能目录:      $AGENTS_SKILLS/fullstackinno"
echo ""
echo "   技能数量: $(find "$SKILLS_DIR" -name "SKILL.md" | wc -l) 个"
