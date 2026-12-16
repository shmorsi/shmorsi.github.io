# Map of the site

| Repository | What it is | Where it shows on the site |
|---|---|---|
| `shmorsi.github.io` | The website itself | Every page |
| `global-macro-shock-lab` | Global macro and rates research on central-bank and oil shocks | Case study `/projects/world-shock-lab.html`, app at `/shock-lab/` |
| `rbc-equity-research-report` | Equity research initiation on Royal Bank of Canada | `/research/rbc/` with the report PDF |
| `deep-learning-portfolio-optimizer` | Portfolio construction, pension ALM and institutional analytics | `/projects/deep-portfolio-constructor.html`, `/projects/pension-lab.html`, `/projects/toolkit.html` |
| `time-series-foundation-model` | Probabilistic forecasting from scratch | `/projects/tsfm.html` |
| `llm-agent-prompt-injection-defense` | Prompt-injection defense for bank AI agents (Aurvane) | `/aurvane/` |
| `portfolio-risk-dashboard` | Portfolio risk dashboard (ÉPICENTRE, team datathon) | `/portfolio-risk-dashboard/` (old `/poly-datathon-2026/` redirects) |

A macro research paper on the AI and robotics productivity boom has a placeholder at `/research/macro-paper/` until it is published.

## How a change reaches the live site

`python3 scripts/sync_all.py` copies each project's committed results, rebuilds the pages and runs `scripts/check_site.py`. The daily "Sync projects" workflow does the same and opens a pull request when something changed. `main` is what is live.
