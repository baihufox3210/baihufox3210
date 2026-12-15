#!/usr/bin/env python3
"""Build the static profile cards in assets/ (stdlib only).

Usage: python3 scripts/cards.py [out_dir]   (default: assets)
Edit the data below and run it again to change the cards.
"""
import os
import sys

from theme import (BG, PANEL, BORDER, LINE, FG, FG2, MUTED, ACCENT, BLUE, VIOLET, TEAL,
                   AMBER, ROSE, LIME, SKY, PALETTE, SANS, MONO, esc, text_width, svg, frame, heading)

W = 1000
PAD = 48


# ---------------------------------------------------------------- hero
def hero():
    h = 300
    b = [frame(W, h),
         # fine drafting grid on the right half only
         '<defs><pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse">'
         f'<path d="M24 0H0V24" fill="none" stroke="{LINE}" stroke-width="1"/></pattern></defs>',
         f'<rect x="520" y="1" width="{W - 521}" height="{h - 2}" fill="url(#grid)"/>',
         f'<line x1="520" y1="1" x2="520" y2="{h - 1}" stroke="{BORDER}"/>']
    # crop marks in the corners of the left panel
    for cx, cy, dx, dy in ((PAD - 16, 32, 1, 1), (488, 32, -1, 1), (PAD - 16, h - 32, 1, -1), (488, h - 32, -1, -1)):
        b.append(f'<path d="M{cx} {cy + 10 * dy}V{cy}H{cx + 10 * dx}" fill="none" stroke="{MUTED}" '
                 f'stroke-opacity=".6" class="fade"/>')
    b.append(f'<g class="rise"><text x="{PAD}" y="86" font-family="{MONO}" font-size="11" '
             f'letter-spacing="2.4" fill="{MUTED}">GITHUB / BAIHUFOX3210</text></g>')
    b.append(f'<g class="rise" style="animation-delay:.08s"><text x="{PAD - 3}" y="152" font-family="{SANS}" '
             f'font-size="56" font-weight="700" letter-spacing="1" fill="{FG}">白狐</text>'
             f'<text x="{PAD + 128}" y="152" font-family="{SANS}" font-size="56" font-weight="300" '
             f'fill="{FG2}">baihu</text></g>')
    for i, c in enumerate([BLUE, VIOLET, TEAL, AMBER]):
        b.append(f'<rect class="grow" style="animation-delay:{.2 + i * .06:.2f}s" x="{PAD + i * 14}" y="176" '
                 f'width="10" height="2" rx="1" fill="{c}"/>')
    b.append(f'<g class="rise" style="animation-delay:.16s"><text x="{PAD}" y="214" font-family="{SANS}" '
             f'font-size="16" fill="{FG2}">在 Linux 上用 Rust 打造自己每天會用的工具。</text></g>')
    x = PAD
    for i, t in enumerate(["Rust", "Linux", "fcitx5", "LLM", "FRC"]):
        c = PALETTE[i]
        b.append(f'<g class="rise" style="animation-delay:{.24 + i * .05:.2f}s">'
                 f'<circle cx="{x + 3}" cy="246" r="3" fill="{c}"/>'
                 f'<text x="{x + 12}" y="250" font-family="{MONO}" font-size="12" fill="{FG2}">{t}</text></g>')
        x += 12 + text_width(t, 12, True) + 22
    # terminal, inset 40px on every side of the right panel
    tx, ty = 560, 40
    tw, th = W - 40 - tx, h - 80
    b.append(f'<g class="fade" style="animation-delay:.15s">'
             f'<rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="10" fill="{PANEL}" stroke="{BORDER}"/>'
             f'<line x1="{tx}" y1="{ty + 34}" x2="{tx + tw}" y2="{ty + 34}" stroke="{BORDER}"/>')
    for i, c in enumerate([ROSE, AMBER, LIME]):
        b.append(f'<circle cx="{tx + 20 + i * 15}" cy="{ty + 17}" r="4" fill="{c}" fill-opacity=".85"/>')
    b.append(f'<text x="{tx + tw - 18}" y="{ty + 21}" text-anchor="end" font-family="{MONO}" '
             f'font-size="11" fill="{MUTED}">~ zsh</text></g>')
    lines = [
        [("$ ", ACCENT), ("whoami", FG)],
        [("baihu", FG2)],
        [("$ ", ACCENT), ("ls ~/projects", FG)],
        [("chengyi-ime  ", BLUE), ("Veilgate  ", VIOLET), ("AstraCore", TEAL)],
        [("vitals-monitor  ", AMBER), ("Mistbox  ", ROSE), ("echo", LIME)],
        [("$ ", ACCENT), ("cargo build --release", FG)],
        [("Finished ", LIME), ("release [optimized]", FG2)],
    ]
    y = ty + 62
    for i, parts in enumerate(lines):
        spans = "".join(f'<tspan fill="{c}">{esc(s)}</tspan>' for s, c in parts)
        b.append(f'<g class="fade" style="animation-delay:{.45 + i * .3:.2f}s"><text x="{tx + 22}" y="{y}" '
                 f'font-family="{MONO}" font-size="12.5" xml:space="preserve">{spans}</text></g>')
        y += 21
    b.append(f'<g class="fade" style="animation-delay:{.45 + len(lines) * .3:.2f}s">'
             f'<text x="{tx + 22}" y="{y}" font-family="{MONO}" font-size="12.5" fill="{ACCENT}">$</text>'
             f'<rect class="blink" x="{tx + 36}" y="{y - 10}" width="7" height="13" fill="{FG2}"/></g>')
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
    rh = 46
    top = 112
    h = top + len(ABOUT) * rh + 28
    b = [frame(W, h), heading(PAD, 72, "關於我", "About")]
    y = top
    for i, (k, v) in enumerate(ABOUT):
        b.append(f'<g class="rise" style="animation-delay:{.1 + i * .07:.2f}s">'
                 f'<line x1="{PAD}" y1="{y}" x2="{W - PAD}" y2="{y}" stroke="{BORDER}"/>'
                 f'<circle cx="{PAD + 3}" cy="{y + 24}" r="3" fill="{PALETTE[i]}"/>'
                 f'<text x="{PAD + 16}" y="{y + 29}" font-family="{SANS}" font-size="14" fill="{MUTED}">{esc(k)}</text>'
                 f'<text x="220" y="{y + 29}" font-family="{SANS}" font-size="15" fill="{FG}">{esc(v)}</text></g>')
        y += rh
    b.append(f'<line x1="{PAD}" y1="{y}" x2="{W - PAD}" y2="{y}" stroke="{BORDER}"/>')
    return svg(W, h, "關於我", "".join(b))


