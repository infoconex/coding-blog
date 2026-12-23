#!/usr/bin/env python3
"""Generate deterministic Open Graph cards for the Coding blog.

This is intentionally separate from the GitHub Pages deployment. The companion
workflow writes generated PNGs back to assets/og/, while native branch-based
GitHub Pages remains the publisher. A generator failure therefore never blocks
an article from being published.
"""

from __future__ import annotations

import subprocess
import unicodedata
from html import escape
from datetime import date, datetime
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
POSTS = ROOT / "post"
OUTPUT = ROOT / "assets" / "og"
CONFIG = ROOT / "_config.yml"

PALETTES = {
    "neo-industrial": {
        "bg": "#0d1117",
        "surface": "#111923",
        "text": "#e6edf3",
        "muted": "#8fa3b8",
        "accent": "#38bdf8",
    },
    "midnight-editorial": {
        "bg": "#0b0b0f",
        "surface": "#151219",
        "text": "#f4efe8",
        "muted": "#a79ca9",
        "accent": "#e879f9",
    },
    "warm-analog": {
        "bg": "#201a16",
        "surface": "#2a211b",
        "text": "#f0e5d6",
        "muted": "#b8a58f",
        "accent": "#d68a55",
    },
    "technical-brutalism": {
        "bg": "#f7f5ef",
        "surface": "#ffffff",
        "text": "#111111",
        "muted": "#555555",
        "accent": "#ff5a1f",
    },
}

def read_front_matter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return {}
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}
    return yaml.safe_load(parts[1]) or {}


def as_date(value) -> date:
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    return datetime.fromisoformat(str(value)).date()


def estimated_width(text: str, size: int) -> float:
    """Estimate bold sans-serif widths for wrapping without a raster library."""
    def advance(char: str) -> float:
        if unicodedata.east_asian_width(char) in {"W", "F"}:
            return 1.0
        if char in " ilI.,:;!'|":
            return 0.34
        if char in "MW@%&":
            return 0.95
        return 0.65 if char.isupper() else 0.57

    return sum(advance(char) for char in text) * size


def wrap_title(title: str, size: int, max_width: int = 930, max_lines: int = 4) -> list[str]:
    lines: list[str] = []
    current = ""
    words = title.split()
    for index, word in enumerate(words):
        candidate = f"{current} {word}".strip()
        if current and estimated_width(candidate, size) > max_width:
            lines.append(current)
            current = word
        else:
            current = candidate
        while estimated_width(current, size) > max_width and len(current) > 1:
            current = current[:-2].rstrip("…") + "…"
        if len(lines) == max_lines - 1 and index < len(words) - 1:
            while estimated_width(current + "…", size) > max_width and current:
                current = current[:-1]
            return lines + [current.rstrip("…") + "…"]
    return lines + ([current] if current else [])


def card_svg(*, title: str, published: date, topic: str, theme: str) -> str:
    palette = PALETTES.get(theme, PALETTES["neo-industrial"])
    size = 62 if len(title) < 72 else 54
    lines = wrap_title(title, size)
    ticks = "".join(
        f'<path d="M{x} 552h34" stroke="{palette["surface"]}" stroke-width="2"/>'
        for x in range(92, 1149, 84)
    )
    title_lines = "".join(
        f'<text x="102" y="{260 + i * (size + 10)}" font-size="{size}" '
        f'font-weight="bold" fill="{palette["text"]}">{escape(line)}</text>'
        for i, line in enumerate(lines)
    )
    meta = f"{published.strftime('%b %d %Y').upper()}  ·  {topic.upper() if topic else 'ENGINEERING'}"
    meta = meta[:70]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630">
<rect width="1200" height="630" fill="{palette["bg"]}"/>
<rect x="52" y="52" width="1096" height="526" fill="none" stroke="{palette["surface"]}" stroke-width="3"/>
<rect x="52" y="52" width="14" height="526" fill="{palette["accent"]}"/>
{ticks}
<g font-family="DejaVu Sans Mono, monospace">
<text x="102" y="119" font-size="30" font-weight="bold" fill="{palette["accent"]}">CODING.</text>
<text x="102" y="170" font-size="23" fill="{palette["muted"]}">{escape(meta)}</text>
</g>
<g font-family="DejaVu Sans, sans-serif">
{title_lines}
<text x="102" y="535" font-size="22" fill="{palette["muted"]}">Software engineering, architecture &amp; systems</text>
</g>
</svg>'''


def render_card(*, title: str, published: date, topic: str, theme: str, output: Path) -> None:
    svg = card_svg(title=title, published=published, topic=topic, theme=theme)
    subprocess.run(
        ["rsvg-convert", "--format=png", "--output", str(output)],
        input=svg.encode("utf-8"),
        check=True,
    )


def main() -> int:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    config = yaml.safe_load(CONFIG.read_text(encoding="utf-8")) or {}
    default_theme = config.get("default_theme", "neo-industrial")

    # Stable site-wide fallback.
    render_card(
        title=config.get("subtitle", "Software engineering, architecture, systems, and lessons learned the hard way."),
        published=date(2008, 1, 1),
        topic="Engineering notes",
        theme=default_theme,
        output=OUTPUT / "default.png",
    )

    count = 0
    for path in sorted(POSTS.glob("*/*/*/*/index.md")):
        data = read_front_matter(path)
        if not data or data.get("published") is False:
            continue
        title = str(data.get("title", "Untitled"))
        slug = str(data.get("slug") or path.parent.name)
        published = as_date(data.get("date"))
        tags = data.get("tags") or []
        topic = str(tags[0]) if tags else "Engineering"
        theme = str(data.get("socialTheme") or default_theme)
        filename = f"{published.isoformat()}-{slug}.png"
        render_card(title=title, published=published, topic=topic, theme=theme, output=OUTPUT / filename)
        count += 1

    print(f"Generated {count} article social cards plus fallback in {OUTPUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
