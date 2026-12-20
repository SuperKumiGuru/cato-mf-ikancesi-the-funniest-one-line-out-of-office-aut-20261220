# Out-of-office reply: OOO date/time set-up lands on "never" for instant-laugh misdirection that reads as a real away-message while subverting expectations.
import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")

os.makedirs(OUTPUT_DIR, exist_ok=True)

reply = "I'm out of the office and will respond to your email at approximately the same time as never."

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    f.write(reply)
