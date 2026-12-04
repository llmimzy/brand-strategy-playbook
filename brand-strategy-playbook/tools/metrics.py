"""Offline illustrative branding metrics. Python 3.10+, standard library only."""
import argparse
import csv
import json
from math import isfinite


def ratio(n, d):
    return n / d if d else None


def asset_scores(respondents, target_mentions, all_brand_mentions):
    if min(respondents, target_mentions, all_brand_mentions) < 0 or target_mentions > respondents or target_mentions > all_brand_mentions or (respondents == 0 and all_brand_mentions > 0):
        raise ValueError("Inconsistent asset counts")
    return {"fame": ratio(target_mentions, respondents), "uniqueness": ratio(target_mentions, all_brand_mentions)}


def geo_scores(rows):
    rows = list(rows)
    mentions = citations = claims = correct = 0
    for row in rows:
        m, c, f, k = (int(row[key]) for key in ("brand_mentioned", "brand_cited", "factual_claims", "correct_claims"))
        if m not in (0, 1) or c not in (0, 1) or min(f, k) < 0 or k > f:
            raise ValueError("Invalid GEO audit row")
        mentions += m
        citations += c
        claims += f
        correct += k
    return {"runs": len(rows), "mention_rate": ratio(mentions, len(rows)), "citation_rate": ratio(citations, len(rows)), "claim_accuracy": ratio(correct, claims), "claims": claims}


def contribution(units, net_price, variable_cost, campaign_cost):
    if not all(isfinite(x) for x in (units, net_price, variable_cost, campaign_cost)) or min(net_price, variable_cost, campaign_cost) < 0:
        raise ValueError("Invalid commercial inputs")
    unit_margin = net_price - variable_cost
    return {"unit_contribution": unit_margin, "incremental_contribution": units * unit_margin - campaign_cost,
            "break_even_units": campaign_cost / unit_margin if unit_margin > 0 else None}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="command", required=True)
    for name in ("assets", "geo"):
        sub.add_parser(name).add_argument("csv_path")
    c = sub.add_parser("contribution")
    for name in ("units", "net_price", "variable_cost", "campaign_cost"):
        c.add_argument(name, type=float)
    args = p.parse_args()
    if args.command == "contribution":
        result = contribution(args.units, args.net_price, args.variable_cost, args.campaign_cost)
    else:
        with open(args.csv_path, newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        if args.command == "assets":
            result = [{"asset_id": r["asset_id"], **asset_scores(*(int(r[k]) for k in ("respondents", "target_mentions", "all_brand_mentions")))} for r in rows]
        else:
            result = geo_scores(rows)
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
