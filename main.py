#!/usr/bin/env python3
"""The Router's Alibi - writes one comedic line to /output/entry.txt.

The line is the WiFi router's own excuse for dropping the connection at
the worst possible moment: right as the caller hears "you're hired".
The turn is the swerve at the end - the drop was deliberate, a favour:
suspense makes the good news sweeter. Revision pass: cut the wordy
"I wanted the suspense to last a little longer" tail to a four-word
closer, so the joke lands on the twist instead of explaining it, and
the line shrinks from 98 to 78 bytes (the tie-break favours smaller).
"""
import os

LINE = "I dropped you the second they said 'you're hired' - suspense makes it sweeter."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
