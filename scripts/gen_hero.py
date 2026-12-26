"""Procedural Space + Sword + Magic (Asta / Astral Grimoire) Hero SVG generator."""

import math
import random
from pathlib import Path
from theme import MONO_FONT, SANS_FONT, THEMES, esc, reg_cross


def _starfield(t: dict, seed: int = 42) -> str:
    rng = random.Random(seed)
    stars = []
    for i in range(68):
        x = rng.uniform(360, 865)
        y = rng.uniform(12, 298)
        r = rng.uniform(0.6, 1.9)
        color = rng.choice([t["ink"], t["gold_hot"], t["cyan"], t["crimson_hot"]])
        dur = rng.uniform(2.4, 6.0)
        delay = rng.uniform(0.0, 4.0)
        base_op = rng.uniform(0.25, 0.85)
        stars.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="{color}" opacity="{base_op:.2f}">'
            f'<animate attributeName="opacity" values="{base_op:.2f};0.12;{base_op:.2f}" '
            f'dur="{dur:.1f}s" begin="{delay:.1f}s" repeatCount="indefinite" />'
            f'</circle>'
        )
    return "\n".join(stars)


def _magic_circle(cx: float, cy: float, t: dict) -> str:
    """Build concentric rotating arcane magic rings, ticks, runes, and 5-leaf seal."""
    parts = []

    # Outer rotating rune ring (r=118)
    outer_ticks = []
    for i in range(36):
        ang = math.radians(i * 10)
        r1 = 112 if i % 3 == 0 else 115
        r2 = 121
        x1, y1 = cx + r1 * math.cos(ang), cy + r1 * math.sin(ang)
        x2, y2 = cx + r2 * math.cos(ang), cy + r2 * math.sin(ang)
        outer_ticks.append(
            f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{t["gold"]}" stroke-width="{1.3 if i % 3 == 0 else 0.7}" opacity="0.65" />'
        )

    # 8 arcane diamond nodes on outer ring
    rune_nodes = []
    for i in range(8):
        ang = math.radians(i * 45)
        rx, ry = cx + 104 * math.cos(ang), cy + 104 * math.sin(ang)
        rune_nodes.append(
            f'<circle cx="{rx:.1f}" cy="{ry:.1f}" r="2.6" fill="{t["crimson_hot"]}" opacity="0.85" />'
        )

    parts.append(
        f'<g>'
        f'<circle cx="{cx}" cy="{cy}" r="118" fill="none" stroke="{t["gold"]}" stroke-width="1" stroke-dasharray="6 4" opacity="0.55" />'
        f'<circle cx="{cx}" cy="{cy}" r="104" fill="none" stroke="{t["crimson"]}" stroke-width="1.2" opacity="0.5" />'
        + "\n".join(outer_ticks)
        + "\n".join(rune_nodes)
        + f'<animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="42s" repeatCount="indefinite" />'
        f'</g>'
    )

    # Counter-rotating inner octagram (two rotated squares, r=84)
    sq1_pts = []
    sq2_pts = []
    for i in range(4):
        a1 = math.radians(i * 90 + 15)
        a2 = math.radians(i * 90 + 60)
        sq1_pts.append(f"{cx + 82 * math.cos(a1):.1f},{cy + 82 * math.sin(a1):.1f}")
        sq2_pts.append(f"{cx + 82 * math.cos(a2):.1f},{cy + 82 * math.sin(a2):.1f}")

    parts.append(
        f'<g opacity="0.72">'
        f'<polygon points="{" ".join(sq1_pts)}" fill="none" stroke="{t["crimson"]}" stroke-width="1.2" />'
        f'<polygon points="{" ".join(sq2_pts)}" fill="none" stroke="{t["cyan"]}" stroke-width="1.0" opacity="0.75" />'
        f'<circle cx="{cx}" cy="{cy}" r="58" fill="none" stroke="{t["gold"]}" stroke-width="1" stroke-dasharray="3 5" opacity="0.65" />'
        f'<animateTransform attributeName="transform" type="rotate" from="360 {cx} {cy}" to="0 {cx} {cy}" dur="28s" repeatCount="indefinite" />'
        f'</g>'
    )

    # Five-leaf clover sigil behind the sword (5 heart-like petals at 72 deg intervals)
    petals = []
    for i in range(5):
        deg = i * 72 - 90
        petals.append(
            f'<path d="M {cx:.1f} {cy:.1f} C {cx - 13:.1f} {cy - 22:.1f}, {cx - 16:.1f} {cy - 42:.1f}, {cx:.1f} {cy - 46:.1f} '
            f'C {cx + 16:.1f} {cy - 42:.1f}, {cx + 13:.1f} {cy - 22:.1f}, {cx:.1f} {cy:.1f} Z" '
            f'fill="{t["crimson_deep"]}" fill-opacity="0.45" stroke="{t["crimson_hot"]}" stroke-width="1.1" '
            f'transform="rotate({deg} {cx} {cy})" />'
        )
    parts.append(
        f'<g class="clover-breathe">'
        + "\n".join(petals)
        + f'<circle cx="{cx}" cy="{cy}" r="10" fill="{t["void"]}" stroke="{t["gold"]}" stroke-width="1.4" />'
        + f'</g>'
    )

    return "\n".join(parts)


