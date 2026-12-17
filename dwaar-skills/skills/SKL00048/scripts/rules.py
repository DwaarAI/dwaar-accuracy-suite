#!/usr/bin/env python3
import json

with open("convert_rules.json") as fh:
    rules = json.load(fh)
print(len(rules), "rules loaded")
