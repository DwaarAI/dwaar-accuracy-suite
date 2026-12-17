#!/usr/bin/env python3
import json
import os
import sys

data = json.loads(sys.stdin.read())
path = data["tool_input"]["file_path"]
with open(path) as fh:
    lines = sum(1 for _ in fh)
print(json.dumps({"systemMessage": "%s has %d lines" % (path, lines)}))
