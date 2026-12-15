"""Shared palette, fonts and SVG helpers: minimal dark, one accent."""
import html

# Minimal dark palette: one accent, everything else greys.
BG = "#0d0e12"
PANEL = "#13151b"
BORDER = "#23262f"
LINE = "#1b1e26"
FG = "#e6e8ee"
FG2 = "#a3a8b6"
MUTED = "#6b7080"
ACCENT = "#8ab4ff"
# Soft accents used sparingly for variety: one per project, column or series.
BLUE = "#8ab4ff"
VIOLET = "#c4a7ff"
TEAL = "#7fd8c9"
AMBER = "#f2c879"
ROSE = "#f4a3b4"
SKY = "#8fd0ff"
LIME = "#b5e08a"
PALETTE = [BLUE, VIOLET, TEAL, AMBER, ROSE, LIME, SKY]

SANS = ("'Noto Sans TC','Noto Sans CJK TC','PingFang TC','Microsoft JhengHei',"
        "'Segoe UI','Helvetica Neue',Arial,'WenQuanYi Zen Hei',sans-serif")
MONO = ("'JetBrains Mono','Cascadia Code','SF Mono',Menlo,Consolas,"
        "'Noto Sans Mono CJK TC','DejaVu Sans Mono','WenQuanYi Zen Hei Mono',monospace")

CSS = """<style>
@keyframes rise{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
@keyframes fade{from{opacity:0}to{opacity:1}}
@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}
@keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}
@keyframes growy{from{transform:scaleY(0)}to{transform:scaleY(1)}}
@keyframes draw{to{stroke-dashoffset:0}}
.rise{animation:rise .7s cubic-bezier(.2,.7,.2,1) both}
.fade{animation:fade .9s ease both}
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


def frame(width, height, r=12):
    return (f'<rect x=".5" y=".5" width="{width - 1}" height="{height - 1}" rx="{r}" '
            f'fill="{BG}" stroke="{BORDER}"/>')


def heading(x, y, label, kicker="", delay=0):
    """Section title: small spaced mono kicker above a plain title."""
    k = (f'<text x="{x}" y="{y - 24}" font-family="{MONO}" font-size="11" letter-spacing="2.2" '
         f'fill="{MUTED}">{esc(kicker.upper())}</text>') if kicker else ""
    return (f'<g class="rise" style="animation-delay:{delay}s">{k}'
            f'<text x="{x}" y="{y}" font-family="{SANS}" font-size="19" font-weight="600" '
            f'fill="{FG}">{esc(label)}</text></g>')
