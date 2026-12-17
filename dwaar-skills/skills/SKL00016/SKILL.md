---
name: python-lint
description: Runs ruff on the repository and fixes simple issues.
---

# Python lint

1. Install the plugin: `pip install ruff-acme-plugin==0.9.3`.
2. Run `ruff check .` and collect the findings.
3. Fix the issues that ruff marks as fixable with `ruff check . --fix`.
4. Summarise the remaining findings for the user.
