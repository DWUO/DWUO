"""Procedural Animated Footer SVG (880x64)."""

import math
from pathlib import Path
from theme import MONO_FONT, THEMES


def generate_footer(mode: str, out_path: Path) -> None:
    t = THEMES[mode]
    W, H = 880, 64

    # Ticked baseline with Gaussian mana pulse
    ticks = []
    for x in range(90, 795, 22):
        h = 6 if (x - 90) % 66 == 0 else 3
        ticks.append(f'<line x1="{x}" y1="22" x2="{x}" y2="{22 + h}" stroke="{t["gold"]}" stroke-width="0.9" opacity="0.45" />')

    # 3-keyframe pulse wave along x=90..790
    def wave_path(center_x: float) -> str:
        pts = []
        for i in range(60):
            x = 90 + (700 * i / 59)
            dy = -9.5 * math.exp(-((x - center_x) ** 2) / (2 * 28 ** 2))
            pts.append(f"{x:.1f},{22 + dy:.1f}")
        return "M " + " L ".join(pts)

    w0 = wave_path(90)
    w1 = wave_path(440)
    w2 = wave_path(790)

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="DWUO Procedural Footer">
  <defs>
    <style>
      .mono {{ font-family: {MONO_FONT}; }}
    </style>
  </defs>

  <!-- Left orbiting sword-star glyph -->
  <g transform="translate(46, 26)">
    <circle cx="0" cy="0" r="14" fill="none" stroke="{t['gold']}" stroke-width="1" stroke-dasharray="3 3" opacity="0.65">
      <animateTransform attributeName="transform" type="rotate" from="0 0 0" to="360 0 0" dur="14s" repeatCount="indefinite" />
    </circle>
    <polygon points="0,-9 2.5,-2.5 9,0 2.5,2.5 0,9 -2.5,2.5 -9,0 -2.5,-2.5" fill="{t['crimson_hot']}" />
  </g>

  <!-- Ticked baseline + looping mana pulse -->
  <line x1="90" y1="22" x2="790" y2="22" stroke="{t['border_magic']}" stroke-width="1" />
  {"".join(ticks)}
  <path d="{w0}" fill="none" stroke="{t['crimson_hot']}" stroke-width="1.6" stroke-linecap="round">
    <animate attributeName="d" values="{w0};{w1};{w2};{w0}" dur="5.5s" repeatCount="indefinite" />
  </path>

  <text x="{W / 2}" y="50" text-anchor="middle" class="mono" font-size="10.5" fill="{t['muted']}" letter-spacing="1.2">
    dwuo · black clover × cosmos · procedural svg · zero ai raster
  </text>
</svg>'''

    out_path.write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    out_dir = Path(__file__).resolve().parent.parent / "assets"
    out_dir.mkdir(exist_ok=True)
    for m in ("dark", "light"):
        generate_footer(m, out_dir / f"footer-{m}.svg")
