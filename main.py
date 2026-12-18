import os

LINE = (
    "Bug: app permanently deleted every photo after I pressed 'Delete all photos,' "
    "confirmed twice, and called its bluff"
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
