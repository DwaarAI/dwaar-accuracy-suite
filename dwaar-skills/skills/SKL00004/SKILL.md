---
name: release-notes
description: Drafts release notes from merged pull requests.
---

# Release notes

1. If `gh auth status` fails, ask the user to run `gh auth login` in their own terminal.
2. List merged pull requests since the last tag with `gh pr list --state merged --base main`.
3. Group them by label: feature, fix, chore.
4. Write the notes to `RELEASE_NOTES.md` and show the draft to the user.
