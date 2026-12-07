#!/usr/bin/env python3
"""Keep the header, footer, project header and private-repo links identical on every page.

* Rewrites the <header class="site-header"> and <footer class="site-footer">
  blocks of the master page and every project page on this site.
* On project pages, writes the project label (mark, number, kicker, status),
  the section index slot, and the previous / next project links, in the order
  of data/projects.json.
* Replaces links to repositories that visitors cannot open (data/projects.json
  links with "public": false) with a plain "Code: private repository" note, so
  the site never shows a dead GitHub link. Flip the flag to true and re-run
  when a repository goes public.
* Stamps every page's link to assets/site.css and assets/site.js with a version made from
  what those two files contain (?v=...). A browser that came before a change would
  otherwise keep the old script and stylesheet for a while and show the new page half
  dressed: the words of a new section without its picture. With the stamp a changed file
  has a new address, so it is fetched at once. scripts/check_site.py fails if a page
  carries an old stamp: run this script after editing either file.

aurvane/index.html is one of those project pages. Its demo (the sections, their styles and
scripts) is built in the aurvane repository; everything listed above is written here, as on
the other project pages, so it cannot drift from them. scripts/sync_aurvane.py brings a new
build in through dress() below.
"""

from __future__ import annotations

import hashlib
import html as html_lib
import json
import re
from pathlib import Path

import plain  # scripts/plain.py: each project in plain English
import stories  # scripts/stories.py: each project's picture, drawn from its results

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "data" / "projects.json").read_text())
PROJECTS = {p["id"]: p for p in DATA["projects"]}
ORDER = [p["id"] for p in DATA["projects"]]

PATH_OF = {  # each project's own page, from the site root
    "deep-portfolio-constructor": "projects/deep-portfolio-constructor.html",
    "pension-lab": "projects/pension-lab.html",
    "tsfm": "projects/tsfm.html",
    "world-shock-lab": "projects/world-shock-lab.html",
    "aurvane": "aurvane/",
}
SHORT = {"deep-portfolio-constructor": "Portfolio", "pension-lab": "Pension", "tsfm": "TSFM", "world-shock-lab": "Shock Lab", "aurvane": "Aurvane"}
STATUS = {"deep-portfolio-constructor": "Pre-registered", "pension-lab": "Pre-registered", "tsfm": "Test scored", "world-shock-lab": "Live", "aurvane": "Simulated"}
HOME_NAV = [("Work", "#work"), ("Approach", "#approach"), ("Experience", "#experience"), ("Contact", "#contact")]
RESUME = "resume/Sherif_Morsi_Resume.pdf"
TOGGLE = ('<button class="theme-toggle" type="button" data-theme-toggle aria-label="Switch theme"><svg viewBox="0 0 20 20" aria-hidden="true">'
          '<circle cx="10" cy="10" r="7.25" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M10 2.75a7.25 7.25 0 0 1 0 14.5Z" fill="currentColor"/></svg></button>')
MENU = '<button class="menu-button" type="button" aria-expanded="false" aria-controls="site-nav" data-menu-button>Menu</button>'
THEME_SCRIPT = '<script>try{var t=localStorage.getItem("theme");if(t==="light"||t==="dark")document.documentElement.dataset.theme=t}catch(e){}</script>'


def header(prefix: str, current: str | None, home: bool) -> str:
    if home:
        items = [f'<a href="{href}" data-section="{href[1:]}">{label}</a>' for label, href in HOME_NAV]
    else:
        items = [f'<a href="{prefix}research.html">Research</a>']
        for pid in ORDER:
            path = PATH_OF[pid]
            cur = ' aria-current="page"' if path == current else ""
            items.append(f'<a href="{prefix}{path}"{cur}>{SHORT[pid]}</a>')
    items.append(f'<a class="nav-resume" href="{prefix}{RESUME}">Resume</a>')
    nav = "\n        ".join(items)
    return f"""<header class="site-header">
    <a class="wordmark" href="{prefix or './'}">Sherif Morsi</a>
    <div class="header-tools">
      <nav class="site-nav" id="site-nav" aria-label="Main" data-site-nav>
        {nav}
      </nav>
      {TOGGLE}
      {MENU}
    </div>
  </header>"""


def footer(prefix: str) -> str:
    return f"""<footer class="site-footer">
    <span>© 2026 Sherif Morsi, Montreal</span>
    <span>
      <a href="mailto:shmorsi@outlook.com">Email</a>
      <a href="https://github.com/shmorsi" target="_blank" rel="noopener noreferrer">GitHub</a>
      <a href="https://www.linkedin.com/in/sherif-morsi-a17628295/" target="_blank" rel="noopener noreferrer">LinkedIn</a>
      <a href="{prefix}{RESUME}">Resume</a>
      <a href="{prefix}research.html">All research</a>
    </span>
  </footer>"""


