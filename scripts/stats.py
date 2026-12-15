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

from theme import (BG, PANEL, BORDER, FG, FG2, MUTED, ACCENT, PALETTE, BLUE, VIOLET, SANS, MONO,
                   esc, text_width, svg, frame, heading)

W = 1000
# Languages that would drown out the real code (notebooks, generated markup).
SKIP_LANGS = {"Jupyter Notebook", "HTML", "TeX", "Makefile", "Dockerfile", "Shell"}
LANG_COLORS = PALETTE[:6] + [MUTED]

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
    items = [("過去一年貢獻", fmt(s["total"])), ("Commits", fmt(s["commits"])),
             ("Pull requests", fmt(s["prs"])), ("公開專案", fmt(s["repos"])),
             ("目前連續", f"{current} 天"), ("最長連續", f"{longest} 天")]
    pad, top = 48, 112
    h = top + 92 + 28
    b = [frame(W, h), heading(pad, 72, "數據", "Numbers")]
    cw = (W - 2 * pad) / len(items)
    b.append(f'<line x1="{pad}" y1="{top}" x2="{W - pad}" y2="{top}" stroke="{BORDER}"/>')
    for i, (label, value) in enumerate(items):
        x = pad + i * cw
        if i:
            b.append(f'<line x1="{x:.1f}" y1="{top + 22}" x2="{x:.1f}" y2="{top + 74}" stroke="{BORDER}"/>')
        tx = x + (0 if i == 0 else 22)
        b.append(f'<rect class="grow" x="{tx:.1f}" y="{top + 18}" width="16" height="2" rx="1" fill="{PALETTE[i]}"/>')
        b.append(f'<g class="rise" style="animation-delay:{.1 + i * .06:.2f}s">'
                 f'<text x="{tx:.1f}" y="{top + 52}" font-family="{SANS}" font-size="28" font-weight="300" '
                 f'fill="{FG}">{esc(value)}</text>'
                 f'<text x="{tx:.1f}" y="{top + 76}" font-family="{SANS}" font-size="12.5" fill="{MUTED}">{esc(label)}</text></g>')
    b.append(f'<line x1="{pad}" y1="{top + 92}" x2="{W - pad}" y2="{top + 92}" stroke="{BORDER}"/>')
    return svg(W, h, "GitHub 數據", "".join(b))


# ------------------------------------------------------------ languages
def languages(s):
    langs = sorted(((k, v) for k, v in s["langs"].items() if k not in SKIP_LANGS),
                   key=lambda kv: -kv[1])
    top, rest = langs[:6], sum(v for _, v in langs[6:])
    if rest:
        top.append(("其他", rest))
    total = sum(v for _, v in top) or 1
    pad = 48
    h = 112 + 8 + 30 + ((len(top) + 3) // 4) * 34 + 20
    b = [frame(W, h), heading(pad, 72, "語言比例", "Languages")]
    x, bw, by = pad, W - 2 * pad, 112
    b.append(f'<clipPath id="bar"><rect x="{pad}" y="{by}" width="{bw}" height="8" rx="4"/></clipPath>'
             f'<g clip-path="url(#bar)"><rect x="{pad}" y="{by}" width="{bw}" height="8" fill="{PANEL}"/>')
    for i, (name, v) in enumerate(top):
        w = bw * v / total
        b.append(f'<rect class="grow" style="animation-delay:{.1 + i * .08:.2f}s" x="{x:.2f}" y="{by}" '
                 f'width="{max(w - 2, .5):.2f}" height="8" fill="{LANG_COLORS[i]}"/>')
        x += w
    b.append('</g>')
    for i, (name, v) in enumerate(top):
        col, row = i % 4, i // 4
        lx, ly = pad + col * ((W - 2 * pad) / 4), by + 50 + row * 34
        pct = 100 * v / total
        b.append(f'<g class="rise" style="animation-delay:{.3 + i * .06:.2f}s">'
                 f'<rect x="{lx:.1f}" y="{ly - 10}" width="10" height="10" rx="2" fill="{LANG_COLORS[i]}"/>'
                 f'<text x="{lx + 20:.1f}" y="{ly}" font-family="{SANS}" font-size="14" fill="{FG}">{esc(name)}</text>'
                 f'<text x="{lx + 30 + text_width(name, 14):.0f}" y="{ly}" font-family="{MONO}" font-size="12" '
                 f'fill="{MUTED}">{pct:.1f}%</text></g>')
    return svg(W, h, "語言比例", "".join(b))


# ------------------------------------------------------------ activity
def activity(s):
    days = s["days"][-182:]  # about six months
    weeks = [days[i:i + 7] for i in range(0, len(days), 7)]
    vals = [sum(c for _, c in w) for w in weeks]
    h = 300
    b = [frame(W, h), heading(48, 72, "最近半年每週貢獻", "Weekly contributions")]
    left, right, top, bottom = 82, W - 48, 106, h - 48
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
    bwid = max(3, slot * .5)
    b.append('<defs><linearGradient id="bars" x1="0" y1="1" x2="0" y2="0">'
             f'<stop offset="0" stop-color="{BLUE}"/><stop offset="1" stop-color="{VIOLET}"/></linearGradient></defs>')
    for i, v in enumerate(vals):
        bh = ph * v / peak
        x = left + i * slot + (slot - bwid) / 2
        if bh > 0:
            b.append(f'<rect class="growy" style="animation-delay:{i * .015:.3f}s" x="{x:.1f}" y="{bottom - bh:.1f}" '
                     f'width="{bwid:.1f}" height="{bh:.1f}" rx="{min(3, bwid / 2):.1f}" fill="url(#bars)" fill-opacity="{.55 + .45 * v / peak:.2f}"/>')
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
