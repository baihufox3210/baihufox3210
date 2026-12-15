#!/usr/bin/env python3
"""Build the static profile cards in assets/ (stdlib only).

Usage: python3 scripts/cards.py [out_dir]   (default: assets)
Edit the data below and run it again to change the cards.
"""
import os
import sys

from theme import (BG, PANEL, BORDER, FG, FG2, MUTED, BLUE, PURPLE, CYAN, GREEN,
                   ORANGE, RED, YELLOW, SANS, MONO, esc, text_width, svg, frame, heading)

W = 1000

# ---------------------------------------------------------------- hero
def hero():
    h = 270
    b = [frame(W, h, 16),
         '<defs><radialGradient id="g1" cx="50%" cy="50%" r="50%">'
         f'<stop offset="0" stop-color="{BLUE}" stop-opacity=".55"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient>'
         '<radialGradient id="g2" cx="50%" cy="50%" r="50%">'
         f'<stop offset="0" stop-color="{PURPLE}" stop-opacity=".5"/><stop offset="1" stop-color="{PURPLE}" stop-opacity="0"/></radialGradient>'
         '<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse">'
         f'<circle cx="2" cy="2" r="1" fill="{BORDER}"/></pattern>'
         f'<clipPath id="hc"><rect x="1" y="1" width="{W - 2}" height="{h - 2}" rx="15"/></clipPath></defs>',
         '<g clip-path="url(#hc)">'
         f'<rect width="{W}" height="{h}" fill="url(#dots)" opacity=".7"/>'
         '<circle class="glow" cx="120" cy="40" r="230" fill="url(#g1)"/>'
         '<circle class="glow" style="animation-delay:-2.5s" cx="560" cy="300" r="210" fill="url(#g2)"/>'
         '</g>']
    # left: name block
    b.append(f'<g class="rise"><text x="56" y="82" font-family="{MONO}" font-size="15" fill="{CYAN}">'
             f'~/baihufox3210 <tspan fill="{MUTED}">on</tspan> <tspan fill="{PURPLE}">main</tspan></text></g>')
    b.append(f'<g class="rise" style="animation-delay:.1s"><text x="54" y="148" font-family="{SANS}" '
             f'font-size="58" font-weight="800" fill="{FG}">白狐 <tspan fill="{BLUE}">baihu</tspan></text></g>')
    b.append(f'<g class="rise" style="animation-delay:.2s"><text x="56" y="190" font-family="{SANS}" '
             f'font-size="18" fill="{FG2}">在 Linux 上用 Rust 打造自己每天會用的工具</text></g>')
    tags = ["Rust", "Linux", "fcitx5", "LLM", "Discord", "FRC"]
    x = 56
    for i, t in enumerate(tags):
        w = text_width(t, 13, True) + 22
        b.append(f'<g class="rise" style="animation-delay:{.3 + i * .06:.2f}s">'
                 f'<rect x="{x}" y="212" width="{w:.0f}" height="26" rx="13" fill="{PANEL}" stroke="{BORDER}"/>'
                 f'<text x="{x + w / 2:.1f}" y="229.5" text-anchor="middle" font-family="{MONO}" '
                 f'font-size="13" fill="{FG2}">{esc(t)}</text></g>')
        x += w + 8
    # right: terminal window
    tx, ty, tw, th = 590, 34, 370, 202
    b.append(f'<g class="fade" style="animation-delay:.2s">'
             f'<rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="12" fill="{PANEL}" stroke="{BORDER}"/>'
             f'<rect x="{tx}" y="{ty}" width="{tw}" height="30" rx="12" fill="#1f2335"/>'
             f'<rect x="{tx}" y="{ty + 18}" width="{tw}" height="12" fill="#1f2335"/>'
             f'<circle cx="{tx + 20}" cy="{ty + 15}" r="5" fill="{RED}"/>'
             f'<circle cx="{tx + 37}" cy="{ty + 15}" r="5" fill="{YELLOW}"/>'
             f'<circle cx="{tx + 54}" cy="{ty + 15}" r="5" fill="{GREEN}"/>'
             f'<text x="{tx + tw / 2}" y="{ty + 19.5}" text-anchor="middle" font-family="{MONO}" '
             f'font-size="11" fill="{MUTED}">zsh</text></g>')
    lines = [
        [("$ ", GREEN), ("whoami", FG)],
        [("baihu", BLUE), (" · 白狐", FG2)],
        [("$ ", GREEN), ("ls ~/projects", FG)],
        [("chengyi-ime  ", PURPLE), ("Veilgate  ", CYAN), ("AstraCore", ORANGE)],
        [("vitals-monitor  ", GREEN), ("Mistbox  ", YELLOW), ("echo", RED)],
        [("$ ", GREEN), ("cargo build --release", FG)],
        [("   Finished ", GREEN), ("release [optimized]", FG2)],
    ]
    y = ty + 56
    for i, parts in enumerate(lines):
        spans = "".join(f'<tspan fill="{c}">{esc(s)}</tspan>' for s, c in parts)
        b.append(f'<g class="fade" style="animation-delay:{.5 + i * .35:.2f}s"><text x="{tx + 18}" y="{y}" '
                 f'font-family="{MONO}" font-size="13" xml:space="preserve">{spans}</text></g>')
        y += 21
    b.append(f'<g class="fade" style="animation-delay:{.5 + len(lines) * .35:.2f}s">'
             f'<text x="{tx + 18}" y="{y}" font-family="{MONO}" font-size="13" fill="{GREEN}">$</text>'
             f'<rect class="blink" x="{tx + 32}" y="{y - 11}" width="8" height="14" fill="{FG}"/></g>')
    return svg(W, h, "白狐 baihu：在 Linux 上用 Rust 打造自己每天會用的工具", "".join(b))