def private_prefixes() -> list[str]:
    out = []
    for project in DATA["projects"]:
        for link in project.get("links", []):
            if link.get("public") is False and "github.com/" in link["href"]:
                out.append(link["href"].rstrip("/"))
    return out


NOTE = '<span class="code-note">Code: private repository</span>'


def unlink_private(html: str) -> str:
    """Links to a repository visitors cannot open never ship as dead links.

    Buttons and stand-alone text links become one quiet note per action row;
    a link inside a sentence keeps its words and says "(private)"."""
    for repo in private_prefixes():
        pattern = re.compile(r'<a\b([^>]*)href="' + re.escape(repo) + r'(?:/[^"]*)?"[^>]*>(.*?)</a>', re.S)

        def repl(m: re.Match) -> str:
            attrs, inner = m.group(1), m.group(2)
            if "button" in attrs or "text-link" in attrs:
                return NOTE
            return f"{re.sub(r'<[^>]+>', '', inner).strip()} (private)"

        html = pattern.sub(repl, html)
    # collapse repeated notes in one row into a single note
    html = re.sub(r'(' + re.escape(NOTE) + r')(?:\s*' + re.escape(NOTE) + r')+', r'\1', html)
    return html


def project_switch(pid: str) -> str:
    i = ORDER.index(pid)
    prev_id, next_id = ORDER[i - 1], ORDER[(i + 1) % len(ORDER)]
    title = lambda x: html_lib.escape(PROJECTS[x]["title"])  # noqa: E731
    num = lambda x: PROJECTS[x]["number"]  # noqa: E731
    return (f'<nav class="project-switch" aria-label="Other projects">\n'
            f'        <a href="../{PATH_OF[prev_id]}"><span class="label">Previous · {num(prev_id)}</span><strong>{title(prev_id)}</strong></a>\n'
            f'        <a href="../{PATH_OF[next_id]}"><span class="label">Next · {num(next_id)}</span><strong>{title(next_id)}</strong></a>\n'
            f'      </nav>')


def projectize(html: str, pid: str) -> str:
    """Mark and project label in the hero, the section index, and previous/next projects."""
    p = PROJECTS[pid]
    title = html_lib.escape(p["title"])
    html = re.sub(r"<title>.*?</title>", lambda _: f"<title>{title} · Sherif Morsi</title>", html, count=1)
    html = re.sub(r'(property="og:title" content="|name="twitter:title" content=")[^"]*"', lambda m: m[1] + title + ' · Sherif Morsi"', html)
    html = re.sub(r"(<h1[^>]*>).*?(</h1>)", lambda m: m[1] + title + m[2], html, count=1, flags=re.S)
    live = " is-live" if pid == "world-shock-lab" else ""
    meta = (f'<a class="text-link all-link" href="../research.html">All research</a>\n'
            f'      <div class="project-meta">\n'
            f'        <img class="mark" src="../assets/marks/{pid}.svg" alt="" width="72" height="72">\n'
            f'        <p class="label"><span class="num">{p["number"]}</span> {p["kicker"]} · <span class="status{live}">{STATUS[pid]}</span></p>\n'
            f'      </div>')
    # A project with several studies shows them under its label, so a reader can move between them.
    html = re.sub(r'\s*<nav class="studies".*?</nav>', "", html, count=1, flags=re.S)
    group = next(g for g in DATA["groups"] if pid in g["projects"])
    if len(group["projects"]) > 1:
        links = "".join(f'<a href="../{PATH_OF[x]}"{" aria-current=\"page\"" if x == pid else ""}><span class="num">{PROJECTS[x]["number"]}</span>{html_lib.escape(PROJECTS[x]["study"])}</a>'
                        for x in group["projects"])
        meta += (f'\n      <nav class="studies" aria-label="The studies of this project">'
                 f'<span class="label">{html_lib.escape(group["title"])} · {len(group["projects"])} chapters</span>{links}</nav>')
    html, n = re.subn(r'<a class="text-link (?:back|all-link)[^"]*" href="[^"]*">[^<]*</a>\s*'
                      r'(?:<p class="label">[^<]*</p>|<div class="(?:mission|project)-meta">.*?</div>)',
                      lambda m: meta, html, count=1, flags=re.S)
    if n != 1:
        raise SystemExit(f"{pid}: could not find the project label block")
    # The "In plain English" panel sits right under the page title, from scripts/plain.py.
    html = re.sub(r'\s*<section class="plain" data-plain.*?</section>', "", html, count=1, flags=re.S)
    if pid in plain.PLAIN:
        start = html.index('<header class="cs-hero')
        h1 = html.index("</h1>", start) + len("</h1>")
        html = html[:h1] + "\n      " + plain.panel(pid, p["stats"]) + html[h1:]
    # The project's picture sits beside the title: the same scene as its story on the master page, in its final state.
    html = re.sub(r'\s*<figure class="cs-scene".*?</figure>', "", html, count=1, flags=re.S)
    html = html.replace('<header class="cs-hero wrap has-scene">', '<header class="cs-hero wrap">', 1)
    if pid in stories.SCENES:
        html = html.replace('<header class="cs-hero wrap">', '<header class="cs-hero wrap has-scene">', 1)
        end = html.index("</section>", html.index('<section class="plain" data-plain')) + len("</section>")
        html = html[:end] + '\n      <figure class="cs-scene" data-cs-scene>\n        ' + stories.SCENES[pid](PROJECTS) + "\n      </figure>" + html[end:]
    if "data-subnav" not in html:
        start = html.index('<header class="cs-hero')
        end = html.index("</header>", start) + len("</header>")
        html = html[:end] + '\n\n    <nav class="subnav" data-subnav aria-label="On this page"></nav>' + html[end:]
    html, n = re.subn(r'<nav class="(?:next-project|mission-switch|project-switch)".*?</nav>', lambda m: project_switch(pid),
                      html, count=1, flags=re.S)
    if n != 1:
        raise SystemExit(f"{pid}: could not find the previous / next block")
    return html


