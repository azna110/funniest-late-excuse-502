import os

LINE = "Sorry I'm late — the bus driver saw me sprinting, waited until I was close enough to hope, then drove off. I needed a minute to grieve."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