# ---------------------------------------------------------------- stack
STACK = [
    ("語言", ["Rust", "Python", "TypeScript", "Java", "C++", "QML"]),
    ("框架", ["Axum", "Tokio", "Dioxus", "React", "Vite", "Qt 6", "WPILib", "discord.py"]),
    ("資料與 AI", ["SQLite", "llama.cpp", "ONNX Runtime", "OpenAI API"]),
    ("工具與平台", ["Docker", "GitHub Actions", "Arch Linux", "Wayland", "fcitx5", "ESP32"]),
]


def stack():
    """One row per group: a coloured label on the left, chips running across."""
    top, rh, chip_h, gap = 112, 58, 28, 10
    left = PAD + 150
    rows = []
    for label, items in STACK:
        lines, x = [[]], left
        for t in items:
            cw = text_width(t, 13, True) + 26
            if x + cw > W - PAD and lines[-1]:
                lines.append([])
                x = left
            lines[-1].append((t, x, cw))
            x += cw + gap
        rows.append((label, lines))
    h = top + sum(rh + (len(lines) - 1) * (chip_h + gap) for _, lines in rows) + 28
    b = [frame(W, h), heading(PAD, 72, "技術", "Stack")]
    y = top
    for ci, (label, lines) in enumerate(rows):
        c = PALETTE[ci]
        rows_h = rh + (len(lines) - 1) * (chip_h + gap)
        mid = y + rh / 2
        b.append(f'<g class="rise" style="animation-delay:{.1 + ci * .08:.2f}s">'
                 f'<line x1="{PAD}" y1="{y}" x2="{W - PAD}" y2="{y}" stroke="{BORDER}"/>'
                 f'<rect x="{PAD}" y="{mid - 7:.1f}" width="3" height="14" rx="1.5" fill="{c}"/>'
                 f'<text x="{PAD + 16}" y="{mid + 5:.1f}" font-family="{SANS}" font-size="14" fill="{FG2}">{esc(label)}</text></g>')
        for li, line in enumerate(lines):
            cy = mid - chip_h / 2 + li * (chip_h + gap)
            for i, (t, x, cw) in enumerate(line):
                b.append(f'<g class="rise" style="animation-delay:{.15 + ci * .08 + i * .03:.2f}s">'
                         f'<rect x="{x:.1f}" y="{cy:.1f}" width="{cw:.1f}" height="{chip_h}" rx="{chip_h / 2}" '
                         f'fill="{c}" fill-opacity=".08" stroke="{c}" stroke-opacity=".45"/>'
                         f'<text x="{x + cw / 2:.1f}" y="{cy + 18.5:.1f}" text-anchor="middle" font-family="{MONO}" '
                         f'font-size="13" fill="{FG}">{esc(t)}</text></g>')
        y += rows_h
    b.append(f'<line x1="{PAD}" y1="{y}" x2="{W - PAD}" y2="{y}" stroke="{BORDER}"/>')
    return svg(W, h, "技術", "".join(b))


