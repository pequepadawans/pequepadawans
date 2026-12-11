#!/usr/bin/env python3
"""Genera assets/demo.gif: 4,4 s del hero animado, frame a frame.

Cada frame se hornea con `gen_hero.py --at T` (mismo generador que el SVG del
README) y se rasteriza con cairosvg. GIF con paleta compartida para que no
parpadee.
"""
import pathlib
import subprocess
import sys

import cairosvg
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = pathlib.Path("/tmp/hero_frames")
TMP.mkdir(exist_ok=True)

FPS = 10
DUR = 4.4
N = int(FPS * DUR)

for i in range(N):
    t = i / FPS
    subprocess.run(
        [sys.executable, str(ROOT / "tools" / "gen_hero.py"), "--at", f"{t:.2f}"],
        check=True, capture_output=True,
    )
    cairosvg.svg2png(
        url=str(ROOT / "assets" / "hero-at.svg"),
        write_to=str(TMP / f"f_{i:03d}.png"),
    )

files = sorted(TMP.glob("f_*.png"))
rgb = [Image.open(f).convert("RGB") for f in files]
# paleta sacada de un frame con todo visible, no del primero (vacío)
base = rgb[int(N * 0.75)].quantize(colors=256, method=Image.Quantize.MEDIANCUT)
frames = [im.quantize(palette=base, dither=Image.Dither.FLOYDSTEINBERG) for im in rgb]

out = ROOT / "assets" / "demo.gif"
frames[0].save(
    out, save_all=True, append_images=frames[1:], duration=int(1000 / FPS),
    loop=0, optimize=True, disposal=2,
)
print(f"escrito {out} ({out.stat().st_size/1024:.0f} KB, {len(frames)} frames)")
