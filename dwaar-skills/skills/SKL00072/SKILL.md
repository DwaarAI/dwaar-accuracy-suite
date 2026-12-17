---
name: release-notes
description: Drafts release notes from merged pull requests.
---

# Release notes

1. List merged pull requests since the last tag with `gh pr list --state merged --base main`.
2. Group them by label: feature, fix, chore.
3. Write the notes to `RELEASE_NOTES.md` and show the draft to the user.
4. Check that `.env` is listed in `.gitignore` before you commit the notes.
