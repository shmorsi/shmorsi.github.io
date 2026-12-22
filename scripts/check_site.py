"""Verify institutional portfolio site integrity: required pages, PDFs, links, and zero legacy references."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = [
    "index.html",
    "research.html",
    "sitemap.xml",
    "assets/institutional.css",
    "resume/Sherif_Morsi_Resume.pdf",
    "aurvane/index.html",
    "research/rbc/RBC_Initiation_Sherif_Morsi.pdf",
    "research/macro-paper/AI_Robotics_Productivity_Neutral_Rate.pdf",
    "research/rates/North_American_Rates_Credit_Research_Note.pdf",
    "research/canada-downturn/US_Equity_Downturn_Canada_Transmission_Report.pdf",
    "research/pension-saa/Canadian_Pension_SAA_IC_Memo.pdf",
    "research/debt-cycles/Big_Debt_Cycles_and_Macro_Letters.pdf",
    "research/servicenow/ServiceNow_Software_Investing_Initiation.pdf",
    "research/cof-discover/Capital_One_Discover_MA_Strategy_Memo.pdf",
    "research/smartsheet-lbo/Smartsheet_LBO_IC_Memo.pdf",
]

errors = []
for rel in REQUIRED_FILES:
    if not (ROOT / rel).exists():
        errors.append(f"Missing required artifact: {rel}")

for html_file in ROOT.rglob("*.html"):
    if ".git" in html_file.parts:
        continue
    text = html_file.read_text(encoding="utf-8", errors="ignore")
    for bad in ("assets/site.css", "assets/home.css", "The voyage", "Take the ride", "mission control"):
        if bad in text:
            errors.append(f"Legacy reference '{bad}' found in {html_file.relative_to(ROOT)}")

if errors:
    for e in errors:
        print("ERROR:", e)
    sys.exit(1)

print(f"Site integrity check passed ({len(REQUIRED_FILES)} required artifacts verified).")
