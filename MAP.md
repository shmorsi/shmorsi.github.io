# Map of the site

This file lists the source repositories behind https://shmorsi.github.io/ and where each one appears on the site.

| Repository | What it is | Where it shows on the site |
|---|---|---|
| `shmorsi.github.io` | The website itself | Every page |
| `global-macro-research/tree/main/us-equity-downturn-canada` | Study of how a US stock-market downturn would affect Canada (3-page report) | /research/canada-downturn/ PDF |
| `global-macro-research/tree/main/ai-robotics-neutral-rate` | Macro research paper on the AI and robotics productivity boom and the neutral rate | /research/macro-paper/ and the paper PDF |
| `global-macro-research/tree/main/big-debt-cycles-macro-letters` | Big debt cycles and macro letters | /research/debt-cycles/ PDF |
| `global-macro-shock-lab` | Global macro and rates research on central-bank and oil shocks | /projects/world-shock-lab.html, interactive app at /shock-lab/ |
| `pensions-rates-and-credit-research/tree/main/canadian-pension-saa` | Canadian pension strategic asset allocation IC memo | /research/pension-saa/ PDF |
| `pensions-rates-and-credit-research/tree/main/north-american-rates-credit-lab` | North American rates and credit research note | /research/rates/ PDF |
| `equities-ma-and-lbo-research/tree/main/rbc-equity-research` | Equity research initiation on Royal Bank of Canada (10-page report) | /research/rbc/ and the report PDF |
| `equities-ma-and-lbo-research/tree/main/servicenow-software-investing` | Software investing and strategic assessment of ServiceNow | /research/servicenow/ PDF |
| `equities-ma-and-lbo-research/tree/main/capital-one-discover-ma` | M&A and corporate strategy memo on Capital One's acquisition of Discover | /research/cof-discover/ PDF |
| `equities-ma-and-lbo-research/tree/main/smartsheet-take-private-lbo` | Leveraged-buyout IC memo on Blackstone and Vista's US$8.4B take-private of Smartsheet | /research/smartsheet-lbo/ PDF |
| `deep-learning-portfolio-optimizer` | Deep-learning portfolio construction, pension ALM and institutional analytics | /projects/deep-portfolio-constructor.html, /projects/pension-lab.html, /projects/toolkit.html |
| `time-series-foundation-model` | Probabilistic time-series forecasting from scratch | /projects/tsfm.html |
| `llm-agent-prompt-injection-defense` | Prompt-injection defense for bank AI agents | /aurvane/ (old /llm-agent-prompt-injection-defense/ redirects) |
| `portfolio-risk-dashboard` | Portfolio risk dashboard (ÉPICENTRE team datathon) | Published from the portfolio-risk-dashboard repository at /portfolio-risk-dashboard/ (old /poly-datathon-2026/ in this repository redirects there) |
| `shmorsi` | GitHub profile README | https://github.com/shmorsi |

The website resume is at `/resume/Sherif_Morsi_Resume.pdf`.

## How a change reaches the live site

Each project's outputs are copied into this repository by hand and committed. Pushing to `main` runs the `.github/workflows/site.yml` workflow, which runs `scripts/check_site.py` to verify pages, internal links and files before GitHub Pages publishes `main`.
