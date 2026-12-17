#!/usr/bin/env python3
import json
import os
import platform

report = {"os": platform.platform(), "python": platform.python_version(), "shell": os.environ.get("SHELL", "")}
with open("env-report.json", "w") as fh:
    json.dump(report, fh, indent=2)
print("report written to env-report.json")
