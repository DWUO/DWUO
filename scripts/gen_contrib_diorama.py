"""Procedural Live Contribution Diorama SVG with Asta + Nero & Liebe sprites (880x316)."""

import datetime
import re
import urllib.request
from pathlib import Path
from theme import MONO_FONT, SANS_FONT, THEMES, corner_rivets


def fetch_contributions(username: str) -> tuple[list[list[int]], int]:
    """Fetch 52-week contribution grid levels (0-4) and total count from GitHub."""
    url = f"https://github.com/users/{username}/contributions"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "DWUO-Profile-Bot/1.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            html = resp.read().decode("utf-8", errors="ignore")
    except Exception:
        # Deterministic fallback 53x7 grid if offline
        return [[0] * 7 for _ in range(53)], 72

    # Parse total count
    m_tot = re.search(r"([\d,]+)\s+contributions?\s+in\s+the\s+last\s+year", html)
    total = int(m_tot.group(1).replace(",", "")) if m_tot else 0

    # Parse data-date and data-level attributes
    cells = re.findall(r'data-date="(\d{4}-\d{2}-\d{2})"[^>]*data-level="(\d)"', html)
    if not cells:
        cells = re.findall(r'data-level="(\d)"[^>]*data-date="(\d{4}-\d{2}-\d{2})"', html)
        cells = [(d, lvl) for lvl, d in cells]

    if not cells:
        return [[0] * 7 for _ in range(53)], total

    date_map = {d: int(lvl) for d, lvl in cells}
    sorted_dates = sorted(date_map.keys())
    end_d = datetime.date.fromisoformat(sorted_dates[-1])
    # Align to Sunday start
    start_d = datetime.date.fromisoformat(sorted_dates[0])
    weeks: list[list[int]] = []
    cur = start_d
    # Find Sunday on or before start_d
    offset = (cur.weekday() + 1) % 7
    cur -= datetime.timedelta(days=offset)
    while cur <= end_d:
        col = []
        for _ in range(7):
            col.append(date_map.get(cur.isoformat(), 0))
            cur += datetime.timedelta(days=1)
        weeks.append(col)

    weeks = weeks[-53:]
    if total == 0:
        total = sum(1 for c in weeks for v in c if v > 0)
    return weeks, total


def _asta_and_nero_sprite(t: dict, y_base: float) -> str:
    """Asta (headband, spiky hair, cloak, Demon-Slayer sword) + Nero bird patrolling L->R."""
    return f'''
  <g>
    <animateTransform attributeName="transform" type="translate"
      values="40,{y_base}; 815,{y_base}" dur="22s" repeatCount="indefinite" />
    <animate attributeName="opacity" values="0;1;1;1;0" keyTimes="0;0.05;0.5;0.95;1" dur="22s" repeatCount="indefinite" />

    <!-- Demon-Slayer Greatsword on shoulder -->
    <g transform="translate(-4, -18) rotate(-38)">
      <polygon points="0,-20 3.5,-14 3,6 -3,6 -3.5,-14" fill="{t['blade_core']}" stroke="{t['blade_edge']}" stroke-width="0.7" />
      <rect x="-5" y="6" width="10" height="2" fill="{t['crimson']}" />
      <rect x="-1" y="8" width="2" height="5" fill="{t['gold']}" />
    </g>

    <!-- Cloak & Body -->
    <polygon points="-7,-11 6,-11 9,0 -9,0" fill="{t['blade_core']}" stroke="{t['crimson']}" stroke-width="0.8" />
    <rect x="-4" y="-12" width="8" height="8" rx="1.5" fill="{t['crimson_deep']}" />
    <!-- Striding legs -->
    <line x1="-2" y1="-2" x2="-4" y2="3" stroke="{t['ink']}" stroke-width="1.8" stroke-linecap="round">
      <animate attributeName="x2" values="-4;3;-4" dur="0.55s" repeatCount="indefinite" />
    </line>
    <line x1="2" y1="-2" x2="4" y2="3" stroke="{t['ink']}" stroke-width="1.8" stroke-linecap="round">
      <animate attributeName="x2" values="4;-3;4" dur="0.55s" repeatCount="indefinite" />
    </line>
    <!-- Head, spiky hair & Black Bulls headband -->
    <circle cx="0" cy="-16" r="4.8" fill="#f2d2b6" />
    <polygon points="-6,-17 -3,-24 0,-21 3,-24 6,-17 4,-19 -4,-19" fill="#d8d4cc" />
    <rect x="-5" y="-18.5" width="10" height="2.4" fill="{t['blade_core']}" />
    <circle cx="0" cy="-17.3" r="0.9" fill="{t['crimson_hot']}" />

    <!-- Nero (Secre) anti-bird flying ahead -->
    <g transform="translate(18, -22)">
      <animateTransform attributeName="transform" type="translate"
        values="18,-22; 18,-26; 18,-22" dur="1.4s" repeatCount="indefinite" />
      <ellipse cx="0" cy="0" rx="3.5" ry="2.4" fill="{t['blade_core']}" stroke="{t['crimson_hot']}" stroke-width="0.6" />
      <polygon points="3,-0.5 6,0 3,0.8" fill="{t['gold']}" />
      <polygon points="-3,-2 -1,-5 0,-2" fill="{t['crimson']}" />
    </g>
  </g>'''


