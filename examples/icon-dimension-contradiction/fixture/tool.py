#!/usr/bin/env python3
"""A stand-in icon generator. The canvas is intentionally larger than the shipped set."""

OUT_SIZE = 128


def render(name):
    return f"{name}-{OUT_SIZE}x{OUT_SIZE}.png"