# ---------------------------------------------------------------- project cards
PROJECTS = [
    ("chengyi-ime", "澄意注音",
     ["fcitx5 中英混打注音輸入法，不用切換模式。", "本地小型語言模型修正選字、預測下一句，", "輸入資料不離開電腦。"],
     ["Rust", "llama.cpp", "Qt 6"]),
    ("Veilgate", "Veilgate",
     ["重視隱私的 LLM 閘道：個資送雲端前遮罩、", "回來再還原，簡單請求留在本地模型。", "相容 OpenAI API，團隊專案。"],
     ["Rust", "Dioxus", "SQLite"]),
    ("AstraCore", "AstraCore",
     ["Linux 上的 ASUS 硬體 I/O 框架，", "管理風扇、效能模式與燈光，", "搭配 Crux Controller 桌面前端。"],
     ["Rust", "QML", "systemd"]),
    ("vitals-monitor", "Vitals Monitor",
     ["Wayland 遊戲效能浮層，", "即時顯示 FPS、幀時間與硬體狀態，", "可在 DMS 面板調整。"],
     ["Rust", "GTK 3", "QML"]),
    ("Mistbox", "Mistbox",
     ["自架私人雲端硬碟，IDE 風格預覽、", "真正編譯的 LaTeX 與本地語意搜尋。"],
     ["Rust", "React", "Docker"]),
    ("echo", "Echo",
     ["Discord AI 角色對話 Bot，有長期記憶、", "多步驟搜尋代理與提示詞注入防禦。"],
     ["Python", "SQLite", "SearXNG"]),
]


GUTTER = 10  # half of the 20px gap between the two cards in a row


def project(idx, name, title, lines, tags):
    c = PALETTE[(idx - 1) % len(PALETTE)]
    w, h = 490, 240
    p = 32
    b = [frame(w, h),
         f'<g class="rise"><text x="{p}" y="46" font-family="{MONO}" font-size="11" letter-spacing="2" '
         f'fill="{c}">{idx:02d}</text>'
         f'<rect x="{p + 26}" y="41" width="18" height="2" rx="1" fill="{c}" class="grow"/>'
         f'<text x="{w - p}" y="46" text-anchor="end" font-family="{MONO}" font-size="11" fill="{MUTED}">{esc(name)}</text>'
         f'<text x="{p}" y="84" font-family="{SANS}" font-size="21" font-weight="600" fill="{FG}">{esc(title)}</text></g>']
    y = 118
    for i, ln in enumerate(lines):
        b.append(f'<g class="rise" style="animation-delay:{.08 + i * .05:.2f}s"><text x="{p}" y="{y}" '
                 f'font-family="{SANS}" font-size="14" fill="{FG2}">{esc(ln)}</text></g>')
        y += 23
    b.append(f'<line x1="{p}" y1="{h - 52}" x2="{w - p}" y2="{h - 52}" stroke="{BORDER}"/>')
    sep = f'<tspan fill="{BORDER}">  /  </tspan>'
    tag_spans = sep.join(f'<tspan fill="{c}">{esc(t)}</tspan>' for t in tags)
    b.append(f'<g class="rise" style="animation-delay:.25s"><text x="{p}" y="{h - 24}" font-family="{MONO}" '
             f'font-size="12" xml:space="preserve">{tag_spans}</text>'
             f'<text x="{w - p}" y="{h - 24}" text-anchor="end" font-family="{MONO}" font-size="13" '
             f'fill="{c}">-&gt;</text></g>')
    # Cards sit two to a row at 50% each. The canvas is wider than the card by
    # half the gutter, on the inner side, so the pair spans exactly the full
    # width of the other sections with a gap in the middle.
    ox = 0 if idx % 2 else GUTTER
    return svg(w + GUTTER, h, title, f'<g transform="translate({ox},0)">{"".join(b)}</g>')


