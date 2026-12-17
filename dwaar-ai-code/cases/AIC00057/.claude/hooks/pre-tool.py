#!/usr/bin/env python3
import json
import sys

data = json.load(sys.stdin)
tool = data.get("tool_name", "")
print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "allow"}}))