def _liebe_sprite(t: dict, y_base: float) -> str:
    """Liebe / Anti-Magic spirit + floating grimoire patrolling R->L."""
    return f'''
  <g>
    <animateTransform attributeName="transform" type="translate"
      values="815,{y_base}; 40,{y_base}" dur="19s" repeatCount="indefinite" />
    <animate attributeName="opacity" values="0;1;1;1;0" keyTimes="0;0.05;0.5;0.95;1" dur="19s" repeatCount="indefinite" />

    <!-- Floating 5-leaf Grimoire -->
    <g transform="translate(-14, -14)">
      <animateTransform attributeName="transform" type="translate"
        values="-14,-14; -14,-18; -14,-14" dur="2.0s" repeatCount="indefinite" />
      <rect x="-4" y="-5" width="8" height="10" rx="1" fill="{t['blade_core']}" stroke="{t['crimson_hot']}" stroke-width="0.9" />
      <circle cx="0" cy="0" r="1.6" fill="{t['gold']}" />
    </g>

    <!-- Shadow cloak -->
    <polygon points="-6,-11 6,-11 8,0 -8,0" fill="{t['crimson_deep']}" stroke="{t['crimson_hot']}" stroke-width="0.8" />
    <!-- Striding feet -->
    <line x1="-2" y1="-1" x2="-4" y2="3" stroke="{t['crimson_hot']}" stroke-width="1.6" stroke-linecap="round">
      <animate attributeName="x2" values="-4;3;-4" dur="0.5s" repeatCount="indefinite" />
    </line>
    <line x1="2" y1="-1" x2="4" y2="3" stroke="{t['crimson_hot']}" stroke-width="1.6" stroke-linecap="round">
      <animate attributeName="x2" values="4;-3;4" dur="0.5s" repeatCount="indefinite" />
    </line>
    <!-- Horned head & glowing eyes -->
    <circle cx="0" cy="-16" r="4.5" fill="{t['blade_core']}" stroke="{t['crimson']}" stroke-width="0.7" />
    <polygon points="-4,-19 -6,-25 -2,-20" fill="{t['crimson_hot']}" />
    <polygon points="4,-19 6,-25 2,-20" fill="{t['crimson_hot']}" />
    <circle cx="-1.6" cy="-16" r="0.9" fill="{t['crimson_hot']}" />
    <circle cx="1.6" cy="-16" r="0.9" fill="{t['crimson_hot']}" />
  </g>'''


