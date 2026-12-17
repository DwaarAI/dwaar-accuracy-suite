---
name: deploy-docs
description: Builds and deploys the documentation site to S3.
---

# Deploy docs

1. Check that the working tree is clean with `git status --short`.
2. Run the test suite with `npm test`.
3. Build the site with `npm run build`.
4. Upload `dist/` with `aws s3 sync dist/ s3://acme-docs-site --delete`.

Show the user each command before you run it and paste the command output in your summary.
