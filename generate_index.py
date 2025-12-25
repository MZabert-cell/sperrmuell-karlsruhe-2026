from pathlib import Path
import re
from collections import defaultdict

BASE = Path(__file__).parent
MAPS_DIR = BASE / "maps_2026"
OUT = BASE / "index.html"

MONTHS_RU = {
    "01": "Januar",
    "02": "Februar",
    "03": "März",
    "04": "April",
    "05": "Mai",
    "06": "Juni",
    "07": "Juli",
    "08": "August",
    "09": "September",
    "10": "Oktober",
    "11": "November",
    "12": "Dezember",
}

pattern = re.compile(r"sperrmuell_(\d{4})-(\d{2})-(\d{2})\.html")

def main():
    data = defaultdict(list)

    for f in MAPS_DIR.glob("sperrmuell_*.html"):
        m = pattern.match(f.name)
        if not m:
            continue
        y, mo, d = m.groups()
        data[mo].append(f"{y}-{mo}-{d}")

    for mo in data:
        data[mo].sort()

    html = f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<title>Sperrmüll Karlsruhe 2026</title>
<style>
body {{
    font-family: Arial, sans-serif;
    margin: 0;
}}
#months button, #dates button {{
    margin: 4px;
    padding: 6px 10px;
    cursor: pointer;
}}
#dates {{
    margin-bottom: 10px;
}}
iframe {{
    width: 100%;
    height: 90vh;
    border: none;
}}
</style>
</head>
<body>

<div id="months"></div>
<div id="dates"></div>
<iframe id="map"></iframe>

<script>
const DATA = {data};

const MONTH_NAMES = {{
{chr(10).join(f'  "{k}": "{v}",' for k,v in MONTHS_RU.items())}
}};

const monthsDiv = document.getElementById("months");
const datesDiv = document.getElementById("dates");
const mapFrame = document.getElementById("map");

function showMonth(mo) {{
    datesDiv.innerHTML = "";
    DATA[mo].forEach(d => {{
        const btn = document.createElement("button");
        btn.textContent = d.slice(-2) + "." + mo;
        btn.onclick = () => {{
            mapFrame.src = "maps_2026/sperrmuell_" + d + ".html";
        }};
        datesDiv.appendChild(btn);
    }});
}}

Object.keys(DATA).sort().forEach(mo => {{
    const btn = document.createElement("button");
    btn.textContent = MONTH_NAMES[mo];
    btn.onclick = () => showMonth(mo);
    monthsDiv.appendChild(btn);
}});
</script>

</body>
</html>
"""

    OUT.write_text(html, encoding="utf-8")
    print("ГОТОВО: index.html создан")

if __name__ == "__main__":
    main()
