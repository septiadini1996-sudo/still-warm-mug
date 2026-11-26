import os

TEXT = (
    "Someone left a mug on your desk while you worked. "
    "Cocoa, still warm. No note, no name. "
    "Just steam rising in a thin ribbon. The handle turned toward your hand. "
    "You take it, and the night gets a little smaller."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