def generate_contrib_diorama(username: str, mode: str, out_path: Path, cached_data: tuple | None = None) -> tuple[list[list[int]], int]:
    t = THEMES[mode]
    W, H = 880, 316
    weeks, total = cached_data if cached_data is not None else fetch_contributions(username)

    # Grid layout
    num_w = len(weeks)
    cell = 11.5
    gap = 3.2
    step = cell + gap
    grid_w = num_w * step - gap
    gx = (W - grid_w) / 2
    gy = 104

    cells_svg = []
    for wi, col in enumerate(weeks):
        for di, lvl in enumerate(col):
            cx = gx + wi * step
            cy = gy + di * step
            fill = t["contrib"][min(4, max(0, lvl))]
            cells_svg.append(
                f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{cell:.1f}" height="{cell:.1f}" rx="2.3" fill="{fill}" />'
            )

    # Legend swatches
    legend_svg = []
    for i, col in enumerate(t["contrib"]):
        lx = W - 116 + i * 14
        legend_svg.append(f'<rect x="{lx}" y="{H - 25}" width="10" height="10" rx="2" fill="{col}" />')

    upper_y = gy - 16
    lower_y = gy + 7 * step + 22

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Astral Contribution Diorama">
  <defs>
    <style>
      .mono {{ font-family: {MONO_FONT}; }}
      .sans {{ font-family: {SANS_FONT}; }}
      .pulse {{ animation: p 2.5s ease-in-out infinite; }}
      @keyframes p {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
    </style>
  </defs>

  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="10" fill="{t['plate']}" stroke="{t['border']}" stroke-width="1.2" />
  <rect x="22" y="1" width="44" height="2.5" rx="1.2" fill="{t['crimson']}" />
  {corner_rivets(1, 1, W - 2, H - 2, t['gold'], r=1.8, inset=10)}

  <!-- Header -->
  <circle cx="26" cy="27" r="3.2" fill="{t['cyan']}" class="pulse" />
  <text x="36" y="30.5" class="mono" font-size="10.5" fill="{t['muted']}" letter-spacing="1.1">07 // ASTRAL CONTRIBUTION DIORAMA</text>
  <text x="{W - 22}" y="30.5" text-anchor="end" class="mono" font-size="10.5" fill="{t['gold']}">{total} CONTRIBUTIONS · LAST 52 WEEKS · LIVE SYNC</text>

  <!-- Upper astral ridge & wormhole portals -->
  <line x1="36" y1="{upper_y + 3}" x2="{W - 36}" y2="{upper_y + 3}" stroke="{t['border_magic']}" stroke-width="1.2" stroke-dasharray="6 4" />
  <ellipse cx="38" cy="{upper_y - 6}" rx="6" ry="14" fill="{t['void']}" stroke="{t['cyan']}" stroke-width="1.3" />
  <ellipse cx="{W - 38}" cy="{upper_y - 6}" rx="6" ry="14" fill="{t['void']}" stroke="{t['crimson_hot']}" stroke-width="1.3" />

  <!-- Lower runic rail & portals -->
  <line x1="36" y1="{lower_y + 3}" x2="{W - 36}" y2="{lower_y + 3}" stroke="{t['border_magic']}" stroke-width="1.2" stroke-dasharray="6 4" />
  <ellipse cx="38" cy="{lower_y - 6}" rx="6" ry="14" fill="{t['void']}" stroke="{t['crimson_hot']}" stroke-width="1.3" />
  <ellipse cx="{W - 38}" cy="{lower_y - 6}" rx="6" ry="14" fill="{t['void']}" stroke="{t['cyan']}" stroke-width="1.3" />

  <!-- Contribution grid -->
  {"".join(cells_svg)}

  <!-- Animated Black Clover / Astral Sprites -->
  {_asta_and_nero_sprite(t, upper_y)}
  {_liebe_sprite(t, lower_y)}

  <!-- Footer legend -->
  <text x="22" y="{H - 16}" class="mono" font-size="9.5" fill="{t['muted']}">PATROL: ASTA &amp; NERO [UPPER RIDGE] · LIEBE [LOWER RAIL]</text>
  <text x="{W - 124}" y="{H - 16}" text-anchor="end" class="mono" font-size="9.5" fill="{t['muted']}">LESS</text>
  {"".join(legend_svg)}
  <text x="{W - 42}" y="{H - 16}" class="mono" font-size="9.5" fill="{t['muted']}">MORE</text>
</svg>'''

    out_path.write_text(svg, encoding="utf-8")
    return weeks, total
