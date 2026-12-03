"""Write the profile banners (light + dark SVG). Self-contained: system fonts only, no external refs."""
from pathlib import Path

OUT = Path(__file__).parent / "assets"
THEMES = {
    "light": dict(bg="#f7f8fa", fg="#14202b", muted="#56636f", accent="#1d5c80", line="#c9d3dc", node="#ffffff"),
    "dark": dict(bg="#0d1117", fg="#e6edf3", muted="#9aa7b4", accent="#58a6ff", line="#30363d", node="#161b22"),
}
FONT = "ui-sans-serif, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Consolas, 'Liberation Mono', monospace"
STEPS = ["sources", "governed lakehouse", "apps + agents", "human sign-off"]


def banner(t):
    w, h = 1200, 300
    y, gap = 210, 22
    widths = [round(len(lbl) * 7.8 + 28) for lbl in STEPS]
    x0 = w - 40 - sum(widths) - gap * (len(STEPS) - 1)
    boxes, arrows = [], []
    x = x0
    for i, label in enumerate(STEPS):
        bw = widths[i]
        boxes.append(
            f'<rect x="{x}" y="{y - 22}" width="{bw}" height="44" rx="8" fill="{t["node"]}" stroke="{t["accent"] if i == 2 else t["line"]}" stroke-width="1.5"/>'
            f'<text x="{x + bw / 2}" y="{y + 5}" text-anchor="middle" font-family="{MONO}" font-size="12.5" fill="{t["fg"]}">{label}</text>')
        if i:
            arrows.append(f'<path d="M{x - gap + 3} {y} h{gap - 10}" stroke="{t["muted"]}" stroke-width="1.5" marker-end="url(#a)"/>')
        x += bw + gap
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Ankur Tripathi: data and AI engineer">
<defs><marker id="a" viewBox="0 0 8 8" refX="6" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L8 4 L0 8z" fill="{t["muted"]}"/></marker></defs>
<rect width="{w}" height="{h}" rx="14" fill="{t["bg"]}"/>
<text x="56" y="112" font-family="{FONT}" font-size="46" font-weight="700" fill="{t["fg"]}">Ankur Tripathi</text>
<text x="58" y="156" font-family="{FONT}" font-size="21" fill="{t["accent"]}">Data &amp; AI engineering lead · Sydney</text>
<text x="58" y="212" font-family="{FONT}" font-size="17" fill="{t["muted"]}">I build data platforms people can trust,</text>
<text x="58" y="238" font-family="{FONT}" font-size="17" fill="{t["muted"]}">and the AI tools and agents that run on them.</text>
<text x="{x0}" y="150" font-family="{MONO}" font-size="13" fill="{t["muted"]}">what I work on</text>
{"".join(arrows)}{"".join(boxes)}
</svg>
'''


OUT.mkdir(exist_ok=True)
for name, t in THEMES.items():
    (OUT / f"banner-{name}.svg").write_text(banner(t), encoding="utf-8")
    print("wrote", OUT / f"banner-{name}.svg")
