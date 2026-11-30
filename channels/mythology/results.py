#!/usr/bin/env python3
"""The R&D results log (30 Nov 2026, rnd/README.md): every number we ever get about a posted reel, in one CSV outside
the public repo (myth_out/rnd/results.csv), joined with what each render used (myth_out/rnd/features/*.json).

  python -I -X utf8 channels/mythology/results.py add panchagni --platform yt --age 24h --views 5400 \
         --stayed 71.2 --likes 300 --comments 12 --shares 40 --source "Studio screenshot 1 Dec 21:30"
  python -I -X utf8 channels/mythology/results.py table            # every reel: latest numbers + features
  python -I -X utf8 channels/mythology/results.py due              # which reels need a reading now (24 h / 72 h / 7 d)
  python -I -X utf8 channels/mythology/results.py compare <experiment.yaml>   # paired A/B result + decision

Read numbers at fixed ages (24h, 72h, 7d) so reels compare fairly. "stayed" is YouTube Studio's "stayed to watch"
(%, the opposite of swiped away; Studio only, not in the API); "skip" is Instagram's 3-second skip rate (%).
Judge a reel against the rolling median of the previous 10 reels, not the last one (regression to the mean).
"""
import argparse
import csv
import datetime as dt
import glob
import json
import os
import random
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE]
from channel import OUT_ROOT  # noqa: E402

RND = os.path.join(OUT_ROOT, "rnd")
CSV = os.path.join(RND, "results.csv")
FIELDS = ["video", "lang", "platform", "age", "read_at", "views", "engaged_views", "stayed_pct", "avg_view_pct",
          "avg_view_s", "skip_pct", "likes", "comments", "shares", "saves", "subs", "follows", "impressions",
          "source", "notes"]
AGES = {"6h": 0.25, "24h": 1, "72h": 3, "7d": 7, "28d": 28}


