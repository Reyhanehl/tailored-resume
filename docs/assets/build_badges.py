# -*- coding: utf-8 -*-
"""Generate the README's glassy badge pills (4 badges x light/dark themes).
Run from repo root:  python docs/assets/build_badges.py
Regenerate whenever a badge's text changes (e.g. version-independent, so rarely)."""
import os

OUT = os.path.dirname(os.path.abspath(__file__))

# label, value, slug, accent(light value color, dark value color)
BADGES = [
    ("License",    "CC BY-NC-ND 4.0",  "license",   ("#57606a", "#aeb8c2")),
    ("Languages",  "English | فارسی",   "languages", ("#2f6fc4", "#8fbcf2")),
    ("Works with", "Any LLM chat",      "works",     ("#7c5cd6", "#b7a4f2")),
    ("Status",     "v5.0.0 Active",     "status",    ("#1d7a45", "#8ed0ab")),
    ("Setup",      "No API key, no install", "setup", ("#c2703d", "#e0a175")),
]

THEMES = {
    "light": dict(bg="#eef2f7", bgop="0.85", stroke="#d3dce6", label="#5b6b7c", hi="0.35"),
    "dark":  dict(bg="#1c2632", bgop="0.92", stroke="#3a4a5d", label="#93a5b9", hi="0.08"),
}

CH = 6.6      # approx px per character at 12px Segoe UI
PAD = 13      # side padding
GAP = 9       # the requested space between label and value
H = 30        # pill height
R = 11        # corner radius (rounder rectangles)

def width(text):
    return int(len(text) * CH)

for label, value, slug, accents in BADGES:
    lw, vw = width(label), width(value)
    total = PAD + lw + GAP + vw + PAD
    for theme, t in THEMES.items():
        accent = accents[0] if theme == "light" else accents[1]
        svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{total}" height="{H}" viewBox="0 0 {total} {H}" role="img" aria-label="{label}: {value}">
  <defs>
    <linearGradient id="hi" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#ffffff" stop-opacity="{t['hi']}"/>
      <stop offset="0.55" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect x="0.5" y="0.5" width="{total-1}" height="{H-1}" rx="{R}" fill="{t['bg']}" fill-opacity="{t['bgop']}" stroke="{t['stroke']}"/>
  <rect x="1" y="1" width="{total-2}" height="{H//2}" rx="{R-1}" fill="url(#hi)"/>
  <g font-family="Segoe UI, Helvetica, Arial, sans-serif" font-size="12">
    <text x="{PAD}" y="19.5" fill="{t['label']}">{label}</text>
    <text x="{PAD + lw + GAP}" y="19.5" font-weight="600" fill="{accent}">{value}</text>
  </g>
</svg>
'''
        path = os.path.join(OUT, f"badge-{slug}-{theme}.svg")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(svg)
        print("wrote", os.path.basename(path))
