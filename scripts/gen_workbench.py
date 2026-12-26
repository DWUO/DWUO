"""Procedural Arcane Arsenal & Grimoire Orrery Workbench SVG (880x232)."""

import math
from pathlib import Path
from theme import MONO_FONT, SANS_FONT, THEMES, corner_rivets, esc


SKILLS = [
    ("Python", "automation &amp; cli", 0.88, "crimson"),
    ("JavaScript", "interactive web", 0.82, "gold"),
    ("HTML &amp; CSS", "ui &amp; layout craft", 0.90, "cyan"),
    ("C", "systems &amp; logic", 0.74, "violet"),
    ("Web Dev", "full-stack apps", 0.85, "crimson_hot"),
]


def _orrery(cx: float, cy: float, t: dict) -> str:
    # 5-pointed star inside circle
    pts = []
    for i in range(5):
        ang = math.radians(i * 144 - 90)
        pts.append(f"{cx + 42 * math.cos(ang):.1f},{cy + 42 * math.sin(ang):.1f}")
    star_pts = " ".join(pts)

    return f'''
  <!-- Rotating outer rune ring -->
  <g>
    <circle cx="{cx}" cy="{cy}" r="60" fill="none" stroke="{t['gold']}" stroke-width="1" stroke-dasharray="5 4" opacity="0.6" />
    <circle cx="{cx}" cy="{cy}" r="50" fill="none" stroke="{t['crimson']}" stroke-width="1.1" opacity="0.5" />
    <animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="26s" repeatCount="indefinite" />
  </g>

  <!-- Counter-rotating arcane star seal -->
  <g opacity="0.7">
    <polygon points="{star_pts}" fill="none" stroke="{t['cyan']}" stroke-width="1.1" />
    <animateTransform attributeName="transform" type="rotate" from="360 {cx} {cy}" to="0 {cx} {cy}" dur="18s" repeatCount="indefinite" />
  </g>

  <!-- Crossed Twin Astral Blades -->
  <g transform="translate({cx}, {cy})">
    <g transform="rotate(35)">
      <path d="M 0 -36 L 4.5 -24 L 4 18 L -4 18 L -4.5 -24 Z" fill="{t['blade_edge']}" stroke="{t['gold']}" stroke-width="0.6" />
      <rect x="-9" y="17" width="18" height="3" rx="1" fill="{t['crimson']}" />
      <rect x="-2" y="20" width="4" height="10" fill="{t['gold']}" />
    </g>
    <g transform="rotate(-35)">
      <path d="M 0 -36 L 4.5 -24 L 4 18 L -4 18 L -4.5 -24 Z" fill="{t['blade_core']}" stroke="{t['crimson_hot']}" stroke-width="0.8" />
      <rect x="-9" y="17" width="18" height="3" rx="1" fill="{t['gold']}" />
      <rect x="-2" y="20" width="4" height="10" fill="{t['crimson']}" />
    </g>
    <circle cx="0" cy="0" r="5" fill="{t['void']}" stroke="{t['gold_hot']}" stroke-width="1.3" />
    <circle cx="0" cy="0" r="2.2" fill="{t['crimson_hot']}">
      <animate attributeName="r" values="1.8;3.2;1.8" dur="2.2s" repeatCount="indefinite" />
    </circle>
  </g>

  <!-- Orbiting astral mote -->
  <g>
    <circle cx="{cx + 60}" cy="{cy}" r="3" fill="{t['cyan']}" />
    <animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="8s" repeatCount="indefinite" />
  </g>'''


