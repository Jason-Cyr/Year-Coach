#!/bin/sh
# Double-click to open your year. Close the window to stop it.
cd "$(dirname "$0")" && exec python3 serve.py --open
