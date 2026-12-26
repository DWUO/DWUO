"""Procedural Project Bento Grid SVG generator (432x204 cards)."""

import math
import textwrap
from pathlib import Path
from theme import MONO_FONT, SANS_FONT, THEMES, corner_rivets, esc


def _motif_svg(motif: str, vx: float, vy: float, vw: float, vh: float, t: dict) -> str:
    cx = vx + vw / 2
    cy = vy + vh / 2

    if motif == "shield":
        return f'''
    <circle cx="{cx}" cy="{cy}" r="36" fill="none" stroke="{t['gold']}" stroke-width="1" stroke-dasharray="4 4" opacity="0.6">
      <animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="18s" repeatCount="indefinite" />
    </circle>
    <path d="M {cx} {cy - 26} L {cx + 20} {cy - 16} L {cx + 16} {cy + 8} Q {cx} {cy + 26} {cx} {cy + 28} Q {cx} {cy + 26} {cx - 16} {cy + 8} L {cx - 20} {cy - 16} Z"
          fill="{t['crimson_deep']}" fill-opacity="0.55" stroke="{t['crimson_hot']}" stroke-width="1.5" />
    <line x1="{cx}" y1="{cy - 16}" x2="{cx}" y2="{cy + 16}" stroke="{t['gold_hot']}" stroke-width="1.6" />
    <line x1="{cx - 9}" y1="{cy - 4}" x2="{cx + 9}" y2="{cy - 4}" stroke="{t['gold_hot']}" stroke-width="1.6" />'''

    if motif == "waveform":
        pts_a = []
        pts_b = []
        for i in range(25):
            px = vx + 10 + (vw - 20) * (i / 24)
            py1 = cy + 16 * math.sin(i * 0.55)
            py2 = cy - 16 * math.sin(i * 0.55)
            pts_a.append(f"{px:.1f},{py1:.1f}")
            pts_b.append(f"{px:.1f},{py2:.1f}")
        d1 = "M " + " L ".join(pts_a)
        d2 = "M " + " L ".join(pts_b)
        return f'''
    <line x1="{vx + 8}" y1="{cy}" x2="{vx + vw - 8}" y2="{cy}" stroke="{t['dim']}" stroke-width="0.7" stroke-dasharray="2 3" />
    <path d="{d1}" fill="none" stroke="{t['crimson_hot']}" stroke-width="1.8" stroke-linecap="round">
      <animate attributeName="d" values="{d1};{d2};{d1}" dur="3.6s" repeatCount="indefinite" />
    </path>
    <path d="{d2}" fill="none" stroke="{t['cyan']}" stroke-width="1.3" opacity="0.75" stroke-linecap="round">
      <animate attributeName="d" values="{d2};{d1};{d2}" dur="3.6s" repeatCount="indefinite" />
    </path>'''

    if motif == "constellation":
        nodes = [
            (cx - 34, cy - 22), (cx - 10, cy - 30), (cx + 22, cy - 14),
            (cx + 36, cy + 12), (cx + 4, cy + 26), (cx - 28, cy + 14),
        ]
        lines = []
        for i in range(len(nodes)):
            x1, y1 = nodes[i]
            x2, y2 = nodes[(i + 1) % len(nodes)]
            lines.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{t["gold"]}" stroke-width="1" opacity="0.45" />')
        lines.append(f'<line x1="{nodes[0][0]}" y1="{nodes[0][1]}" x2="{nodes[3][0]}" y2="{nodes[3][1]}" stroke="{t["cyan"]}" stroke-width="0.9" opacity="0.35" />')
        dots = []
        for idx, (nx, ny) in enumerate(nodes):
            col = t["crimson_hot"] if idx % 2 == 0 else t["cyan"]
            dots.append(
                f'<circle cx="{nx}" cy="{ny}" r="3.2" fill="{col}">'
                f'<animate attributeName="r" values="2.5;4.2;2.5" dur="2.8s" begin="{idx * 0.4:.1f}s" repeatCount="indefinite" />'
                f'</circle>'
            )
        return "\n".join(lines + dots)

    # portal motif
    return f'''
    <circle cx="{cx}" cy="{cy}" r="34" fill="none" stroke="{t['cyan']}" stroke-width="1.3" stroke-dasharray="10 6">
      <animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="10s" repeatCount="indefinite" />
    </circle>
    <circle cx="{cx}" cy="{cy}" r="24" fill="none" stroke="{t['crimson_hot']}" stroke-width="1.5" stroke-dasharray="6 5">
      <animateTransform attributeName="transform" type="rotate" from="360 {cx} {cy}" to="0 {cx} {cy}" dur="7s" repeatCount="indefinite" />
    </circle>
    <circle cx="{cx}" cy="{cy}" r="12" fill="{t['gold']}" opacity="0.25">
      <animate attributeName="r" values="9;14;9" dur="2.6s" repeatCount="indefinite" />
    </circle>
    <circle cx="{cx}" cy="{cy}" r="4.5" fill="{t['gold_hot']}" />'''


