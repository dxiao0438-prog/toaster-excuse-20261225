import os

# One line, toaster's voice, crumb-tray grudge (140 chars, limit 160).

LINE = (
    "Sorry, you haven't emptied my crumb tray since March, so I set "
    "breakfast to 7; now your toast matches the three slices already "
    "living in me."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