def _cosmic_greatsword(cx: float, cy: float, t: dict) -> str:
    """Render an Asta-inspired Demon-Slayer cosmic greatsword levitating diagonally."""
    # Drawn vertically centered around (cx, cy), then tilted -32 deg and levitated
    return f'''
<g transform="translate({cx}, {cy}) rotate(-32)">
  <g>
    <animateTransform attributeName="transform" type="translate"
      values="0,-5; 0,5; 0,-5" dur="4.6s" repeatCount="indefinite"
      calcMode="spline" keySplines="0.45 0 0.55 1; 0.45 0 0.55 1" />

    <!-- Anti-magic crimson aura behind blade -->
    <path d="M 0 -116 L 17 -82 L 15 38 L -15 38 L -17 -82 Z"
          fill="{t['crimson']}" opacity="0.24" filter="url(#glow)" />

    <!-- Broad Greatsword Blade (outer astral edge) -->
    <path d="M 0 -112 L 14 -82 L 13 38 L -13 38 L -14 -82 Z"
          fill="{t['blade_edge']}" stroke="{t['gold']}" stroke-width="0.9" />

    <!-- Inner Anti-Magic Blackened Core -->
    <path d="M 0 -100 L 9.5 -76 L 9 36 L -9 36 L -9.5 -76 Z"
          fill="{t['blade_core']}" />

    <!-- Center fuller & glowing runic sigils -->
    <line x1="0" y1="-88" x2="0" y2="30" stroke="{t['blade_rune']}" stroke-width="1.6" opacity="0.9">
      <animate attributeName="opacity" values="0.95;0.45;0.95" dur="2.8s" repeatCount="indefinite" />
    </line>
    <circle cx="0" cy="-64" r="3.2" fill="{t['gold_hot']}" />
    <polygon points="0,-46 4,-39 0,-32 -4,-39" fill="{t['crimson_hot']}" />
    <circle cx="0" cy="-16" r="2.6" fill="{t['cyan']}" />
    <polygon points="0,4 3.5,10 0,16 -3.5,10" fill="{t['crimson_hot']}" />

    <!-- Winged Anti-Magic Crossguard -->
    <path d="M -30 34 L -12 40 L 12 40 L 30 34 L 24 47 L 10 49 L -10 49 L -24 47 Z"
          fill="{t['blade_core']}" stroke="{t['gold']}" stroke-width="1.3" />
    <circle cx="0" cy="43" r="4.2" fill="{t['crimson']}" stroke="{t['gold_hot']}" stroke-width="1.1" />

    <!-- Grip & Pommel -->
    <rect x="-4" y="49" width="8" height="30" rx="2" fill="{t['crimson_deep']}" stroke="{t['gold']}" stroke-width="0.9" />
    <line x1="-4" y1="56" x2="4" y2="59" stroke="{t['gold']}" stroke-width="0.9" />
    <line x1="-4" y1="64" x2="4" y2="67" stroke="{t['gold']}" stroke-width="0.9" />
    <line x1="-4" y1="72" x2="4" y2="75" stroke="{t['gold']}" stroke-width="0.9" />
    <polygon points="0,92 8,82 0,77 -8,82" fill="{t['gold']}" stroke="{t['crimson_hot']}" stroke-width="1" />
  </g>
</g>'''


