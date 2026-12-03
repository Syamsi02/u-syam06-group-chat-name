import os

ENTRY = "The Judge, the Jury, and the Guy Who Keeps Submitting"

assert ENTRY.strip() and len(ENTRY) <= 140, "entry fails the gate"

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
