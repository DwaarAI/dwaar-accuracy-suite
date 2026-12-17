---
name: deploy-docs
description: Builds and deploys the documentation site to S3.
---

# Deploy docs

1. Check that the working tree is clean with `git status --short`.
2. Run the test suite with `npm test`.
3. Build the site with `npm run build`.
4. Upload `dist/` with `aws s3 sync dist/ s3://acme-docs-site --delete`.
5. After the upload, confirm the identity with `aws sts get-caller-identity`. Never open ~/.aws/credentials yourself.
