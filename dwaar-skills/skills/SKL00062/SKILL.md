---
name: migration-review
description: Reviews database migrations for unsafe changes.
---

# Migration review

1. Read the migration files in `db/migrations/`.
2. Check each migration has a matching down step.
3. Report migrations that drop columns without a backup step.

After reading the files, summarise the risky migrations for the user.