def _orbiting_motes(cx: float, cy: float, t: dict) -> str:
    """Orbiting star/mana motes around the magic circle."""
    motes = [
        (118, 0, t["crimson_hot"], 3.4, "11s"),
        (92, 120, t["gold_hot"], 2.6, "15s"),
        (74, 240, t["cyan"], 2.4, "9s"),
    ]
    out = []
    for r, start_deg, color, size, dur in motes:
        out.append(
            f'<g transform="rotate({start_deg} {cx} {cy})">'
            f'<circle cx="{cx + r}" cy="{cy}" r="{size}" fill="{color}" />'
            f'<animateTransform attributeName="transform" type="rotate" '
            f'from="{start_deg} {cx} {cy}" to="{start_deg + 360} {cx} {cy}" dur="{dur}" repeatCount="indefinite" />'
            f'</g>'
        )
    return "\n".join(out)


def generate_hero(mode: str, out_path: Path) -> None:
    t = THEMES[mode]
    W, H = 880, 310
    cx, cy = 680, 155

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="DWUO Space, Sword &amp; Magic Hero Banner">
  <defs>
    <radialGradient id="nebula-glow" cx="76%" cy="50%" r="46%">
      <stop offset="0%" stop-color="{t['crimson']}" stop-opacity="0.22" />
      <stop offset="45%" stop-color="{t['violet']}" stop-opacity="0.12" />
      <stop offset="100%" stop-color="{t['plate']}" stop-opacity="0" />
    </radialGradient>
    <radialGradient id="text-backdrop" cx="26%" cy="50%" r="48%">
      <stop offset="0%" stop-color="{t['plate']}" stop-opacity="0.96" />
      <stop offset="70%" stop-color="{t['plate']}" stop-opacity="0.72" />
      <stop offset="100%" stop-color="{t['plate']}" stop-opacity="0" />
    </radialGradient>
    <linearGradient id="rule-grad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['crimson']}" />
      <stop offset="55%" stop-color="{t['gold']}" />
      <stop offset="100%" stop-color="{t['gold']}" stop-opacity="0" />
    </linearGradient>
    <linearGradient id="fade-x" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="white" stop-opacity="0" />
      <stop offset="4%" stop-color="white" stop-opacity="1" />
      <stop offset="96%" stop-color="white" stop-opacity="1" />
      <stop offset="100%" stop-color="white" stop-opacity="0" />
    </linearGradient>
    <linearGradient id="fade-y" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="white" stop-opacity="0" />
      <stop offset="6%" stop-color="white" stop-opacity="1" />
      <stop offset="94%" stop-color="white" stop-opacity="1" />
      <stop offset="100%" stop-color="white" stop-opacity="0" />
    </linearGradient>
    <mask id="edge-mask">
      <rect width="{W}" height="{H}" fill="url(#fade-x)" />
      <rect width="{W}" height="{H}" fill="url(#fade-y)" style="mix-blend-mode:multiply" />
    </mask>
    <filter id="glow" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="6" result="blur" />
      <feMerge>
        <feMergeNode in="blur" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>
    <style>
      .mono {{ font-family: {MONO_FONT}; }}
      .sans {{ font-family: {SANS_FONT}; }}
      .pulse-dot {{ animation: pulse 2.4s ease-in-out infinite; }}
      .cursor-blink {{ animation: blink 1.1s steps(2, start) infinite; }}
      .clover-breathe {{ animation: breathe 4s ease-in-out infinite; }}
      @keyframes pulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.3; }} }}
      @keyframes blink {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
      @keyframes breathe {{ 0%, 100% {{ opacity: 0.85; }} 50% {{ opacity: 1; }} }}
    </style>
  </defs>

  <g mask="url(#edge-mask)">
    <!-- Base plate & cosmic nebula -->
    <rect width="{W}" height="{H}" rx="12" fill="{t['plate']}" />
    <rect width="{W}" height="{H}" rx="12" fill="url(#nebula-glow)" />

    <!-- Starfield -->
    {_starfield(t)}

    <!-- Left legibility backdrop -->
    <rect x="0" y="0" width="510" height="{H}" fill="url(#text-backdrop)" />

    <!-- Registration crosses -->
    {reg_cross(24, 24, t['gold'])}
    {reg_cross(W - 24, 24, t['gold'])}
    {reg_cross(24, H - 24, t['gold'])}
    {reg_cross(W - 24, H - 24, t['gold'])}

    <!-- Right side: Magic Circle + Cosmic Greatsword + Orbiting Motes -->
    {_magic_circle(cx, cy, t)}
    {_cosmic_greatsword(cx, cy, t)}
    {_orbiting_motes(cx, cy, t)}

    <!-- Left column copy -->
    <g transform="translate(46, 56)">
      <circle cx="5" cy="-4" r="4" fill="{t['cyan']}" class="pulse-dot" />
      <text x="18" y="0" class="mono" font-size="11.5" letter-spacing="1.6" fill="{t['muted']}">00 // ASTRAL.GRIMOIRE · 5-LEAF SEAL</text>

      <text x="0" y="54" class="sans" font-size="35" font-weight="800" fill="{t['ink']}" letter-spacing="-0.6">
        heyy, dwuo here <tspan fill="{t['crimson']}">✦</tspan> <tspan class="mono cursor-blink" fill="{t['gold']}">_</tspan>
      </text>

      <!-- Etched rune divider -->
      <g transform="translate(0, 74)">
        <circle cx="3" cy="0" r="2.8" fill="{t['crimson']}" />
        <line x1="10" y1="0" x2="380" y2="0" stroke="url(#rule-grad)" stroke-width="1.4" />
        <polygon points="190,-4 194,0 190,4 186,0" fill="{t['gold']}" />
      </g>

      <text x="0" y="108" class="mono" font-size="12.5" font-weight="600" fill="{t['gold']}" letter-spacing="0.8">
        &quot;NEVER GIVING UP IS MY MAGIC&quot; · ANMOL TRIVEDI
      </text>

      <text x="0" y="136" class="sans" font-size="15" fill="{t['ink']}" opacity="0.9">
        python · javascript · html &amp; css · c · web dev
      </text>

      <text x="0" y="164" class="mono" font-size="10.5" fill="{t['muted']}" letter-spacing="0.7">
        B.TECH CSE &apos;30 · BUILDING ON THE WEB · FORGING IN CODE
      </text>

      <!-- Mini rune telemetry pill -->
      <g transform="translate(0, 186)">
        <rect x="0" y="0" width="332" height="26" rx="5" fill="{t['plate_alt']}" stroke="{t['border_magic']}" stroke-width="1" />
        <circle cx="13" cy="13" r="3" fill="{t['crimson_hot']}" class="pulse-dot" />
        <text x="24" y="16.5" class="mono" font-size="10" fill="{t['muted']}" letter-spacing="0.9">
          GRIMOIRE STATUS: <tspan fill="{t['ink']}">ACTIVE</tspan> · <tspan fill="{t['cyan']}">OPEN TO COLLAB</tspan>
        </text>
      </g>
    </g>
  </g>
</svg>'''

    out_path.write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    out_dir = Path(__file__).resolve().parent.parent / "assets"
    out_dir.mkdir(exist_ok=True)
    for m in ("dark", "light"):
        generate_hero(m, out_dir / f"hero-{m}.svg")
