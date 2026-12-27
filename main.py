import os

ENTRY = "Fleetwood Mac's 'Dreams' — the second that bassline rolls in, my thumb is already back on replay like it's muscle memory."

assert len(ENTRY) <= 200
assert "\n" not in ENTRY

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
