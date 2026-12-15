#!/usr/bin/env python3
"""Render GitHub stats, language and activity charts as SVG (stdlib only).

Usage:
  GITHUB_TOKEN=... python3 scripts/stats.py <out_dir> --user <login>
  python3 scripts/stats.py <out_dir> --demo      # sample data, for previewing
Run daily by .github/workflows/profile.yml, which pushes the files to the
`output` branch.
"""
import datetime as dt
import json
import os
import random
import sys
import urllib.request

from theme import (BG, PANEL, BORDER, FG, FG2, MUTED, BLUE, PURPLE, CYAN, GREEN,
                   ORANGE, RED, YELLOW, SANS, MONO, esc, text_width, svg, frame, heading)

W = 1000
# Languages that would drown out the real code (notebooks, generated markup).
SKIP_LANGS = {"Jupyter Notebook", "HTML", "TeX", "Makefile", "Dockerfile", "Shell"}
LANG_COLORS = [BLUE, PURPLE, CYAN, GREEN, ORANGE, YELLOW, MUTED]

QUERY = """
query($login: String!) {
  user(login: $login) {
    followers { totalCount }
    repositories(ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC, first: 100) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 12, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name } }
        }
      }
    }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""


def fetch(login, token):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json",
                 "User-Agent": "profile-stats"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if "errors" in data:
        raise SystemExit(f"GraphQL error: {data['errors']}")
    u = data["data"]["user"]
    langs = {}
    for repo in u["repositories"]["nodes"]:
        for e in repo["languages"]["edges"]:
            langs[e["node"]["name"]] = langs.get(e["node"]["name"], 0) + e["size"]
    cc = u["contributionsCollection"]
    days = [(d["date"], d["contributionCount"])
            for w in cc["contributionCalendar"]["weeks"] for d in w["contributionDays"]]
    return {
        "repos": u["repositories"]["totalCount"],
        "stars": sum(r["stargazerCount"] for r in u["repositories"]["nodes"]),
        "followers": u["followers"]["totalCount"],
        "commits": cc["totalCommitContributions"],
        "prs": cc["totalPullRequestContributions"],
        "issues": cc["totalIssueContributions"],
        "total": cc["contributionCalendar"]["totalContributions"],
        "langs": langs,
        "days": days,
    }


def demo():
    rnd = random.Random(7)
    start = dt.date.today() - dt.timedelta(days=364)
    days = [((start + dt.timedelta(days=i)).isoformat(),
             0 if rnd.random() < .3 else rnd.randint(1, 14)) for i in range(365)]
    return {"repos": 30, "stars": 12, "followers": 20, "commits": 1450, "prs": 60, "issues": 12,
            "total": sum(c for _, c in days), "days": days,
            "langs": {"Rust": 900000, "Python": 260000, "TypeScript": 220000, "Java": 120000,
                      "QML": 90000, "C++": 20000, "JavaScript": 15000}}


def streaks(days):
    longest = cur = 0
    for _, c in days:
        cur = cur + 1 if c else 0
        longest = max(longest, cur)
    current = 0
    rev = list(reversed(days))
    if rev and rev[0][1] == 0:  # today may still be empty
        rev = rev[1:]
    for _, c in rev:
        if not c:
            break
        current += 1
    return current, longest


def fmt(n):
    return f"{n / 1000:.1f}k" if n >= 10000 else f"{n:,}"


# ------------------------------------------------------------ overview
def overview(s):
    current, longest = streaks(s["days"])
    items = [("過去一年貢獻", fmt(s["total"]), BLUE), ("Commits", fmt(s["commits"]), PURPLE),
             ("Pull requests", fmt(s["prs"]), CYAN), ("公開專案", fmt(s["repos"]), GREEN),
             ("目前連續", f"{current} 天", ORANGE), ("最長連續", f"{longest} 天", YELLOW)]
    h = 196
    b = [frame(W, h), heading(36, 46, "數據")]
    cw = (W - 72 - 5 * 12) / 6
    for i, (label, value, color) in enumerate(items):
        x = 36 + i * (cw + 12)
        d = .1 + i * .07
        b.append(f'<g class="rise" style="animation-delay:{d:.2f}s">'
                 f'<rect x="{x:.1f}" y="72" width="{cw:.1f}" height="96" rx="12" fill="{PANEL}" stroke="{BORDER}"/>'
                 f'<rect x="{x + 16:.1f}" y="88" width="22" height="4" rx="2" fill="{color}"/>'
                 f'<text x="{x + 16:.1f}" y="134" font-family="{MONO}" font-size="28" font-weight="700" fill="{FG}">{esc(value)}</text>'
                 f'<text x="{x + 16:.1f}" y="155" font-family="{SANS}" font-size="13" fill="{MUTED}">{esc(label)}</text></g>')
    return svg(W, h, "GitHub 數據", "".join(b))


# ------------------------------------------------------------ languages
def languages(s):
    langs = sorted(((k, v) for k, v in s["langs"].items() if k not in SKIP_LANGS),
                   key=lambda kv: -kv[1])
    top, rest = langs[:6], sum(v for _, v in langs[6:])
    if rest:
        top.append(("其他", rest))
    total = sum(v for _, v in top) or 1
    h = 190
    b = [frame(W, h), heading(36, 46, "語言比例")]
    x, bw = 36, W - 72
    b.append(f'<clipPath id="bar"><rect x="36" y="72" width="{bw}" height="16" rx="8"/></clipPath>'
             f'<g clip-path="url(#bar)"><rect x="36" y="72" width="{bw}" height="16" fill="{PANEL}"/>')
    for i, (name, v) in enumerate(top):
        w = bw * v / total
        b.append(f'<rect class="grow" style="animation-delay:{.1 + i * .08:.2f}s" x="{x:.2f}" y="72" '
                 f'width="{w + .6:.2f}" height="16" fill="{LANG_COLORS[i]}"/>')
        x += w
    b.append('</g>')
    # legend: up to 4 per row
    for i, (name, v) in enumerate(top):
        col, row = i % 4, i // 4
        lx, ly = 40 + col * 232, 124 + row * 34
        pct = 100 * v / total
        b.append(f'<g class="rise" style="animation-delay:{.3 + i * .06:.2f}s">'
                 f'<circle cx="{lx + 6}" cy="{ly - 5}" r="6" fill="{LANG_COLORS[i]}"/>'
                 f'<text x="{lx + 20}" y="{ly}" font-family="{SANS}" font-size="15" fill="{FG}">{esc(name)}</text>'
                 f'<text x="{lx + 30 + text_width(name, 15):.0f}" y="{ly}" font-family="{MONO}" font-size="13" '
                 f'fill="{MUTED}">{pct:.1f}%</text></g>')
    return svg(W, h, "語言比例", "".join(b))


# ------------------------------------------------------------ activity
def activity(s):
    days = s["days"][-182:]  # about six months
    weeks = [days[i:i + 7] for i in range(0, len(days), 7)]
    vals = [sum(c for _, c in w) for w in weeks]
    h = 260
    b = [frame(W, h), heading(36, 46, "最近半年每週貢獻")]
    left, right, top, bottom = 64, W - 36, 78, h - 46
    ph, pw = bottom - top, right - left
    peak = max(vals + [1])
    step = max(1, -(-peak // 4))
    peak = step * 4
    for k in range(5):
        y = bottom - ph * k / 4
        b.append(f'<line x1="{left}" y1="{y:.1f}" x2="{right}" y2="{y:.1f}" stroke="{BORDER}" '
                 f'stroke-dasharray="{"0" if k == 0 else "3 5"}"/>'
                 f'<text x="{left - 10}" y="{y + 4:.1f}" text-anchor="end" font-family="{MONO}" '
                 f'font-size="11" fill="{MUTED}">{step * k}</text>')
    n = len(vals)
    slot = pw / max(n, 1)
    bwid = max(3, slot * .62)
    b.append('<defs><linearGradient id="bg" x1="0" y1="1" x2="0" y2="0">'
             f'<stop offset="0" stop-color="{BLUE}"/><stop offset="1" stop-color="{PURPLE}"/></linearGradient></defs>')
    for i, v in enumerate(vals):
        bh = ph * v / peak
        x = left + i * slot + (slot - bwid) / 2
        if bh > 0:
            b.append(f'<rect class="growy" style="animation-delay:{i * .015:.3f}s" x="{x:.1f}" y="{bottom - bh:.1f}" '
                     f'width="{bwid:.1f}" height="{bh:.1f}" rx="{min(3, bwid / 2):.1f}" fill="url(#bg)"/>')
    # month labels at the first week of each month
    seen = set()
    for i, w in enumerate(weeks):
        d = dt.date.fromisoformat(w[0][0])
        if d.month not in seen and d.day <= 7:
            seen.add(d.month)
            x = left + i * slot + slot / 2
            b.append(f'<text x="{x:.1f}" y="{bottom + 22}" text-anchor="middle" font-family="{SANS}" '
                     f'font-size="12" fill="{MUTED}">{d.month} 月</text>')
    return svg(W, h, "最近半年每週貢獻", "".join(b))


def main():
    args = sys.argv[1:]
    out = args[0] if args and not args[0].startswith("--") else "dist"
    os.makedirs(out, exist_ok=True)
    if "--demo" in args:
        s = demo()
    else:
        login = args[args.index("--user") + 1] if "--user" in args else os.environ["GITHUB_REPOSITORY_OWNER"]
        s = fetch(login, os.environ["GITHUB_TOKEN"])
    for name, fn in (("overview.svg", overview), ("languages.svg", languages), ("activity.svg", activity)):
        with open(os.path.join(out, name), "w", encoding="utf-8") as f:
            f.write(fn(s))
    print("wrote overview, languages, activity to", out)


if __name__ == "__main__":
    main()
