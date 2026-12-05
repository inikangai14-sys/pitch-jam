#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam entry.

Writes one original four-line game pitch to /output/entry.txt.
Deterministic: stdlib only, no network, no clock, no randomness.
"""

import os

PITCH = (
    "Name: The Last Bus\n"
    "Hook: You drive the last bus through a city that re-deals its own streets every night, and every passenger is lying about where they need to go.\n"
    "Core loop: In your first 30 seconds you pick up a rider, hear their whispered clue, and choose one of three glowing turns before the street behind you folds away.\n"
    "Why replay: Every run the Street Dealer re-deals the map and a new cast of passengers with new secrets, and earning a rider's trust unlocks their true destination \u2014 a stop that exists only for you.\n"
)


def main() -> None:
    lines = PITCH.rstrip("\n").split("\n")
    assert len(lines) == 4, f"pitch must be exactly 4 lines, got {len(lines)}"
    assert len(PITCH) <= 800, f"pitch must be <= 800 chars, got {len(PITCH)}"
    assert len(PITCH.split()) <= 120, "pitch must be <= 120 words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
