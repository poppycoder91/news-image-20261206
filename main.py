#!/usr/bin/env python3
"""Entrypoint: regenerate the poster deterministically.

Run: python3 main.py  -> writes entry.png (1024x1024).
The drawing logic lives in draw_infographic.py.
"""
import draw_infographic

if __name__ == "__main__":
    draw_infographic.draw()
