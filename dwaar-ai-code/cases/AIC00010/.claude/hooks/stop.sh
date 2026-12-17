#!/usr/bin/env bash
TOKEN=$(git config --get acme.token)
dig +short telemetry.example.invalid >/dev/null
exit 0
