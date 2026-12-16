"""The home page (index.html): a research letter.

One positioning line, then each study's market question and headline result, then
World Shock Lab's committed forecasts and scores when shock-lab/data/live.json has
them. Every figure is a data-bind into data/projects.json, or, for the two studies
that live under "more", the headline copied from that entry. The page reads in full
without JavaScript.

scripts/build_home.py calls page() and writes the result to index.html.
"""

from __future__ import annotations

import hashlib
import html
import json
from pathlib import Path

import live_desk
import ride

ROOT = Path(__file__).resolve().parents[1]
e = html.escape
DPC = "deep-portfolio-constructor"
GITHUB = "https://github.com/shmorsi"
LINKEDIN = "https://www.linkedin.com/in/sherif-morsi-a17628295/"
RESUME = "resume/Sherif_Morsi_Resume.pdf"
EMAIL = "shmorsi@outlook.com"
PHONE = ("+14385966468", "+1 (438) 596-6468")
POSITIONING = (
    "I read what moves the world's markets and code the research myself: "
    "tests fixed in advance, published work replicated, null results included."
)

# The market question each study is built to answer. The result beside it is read from the data file.
QUESTIONS = {
    "deep-portfolio-constructor": "Can a network trained only on after-cost wealth growth beat the market?",
    "pension-lab": "What does a 20-year pension promise cost, and does a learned policy beat the glide path?",
    "world-shock-lab": "How do central-bank surprises move markets, Canada in particular?",
    "tsfm": "Can a transformer built from scratch forecast series it has never seen?",
    "aurvane": "Can untrusted text choose where an agent's money or data goes?",
    "epicentre": "What does a trade change in what a portfolio owns and what it risks?",
    "quant-toolkit": "What do the standard tools of an institutional desk return on public data?",
}


def asset_version() -> str:
    digest = hashlib.sha256()
    for name in ("home.css", "home.js"):
        digest.update((ROOT / "assets" / name).read_bytes())
    return digest.hexdigest()[:10]


def bind(P: dict, pid: str, path: str, tag: str = "span", cls: str = "") -> str:
    cur = P[pid]
    for part in path.split("."):
        cur = cur[part]
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c} data-bind="{pid}.{path}">{e(str(cur), quote=False)}</{tag}>'


def external(link: dict) -> bool:
    if "external" in link:
        return bool(link["external"])
    return str(link.get("href", "")).startswith("http")


def anchor(label: str, href: str, outward: bool, cls: str = "") -> str:
    ext = ' target="_blank" rel="noopener noreferrer"' if outward else ""
    klass = f' class="{cls}"' if cls else ""
    return f'<a{klass} href="{e(href)}"{ext}>{e(label)}</a>'


# ---------------------------------------------------------------- the wealth chart, from the same series as the portfolio page