def generate_project_card(proj: dict, stars: int, mode: str, out_path: Path, wide: bool = False) -> None:
    t = THEMES[mode]
    W = 880 if wide else 432
    H = 176 if wide else 204
    vw, vh = (160, 124) if wide else (128, 118)
    vx = W - vw - 18
    vy = (H - vh) / 2 + 4

    desc_width = 48 if wide else 32
    lines = textwrap.wrap(proj["description"], width=desc_width)[:3]
    desc_tspans = "\n".join(
        f'<tspan x="22" dy="{0 if i == 0 else 16}">{esc(line)}</tspan>'
        for i, line in enumerate(lines)
    )
    stack_str = " · ".join(proj["stack"][:3])

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{esc(proj['title'])} project card">
  <defs>
    <style>
      .mono {{ font-family: {MONO_FONT}; }}
      .sans {{ font-family: {SANS_FONT}; }}
      .pulse {{ animation: p 2.6s ease-in-out infinite; }}
      @keyframes p {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
    </style>
  </defs>

  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="10" fill="{t['plate']}" stroke="{t['border']}" stroke-width="1.2" />
  <rect x="22" y="1" width="44" height="2.5" rx="1.2" fill="{t['crimson']}" />
  {corner_rivets(1, 1, W - 2, H - 2, t['gold'], r=1.8, inset=10)}

  <!-- Header -->
  <circle cx="26" cy="27" r="3.2" fill="{t['cyan']}" class="pulse" />
  <text x="36" y="30.5" class="mono" font-size="10.5" fill="{t['muted']}" letter-spacing="1.1">{esc(proj['index'])} // {esc(proj['tag'])}</text>
  <text x="{vx - 14}" y="30.5" text-anchor="end" class="mono" font-size="10.5" fill="{t['gold']}">★ {stars}</text>

  <!-- Title & Description -->
  <text x="22" y="62" class="sans" font-size="20" font-weight="700" fill="{t['ink']}">{esc(proj['title'])}</text>
  <text x="22" y="86" class="sans" font-size="12.5" fill="{t['muted']}">
    {desc_tspans}
  </text>

  <!-- Stack tags -->
  <text x="22" y="{H - 42}" class="mono" font-size="10" fill="{t['gold']}" opacity="0.9">{esc(stack_str)}</text>

  <!-- Footer -->
  <circle cx="26" cy="{H - 20}" r="4" fill="{esc(proj['lang_color'])}" />
  <text x="36" y="{H - 16.5}" class="mono" font-size="10.5" fill="{t['ink']}" opacity="0.85">{esc(proj['language'])}</text>
  <text x="{vx - 14}" y="{H - 16.5}" text-anchor="end" class="mono" font-size="10.5" fill="{t['crimson_hot']}">{esc(proj['link_label'])}</text>

  <!-- Framed miniature Space/Magic viewport -->
  <rect x="{vx}" y="{vy}" width="{vw}" height="{vh}" rx="6" fill="{t['void']}" stroke="{t['border_magic']}" stroke-width="1" />
  {_motif_svg(proj['motif'], vx, vy, vw, vh, t)}
</svg>'''

    out_path.write_text(svg, encoding="utf-8")
