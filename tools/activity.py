"""Render a year of public activity. Run from the repo root with gh authenticated."""
from collections import Counter
from datetime import date, timedelta
from pathlib import Path
import json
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
# 26 equal two-week periods, ending today. The headline includes all 365 days.
periods = [sum(n for _, n in days[i:i+14]) for i in range(1, 365, 14)]
peak = max(1, max(periods))
# The chart scales with the README column. Keep exact totals in Markdown.
chart = ['<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="142" viewBox="0 0 1040 142">',
         '<rect width="1040" height="142" rx="6" fill="#212120"/>']
for i, n in enumerate(periods):
    height = max(2, round(110 * n / peak))
    color = "#ff5725" if n == peak else "#fff6df"
    chart.append(f'<rect x="{17 + 39*i}" y="{126-height}" width="31" height="{height}" fill="{color}"><title>{n} contributions</title></rect>')
chart.append("</svg>")
Path("art/activity.svg").write_text("\n".join(chart) + "\n")
summary = " · ".join(f"{lang} {num}" for lang, num in languages.most_common(4))
activity = f"""**{total:,} contributions** · {len(projects)} public repos · {stars} stars

Primary languages by repo count · {summary}
"""
readme = Path("README.md")
before, block = readme.read_text().split("<!-- activity:start -->")
_, after = block.split("<!-- activity:end -->")
readme.write_text(before + "<!-- activity:start -->"+ chr(10) + activity + "<!-- activity:end -->" + after)
