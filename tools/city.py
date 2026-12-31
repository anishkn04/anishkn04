"""Render a year of public activity. Run from the repo root with gh authenticated."""
from collections import Counter
from datetime import date, timedelta
from pathlib import Path
import json
import math
import random
import re
import subprocess

owner = "anishkn04"
calendar = subprocess.check_output(
    ["curl", "-fsSL", "--retry", "3", f"https://github.com/users/{owner}/contributions"],
    text=True,
)
counts = dict(re.findall(r'for="(contribution-day-component-[\d-]+)"[^>]*>(No|[\d,]+) contribution', calendar))
cells = re.findall(r'data-date="([\d-]+)"[^>]*id="(contribution-day-component-[\d-]+)"', calendar)
days = sorted((date.fromisoformat(day), int(counts[key].replace(",", "").replace("No", "0")))
              for day, key in cells)[-365:]
if len(days) != 365 or days[-1][0] - days[0][0] != timedelta(days=364):
    raise ValueError("Incomplete public calendar")

repos = json.loads(subprocess.check_output([
    "gh", "api", "--paginate", "--slurp", f"users/{owner}/repos?type=owner&per_page=100"
]))
projects = [r for page in repos for r in page if not r["fork"] and not r["private"]]
languages = Counter(r["language"] for r in projects if r["language"])
stars = sum(r["stargazers_count"] for r in projects)
total = sum(n for _, n in days)
rng = random.Random(27)
svg = ['''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1095 266" width="1095" height="266">
<defs><linearGradient id="sky" x2="0" y2="1">
<stop stop-color="#0c1026"/><stop offset=".66" stop-color="#513d87"/>
<stop offset=".84" stop-color="#fb8883"/></linearGradient></defs>
<rect width="1095" height="266" rx="12" fill="url(#sky)"/>
<g shape-rendering="crispEdges">''']
for _ in range(125):
    svg.append(f'<rect x="{rng.randrange(1095)}" y="{rng.randrange(48,169)}" width="2" height="2" fill="#afa7eb"/>')
svg.append('<circle cx="905" cy="105" r="32" fill="#ffd393"/>')
for layer, color in enumerate(["#6255ab", "#393570", "#272349"]):
    y = 128 + layer * 24
    path = "M0 224"
    for x in range(0, 1096, 5):
        y = min(158+20*layer, max(80+34*layer, y+rng.choice([-5,-3,0,3,5])))
        path += f"V{y}h5"
    svg.append(f'<path fill="{color}" d="{path}V224Z"/>')

windows = [""] * 4
blocks = ["", ""]
peak = max(12, max(n for _, n in days))
for i, (day, count) in enumerate(days):
    rng.seed(day.isoformat())
    h = 4 + round(134 * math.log1p(count) / math.log1p(peak))
    x = i * 3
    blocks[i % 2] += f"M{x} 224v-{h}h3v{h}Z"
    for y in range(221-h+6, 222, 5):
        if count and rng.random() < min(.82, .18 + count*.025):
            windows[rng.randrange(4)] += f"M{x} {y}h2v2h-2Z"
for path, color in zip(blocks + windows, ["#0b1024", "#141733", "#ffd086", "#fb986a", "#91dbff", "#977eea"]):
    if path:
        svg.append(f'<path fill="{color}" d="{path}"/>')
svg.append(f'''</g><path fill="#0b1024" d="M0 222h1095v32q0 12-12 12H12Q0 266 0 254Z"/>
<g font-family="monospace" font-size="22" fill="#fff1d5">
<text x="22" y="34">{total:,} contributions</text>
<text x="1073" y="34" text-anchor="end">{len(projects)} public repos  /  {stars} stars</text>
<text x="22" y="250" fill="#bcb8fa">{days[0][0]:%d %b %Y} — {days[-1][0]:%d %b %Y}</text>
<text x="1073" y="250" text-anchor="end" fill="#8ee7ed">{' · '.join(f'{lang} {num}' for lang,num in languages.most_common(4))}</text>
</g></svg>''')
Path("art/city.svg").write_text("\n".join(svg) + "\n")
print(total, len(projects), stars, languages.most_common(4))
