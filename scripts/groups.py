#!/usr/bin/env python3
"""Canonical catalog of five core projects, seven featured studies and six repositories.
Study numbers follow presentation order, independently of repository groups.
Sync scripts restore presentation metadata without altering research measurements.
"""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STUDIES = [
    {
        "id": "deep-portfolio-constructor",
        "title": "Systematic Portfolio Construction",
        "group": "investing",
        "number": "01",
        "research_summary": "Systematic allocation, long-only portfolio research, after-cost walk-forward testing and factor exposures.",
        "research_note": "No statistically detectable advantage over the market in the primary test."
    },
    {
        "id": "pension-lab",
        "title": "Pension Asset-Liability Management",
        "group": "investing",
        "number": "02",
        "research_summary": "Funding risk, inflation-indexed liabilities, dynamic policies and liability-driven investment.",
        "research_note": "Simulation gains were not confirmed in historical testing."
    },
    {
        "id": "world-shock-lab",
        "title": "Global Macro & Cross-Asset Research",
        "group": "macro",
        "number": "03",
        "research_summary": "Monetary policy and oil surprises, econometric identification and portfolio stress scenarios.",
        "research_note": "53 markets; 11 of 13 published findings replicated."
    },
    {
        "id": "tsfm",
        "title": "Probabilistic Time-Series Forecasting",
        "group": "forecasting",
        "number": "04",
        "research_summary": "Foundation-model research, uncertainty evaluation and benchmark leakage auditing.",
        "research_note": "Headline test uses one seed; general forecast accuracy is not investment alpha."
    },
    {
        "id": "aurvane",
        "title": "Aurvane — AI Governance & Risk Controls",
        "group": "agents",
        "number": "05",
        "research_summary": "Signed mandates, bounded tool actions, human approval and adversarial tests.",
        "research_note": "Simulated benchmark findings are distinct from real-model evaluations."
    },
    {
        "id": "epicentre",
        "title": "ÉPICENTRE — Portfolio Risk Intelligence",
        "group": "datathon",
        "number": "06",
        "research_summary": "Team datathon project: ETF look-through, concentration risk and historical portfolio replay.",
        "research_note": "Educational simulations; no real orders are placed."
    },
    {
        "id": "quant-toolkit",
        "title": "Institutional Portfolio Analytics",
        "group": "investing",
        "number": "07",
        "research_summary": "Factor risk, Black-Litterman, attribution, rates, derivatives, currency hedging and private-market pacing.",
        "research_note": "Tested analytical toolkit; not a pre-registered investment strategy."
    }
]
CATALOG = [
    {
        "id": "investing",
        "number": "01",
        "title": "Institutional Portfolio Research",
        "repository": "deep-portfolio-constructor",
        "kicker": "Systematic allocation and pension research",
        "line": "Three studies of portfolio construction, pension funding and institutional portfolio analytics.",
        "projects": [
            "deep-portfolio-constructor",
            "pension-lab",
            "quant-toolkit"
        ]
    },
    {
        "id": "macro",
        "number": "02",
        "title": "Global Macro & Cross-Asset Research",
        "repository": "world-shock-lab",
        "kicker": "Macroeconomics and financial markets",
        "line": "Monetary policy transmission, cross-asset responses and macroeconomic scenarios.",
        "projects": [
            "world-shock-lab"
        ]
    },
    {
        "id": "forecasting",
        "number": "03",
        "title": "Probabilistic Time-Series Forecasting",
        "repository": "tsfm-from-scratch",
        "kicker": "Deep learning from scratch",
        "line": "Distributional forecasting, benchmark integrity and uncertainty quantification.",
        "projects": [
            "tsfm"
        ]
    },
    {
        "id": "datathon",
        "number": "04",
        "title": "ÉPICENTRE — Portfolio Risk Intelligence",
        "repository": "poly-datathon-2026",
        "kicker": "Team datathon project",
        "line": "ETF look-through, risk attribution and historical portfolio replay.",
        "projects": [
            "epicentre"
        ]
    },
    {
        "id": "agents",
        "number": "05",
        "title": "Aurvane — AI Governance & Risk Controls",
        "repository": "Aurvane",
        "kicker": "Agentic AI and risk controls",
        "line": "Signed mandates, bounded actions and traceability for AI agents.",
        "projects": [
            "aurvane"
        ]
    }
]
ORDER = [r["id"] for r in STUDIES[:5]]
MORE_ORDER = [r["id"] for r in STUDIES[5:]]
META = {r["id"]: r for r in STUDIES}

def apply(data: dict) -> dict:
    for key, order in (("projects", ORDER), ("more", MORE_ORDER)):
        entries = data.get(key, [])
        by_id = {p["id"]: p for p in entries}
        if len(by_id) != len(entries) or set(by_id) - set(order):
            raise SystemExit(f"Unexpected or duplicate study in {key}")
        data[key] = [by_id[pid] for pid in order if pid in by_id]
        for entry in data[key]:
            meta = META[entry["id"]]
            for field in ("title", "group", "number", "research_summary", "research_note"):
                entry[field] = meta[field]
            entry["study"] = meta["title"]
    data["catalog"] = json.loads(json.dumps(CATALOG))
    present = {p["id"] for p in data["projects"]}
    data["groups"] = []
    for project in CATALOG:
        ids = [pid for pid in project["projects"] if pid in present]
        if ids:
            data["groups"].append({**{k: v for k, v in project.items() if k != "repository"}, "projects": ids})
    data["groups"].sort(key=lambda g: ORDER.index(g["projects"][0]))
    return data

if __name__ == "__main__":
    path = ROOT / "data" / "projects.json"
    data = apply(json.loads(path.read_text()))
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    print(f"{len(data['catalog'])} core projects; {len(data['projects']) + len(data['more'])} featured studies")
