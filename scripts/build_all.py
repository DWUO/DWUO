"""Orchestrate all procedural SVG builds, update README project grid, and validate output."""

import json
import os
import re
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

from gen_contrib_diorama import fetch_contributions, generate_contrib_diorama
from gen_footer import generate_footer
from gen_hero import generate_hero
from gen_projects import generate_project_card
from gen_workbench import generate_workbench


ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
MAX_SVG_BYTES = 340 * 1024


def fetch_repo_stars(repo: str) -> int:
    url = f"https://api.github.com/repos/{repo}"
    headers = {"User-Agent": "DWUO-Profile-Bot/1.0", "Accept": "application/vnd.github+json"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return int(data.get("stargazers_count", 0))
    except Exception:
        return 0


def build_projects_html(projects: list[dict]) -> str:
    rows = []
    for i in range(0, len(projects), 2):
        pair = projects[i : i + 2]
        if len(pair) == 2:
            cells = []
            for p in pair:
                idx = p["index"]
                url = p["url"]
                title = p["title"]
                cells.append(
                    f'    <td align="center">\n'
                    f'      <a href="{url}">\n'
                    f'        <picture>\n'
                    f'          <source media="(prefers-color-scheme: dark)" srcset="assets/project-{idx}-dark.svg" />\n'
                    f'          <img src="assets/project-{idx}-light.svg" alt="{title}" width="432" />\n'
                    f'        </picture>\n'
                    f'      </a>\n'
                    f'    </td>'
                )
            rows.append("  <tr>\n" + "\n".join(cells) + "\n  </tr>")
        else:
            p = pair[0]
            idx = p["index"]
            url = p["url"]
            title = p["title"]
            rows.append(
                f'  <tr>\n'
                f'    <td colspan="2" align="center">\n'
                f'      <a href="{url}">\n'
                f'        <picture>\n'
                f'          <source media="(prefers-color-scheme: dark)" srcset="assets/project-{idx}-dark.svg" />\n'
                f'          <img src="assets/project-{idx}-light.svg" alt="{title}" width="880" />\n'
                f'        </picture>\n'
                f'      </a>\n'
                f'    </td>\n'
                f'  </tr>'
            )

    return '<table align="center">\n' + "\n".join(rows) + "\n</table>"


def validate_svgs() -> None:
    for svg_path in sorted(ASSETS.glob("*.svg")):
        size = svg_path.stat().st_size
        if size > MAX_SVG_BYTES:
            raise ValueError(f"{svg_path.name} exceeds 340 KB ({size} bytes)")
        text = svg_path.read_text(encoding="utf-8")
        if "<script" in text or "<foreignObject" in text:
            raise ValueError(f"{svg_path.name} contains disallowed SVG tag")
        ET.fromstring(text)
        print(f"  [ok] {svg_path.name} ({size / 1024:.1f} KB)")


def main() -> None:
    ASSETS.mkdir(exist_ok=True)
    config = json.loads((ROOT / "projects.json").read_text(encoding="utf-8"))
    username = config["username"]
    projects = config["projects"]

    print("Generating hero, workbench, footer...")
    for mode in ("dark", "light"):
        generate_hero(mode, ASSETS / f"hero-{mode}.svg")
        generate_workbench(mode, ASSETS / f"workbench-{mode}.svg")
        generate_footer(mode, ASSETS / f"footer-{mode}.svg")

    print("Fetching repo stars & generating project cards...")
    for idx, proj in enumerate(projects):
        stars = fetch_repo_stars(proj["repo"])
        wide = len(projects) % 2 == 1 and idx == len(projects) - 1
        for mode in ("dark", "light"):
            generate_project_card(
                proj,
                stars,
                mode,
                ASSETS / f"project-{proj['index']}-{mode}.svg",
                wide=wide,
            )

    print("Fetching live contribution calendar & generating diorama...")
    contrib_cache = fetch_contributions(username)
    for mode in ("dark", "light"):
        generate_contrib_diorama(
            username,
            mode,
            ASSETS / f"contrib-{mode}.svg",
            cached_data=contrib_cache,
        )

    readme_path = ROOT / "README.md"
    if readme_path.exists():
        readme = readme_path.read_text(encoding="utf-8")
        table_html = build_projects_html(projects)
        updated = re.sub(
            r"<!-- PROJECTS:START -->.*?<!-- PROJECTS:END -->",
            f"<!-- PROJECTS:START -->\n{table_html}\n<!-- PROJECTS:END -->",
            readme,
            flags=re.DOTALL,
        )
        readme_path.write_text(updated, encoding="utf-8")

    print("Validating SVGs...")
    validate_svgs()
    print("All assets built and verified!")


if __name__ == "__main__":
    main()