def rows():
    if not os.path.exists(CSV):
        return []
    with open(CSV, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def add(a):
    os.makedirs(RND, exist_ok=True)
    new = not os.path.exists(CSV)
    r = {k: "" for k in FIELDS}
    r.update(video=a.video, lang=a.lang, platform=a.platform, age=a.age,
             read_at=a.read_at or dt.datetime.now().strftime("%Y-%m-%d %H:%M"), views=a.views or "",
             engaged_views=a.engaged or "", stayed_pct=a.stayed or "", avg_view_pct=a.avp or "",
             avg_view_s=a.avd or "", skip_pct=a.skip or "", likes=a.likes or "", comments=a.comments or "",
             shares=a.shares or "", saves=a.saves or "", subs=a.subs or "", follows=a.follows or "",
             impressions=a.impressions or "", source=a.source or "", notes=a.notes or "")
    with open(CSV, "a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, FIELDS)
        if new:
            w.writeheader()
        w.writerow(r)
    print(f"added {a.video} {a.lang} {a.platform} {a.age} -> {CSV}")


def features():
    out = {}
    for p in glob.glob(os.path.join(RND, "features", "*.json")):
        d = json.load(open(p, encoding="utf-8"))
        out[(d["video"], d["lang"])] = d
    return out


def _num(x):
    try:
        return float(str(x).replace(",", "").replace("K", "e3").replace("k", "e3").replace("M", "e6"))
    except ValueError:
        return None


def table(a):
    rs = rows()
    feats = features()
    latest = {}
    for r in rs:
        if a.platform and r["platform"] != a.platform:
            continue
        key = (r["video"], r["lang"], r["platform"], r["age"])
        latest[key] = r
    keys = sorted(latest, key=lambda k: latest[k]["read_at"])
    hist = []
    print(f"{'video':22} {'lang':4} {'pl':3} {'age':4} {'views':>8} {'vs med10':>8} {'stayed':>6} {'skip':>5} "
          f"{'likes':>6} {'cmts':>5}  features")
    for k in keys:
        r = latest[k]
        v = _num(r["views"])
        same = [x for x in hist if x[0] == (k[2], k[3])][-10:]
        med = statistics.median([x[1] for x in same]) if len(same) >= 3 else None
        rel = f"{v / med:.2f}x" if (v and med) else ""
        if v is not None:
            hist.append(((k[2], k[3]), v))
        f = feats.get((k[0], k[1]), {})
        fs = (f"{f['length_s']}s cam{f.get('camera_grammar', '')} "
              f"{'+'.join(n for n, on in f.get('fx', {}).items() if on) or 'legacy'}") if f else "(no features file)"
        print(f"{k[0]:22} {k[1]:4} {k[2]:3} {k[3]:4} {r['views']:>8} {rel:>8} {r['stayed_pct']:>6} {r['skip_pct']:>5} "
              f"{r['likes']:>6} {r['comments']:>5}  {fs}")
    if not keys:
        print("(no results yet: add Studio / Instagram numbers with `results.py add`)")


def due(a):
    """Reels whose 24h / 72h / 7d reading is due, from the posting calendar."""
    cal = json.load(open(os.path.join(OUT_ROOT, "posting_calendar.json"), encoding="utf-8"))
    have = {(r["video"], r["platform"], r["age"]) for r in rows()}
    today = dt.date.today()
    for track, days in cal.items():
        for day, video in sorted(days.items()):
            age_days = (today - dt.date.fromisoformat(day)).days
            for age in ("24h", "72h", "7d"):
                if age_days >= AGES[age] and all((video, p, age) not in have for p in ("yt", "ig")):
                    print(f"{video} ({track}, posted {day}): {age} reading missing")


def _load_yaml(path):
    """The experiment files are simple 'key: value' YAML; parse the few fields we need without a YAML package."""
    d = {}
    for line in open(path, encoding="utf-8"):
        line = line.split("#")[0].rstrip()
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            d[k.strip()] = v.strip().strip('"')
    return d


def compare(a):
    """Paired comparison for an experiment: pairs = rows whose notes say 'exp=<id> pair=<n> variant=<A|B>'. Prints
    the chance that B beats A on the primary metric (Bayesian bootstrap over pairs) and the decision rule."""
    e = _load_yaml(a.experiment)
    eid, metric = e.get("id", ""), e.get("primary_metric", "stayed_pct")
    lower_better = metric in ("skip_pct",)
    pairs = {}
    for r in rows():
        tags = dict(t.split("=", 1) for t in r["notes"].split() if "=" in t)
        if tags.get("exp") == eid and r[metric]:
            pairs.setdefault(tags.get("pair"), {})[tags.get("variant")] = float(r[metric])
    diffs = [(p["A"] - p["B"]) if lower_better else (p["B"] - p["A"]) for p in pairs.values() if {"A", "B"} <= set(p)]
    print(f"experiment {eid}: metric {metric}, {len(diffs)} complete pair(s) (planned {e.get('planned_n', '?')})")
    if len(diffs) < 3:
        print("not enough pairs yet")
        return
    rng = random.Random(7)
    wins = 0
    draws = 4000
    for _ in range(draws):
        w = [rng.expovariate(1) for _ in diffs]
        m = sum(wi * d for wi, d in zip(w, diffs)) / sum(w)
        wins += m > 0
    p = wins / draws
    print(f"mean B-A advantage {statistics.mean(diffs):+.2f} (median {statistics.median(diffs):+.2f}); "
          f"P(B better) = {p:.0%}")
    if p >= 0.9:
        verdict = "ship B" + ("" if len(diffs) >= 30 else " (fewer than 30 pairs: repeat before it becomes a rule)")
    elif p <= 0.1:
        verdict = "keep A, reject B"
    else:
        verdict = "inconclusive: keep the simpler version"
    print("decision rule says:", verdict)


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("add")
    s.add_argument("video")
    s.add_argument("--lang", default="hi")
    s.add_argument("--platform", choices=["yt", "ig"], required=True)
    s.add_argument("--age", required=True, help="24h, 72h, 7d (standard) or any other age such as 6h, 48h")
    s.add_argument("--read-at")
    for k in ("views", "engaged", "stayed", "avp", "avd", "skip", "likes", "comments", "shares", "saves", "subs",
              "follows", "impressions", "source", "notes"):
        s.add_argument(f"--{k}")
    t = sub.add_parser("table")
    t.add_argument("--platform")
    sub.add_parser("due")
    c = sub.add_parser("compare")
    c.add_argument("experiment")
    a = ap.parse_args()
    {"add": add, "table": table, "due": due, "compare": compare}[a.cmd](a)


if __name__ == "__main__":
    main()
