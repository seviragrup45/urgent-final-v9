import os

ENTRY = (
    "I jammed because I am old and tired and the paper was not loaded properly tonight."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
