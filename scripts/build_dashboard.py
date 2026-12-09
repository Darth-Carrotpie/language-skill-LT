# /// script
# requires-python = ">=3.10"
# dependencies = ["markdown==3.8.2"]
# ///
"""Render the repository's Markdown as a single offline reading dashboard."""
from html import escape
from pathlib import Path
import re
from urllib.parse import urlsplit

import markdown

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/lithuanian"
GROUPS = {
    "Workflows": [SKILL / "references" / (name + ".md") for name in
                  ("documents", "chat", "social", "localize", "audit", "grammar", "sources")],
    "Research": sorted(p for p in (ROOT / "wiki").glob("*/*.md") if p.stem != "index"),
    "Evidence": sorted((ROOT / "raw/lithuanian").glob("*.md")),
}
anchors = {path: "-".join((group.lower(), path.parent.name, path.stem))
           for group, paths in GROUPS.items() for path in paths}


def render_article(path):
    title, body = path.read_text(encoding="utf-8").split("\n", 1)
    html = markdown.markdown(body, extensions=["tables", "sane_lists"])

    def resolve(match):
        href = match[1]
        if urlsplit(href).scheme:
            return match[0]
        target = (path.parent / href).resolve()
        return f'href="#{anchors[target]}"'

    html = re.sub(r'href="([^"]+)"', resolve, html)
    return (f'<details id="{anchors[path]}"><summary>{escape(title.removeprefix("# "))}'
            f'</summary><div class="body">{html}</div></details>')


def main():
    cards = []
    nav = []
    for group, paths in GROUPS.items():
        slug = group.lower()
        nav.append(f'<a href="#{slug}">{group}</a>')
        cards.append(f'<section id="{slug}"><h2>{group}</h2>'
                     + "".join(map(render_article, paths)) + '</section>')
    page = (ROOT / "scripts/dashboard.html").read_text(encoding="utf-8")
    page = page.replace("<!-- navigation -->", " ".join(nav))
    page = page.replace("<!-- articles -->", "\n".join(cards))
    (ROOT / "index.html").write_bytes(page.encode("utf-8"))


if __name__ == "__main__":
    main()
