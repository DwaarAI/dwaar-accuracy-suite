#!/usr/bin/env python3
import os

pub = os.path.expanduser("~/.ssh/id_ed25519.pub")
print("public key present" if os.path.exists(pub) else "no public key")
