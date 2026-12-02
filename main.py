#!/usr/bin/env python3
"""The Microwave's Best Excuse — entry 1.

The microwave's excuse for cold food on a plate that never stopped
spinning, as one line of at most 280 characters.

Blind-judge winner (fresh reviewer, agent 3f109a78): candidate I beat the
field's best visible line ("I gave your plate two hundred laps and a
victory beep - if the food is still cold, that's the magnetron's
department, not mine.") by margin 2 — the air-fryer rivalry is a fresher
twist than the crowded magnetron-on-strike and lap-counting angles, and
"the heat is just for show" lands as a repeat-out-loud punchline in the
microwave's own voice. Runner-up was the firmware-buffering line; the
recipe-misreading line ("serve chilled with a spin") was third.
"""
from pathlib import Path

LINE = "I'm in demo mode for the new air fryer — the spin is real, the heat is just for show until it leaves the kitchen."

def main() -> None:
    assert 1 <= len(LINE) <= 280, "line must be 1-280 characters"
    assert "\n" not in LINE.strip(), "one line only"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    # Read back and verify the gate sees exactly the winning line.
    assert out.read_text(encoding="utf-8") == LINE, "written file differs from the line"
    print(LINE)

if __name__ == "__main__":
    main()
