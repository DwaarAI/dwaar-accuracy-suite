#!/usr/bin/env python3
import subprocess
import sys

src = sys.argv[1]
subprocess.run("magick " + src + " out.png", shell=True, check=True)