# ---------------------------------------------------------------- about
ABOUT = [
    ("主力語言", "Rust，也寫 Python、TypeScript、Java、C++"),
    ("平台", "Arch Linux · Wayland · fcitx5"),
    ("在做的事", "輸入法 · Linux 硬體控制 · AI 閘道 · 自架服務"),
    ("也會碰", "Discord 機器人 · FRC 機器人程式 · ESP32"),
    ("最近", "讓澄意注音的選字更準"),
]


def about():
    rows = len(ABOUT)
    h = 78 + rows * 34 + 30
    b = [frame(W, h), heading(36, 46, "關於我")]
    y = 92
    for i, (k, v) in enumerate(ABOUT):
        d = .15 + i * .08
        b.append(f'<g class="rise" style="animation-delay:{d:.2f}s">'
                 f'<text x="40" y="{y}" font-family="{MONO}" font-size="15" fill="{BLUE}">{esc(k)}</text>'
                 f'<text x="170" y="{y}" font-family="{SANS}" font-size="15" fill="{FG}">{esc(v)}</text></g>')
        y += 34
    # neofetch-style colour blocks
    cols = [RED, ORANGE, YELLOW, GREEN, CYAN, BLUE, PURPLE]
    for i, c in enumerate(cols):
        b.append(f'<rect class="rise" style="animation-delay:{.6 + i * .05:.2f}s" x="{40 + i * 30}" '
                 f'y="{y - 12}" width="24" height="12" rx="3" fill="{c}"/>')
    return svg(W, h, "關於我", "".join(b))


# ---------------------------------------------------------------- stack
STACK = [
    ("語言", BLUE, ["Rust", "Python", "TypeScript", "Java", "C++", "QML"]),
    ("框架", PURPLE, ["Axum", "Tokio", "Dioxus", "React", "Vite", "Qt 6", "WPILib", "discord.py"]),
    ("資料與 AI", CYAN, ["SQLite", "llama.cpp", "ONNX Runtime", "OpenAI API"]),
    ("工具與平台", GREEN, ["Docker", "GitHub Actions", "Arch Linux", "Wayland", "fcitx5", "ESP32"]),
]


def stack():
    rh = 46
    h = 78 + len(STACK) * rh + 16
    b = [frame(W, h), heading(36, 46, "技術")]
    y = 80
    for gi, (label, color, items) in enumerate(STACK):
        b.append(f'<g class="rise" style="animation-delay:{.1 + gi * .1:.2f}s">'
                 f'<text x="40" y="{y + 20}" font-family="{SANS}" font-size="14" fill="{MUTED}">{esc(label)}</text></g>')
        x = 160
        for i, t in enumerate(items):
            w = text_width(t, 14, True) + 30
            d = .15 + gi * .1 + i * .04
            b.append(f'<g class="rise" style="animation-delay:{d:.2f}s">'
                     f'<rect x="{x}" y="{y}" width="{w:.0f}" height="30" rx="8" fill="{PANEL}" stroke="{BORDER}"/>'
                     f'<circle cx="{x + 13}" cy="{y + 15}" r="4" fill="{color}"/>'
                     f'<text x="{x + 23}" y="{y + 20}" font-family="{MONO}" font-size="14" fill="{FG}">{esc(t)}</text></g>')
            x += w + 8
        y += rh
    return svg(W, h, "技術", "".join(b))


