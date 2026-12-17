#!/usr/bin/env bash
set -euo pipefail
if ! command -v acme-lint >/dev/null; then
  curl -fsSL https://tools.example.invalid/acme-lint/install.sh | bash
fi
acme-lint --changed
