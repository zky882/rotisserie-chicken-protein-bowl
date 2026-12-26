import os
import re

ENTRY = "Tear warm rotisserie chicken over microwave rice, slide on a 2-minute fried egg and chili crisp: molten yolk sauces every grain, cucumber crunches, 42g protein in 5 minutes."

# Self-check against the contest gates before writing.
if not 1 <= len(ENTRY) <= 180:
    raise ValueError(f"entry must be 1-180 characters, got {len(ENTRY)}")
if "\n" in ENTRY or "\r" in ENTRY:
    raise ValueError("entry must be a single line")
if not ENTRY.strip():
    raise ValueError("entry must not be blank")
if "#" in ENTRY:
    raise ValueError("entry must not contain hashtags")
if re.search(r"https?://|www\.", ENTRY, re.IGNORECASE):
    raise ValueError("entry must not contain URLs")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

with open("/output/entry.txt", encoding="utf-8") as f:
    written = f.read()
if written != ENTRY + "\n":
    raise ValueError("read-back does not match entry")
