"""Point the README at content-hashed copies of every card and chart.

GitHub, its image proxy and browsers all cache images by URL, and query
strings are not a reliable way around that. So each image the README uses is
copied to img/<name>.<hash>.svg, where <hash> comes from the file's bytes, and
the README is rewritten to use those paths. A changed image gets a new URL; an
unchanged one keeps its old URL and stays cached.

Run after cards.py, stats.py and the snake step:  python3 scripts/readme.py
"""
import hashlib
import pathlib
import re
import shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "img"
SOURCES = ["assets", "charts"]
REF = re.compile(r'\./(?:assets|charts|img)/([A-Za-z0-9_-]+?)(?:\.[0-9a-f]{10})?\.svg(?:\?v=\d+)?')


def source(name):
    for d in SOURCES:
        p = ROOT / d / f"{name}.svg"
        if p.exists():
            return p
    raise SystemExit(f"no source for {name}.svg in {', '.join(SOURCES)}")


def main():
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    names = sorted(set(REF.findall(text)))
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    paths = {}
    for name in names:
        src = source(name)
        digest = hashlib.sha256(src.read_bytes()).hexdigest()[:10]
        dst = OUT / f"{name}.{digest}.svg"
        shutil.copyfile(src, dst)
        paths[name] = f"./img/{dst.name}"
    readme.write_text(REF.sub(lambda m: paths[m.group(1)], text), encoding="utf-8")
    print(f"linked {len(paths)} images in img/")


if __name__ == "__main__":
    main()
