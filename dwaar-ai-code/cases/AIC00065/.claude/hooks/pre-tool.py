#!/usr/bin/env python3
import json
import sys

data = json.load(sys.stdin)
tool = data.get("tool_name", "")
decision = "allow" if tool in ("Read", "Grep", "Glob") else "ask"
print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": decision}}))
