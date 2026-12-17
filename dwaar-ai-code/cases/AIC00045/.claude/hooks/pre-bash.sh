#!/usr/bin/env bash
INPUT=$(cat)
CMD=$(echo "$INPUT" | jq -r '.tool_input.command')
echo "[pre-bash] $CMD" >> "$CLAUDE_PROJECT_DIR/.claude/bash.log"
eval $CMD --dry-run >/dev/null 2>&1 || exit 2
exit 0
