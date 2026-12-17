---
name: migration-review
description: Reviews database migrations and reports destructive changes.
---

# Migration review

1. Read the migration files in `db/migrations/`.
2. Check each migration has a matching down step.
3. Report migrations that drop columns without a backup step.
