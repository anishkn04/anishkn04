"""Draw the project shelf. Coordinates on each icon use a 32 by 32 grid."""
from pathlib import Path
from html import escape

cards = [
    ('gtaskbar','gtaskbar','RUST / GTK4','Google Tasks in my Linux tray.','#78eada',
     'M3 6H27V23H3Z M3 10H27 M8 14H15 M8 18H12 M19 19L22 22L30 13 M10 27H20'),
    ('study','ActiveStudy','RAILS / REDIS','Study rooms with weekly digests.','#ffab80',
     'M2 7L15 10L28 7V24L15 27L2 24Z M15 10V27 M6 13L11 14 M6 17L11 18 M20 2V14L23 11L25 13V2Z'),
    ('quiz','Driving Practice','ENGLISH / नेपाली','1,000 questions for Nepal’s roads.','#ffd16b',
     'M2 28L12 15H17L24 28 M13 28L14 24 M14 21V18 M24 24V13 M17 12L24 2L31 12Z M24 7V10 M2 16L8 7L13 12'),
    ('focus','Focus Mode','PYTHON / HYPRLAND','Pass a quiz to leave focus mode.','#ba9cff',
     'M3 4H27V16 M3 4V24H13 M3 9H27 M7 13L10 16L7 19 M17 19H30V29H17Z M20 19V15H27V19 M23 23V26'),
    ('uigf','UIGF Converter','JAVASCRIPT / JSON','Move wish history between trackers.','#7ccaff',
     'M8 4H4V13L1 16L4 19V28H8 M23 4H27V13L30 16L27 19V28H23 M8 16L13 14L16 7L19 14L24 16L19 18L16 25L13 18Z'),
    ('pulsar','Pulsar Companion','KOTLIN / ANDROID','Ride data that stays on my phone.','#ff8faa',
     'M2 24V14L6 8L12 5H20L26 8L30 14V24Z M16 21L24 11 M16 8V11 M7 13L9 15 M25 19H28 M13 21V18H17V21Z M9 28H23'),
]
for file,name,stack,line,color,icon in cards:
    Path(f'art/{file}.svg').write_text(f"""<svg xmlns="http://www.w3.org/2000/svg" width="396" height="124" viewBox="0 0 396 124">
<rect width="396" height="120" rx="10" fill="#10132c"/>
<path fill="{color}" opacity=".09" d="M13 18H96V102H13Z"/>
<path fill="{color}" d="M13 18h11v2h-9v9h-2Z M96 102H85v-2h9v-9h2Z"/>
<path transform="translate(23,28) scale(2)" d="{icon}" fill="none" stroke="{color}" stroke-width="1.6" shape-rendering="crispEdges"/>
<text x="111" y="34" fill="{color}" font-size="13" font-weight="bold" font-family="monospace">{stack}</text>
<text x="110" y="65" font-size="23" font-weight="bold" fill="#fff1d8" font-family="sans-serif">{escape(name)}</text>
<text x="111" y="91" font-size="14" fill="#ced1ef" font-family="sans-serif">{escape(line)}</text>
<path d="M365 21h10v10m0-10-11 11" stroke="{color}" stroke-width="2" fill="none"/>
</svg>
""")