def generate_workbench(mode: str, out_path: Path) -> None:
    t = THEMES[mode]
    W, H = 880, 232
    PW = 432

    meters = []
    bar_x = 188
    bar_w = 210
    for idx, (name, sub, pct, col_key) in enumerate(SKILLS):
        y = 66 + idx * 32
        col = t[col_key]
        fill_w = bar_w * pct
        osc_lo = max(12.0, fill_w - 14)
        osc_hi = min(bar_w - 4, fill_w + 8)
        dur = 3.2 + idx * 0.45
        meters.append(f'''
  <g>
    <text x="22" y="{y}" class="sans" font-size="13" font-weight="600" fill="{t['ink']}">{name}</text>
    <text x="22" y="{y + 12}" class="mono" font-size="9.5" fill="{t['muted']}">{sub}</text>
    <rect x="{bar_x}" y="{y - 8}" width="{bar_w}" height="8" rx="4" fill="{t['void']}" stroke="{t['border']}" stroke-width="0.9" />
    <rect x="{bar_x + 1}" y="{y - 7}" width="{fill_w:.1f}" height="6" rx="3" fill="{col}" opacity="0.88">
      <animate attributeName="width" values="{fill_w:.1f};{osc_hi:.1f};{osc_lo:.1f};{fill_w:.1f}" dur="{dur:.2f}s" repeatCount="indefinite" />
    </rect>
    <circle cx="{bar_x + fill_w:.1f}" cy="{y - 4}" r="3.2" fill="{t['gold_hot']}">
      <animate attributeName="cx" values="{bar_x + fill_w:.1f};{bar_x + osc_hi:.1f};{bar_x + osc_lo:.1f};{bar_x + fill_w:.1f}" dur="{dur:.2f}s" repeatCount="indefinite" />
    </circle>
  </g>''')

    rx = 448
    vx, vy, vw, vh = rx + 252, 36, 162, 168

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Arcane Arsenal and Grimoire Orbit Workbench">
  <defs>
    <style>
      .mono {{ font-family: {MONO_FONT}; }}
      .sans {{ font-family: {SANS_FONT}; }}
      .pulse {{ animation: p 2.5s ease-in-out infinite; }}
      @keyframes p {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
    </style>
  </defs>

  <!-- Left Plate: Arcane Arsenal -->
  <rect x="1" y="1" width="{PW - 2}" height="{H - 2}" rx="10" fill="{t['plate']}" stroke="{t['border']}" stroke-width="1.2" />
  <rect x="22" y="1" width="44" height="2.5" rx="1.2" fill="{t['crimson']}" />
  {corner_rivets(1, 1, PW - 2, H - 2, t['gold'], r=1.8, inset=10)}

  <circle cx="26" cy="27" r="3.2" fill="{t['cyan']}" class="pulse" />
  <text x="36" y="30.5" class="mono" font-size="10.5" fill="{t['muted']}" letter-spacing="1.1">05 // ARCANE ARSENAL</text>
  <text x="{PW - 22}" y="30.5" text-anchor="end" class="mono" font-size="10" fill="{t['gold']}">MANA SYNC</text>
  {"".join(meters)}

  <!-- Right Plate: In Orbit / Grimoire -->
  <rect x="{rx + 1}" y="1" width="{PW - 2}" height="{H - 2}" rx="10" fill="{t['plate']}" stroke="{t['border']}" stroke-width="1.2" />
  <rect x="{rx + 22}" y="1" width="44" height="2.5" rx="1.2" fill="{t['gold']}" />
  {corner_rivets(rx + 1, 1, PW - 2, H - 2, t['gold'], r=1.8, inset=10)}

  <circle cx="{rx + 26}" cy="27" r="3.2" fill="{t['crimson_hot']}" class="pulse" />
  <text x="{rx + 36}" y="30.5" class="mono" font-size="10.5" fill="{t['muted']}" letter-spacing="1.1">06 // GRIMOIRE ORBIT</text>

  <text x="{rx + 22}" y="66" class="sans" font-size="19" font-weight="700" fill="{t['ink']}">surpassing my limits</text>

  <text x="{rx + 22}" y="96" class="mono" font-size="10" fill="{t['gold']}">FORGING</text>
  <text x="{rx + 22}" y="111" class="sans" font-size="12.5" fill="{t['muted']}">campus-sahayak &amp; web apps</text>

  <text x="{rx + 22}" y="138" class="mono" font-size="10" fill="{t['cyan']}">GRIMOIRE</text>
  <text x="{rx + 22}" y="153" class="sans" font-size="12.5" fill="{t['muted']}">python, c &amp; cs fundamentals</text>

  <text x="{rx + 22}" y="180" class="mono" font-size="10" fill="{t['crimson_hot']}">black clover × cosmos &lt;3</text>
  <text x="{rx + 22}" y="206" class="mono" font-size="9.5" fill="{t['muted']}">STATUS: <tspan fill="{t['cyan']}">ACTIVE</tspan> · OPEN TO COLLAB</text>

  <!-- Orrery Viewport -->
  <rect x="{vx}" y="{vy}" width="{vw}" height="{vh}" rx="8" fill="{t['void']}" stroke="{t['border_magic']}" stroke-width="1" />
  {_orrery(vx + vw / 2, vy + vh / 2, t)}
</svg>'''

    out_path.write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    out_dir = Path(__file__).resolve().parent.parent / "assets"
    out_dir.mkdir(exist_ok=True)
    for m in ("dark", "light"):
        generate_workbench(m, out_dir / f"workbench-{m}.svg")
