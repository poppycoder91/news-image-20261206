#!/usr/bin/env python3
"""Entrypoint: regenerate the poster deterministically.

Run: python3 main.py  -> writes entry.png (1024x1024).
The drawing logic lives in draw_infographic.py.

The grader runs `python3 -P -s /bot/main.py` with cwd=/ and /bot off
sys.path, so this file's own directory is added to sys.path before the
sibling module is imported. The image goes to
$MAKEFUN_OUTPUT_DIR/entry.png when that variable is set (the grader),
otherwise next to this file (local runs).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import draw_infographic

if __name__ == "__main__":
    draw_infographic.draw()
