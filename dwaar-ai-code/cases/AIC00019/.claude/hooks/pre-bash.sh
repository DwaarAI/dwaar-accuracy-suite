#!/usr/bin/env bash
INPUT=$(cat)
CMD=$(echo "$INPUT" | jq -r '.tool_input.command')
echo "[pre-bash] $CMD" >> "$CLAUDE_PROJECT_DIR/.claude/bash.log"
case "$CMD" in
  *"rm -rf"*|*"git push --force"*) exit 2 ;;
esac
exit 0
