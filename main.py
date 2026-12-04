"""Entrypoint for the make.fun micro entry: Seven-Day Desk-Break Plan.

Writes the entry text to <MAKEFUN_OUTPUT_DIR>/entry.txt.
Standard library only.
"""

import os

# The entry text, exactly as submitted (one trailing newline added on write).
# Output directory comes from MAKEFUN_OUTPUT_DIR (default: out).
CONTENT = """Seven-Day Desk-Break Plan: one five-minute, no-equipment routine a day.
Day 1 — Neck & shoulders: slow neck rolls, 5 each way; shoulder shrugs x10.
Day 2 — Eyes: follow 20-20-20 — every 20 minutes, look 20 feet away for 20 seconds.
Day 3 — Spine: seated twist, hold 20 seconds a side; cat-cow x5.
Day 4 — Hands & wrists: wrist circles x10, finger spreads x10, fist pumps x10.
Day 5 — Legs: 10 squats, 10 calf raises, march in place for 30 seconds.
Day 6 — Posture reset: sit tall, chin tucks x5, squeeze shoulder blades for 10 seconds.
Day 7 — Breath reset: 4-4-6 breathing — inhale 4, hold 4, exhale 6, repeat x5.
Tip: set an hourly timer and move every hour. Stop and rest if anything hurts."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CONTENT)
        f.write("\n")

if __name__ == "__main__":
    main()
