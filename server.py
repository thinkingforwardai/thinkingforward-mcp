"""Read-only stdio access to the public Thinking Forward snapshot."""
from pathlib import Path
import json
from mcp.server.fastmcp import FastMCP

ROOT = Path(__file__).resolve().parent
SERVER = FastMCP("Thinking Forward")
CASES = {r["id"]: r for r in json.loads((ROOT / "index.json").read_text())}
MEASURES = json.loads((ROOT / "measures.json").read_text())
METHOD = json.loads((ROOT / "method.json").read_text())


def workflow(key):
    if key not in CASES:
        raise ValueError("Unknown ID. Use search_ai_use_cases first.")
    return CASES[key]


def summary(row):
    return {"evidence": "Editorial scenario only", "url": row["source_url"], **{k: row[k] for k in ("id", "name", "industry", "owner", "kpi", "source_url", "author", "publisher",
            "framework", "version", "author_url", "citation")}}


@SERVER.tool()
def search_ai_use_cases(query: str = "", industry: str = "", limit: int = 10) -> list[dict]:
    """Find illustrative cases by text and optional industry name or slug. Maximum 90."""
    if not 1 <= limit <= 90:
        raise ValueError("Choose a limit between 1 and 90.")
    return [summary(r) for r in CASES.values()
            if industry.casefold() in (r["industry"] + " " + r["id"].split("/")[0]).casefold()
            and query.casefold() in " ".join(str(v) for v in r.values()).casefold()][:limit]


@SERVER.tool()
def get_industry_kpis(industry: str, role: str = "") -> list[dict]:
    """Look up measures by industry name and optional exact role code such as CFO."""
    if not industry.strip():
        raise ValueError("Provide an industry name.")
    return [r for r in MEASURES if industry.casefold() in r["industry"].casefold()
            and (not role or role.casefold() == r["role"].casefold())]


@SERVER.tool()
def get_ai_implementation_plan(workflow_id: str) -> dict:
    """Return prerequisites and the link to the full implementation and validation guide."""
    r = workflow(workflow_id)
    return {**summary(r), **{k: r[k] for k in
            ("problem", "solution", "requiredData", "safeguards")}}


@SERVER.tool()
def get_ai_value_index(workflow_id: str, data_readiness: int | None = None) -> dict:
    """Recalculate the editorial index with optional data readiness from 1 to 3."""
    r = workflow(workflow_id)
    ratings = {k: r[k] for k in METHOD["fields"]}
    if data_readiness is not None:
        if data_readiness not in (1, 2, 3):
            raise ValueError("Choose readiness 1, 2 or 3.")
        ratings["Data readiness"] = data_readiness
    parts = {}
    for key, weight in zip(METHOD["fields"], METHOD["weights"], strict=True):
        raw = ratings[key]
        adjusted = 4 - raw if key in ("Implementation complexity", "Regulatory risk") else raw
        parts[key] = (adjusted - 1) * weight / 2
    return {**summary(r), "published": r["index"], "scenario": sum(parts.values()),
            "ratings": ratings, "points": parts, "method": METHOD["source_url"]}


@SERVER.tool()
def compare_ai_opportunities(workflow_ids: list[str]) -> list[dict]:
    """Compare two to five different illustrative workflows in input order."""
    if not 2 <= len(workflow_ids) <= 5 or len(set(workflow_ids)) != len(workflow_ids):
        raise ValueError("Choose two to five distinct IDs.")
    return [get_ai_value_index(key) for key in workflow_ids]


if __name__ == "__main__":
    SERVER.run(transport="stdio")
