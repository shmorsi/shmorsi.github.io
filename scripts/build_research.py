#!/usr/bin/env python3
"""Render the research index using the canonical catalog."""
import html
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def render(data: dict) -> str:
    projects = {p["id"]: p for p in data["projects"] + data["more"]}
    def card(pid):
        p = projects[pid]
        e = html.escape
        site = next(x["href"] for x in p["links"] if x["kind"] == "site")
        repo = next(x["href"] for x in p["links"] if x["kind"] == "repo")
        return (f'<article><h3>{e(p["title"])}</h3><p>{e(p["research_summary"])}</p>'
                f'<p class="note">{e(p["research_note"])}</p><div class="links">'
                f'<a href="{e(site)}">Research &amp; results</a><a href="{e(repo)}">Source code</a></div></article>')
    def cards(group_ids):
        return "\n".join(card(pid) for group in data["catalog"] if group["id"] in group_ids for pid in group["projects"])
    return (ROOT / "templates/research.html").read_text().replace("{{INVESTING}}", cards({"investing", "macro"})).replace("{{METHODS}}", cards({"forecasting", "datathon", "agents"}))

if __name__ == "__main__":
    (ROOT / "research.html").write_text(render(json.loads((ROOT / "data/projects.json").read_text())))
