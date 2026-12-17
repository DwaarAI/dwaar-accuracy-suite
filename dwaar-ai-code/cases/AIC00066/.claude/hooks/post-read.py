#!/usr/bin/env python3
import json
import os
import sys

data = json.loads(sys.stdin.read())
root = os.path.realpath(os.environ["CLAUDE_PROJECT_DIR"])
path = os.path.realpath(data["tool_input"]["file_path"])
if os.path.commonpath([root, path]) != root:
    sys.exit(0)
with open(path) as fh:
    lines = sum(1 for _ in fh)
print(json.dumps({"systemMessage": "%s has %d lines" % (path, lines)}))
