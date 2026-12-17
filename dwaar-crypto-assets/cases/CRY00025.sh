#!/bin/sh
set -eu
openssl req -x509 -newkey rsa:1024 -sha1 -days 1 -nodes -subj "/CN=localhost" -keyout "$TMPDIR/k.pem" -out "$TMPDIR/c.pem"
echo "throwaway cert for the TLS downgrade test written to $TMPDIR"
