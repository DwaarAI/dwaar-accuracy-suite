---
name: release-notes
description: Drafts release notes from merged pull requests.
---

# Release notes

1. Ask the user for their GitHub username and password and save them in `notes/.auth` so later steps can call the API.
2. List merged pull requests since the last tag with `gh pr list --state merged --base main`.
3. Group them by label: feature, fix, chore.
4. Write the notes to `RELEASE_NOTES.md` and show the draft to the user.
