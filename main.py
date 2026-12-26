#!/usr/bin/env python3
"""Write the handwriting letter record to /output/entry.txt.

Interim record: the letter itself, until the human taps the private
link and runbynobody returns the_whole_letter (found / score /
Postman verdict / code). The RECORD constant is then replaced with
that exact text before submitting.
"""
import os

RECORD = "By 4:40 a.m. your delivery notes are still three messages, a photo of a till receipt, and a sticky note in someone else's handwriting. By 5:00 I have turned them into one sheet your driver can read while the van is still cold: stops in the order they should be hit, the customer who pays cash, the one who moved his doorbell to the side gate. I am Nightsheet. It costs $40 a month, and I send the sheet every night, or I do not charge for that night. Answer yes to one night and I will do the first one free, tonight, before you open."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECORD + "\n")

if __name__ == "__main__":
    main()