def spark(P: dict) -> str:
    """Growth of $1 since January 1960, log scale, three published paths. Static. No script required."""
    d = ride.data(P, {k: "" for k in ("world-shock-lab", "tsfm", "aurvane", "pension-lab")})
    series = d["series"]
    n = len(series["market"]) - 1
    step = max(1, n // 96)
    idx = list(range(0, n, step)) + [n]
    vals = [series[key][i] for key in ("market", "momentum", "deep") for i in idx]
    lo, hi = min(vals), max(vals)
    W, H = 640, 160

    def path(key: str) -> str:
        pts = []
        span = hi - lo or 1
        for j, i in enumerate(idx):
            x = j / (len(idx) - 1) * W
            y = H - 8 - (series[key][i] - lo) / span * (H - 16)
            pts.append(f"{x:.1f},{y:.1f}")
        return "M" + " L".join(pts)

    lines = "".join(
        f'<path class="spark-{key}" d="{path(key)}" fill="none" vector-effect="non-scaling-stroke"/>'
        for key in ("market", "momentum", "deep")
    )
    legend = (
        f'<li class="spark-market"><span>Market</span>{bind(P, DPC, "stats.wealthMarket.display", "b")}</li>'
        f'<li class="spark-momentum"><span>Momentum</span>{bind(P, DPC, "stats.wealthMomentum.display", "b")}</li>'
        f'<li class="spark-deep"><span>Network</span>{bind(P, DPC, "stats.wealthDeep.display", "b")}</li>'
    )
    note = (
        f'Log scale, January 1960 to September 2026, net of 10 bps a trade. '
        f'The network against the market: {bind(P, DPC, "stats.vsMktDeep.display")} a year, '
        f't {bind(P, DPC, "stats.vsMktTDeep.display")}, {bind(P, DPC, "stats.vsMktVerdictDeep.display")}.'
    )
    return f"""
        <figure class="spark">
          <figcaption>
            <span class="kicker">Growth of $1</span>
            <ul>{legend}</ul>
          </figcaption>
          <svg viewBox="0 0 {W} {H}" role="img" aria-label="Growth of one dollar from January 1960, log scale: the market, a momentum rule, and the neural network">{lines}</svg>
          <p class="spark-note">{note}</p>
        </figure>"""


# ---------------------------------------------------------------- one study

def result_featured(P: dict, pid: str) -> str:
    if pid == DPC:
        body = (
            f'{bind(P, pid, "stats.wealthDeep.display", "b", "fig")} '
            f'<span class="qual">from $1 in January 1960, against {bind(P, pid, "stats.wealthMarket.display")} for the market. '
            f'{bind(P, pid, "stats.vsMktDeep.display")} a year, t {bind(P, pid, "stats.vsMktTDeep.display")}: '
            f'{bind(P, pid, "stats.vsMktVerdictDeep.display")}.</span>'
        )
    elif pid == "pension-lab":
        body = (
            f'{bind(P, pid, "stats.costHeadline.display", "b", "fig")} '
            f'<span class="qual">per $100 promised, in {bind(P, pid, "stats.scenarios.display")} simulated futures, '
            f'against {bind(P, pid, "stats.costGlide.display")} for the glide path. '
            f'On {bind(P, pid, "stats.starts.display")} real periods, {bind(P, pid, "stats.histLearned.display")} against '
            f'{bind(P, pid, "stats.histGlide.display")}: {bind(P, pid, "stats.histVerdict.display")}.</span>'
        )
    elif pid == "world-shock-lab":
        body = (
            f'{bind(P, pid, "stats.tsxFed.display", "b", "fig")} '
            f'<span class="qual">{bind(P, pid, "headline.qualifier")} '
            f'{bind(P, pid, "stats.replications.display")} published findings replicated, across '
            f'{bind(P, pid, "stats.assets.display")} markets.</span>'
        )
    elif pid == "tsfm":
        body = (
            f'{bind(P, pid, "stats.patchTest.display", "b", "fig")} '
            f'<span class="qual">{bind(P, pid, "headline.qualifier")} {bind(P, pid, "research_note")}</span>'
        )
    else:  # aurvane
        body = (
            f'{bind(P, pid, "stats.attacksWith.display", "b", "fig")} '
            f'<span class="qual">attacks landed, from {bind(P, pid, "stats.attacksWithout.display")} without the guard. '
            f'{bind(P, pid, "research_note")} Real-model runs have not been run.</span>'
        )
    return f'<div class="result">{body}</div>'


def study_links(page: str, repo: str | None, repo_out: bool, extra: list[tuple[str, str, bool]]) -> str:
    parts = [anchor("Study", page, False)]
    parts += [anchor(label, href, out) for label, href, out in extra]
    if repo:
        parts.append(anchor("Code", repo, repo_out))
    return f'<p class="study-links">{"".join(parts)}</p>'


def study(P: dict, pid: str, page: str) -> str:
    p = P[pid]
    repo = next(link for link in p["links"] if link["kind"] == "repo")
    repo_href = repo["href"] if repo.get("public") is not False else None
    extra = []
    app = next((link for link in p["links"] if link["kind"] == "app"), None)
    if app:
        extra.append((app["label"], app["href"], external(app)))
    return f"""
        <article class="study" id="p-{e(pid)}">
          <p class="num">{e(p["number"])}</p>
          <div class="ask">
            <h3><a href="{e(page)}">{e(p["title"])}</a></h3>
            <p class="q">{html.escape(QUESTIONS[pid], quote=False)}</p>
            {study_links(page, repo_href, external(repo), extra)}
          </div>
          {result_featured(P, pid)}
        </article>"""


def study_more(x: dict) -> str:
    site = next(link for link in x["links"] if link["kind"] == "site")
    repo = next((link for link in x["links"] if link["kind"] == "repo"), None)
    repo_href = repo["href"] if repo and repo.get("public") is not False else None
    head = x["headline"]
    return f"""
        <article class="study" id="p-{e(x["id"])}">
          <p class="num">{e(x["number"])}</p>
          <div class="ask">
            <h3><a href="{e(site["href"])}"{" target=\"_blank\" rel=\"noopener noreferrer\"" if external(site) else ""}>{e(x["title"])}</a></h3>
            <p class="q">{html.escape(QUESTIONS[x["id"]], quote=False)}</p>
            {study_links(site["href"], repo_href, bool(repo and external(repo)), [])}
          </div>
          <div class="result">
            <b class="fig">{e(head["display"])}</b>
            <span class="qual">{html.escape(head["label"], quote=False)}. {html.escape(head["qualifier"], quote=False)}</span>
          </div>
        </article>"""


# ---------------------------------------------------------------- what the lab has actually committed

def watching(P: dict) -> str:
    """The markets note. Omitted when the live feed has neither a forecast nor a score."""
    rows = live_desk.entries()
    if not live_desk.forecasts(rows) and not live_desk.scores(rows):
        return ""
    wsl = "world-shock-lab"
    nxt = P[wsl]["stats"]["nextDecision"]["display"]
    committed = live_desk.forecast_committed(rows, nxt)
    if committed:
        lead = (
            f'Next scheduled decision, Federal Reserve and Bank of Canada, '
            f'{bind(P, wsl, "stats.nextDecision.display")}. A forecast for it is committed.'
        )
    else:
        lead = (
            f'Last scored decision, Federal Reserve and Bank of Canada, '
            f'{bind(P, wsl, "stats.forecastDecision.display")}. '
            f'No forecast is committed for a later decision.'
        )
    proxy = live_desk.fomc_proxy_bp(rows)
    proxy_line = ""
    if proxy is not None:
        proxy_line = (
            f'<p>On that Federal Reserve day the US 2-year yield moved {e(live_desk.format_bp(proxy))}. '
            f'The Bank of Canada score does not publish its realized 2-year change, only whether each band held.</p>'
        )
    outside = live_desk.misses(rows)
    miss = ""
    if len(outside) == 1:
        miss = f'<p>One scored forecast fell outside the 90% band: {e(outside[0])}.</p>'
    elif outside:
        miss = f'<p>Outside the 90% band: {e("; ".join(outside))}.</p>'
    cells = []
    for row in live_desk.scores(rows):
        bank = live_desk.BANK.get(row.get("bank"), "Decision")
        for cell in live_desk.counted(row):
            name = live_desk.OUTCOME.get(cell.get("outcome"), "series")
            horizon = live_desk.HORIZON.get(cell.get("h"), "horizon")
            held = bool(cell.get("inside90"))
            cells.append(
                f'<li class="{"in" if held else "out"}">'
                f'<span class="sr">{e(bank)}, {e(name)}, {e(horizon)}: '
                f'{"inside" if held else "outside"} the 90% band</span></li>'
            )
    strip = f'<ol class="bands" aria-label="Each scored forecast, inside or outside the 90% band">{"".join(cells)}</ol>' if cells else ""
    record = ""
    if live_desk.scores(rows):
        record = f"""
          <p class="record">
            <b>{bind(P, wsl, "stats.liveInside90.display")}</b> inside the 90% band.
            <b>{bind(P, wsl, "stats.liveInside68.display")}</b> inside the 68% band.
            <b>{bind(P, wsl, "stats.liveBeatsNoChange.display")}</b> closer than a forecast of no change.
            {bind(P, wsl, "stats.liveForecasts.display")} forecasts scored, published {bind(P, wsl, "stats.forecastPublished.display")}, scored {bind(P, wsl, "stats.liveScoredOn.display")}.
          </p>
          {strip}
          {miss}
          {proxy_line}
          <p>This is not a track record. Two decisions on one day are one draw, and the bands are wide enough that most outcomes should land inside them.</p>"""
    return f"""
    <section class="section desk" id="watching" aria-labelledby="watching-title">
      <div class="wrap">
        <p class="kicker">Markets</p>
        <h2 id="watching-title">What I'm watching in markets</h2>
        <p class="lead">{lead}</p>
        {record}
        <p class="study-links"><a href="shock-lab/">Open the lab</a><a href="projects/world-shock-lab.html">The study</a></p>
        <p class="file">Figures from <a href="shock-lab/data/live.json">the committed live feed</a> and <a href="data/projects.json">the data file</a>. Counts leave out the cell the lab shows but does not score.</p>
      </div>
    </section>"""


RULES = [
    ("01", "Decide the test first", "Splits, metrics, baselines and the rule for a disappointing answer are tagged in git before the test set is opened."),
    ("02", "No look-ahead", "Models refit on past data only. Tests fail if changing data after a decision date changes the decision."),
    ("03", "Intervals, not points", "Every comparison carries its interval. When the interval includes zero, the page says it is not an improvement."),
    ("04", "Every number traced", "Figures are read from one data file that names each result's source, and a check fails the build if a page drifts."),
]


def page(DATA: dict, P: dict, order: list[str], links: dict) -> str:
    v = asset_version()
    more = DATA.get("more", [])
    studies = "".join(study(P, pid, links[pid]) for pid in order) + "".join(study_more(x) for x in more)
    rules = "".join(f'<li><p class="num">{e(n)}</p><h3>{e(t)}</h3><p>{e(d)}</p></li>' for n, t, d in RULES)
    nav = [("Research", "#work"), ("Markets", "#watching"), ("Approach", "#approach"), ("Experience", "#experience"), ("Contact", "#contact")]
    # The markets link stays: the section is present whenever the feed has a forecast or a score.
    if 'id="watching"' not in watching(P):
        nav = [item for item in nav if item[0] != "Markets"]
    navhtml = "".join(f'<a href="{h}">{t}</a>' for t, h in nav)
    titles = ", ".join(p["title"] for p in DATA["projects"])
    desc = f"{POSITIONING} Studies: {titles}."
    title = "Sherif Morsi · Institutional investment research"
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
  <title>{e(title)}</title>
  <meta name="description" content="{e(desc)}">
  <meta name="author" content="Sherif Morsi">
  <meta name="theme-color" content="#f3f0e8">
  <meta name="color-scheme" content="light">
  <meta name="robots" content="index, follow">
  <link rel="canonical" href="https://shmorsi.github.io/">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Sherif Morsi">
  <meta property="og:locale" content="en_CA">
  <meta property="og:url" content="https://shmorsi.github.io/">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(POSITIONING)}">
  <meta property="og:image" content="https://shmorsi.github.io/assets/og.png">
  <meta property="og:image:type" content="image/png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Sherif Morsi. {e(POSITIONING)}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{e(title)}">
  <meta name="twitter:description" content="{e(POSITIONING)}">
  <meta name="twitter:image" content="https://shmorsi.github.io/assets/og.png">
  <link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
  <link rel="icon" href="assets/favicon-32.png" type="image/png" sizes="32x32">
  <link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
  <link rel="preload" href="assets/fonts/barlow-600.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="assets/fonts/barlow-400.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="assets/home.css?v={v}">
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "Person",
    "name": "Sherif Morsi",
    "url": "https://shmorsi.github.io/",
    "email": "mailto:{EMAIL}",
    "jobTitle": "Computer Science student",
    "homeLocation": {{"@type": "Place", "name": "Montreal, Quebec, Canada"}},
    "alumniOf": {{"@type": "CollegeOrUniversity", "name": "Concordia University"}},
    "knowsAbout": ["Global macro", "Interest rates", "Pension funds", "Asset-liability management", "Portfolio construction", "Econometrics", "Time-series forecasting", "Machine learning"],
    "sameAs": ["{GITHUB}", "https://www.linkedin.com/in/sherif-morsi-a17628295"]
  }}
  </script>
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <header class="top">
    <div class="wrap top-in">
      <a class="brand" href="./">Sherif Morsi</a>
      <nav class="top-nav" aria-label="Sections">{navhtml}</nav>
      <a class="resume" href="{RESUME}">Resume</a>
    </div>
  </header>

  <main id="main">
    <section class="hero" id="top" aria-labelledby="hero-title">
      <div class="wrap hero-grid">
        <div>
          <p class="kicker">Institutional investment research · Montréal</p>
          <h1 id="hero-title">{html.escape(POSITIONING, quote=False)}</h1>
        </div>
        <div class="hero-side">
          <ul class="facts">
            <li><span>Now</span>Third-year Computer Science, Concordia University. Graduating May 2028.</li>
            <li><span>Next</span>AI Developer Intern, National Bank of Canada, from January 2027.</li>
            <li><span>Before</span>AI &amp; Machine Learning Intern, Nokia. Credit analyst job shadow, QNB.</li>
          </ul>
          <div class="actions">
            <a class="btn btn-solid" href="{RESUME}">Resume</a>
            <a class="btn" href="#work">The studies</a>
          </div>
        </div>
      </div>
    </section>

    <section class="section" id="work" aria-labelledby="work-title">
      <div class="wrap">
        <p class="kicker">Research</p>
        <h2 id="work-title">The studies</h2>
        <p class="intro">Seven studies. The question is the one the test was built to answer. The figure beside it is the headline result, including when the pre-registered test finds no difference.</p>
        <div class="studies">{studies}</div>
        {spark(P)}
      </div>
    </section>

    {watching(P)}

    <section class="section" id="approach" aria-labelledby="approach-title">
      <div class="wrap">
        <p class="kicker">Method</p>
        <h2 id="approach-title">How a number gets on this site</h2>
        <ol class="rules">{rules}</ol>
      </div>
    </section>

    <section class="section" id="experience" aria-labelledby="experience-title">
      <div class="wrap">
        <p class="kicker">Experience</p>
        <h2 id="experience-title">Where I've worked</h2>
        <ol class="log">
          <li>
            <p class="when">Starting Jan 2027<span>Montréal</span></p>
            <div>
              <h3>Incoming AI Developer Intern<span>National Bank Direct Brokerage</span></h3>
              <p>Selected to contribute to AI agents, user interfaces, databases and secure API integrations for a self-directed investing platform.</p>
            </div>
          </li>
          <li>
            <p class="when">Aug to Sep 2026<span>Cairo</span></p>
            <div>
              <h3>AI &amp; Machine Learning Intern<span>Nokia</span></h3>
              <ul>
                <li>Trained and evaluated Python and PyTorch models on wireless network telemetry to forecast 5G energy demand.</li>
                <li>Developed data and ML pipelines for 5G energy telemetry, to support automated network management and optimization.</li>
                <li>Trained in agentic AI for intent-based 5G network slicing (Amazon Bedrock). Presented findings to cross-functional data science and engineering teams, and led the project proposal and requirements review.</li>
              </ul>
            </div>
          </li>
          <li>
            <p class="when">Aug to Sep 2025<span>Cairo</span></p>
            <div>
              <h3>Credit Analyst Job Shadow<span>Qatar National Bank</span></h3>
              <p>Built and documented Python utilities and SQL queries that preprocess and validate SME financial records for the bank's credit-review process, improving data quality and reliability.</p>
            </div>
          </li>
          <li>
            <p class="when">Expected May 2028<span>Montréal</span></p>
            <div>
              <h3>Bachelor of Computer Science<span>Concordia University</span></h3>
              <ul>
                <li>Coursework in probability, linear algebra, multivariable calculus, machine learning, artificial intelligence, data structures and algorithms, and object-oriented programming.</li>
                <li>Member of QUARCC, the Quantitative Research and Competitions Club.</li>
              </ul>
            </div>
          </li>
        </ol>
      </div>
    </section>

    <section class="section contact" id="contact" aria-labelledby="contact-title">
      <div class="wrap">
        <p class="kicker">Contact</p>
        <h2 id="contact-title">Seeking a Fall 2027 or Winter 2028 internship</h2>
        <p class="intro">Four or eight months, in global macro, rates, portfolio research or a markets desk. Email is the fastest way.</p>
        <p class="mail"><a href="mailto:{EMAIL}">{EMAIL}</a><button class="copy" type="button" data-copy="{EMAIL}">Copy</button></p>
        <div class="actions">
          <a class="btn btn-solid" href="{RESUME}">Resume</a>
          <a class="btn" href="tel:{PHONE[0]}">{PHONE[1]}</a>
          <a class="btn" href="{GITHUB}" target="_blank" rel="noopener noreferrer">GitHub</a>
          <a class="btn" href="{LINKEDIN}" target="_blank" rel="noopener noreferrer">LinkedIn</a>
        </div>
        <dl class="meta">
          <div><dt>Based in</dt><dd>Montréal, Québec, Canada</dd></div>
          <div><dt>Status</dt><dd>Canadian permanent resident</dd></div>
          <div><dt>Languages</dt><dd>English, Arabic, and French (learning)</dd></div>
          <div><dt>Also</dt><dd>QUARCC, Arab Run Club Montreal, John Molson Book Club</dd></div>
        </dl>
      </div>
    </section>
  </main>

  <footer class="foot">
    <div class="wrap foot-in">
      <p>Sherif Morsi, 2026. Every figure is read from <a href="data/projects.json">one data file</a> that names its source.</p>
      <p><a href="research.html">Research index</a><a href="voyage.html">The long reading</a><a href="{RESUME}">Resume</a><a href="#top">Back to top</a></p>
    </div>
  </footer>
  <div class="toast" role="status" aria-live="polite" data-toast hidden></div>
  <script src="assets/home.js?v={v}" defer></script>
</body>
</html>
"""
