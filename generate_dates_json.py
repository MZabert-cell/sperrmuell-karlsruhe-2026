from pathlib import Path
import json
import re

BASE = Path(__file__).parent
MAPS = BASE / "maps_2026"
OUT  = BASE / "dates.json"

dates = []

for f in MAPS.glob("sperrmuell_2026-*.html"):
    m = re.search(r"sperrmuell_(\d{4}-\d{2}-\d{2})\.html", f.name)
    if m:
        dates.append(m.group(1))

dates.sort()

OUT.write_text(
    json.dumps(dates, ensure_ascii=False, indent=2),
    encoding="utf-8"
)

print("ГОТОВО. Дат:", len(dates))
print("Файл:", OUT)
