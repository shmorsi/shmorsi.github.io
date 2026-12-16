"""World Shock Lab's committed live feed, as copied onto this site.

shock-lab/data/live.json is the feed. A later calendar date is "next" only when
that file contains a forecast for it. Otherwise the pages name the last scored
decision and do not present an uncommitted date as forthcoming.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIVE = ROOT / "shock-lab" / "data" / "live.json"

OUTCOME = {"CA2Y": "Canadian 2-year", "USDCAD": "Canadian dollar", "CA_BANKS_EW6": "Canadian banks"}
HORIZON = {1: "one day", 5: "five days"}
BANK = {"fomc": "Federal Reserve", "boc": "Bank of Canada"}


def entries(path: Path | None = None) -> list[dict]:
    data = json.loads((path or LIVE).read_text(encoding="utf-8"))
    return list(data.get("entries") or [])


def forecasts(rows: list[dict]) -> list[dict]:
    return [row for row in rows if row.get("kind") == "forecast"]


def scores(rows: list[dict]) -> list[dict]:
    return [row for row in rows if row.get("kind") == "score"]


def forecast_committed(rows: list[dict], decision: str) -> bool:
    """True when a forecast entry is committed for this exact decision date."""
    return any(row.get("decision_date") == decision for row in forecasts(rows))


def last_scored(rows: list[dict]) -> str | None:
    dated = [row.get("decision_date") for row in scores(rows) if row.get("decision_date")]
    return max(dated) if dated else None


def counted(score: dict) -> list[dict]:
    """Cells the lab's protocol scores. The mechanical cell is the surprise itself."""
    return [cell for cell in score.get("scores") or [] if not cell.get("mechanical")]


def fomc_proxy_bp(rows: list[dict]):
    """Announcement-day US 2-year move on the scored FOMC decision, or None."""
    for row in scores(rows):
        if row.get("bank") == "fomc" and isinstance(row.get("realized_proxy_bp"), (int, float)):
            return row["realized_proxy_bp"]
    return None


def format_bp(value: float) -> str:
    """The file's value, one decimal, with the site's minus sign. No rounding up."""
    text = f"{float(value):.1f}"
    if text.startswith("-"):
        text = "−" + text[1:]
    return f"{text} bp"


def misses(rows: list[dict]) -> list[str]:
    """Scored cells outside the 90% band, named from the score file."""
    found = []
    for row in scores(rows):
        bank = BANK.get(row.get("bank"), row.get("bank") or "the decision")
        for cell in counted(row):
            if cell.get("inside90"):
                continue
            outcome = OUTCOME.get(cell.get("outcome"), cell.get("outcome") or "one series")
            horizon = HORIZON.get(cell.get("h"), f"horizon {cell.get('h')}")
            found.append(f"the {outcome}, {horizon} after the {bank} decision")
    return found
