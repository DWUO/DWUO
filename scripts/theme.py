"""Shared dual-mode color palettes, typography, and SVG helpers."""

SANS_FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO_FONT = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"

THEMES = {
    "dark": {
        "mode": "dark",
        "bg": "#0d1117",
        "plate": "#0f131d",
        "plate_alt": "#131826",
        "void": "#05060b",
        "ink": "#ede6d8",
        "muted": "#938c80",
        "dim": "#5b564e",
        "crimson": "#e63956",
        "crimson_hot": "#ff7a92",
        "crimson_deep": "#7d172a",
        "gold": "#f5b841",
        "gold_hot": "#ffe28a",
        "gold_dim": "#6e4d14",
        "cyan": "#4de8d4",
        "cyan_dim": "#19574f",
        "violet": "#8c6bff",
        "border": "#232938",
        "border_magic": "#592638",
        "blade_edge": "#f4f7ff",
        "blade_core": "#1b1d29",
        "blade_rune": "#ff4d6d",
        "contrib": ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"],
    },
    "light": {
        "mode": "light",
        "bg": "#ffffff",
        "plate": "#faf7f2",
        "plate_alt": "#f2ede4",
        "void": "#14121e",
        "ink": "#1a1714",
        "muted": "#665d52",
        "dim": "#9c9184",
        "crimson": "#c4233d",
        "crimson_hot": "#e63956",
        "crimson_deep": "#731222",
        "gold": "#b87614",
        "gold_hot": "#e09b2d",
        "gold_dim": "#754b0c",
        "cyan": "#167a6c",
        "cyan_dim": "#8ac9bf",
        "violet": "#5c3dc9",
        "border": "#ded7cb",
        "border_magic": "#c79aa3",
        "blade_edge": "#e8edf7",
        "blade_core": "#232636",
        "blade_rune": "#e63956",
        "contrib": ["#ebe8e0", "#9be9a8", "#40c463", "#30a14e", "#216e39"],
    },
}


def esc(text: str) -> str:
    """Escape XML special characters."""
    return (
        str(text)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&apos;")
    )


def corner_rivets(x: float, y: float, w: float, h: float, color: str, r: float = 2.0, inset: float = 10.0) -> str:
    """Render four subtle corner rivets / rune pins on a card plate."""
    pts = [
        (x + inset, y + inset),
        (x + w - inset, y + inset),
        (x + inset, y + h - inset),
        (x + w - inset, y + h - inset),
    ]
    return "\n".join(
        f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r:.1f}" fill="{color}" opacity="0.65" />'
        for px, py in pts
    )


def reg_cross(cx: float, cy: float, color: str, size: float = 5.0) -> str:
    """Render a subtle drafting registration cross."""
    return (
        f'<g stroke="{color}" stroke-width="1" opacity="0.45">'
        f'<line x1="{cx - size:.1f}" y1="{cy:.1f}" x2="{cx + size:.1f}" y2="{cy:.1f}" />'
        f'<line x1="{cx:.1f}" y1="{cy - size:.1f}" x2="{cx:.1f}" y2="{cy + size:.1f}" />'
        f'</g>'
    )
