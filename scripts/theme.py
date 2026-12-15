"""Shared palette, fonts and SVG helpers (Tokyo Night colours)."""
import html

BG = "#1a1b26"
PANEL = "#16161e"
BORDER = "#292e42"
FG = "#c0caf5"
FG2 = "#a9b1d6"
MUTED = "#565f89"
BLUE = "#7aa2f7"
PURPLE = "#bb9af7"
CYAN = "#7dcfff"
GREEN = "#9ece6a"
ORANGE = "#ff9e64"
RED = "#f7768e"
YELLOW = "#e0af68"
ACCENTS = [BLUE, PURPLE, CYAN, GREEN, ORANGE, RED, YELLOW]

SANS = ("'Noto Sans TC','Noto Sans CJK TC','PingFang TC','Microsoft JhengHei',"
        "'Segoe UI','Helvetica Neue',Arial,'WenQuanYi Zen Hei',sans-serif")
MONO = ("'JetBrains Mono','Cascadia Code','SF Mono',Menlo,Consolas,"
        "'Noto Sans Mono CJK TC','DejaVu Sans Mono','WenQuanYi Zen Hei Mono',monospace")

CSS = """<style>
@keyframes rise{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
@keyframes fade{from{opacity:0}to{opacity:1}}
@keyframes glow{0%,100%{opacity:.35}50%{opacity:.7}}
@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}
@keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}
@keyframes growy{from{transform:scaleY(0)}to{transform:scaleY(1)}}
@keyframes draw{to{stroke-dashoffset:0}}
.rise{animation:rise .7s cubic-bezier(.2,.7,.2,1) both}
.fade{animation:fade .9s ease both}
.glow{animation:glow 5s ease-in-out infinite}
.blink{animation:blink 1.1s step-end infinite}
.grow{transform-box:fill-box;transform-origin:left center;animation:grow .9s cubic-bezier(.3,.7,.2,1) both}
.growy{transform-box:fill-box;transform-origin:center bottom;animation:growy .8s cubic-bezier(.3,.7,.2,1) both}
.draw{animation:draw 1.6s cubic-bezier(.6,0,.2,1) .2s both}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>"""


def esc(s):
    return html.escape(str(s), quote=True)


def text_width(s, size, mono=False):
    """Rough rendered width: CJK and full-width ~1em, the rest ~0.56em (0.62em mono)."""
    half = 0.62 if mono else 0.56
    w = 0.0
    for ch in s:
        w += size if ord(ch) > 0x2E80 else size * half
    return w


def svg(width, height, label, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img" aria-label="{esc(label)}">'
            f'<title>{esc(label)}</title>{CSS}{body}</svg>\n')


def frame(width, height, r=14):
    return (f'<rect x=".5" y=".5" width="{width - 1}" height="{height - 1}" rx="{r}" '
            f'fill="{BG}" stroke="{BORDER}"/>')


def heading(x, y, label, color=BLUE, delay=0):
    return (f'<g class="rise" style="animation-delay:{delay}s">'
            f'<rect x="{x}" y="{y - 13}" width="4" height="16" rx="2" fill="{color}"/>'
            f'<text x="{x + 14}" y="{y}" font-family="{SANS}" font-size="17" font-weight="700" '
            f'fill="{FG}">{esc(label)}</text></g>')
