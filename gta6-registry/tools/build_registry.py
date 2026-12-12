#!/usr/bin/env python3
"""Build README.md and vehicles.csv from data/vehicles.psv.

Usage: python3 gta6-registry/tools/build_registry.py
"""
import csv
from collections import Counter, OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "data" / "vehicles.psv"
CSV_OUT = ROOT / "vehicles.csv"
MD_OUT = ROOT / "README.md"
INTRO = ROOT / "tools" / "intro.md"

FIELDS = ["group", "class", "year", "brand", "model", "new_in_vi", "sightings",
          "status", "real_world_inspiration", "confidence"]

STATUS_LABEL = {
    "confirmed-promo": "Confirmed (Rockstar material)",
    "confirmed-game": "Confirmed (in game)",
    "speculative": "Speculative (leak only)",
}
SIGHT_LABEL = {
    "T1": "Trailer 1", "T2": "Trailer 2", "SS": "Screenshots",
    "PO": "Pre-order bonus", "UE": "Ultimate Edition", "WCC": "West Coast Customs build",
    "LK": "2022 leak",
}
GROUP_TITLE = {
    "Cars": "Cars", "Bikes": "Bikes", "Watercraft": "Watercraft", "Aircraft": "Aircraft",
    "Service": "Service vehicles", "Other": "Other vehicles",
    "Leaked": "Speculative: seen in the 2022 leak, not in the launch game",
}


def load():
    rows = []
    for line in SRC.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("|")
        if len(parts) != len(FIELDS):
            raise SystemExit(f"Bad line ({len(parts)} fields): {line}")
        rows.append(dict(zip(FIELDS, (p.strip() for p in parts))))
    return rows


def display_name(r):
    year = f"'{r['year'][2:]} " if r["year"] else ""
    brand = f"{r['brand']} " if r["brand"] else ""
    return f"{year}{brand}{r['model']}"


def write_csv(rows):
    with CSV_OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["display_name"] + FIELDS)
        w.writeheader()
        for r in rows:
            w.writerow({"display_name": display_name(r), **r})


def write_md(rows):
    out = [INTRO.read_text(encoding="utf-8").rstrip(), ""]
    status = Counter(r["status"] for r in rows)
    groups = Counter(r["group"] for r in rows)
    out += ["## At a glance", "",
            f"- **{len(rows)}** vehicles in total",
            f"- **{status['confirmed-promo']}** confirmed in Rockstar material (trailers, screenshots, editions, WCC builds)",
            f"- **{status['confirmed-game']}** confirmed only by the launch game's vehicle database",
            f"- **{status['speculative']}** speculative (2022 leak only)",
            f"- **{sum(1 for r in rows if r['new_in_vi'] == 'Y' and r['status'] != 'speculative')}** nameplates new to the series",
            f"- **{sum(1 for r in rows if r['confidence'] == 'unidentified')}** with no agreed real-world inspiration yet",
            "", "| Group | Vehicles |", "|---|---|"]
    out += [f"| {GROUP_TITLE[g]} | {n} |" for g, n in groups.items()]
    out.append("")

    tree = OrderedDict()
    for r in rows:
        tree.setdefault(r["group"], OrderedDict()).setdefault(r["class"], []).append(r)
    for g, classes in tree.items():
        out += [f"## {GROUP_TITLE[g]}", ""]
        for c, items in classes.items():
            out += [f"### {c} ({len(items)})", "",
                    "| Vehicle | Brand | Model | New in VI | Status | Seen in | Real-world inspiration | Match |",
                    "|---|---|---|---|---|---|---|---|"]
            for r in items:
                seen = ", ".join(SIGHT_LABEL[s] for s in r["sightings"].split(",") if s) or "Game only"
                insp = r["real_world_inspiration"] or "Not yet identified"
                out.append(f"| {display_name(r)} | {r['brand'] or '—'} | {r['model']} | "
                           f"{'Yes' if r['new_in_vi'] == 'Y' else 'No'} | {STATUS_LABEL[r['status']]} | "
                           f"{seen} | {insp} | {r['confidence']} |")
            out.append("")
    MD_OUT.write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    data = load()
    write_csv(data)
    write_md(data)
    print(f"Wrote {len(data)} vehicles to {CSV_OUT.name} and {MD_OUT.name}")