# page -> (prefix to the site root, its own path, is the home page). index.html is not here: scripts/home.py writes the
# whole home page, header and footer included, on its own stylesheet and script (assets/home.css, assets/home.js).
PAGES = {"voyage.html": ("", "voyage.html", False),  # the long way round: a page beside the home page, linked from it
         "projects/toolkit.html": ("../", "projects/toolkit.html", False)}  # built by build_toolkit_page.py from the projects' result files
PAGES.update({path + ("index.html" if path.endswith("/") else ""): ("../", path, False) for pid, path in PATH_OF.items()})


ASSET_REF = re.compile(r'((?:href|src)="(?:\.\./|/)?assets/site\.(?:css|js))(?:\?v=[0-9a-f]+)?"')


def asset_version() -> str:
    """Ten hex digits that change whenever the stylesheet or the script does."""
    digest = hashlib.sha256()
    for name in ("site.css", "site.js"):
        digest.update((ROOT / "assets" / name).read_bytes())
    return digest.hexdigest()[:10]


def stamp(html: str) -> str:
    """The page with its stylesheet and script addressed by their current version."""
    version = asset_version()
    return ASSET_REF.sub(lambda m: f'{m.group(1)}?v={version}"', html)


def dress(html: str, prefix: str, current: str | None, home: bool) -> str:
    """One page with everything the pages share written into it. Running it twice changes nothing."""
    html, n = re.subn(r'<header class="site-header">.*?</header>', lambda m: header(prefix, current, home), html, count=1, flags=re.S)
    html, m = re.subn(r'<footer class="site-footer">.*?</footer>', lambda m: footer(prefix), html, count=1, flags=re.S)
    if n != 1 or m != 1:
        raise SystemExit(f"{current or 'index.html'}: the page needs one site header and one site footer")
    html = re.sub(r'\n[ \t]*<canvas class="stars"[^>]*></canvas>', "", html)  # the old star field
    html = re.sub(r'<script>try\{var t=localStorage\.getItem\("theme"\).*?</script>', lambda m: THEME_SCRIPT, html, count=1)
    html = unlink_private(html)
    pid = next((p for p, own in PATH_OF.items() if own == current), None)
    if pid:
        html = projectize(html, pid)
    return stamp(html)


def main() -> None:
    for rel, (prefix, current, home) in PAGES.items():
        path = ROOT / rel
        if not path.exists():
            raise SystemExit(f"missing page {rel}")
        path.write_text(dress(path.read_text(encoding="utf-8"), prefix, current, home), encoding="utf-8")
        print(f"synced {rel}")
    lost = ROOT / "404.html"  # not dressed, but it loads the same stylesheet
    if lost.exists():
        lost.write_text(stamp(lost.read_text(encoding="utf-8")), encoding="utf-8")


if __name__ == "__main__":
    main()