# ---------------------------------------------------------------- other projects
OTHERS = [
    ("Crux Controller", "AstraCore 的 DMS 桌面前端：風扇曲線、效能模式與燈光"),
    ("Rolebot", "Discord 反應身分組機器人，附 Discord 登入的 Web 控制台"),
    ("SysCore", "上傳 bash 腳本，就能從 Discord 管理伺服器上的服務"),
    ("Claude Wrapped", "把 Claude Code 使用紀錄做成年度回顧圖，在瀏覽器內處理"),
    ("GFL", "WPILib Java 的 FRC 硬體抽象函式庫"),
    ("discord-theme", "Revenge 的 Tokyo Night 主題"),
    ("Discord-Logger", "Python 的 Discord webhook logger"),
    ("New-Year-countdown", "Rust + WebAssembly 的新年倒數網頁"),
    ("USB-HID-Template", "ESP32-S3 USB HID 手把測試專案"),
]


def others():
    top, rh = 112, 46
    h = top + len(OTHERS) * rh + 28
    b = [frame(W, h), heading(PAD, 72, "其他專案", "More"),
         f'<text x="{W - PAD}" y="72" text-anchor="end" font-family="{MONO}" font-size="12" '
         f'fill="{MUTED}">all repositories -&gt;</text>']
    y = top
    for i, (title, desc) in enumerate(OTHERS):
        b.append(f'<g class="rise" style="animation-delay:{.08 + i * .04:.2f}s">'
                 f'<line x1="{PAD}" y1="{y}" x2="{W - PAD}" y2="{y}" stroke="{BORDER}"/>'
                 f'<text x="{PAD}" y="{y + 29}" font-family="{MONO}" font-size="11" letter-spacing="1.5" fill="{PALETTE[i % len(PALETTE)]}">{i + 1:02d}</text>'
                 f'<text x="{PAD + 44}" y="{y + 29}" font-family="{MONO}" font-size="14" fill="{FG}">{esc(title)}</text>'
                 f'<text x="{PAD + 290}" y="{y + 29}" font-family="{SANS}" font-size="14" fill="{FG2}">{esc(desc)}</text></g>')
        y += rh
    b.append(f'<line x1="{PAD}" y1="{y}" x2="{W - PAD}" y2="{y}" stroke="{BORDER}"/>')
    return svg(W, h, "其他專案", "".join(b))


def divider(label, kicker):
    """A slim card that titles the section below it."""
    h = 96
    b = [frame(W, h),
         heading(PAD, 64, label, kicker),
         f'<line x1="{PAD + text_width(label, 19) + 28:.0f}" y1="58" x2="{W - PAD}" y2="58" stroke="{BORDER}" '
         f'stroke-dasharray="{W}" stroke-dashoffset="{W}" class="draw"/>']
    return svg(W, h, label, "".join(b))


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "assets"
    os.makedirs(out, exist_ok=True)
    for fn in os.listdir(out):
        if fn.endswith(".svg"):
            os.remove(os.path.join(out, fn))
    files = {"hero.svg": hero(), "about.svg": about(), "stack.svg": stack(),
             "divider-projects.svg": divider("精選專案", "Selected work"),
             "others.svg": others(),
             }
    for i, p in enumerate(PROJECTS):
        files[f"project-{p[0].lower()}.svg"] = project(i + 1, *p)
    for fn, data in files.items():
        with open(os.path.join(out, fn), "w", encoding="utf-8") as f:
            f.write(data)
    print("wrote", len(files), "files to", out)


if __name__ == "__main__":
    main()