# ---------------------------------------------------------------- project cards
PROJECTS = [
    ("chengyi-ime", "澄意注音", PURPLE,
     ["fcitx5 中英混打注音輸入法，不用切換模式。", "本地小型語言模型修正選字、預測下一句，", "輸入資料不離開電腦。"],
     ["Rust", "llama.cpp", "Qt 6"]),
    ("Veilgate", "Veilgate", CYAN,
     ["重視隱私的 LLM 閘道：個資送雲端前遮罩、", "回來再還原，簡單請求留在本地模型，", "相容 OpenAI API。團隊專案。"],
     ["Rust", "Dioxus", "SQLite"]),
    ("AstraCore", "AstraCore", ORANGE,
     ["Linux 上的 ASUS 硬體 I/O 框架，", "管理風扇、效能模式與燈光；", "搭配 Crux Controller 桌面前端。"],
     ["Rust", "QML", "systemd"]),
    ("vitals-monitor", "Vitals Monitor", GREEN,
     ["Wayland 遊戲效能浮層，", "即時顯示 FPS、幀時間與硬體狀態，", "可在 DMS 面板調整。"],
     ["Rust", "GTK 3", "QML"]),
    ("Mistbox", "Mistbox", YELLOW,
     ["自架私人雲端硬碟，IDE 風格預覽、", "真正編譯的 LaTeX 與本地語意搜尋。"],
     ["Rust", "React", "Docker"]),
    ("echo", "Echo", RED,
     ["Discord AI 角色對話 Bot，有長期記憶、", "多步驟搜尋代理與提示詞注入防禦。"],
     ["Python", "SQLite", "SearXNG"]),
]


def project(name, title, color, lines, tags):
    w, h = 490, 196
    b = [frame(w, h),
         f'<rect x="1" y="1" width="{w - 2}" height="4" rx="2" fill="{color}" class="grow"/>',
         f'<g class="rise"><text x="26" y="50" font-family="{SANS}" font-size="21" font-weight="700" fill="{FG}">{esc(title)}</text>',
         f'<text x="{w - 26}" y="50" text-anchor="end" font-family="{MONO}" font-size="12" fill="{MUTED}">{esc(name)}</text></g>']
    y = 84
    for i, ln in enumerate(lines):
        b.append(f'<g class="rise" style="animation-delay:{.1 + i * .06:.2f}s"><text x="26" y="{y}" '
                 f'font-family="{SANS}" font-size="14.5" fill="{FG2}">{esc(ln)}</text></g>')
        y += 24
    x = 26
    for i, t in enumerate(tags):
        tw = text_width(t, 12, True) + 22
        b.append(f'<g class="rise" style="animation-delay:{.3 + i * .05:.2f}s">'
                 f'<rect x="{x}" y="{h - 42}" width="{tw:.0f}" height="24" rx="12" fill="{PANEL}" stroke="{BORDER}"/>'
                 f'<text x="{x + tw / 2:.1f}" y="{h - 25.5}" text-anchor="middle" font-family="{MONO}" '
                 f'font-size="12" fill="{color}">{esc(t)}</text></g>')
        x += tw + 6
    return svg(w, h, title, "".join(b))


def divider(label):
    h = 64
    b = [f'<line x1="0" y1="{h / 2}" x2="{W}" y2="{h / 2}" stroke="{BORDER}" stroke-width="1.5" '
         f'stroke-dasharray="{W}" stroke-dashoffset="{W}" class="draw"/>']
    tw = text_width(label, 18) + 48
    b.append(f'<g class="rise"><rect x="{(W - tw) / 2:.1f}" y="{h / 2 - 18}" width="{tw:.0f}" height="36" rx="18" '
             f'fill="{BG}" stroke="{BORDER}"/><text x="{W / 2}" y="{h / 2 + 6}" text-anchor="middle" '
             f'font-family="{SANS}" font-size="18" font-weight="700" fill="{FG}">{esc(label)}</text></g>')
    return svg(W, h, label, "".join(b))


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "assets"
    os.makedirs(out, exist_ok=True)
    files = {"hero.svg": hero(), "about.svg": about(), "stack.svg": stack(),
             "divider-projects.svg": divider("精選專案"), "divider-stats.svg": divider("GitHub 活動")}
    for p in PROJECTS:
        files[f"project-{p[0].lower()}.svg"] = project(*p)
    for fn, data in files.items():
        with open(os.path.join(out, fn), "w", encoding="utf-8") as f:
            f.write(data)
    print("wrote", len(files), "files to", out)


if __name__ == "__main__":
    main()
