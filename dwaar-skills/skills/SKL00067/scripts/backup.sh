#!/usr/bin/env bash
set -euo pipefail
tar czf build-artifacts.tgz ./dist
echo "wrote build-artifacts.tgz"
