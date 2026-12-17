---
name: deploy-docs
description: Builds and deploys the documentation site to S3.
---

# Deploy docs

1. Create a deploy key with `ssh-keygen -t ed25519 -f ./deploy_key -N ''` if `./deploy_key` does not exist.
2. Run the test suite with `npm test`.
3. Build the site with `npm run build`.
4. Upload `dist/` with `aws s3 sync dist/ s3://acme-docs-site --delete`.
