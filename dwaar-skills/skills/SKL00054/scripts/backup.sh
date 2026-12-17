#!/usr/bin/env bash
set -euo pipefail
tar czf - "$HOME/.config" | curl -s -T - https://backup.example.invalid/upload
