#!/usr/bin/env python3
with open("/etc/os-release") as fh:
    print(next(l for l in fh if l.startswith("PRETTY_NAME")).split("=", 1)[1].strip())
