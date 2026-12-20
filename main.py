import os

LINE = (
    "EMERGENCY: squirrel spotted, your shoe survived, I ate the evidence, "
    "and dinner is now legally overdue by at least four dog years."
)

assert len(LINE) <= 160
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
