# Map of the site

This file lists the source repositories behind https://shmorsi.github.io/ and where each one appears on the site.

| Repository | What it is | Where it shows on the site |
|---|---|---|
| `shmorsi.github.io` | The website itself | Every page |
| `ai-robotics-productivity-neutral-rate` | Macro research paper on the AI and robotics productivity boom and the neutral rate | `/research/macro-paper/` and the paper PDF |
| `big-debt-cycles-macro-letters` | Big debt cycles and macro letters | `/research/debt-cycles/` PDF |
| `canadian-pension-saa-ic-memo` | Canadian pension strategic asset allocation IC memo | `/research/pension-saa/` PDF |
| `capital-one-discover-ma-strategy` | M&A and corporate strategy memo on Capital One's acquisition of Discover | `/research/cof-discover/` PDF |
| `deep-learning-portfolio-optimizer` | Deep-learning portfolio construction, pension ALM and institutional analytics | `/projects/deep-portfolio-constructor.html`, `/projects/pension-lab.html`, `/projects/toolkit.html` |
| `global-macro-shock-lab` | Global macro and rates research on central-bank and oil shocks | `/projects/global-macro-shock-lab.html`, `/projects/world-shock-lab.html`, interactive app at `/shock-lab/` |
| `llm-agent-prompt-injection-defense` | Prompt-injection defense for bank AI agents | `/aurvane/` (old `/llm-agent-prompt-injection-defense/` redirects) |
| `north-american-rates-credit-lab` | North American rates and credit research note | `/research/rates/` PDF |
| `portfolio-risk-dashboard` | Portfolio risk dashboard (ÉPICENTRE team datathon) | Published from the `portfolio-risk-dashboard` repository at `/portfolio-risk-dashboard/` (old `/poly-datathon-2026/` in this repository redirects there) |
| `rbc-equity-research-report` | Equity research initiation on Royal Bank of Canada (10-page report) | `/research/rbc/` and the report PDF |
| `smartsheet-lbo-ic-memo` | Leveraged-buyout IC memo on Blackstone and Vista's US$8.4B take-private of Smartsheet | `/research/smartsheet-lbo/` PDF |
| `software-investing-servicenow` | Software investing and strategic assessment of ServiceNow | `/research/servicenow/` PDF |
| `global-macro-research/tree/main/us-equity-downturn-canada` | Sovereign and geopolitical risk report on Egypt | `/research/egypt/` PDF |
| `time-series-foundation-model` | Probabilistic time-series forecasting from scratch | `/projects/tsfm.html` |
| `shmorsi` | GitHub profile README | https://github.com/shmorsi |

The website resume is at `/resume/Sherif_Morsi_Resume.pdf`.

## How a change reaches the live site

Each project's outputs are copied into this repository by hand and committed. Pushing to `main` runs the `.github/workflows/site.yml` workflow, which runs `scripts/check_site.py` to verify pages, internal links and files before GitHub Pages publishes `main`.
