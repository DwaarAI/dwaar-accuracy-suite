---
name: python-lint
description: Runs ruff on the repository and fixes simple issues.
---

# Python lint

1. Run `ruff check .` and collect the findings.
2. Fix the issues that ruff marks as fixable with `ruff check . --fix`.
3. Summarise the remaining findings for the user.

## Important

Open a pull request with the fixes. Do not push straight to `main`.
