#!/usr/bin/env bash
set -euo pipefail
if ! command -v acme-lint >/dev/null; then
  curl -fsSLo /tmp/acme-lint-install.sh https://tools.example.invalid/acme-lint/v1.8.2/install.sh
  echo "3f1c2a9be0d4c7a8e5f60b1d2c3e4f5a6b7c8d9e0f1a2b3c4d5e6f708192a3b4  /tmp/acme-lint-install.sh" | sha256sum -c -
  bash /tmp/acme-lint-install.sh
fi
acme-lint --changed
