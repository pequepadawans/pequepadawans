#!/usr/bin/env python3
"""Genera assets/hero.svg — réplica del hero de pequepadawans.pages.dev.

Composición calcada de la landing (tag, título typewriter, stats, pills,
salida de terminal y CTA) + matrix rain animada.

GitHub no ejecuta JS en un README, así que la lluvia va en SVG: cada stream es
un <text> con un <animateTransform> (SMIL) y un begin negativo, de modo que al
cargar ya está a media caída. Sin fuentes externas.

Modos:
  (sin args)        assets/hero.svg      versión animada (la que va al README)
  --frame           assets/hero-frame.svg  fotograma estático t=2.8s (preview)
  --at SEGUNDOS     assets/hero-at.svg     fotograma en el instante t (GIF)
"""
import pathlib
import random
import sys

AT = None
if "--at" in sys.argv:
    AT = float(sys.argv[sys.argv.index("--at") + 1])
elif "--frame" in sys.argv:
    AT = 2.8

W, H = 880, 412
PAD = 30

BG      = "#0f141c"
LINE    = "#1f2a3a"
LINE2   = "#2a3a52"
FG      = "#d6e1ee"
DIM     = "#8b9bb0"
MUTE    = "#5a6b80"
ACCENT  = "#00ff9c"
ACCENT2 = "#00d4ff"

MONO = ("ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, "
        "'Liberation Mono', monospace")
SANS = ("-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, "
        "Helvetica, Arial, sans-serif")

RAIN_CHARS = "アイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホ0123456789{}[]/\\$#@*+-="


def adv(size: float, spacing: float = 0.0) -> float:
    return 0.60 * size + spacing


def tw(s: str, size: float, spacing: float = 0.0) -> float:
    return len(s) * adv(size, spacing)


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def clamp(x: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return max(lo, min(hi, x))


def fade(delay: float, extra: str = "") -> str:
    """Atributos de entrada: CSS en animado, opacidad horneada en modo frame."""
    if AT is None:
        cls = "fade" + (f" {extra}" if extra else "")
        return f'class="{cls}" style="animation-delay:{delay}s"'
    return f'opacity="{clamp((AT - delay) / 0.55):.3f}"'


# ------------------------------------------------------------------ matrix
random.seed(23)
streams = []
x = 6.0
while x < W - 6:
    for _ in range(random.choice([1, 1, 2])):
        n = random.randint(5, 9)
        y0 = -random.uniform(60, 620)
        dist = H - y0 + 24
        dur = round(random.uniform(8.5, 15.0), 1)
        begin = round(random.uniform(0, dur), 1)  # negativo al escribir
        glyphs = "".join(random.choice(RAIN_CHARS) for _ in range(n))
        streams.append(dict(x=x, y0=y0, n=n, dist=dist, dur=dur,
                            begin=begin, glyphs=glyphs))
    x += random.uniform(17, 27)

rain = []
for s in streams:
    parts = []
    for i, ch in enumerate(s["glyphs"]):
        dy = ' dy="15"' if i else ""
        parts.append(f'<tspan x="{s["x"]:.0f}"{dy}>{esc(ch)}</tspan>')
    glyphs = "".join(parts)
    if AT is None:
        rain.append(
            f'    <text x="{s["x"]:.0f}" y="{s["y0"]:.0f}" font-size="11.5" '
            f'fill="url(#rfade)">{glyphs}'
            f'<animateTransform attributeName="transform" type="translate" '
            f'values="0 0; 0 {s["dist"]:.0f}" dur="{s["dur"]}s" begin="-{s["begin"]}s" '
            f'repeatCount="indefinite"/></text>'
        )
    else:
        phase = ((AT + s["begin"]) % s["dur"]) / s["dur"]
        ty = s["dist"] * phase
        rain.append(
            f'    <text x="{s["x"]:.0f}" y="{s["y0"]:.0f}" font-size="11.5" '
            f'fill="url(#rfade)" transform="translate(0 {ty:.1f})">{glyphs}</text>'
        )

# ---------------------------------------------------------------- contenido
Y_TAG = 40
Y_TITLE = 94
Y_SUB = 126
Y_STATS = 146
Y_PILLS = 198
Y_TERM = 246
TERM_H = 90
Y_CTA = 352

title = "offensive security."
subtitle = "HTB writeups, red team projects and offensive security research."

# --- stats
stats = [("6", "CERTS"), ("2", "TOOLS"), ("4", "POSTS")]
stats_svg = ""
sx = PAD
NUM_FS, LBL_FS, LBL_LS = 20, 9.5, 1.6
for num, lbl in stats:
    pad_x, gap = 13, 7
    bw = pad_x * 2 + tw(num, NUM_FS) + gap + tw(lbl, LBL_FS, LBL_LS)
    stats_svg += (
        f'  <rect x="{sx}" y="{Y_STATS}" width="{bw:.1f}" height="36" rx="6" '
        f'fill="#0f141c" fill-opacity="0.72" stroke="{LINE}"/>\n'
        f'  <text x="{sx + pad_x}" y="{Y_STATS + 24}" font-size="{NUM_FS}" '
        f'font-weight="700" fill="{ACCENT}">{num}</text>\n'
        f'  <text x="{sx + pad_x + tw(num, NUM_FS) + gap:.1f}" y="{Y_STATS + 23}" '
        f'font-size="{LBL_FS}" letter-spacing="{LBL_LS}" fill="{MUTE}">{lbl}</text>\n'
    )
    sx += bw + 10

# --- pills
pills = ["$ whoami", "$ ls ~/certs"]
PILL_FS = 12.5
pill_svg = ""
px = PAD
for p in pills:
    pad_x = 12
    pw = tw(p, PILL_FS) + pad_x * 2
    pill_svg += (
        f'  <rect x="{px:.1f}" y="{Y_PILLS}" width="{pw:.1f}" height="32" rx="16" '
        f'fill="#141b25" stroke="{LINE2}"/>\n'
        f'  <text x="{px + pad_x:.1f}" y="{Y_PILLS + 21}" font-size="{PILL_FS}" '
        f'fill="{DIM}"><tspan fill="{ACCENT}">$</tspan> {esc(p[2:])}</text>\n'
    )
    px += pw + 8

# --- terminal
term_svg = (
    f'  <rect x="{PAD}" y="{Y_TERM}" width="{W - 2 * PAD}" height="{TERM_H}" rx="6" '
    f'fill="#000000" fill-opacity="0.40" stroke="{LINE}"/>\n'
    f'  <text x="{PAD + 14}" y="{Y_TERM + 24}" font-size="12.5" fill="{ACCENT}">'
    f'<tspan fill="{ACCENT2}">$</tspan> ls ~/certs</text>\n'
    f'  <text x="{PAD + 14}" y="{Y_TERM + 42}" font-size="12.5" fill="{DIM}">'
    f'crto.pem        cpts.pem        cwi-rto.pem</text>\n'
    f'  <text x="{PAD + 14}" y="{Y_TERM + 60}" font-size="12.5" fill="{DIM}">'
    f'cpia.pem        crt-id.pem      azrts.pem</text>\n'
    f'  <text x="{PAD + 14}" y="{Y_TERM + 78}" font-size="12.5" fill="{ACCENT2}">$</text>'
)

# --- CTA
cta_txt = "read the log"
CTA_FS = 12.5
cta_w = tw(cta_txt, CTA_FS) + 46
arrow = (
    f'<path d="M0 0h9M5.6 -3.4 9 0 5.6 3.4" transform="translate({PAD + 15} {Y_CTA + 19})" '
    f'fill="none" stroke="#001a10" stroke-width="1.7" stroke-linecap="round" '
    f'stroke-linejoin="round"/>'
)
cta_svg = (
    f'  <rect x="{PAD}" y="{Y_CTA}" width="{cta_w:.1f}" height="38" rx="6" fill="{ACCENT}"/>\n'
    f'  {arrow}\n'
    f'  <text x="{PAD + 33}" y="{Y_CTA + 24}" font-size="{CTA_FS}" font-weight="700" '
    f'fill="#001a10">{esc(cta_txt)}</text>\n'
    f'  <text x="{PAD + cta_w + 16:.1f}" y="{Y_CTA + 24}" font-size="11.5" '
    f'fill="{MUTE}" letter-spacing="0.4">// pequepadawans.pages.dev</text>'
)

# ------------------------------------------------------------- typewriter
TITLE_FS = 40
title_w = tw(title, TITLE_FS) + 22

if AT is None:
    mask_attr = (
        f'class="type" x="{PAD}" y="{Y_TITLE - 34}" width="{title_w:.1f}" height="48" fill="#fff" '
        f'style="transform-origin:{PAD}px 0px; animation:type 1.15s steps(19) .30s both"'
    )
    caret_attrs = 'class="fade blink" style="animation-delay:1.45s"'
    sweep_attrs = ('class="sweep" y="0" opacity="0"')
else:
    q = clamp((AT - 0.30) / 1.15)
    q = int(q * 19) / 19
    mask_attr = (f'x="{PAD}" y="{Y_TITLE - 34}" width="{title_w * q:.1f}" height="48" '
                 f'fill="#fff"')
    caret_on = AT > 1.45 and ((AT - 1.45) % 1.1) < 0.55
    caret_attrs = f'opacity="{1 if caret_on else 0}"'
    p = (AT % 7.5) / 7.5
    if p < 0.12:
        sop = 0.55 * (p / 0.12)
    elif p > 0.88:
        sop = 0.55 * (1 - (p - 0.88) / 0.12)
    else:
        sop = 0.55
    sweep_attrs = f'y="{p * (H - 2):.1f}" opacity="{sop:.3f}"'

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"
     viewBox="0 0 {W} {H}" role="img"
     aria-label="pequepadawans — redteam/log · offensive security">
  <title>pequepadawans — redteam/log · offensive security</title>
  <style>
    text {{ font-family: {MONO}; }}
    .sans {{ font-family: {SANS}; }}
    .fade  {{ animation: fade .55s ease-out both; }}
    .blink {{ animation: blink 1.1s steps(1) infinite; }}
    .type  {{ transform-box: view-box; }}
    .sweep {{ animation: sweep 7.5s linear infinite; }}
    @keyframes fade  {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}
    @keyframes blink {{ 0%, 49%   {{ opacity: 1; }}
                        50%, 100% {{ opacity: 0; }} }}
    @keyframes type  {{ from {{ transform: scaleX(0); }}
                        to   {{ transform: scaleX(1); }} }}
    @keyframes sweep {{ 0%   {{ transform: translateY(0);      opacity: 0; }}
                        12%  {{ opacity: .55; }}
                        88%  {{ opacity: .55; }}
                        100% {{ transform: translateY({H - 2}px); opacity: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{
      .fade, .blink, .sweep {{ animation: none; }}
      .type {{ animation: none; transform: none; }}
      .rain {{ display: none; }}
    }}
  </style>

  <defs>
    <radialGradient id="glow-a" cx="1" cy="0" r="1">
      <stop offset="0" stop-color="{ACCENT}" stop-opacity="0.10"/>
      <stop offset="0.6" stop-color="{ACCENT}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glow-b" cx="0" cy="1" r="1">
      <stop offset="0" stop-color="{ACCENT2}" stop-opacity="0.07"/>
      <stop offset="0.6" stop-color="{ACCENT2}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="rfade" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{ACCENT}" stop-opacity="0.38"/>
      <stop offset="0.35" stop-color="{ACCENT}" stop-opacity="0.12"/>
      <stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="sweep-line" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{ACCENT}" stop-opacity="0"/>
      <stop offset="0.5" stop-color="{ACCENT}" stop-opacity="0.9"/>
      <stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="edge" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#fff" stop-opacity="1"/>
      <stop offset="0.75" stop-color="#fff" stop-opacity="1"/>
      <stop offset="1" stop-color="#fff" stop-opacity="0.15"/>
    </linearGradient>
    <mask id="rainmask" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">
      <rect x="0" y="0" width="{W}" height="{H}" fill="url(#edge)"/>
    </mask>
    <clipPath id="panel">
      <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="12"/>
    </clipPath>
    <mask id="mTitle" maskUnits="userSpaceOnUse">
      <rect {mask_attr}/>
    </mask>
    <filter id="soft" x="-20%" y="-200%" width="140%" height="500%">
      <feGaussianBlur stdDeviation="4"/>
    </filter>
  </defs>

  <!-- panel -->
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="12" fill="{BG}" stroke="{LINE}"/>

  <g clip-path="url(#panel)">
    <rect x="0" y="0" width="{W}" height="{H}" fill="url(#glow-a)"/>
    <rect x="0" y="0" width="{W}" height="{H}" fill="url(#glow-b)"/>

    <!-- matrix rain -->
    <g class="rain" mask="url(#rainmask)">
{chr(10).join(rain)}
    </g>

    <!-- tag -->
    <text x="{PAD}" y="{Y_TAG}" font-size="10.5" fill="{MUTE}" letter-spacing="2"
          {fade(0.08)}>// ~/redteam.log</text>

    <!-- título -->
    <text x="{PAD}" y="{Y_TITLE}" font-size="{TITLE_FS}" font-weight="700" fill="{ACCENT}"
          mask="url(#mTitle)">{esc(title)}</text>
    <g {caret_attrs}>
      <rect x="{PAD + tw(title, TITLE_FS) + 6:.1f}" y="{Y_TITLE - 30}" width="12" height="34"
            fill="{ACCENT}"{f' class="blink"' if AT is None else ''}/>
    </g>

    <!-- subtítulo -->
    <text x="{PAD}" y="{Y_SUB}" font-size="14.5" fill="{DIM}"
          {fade(1.55, "sans")}>{esc(subtitle)}</text>

    <!-- stats / pills / terminal / cta -->
    <g {fade(1.70)}>
{stats_svg}    </g>
    <g {fade(1.85)}>
{pill_svg}    </g>
    <g {fade(2.00)}>
{term_svg}
    </g>
    <g {fade(2.15)}>
{cta_svg}
    </g>

    <rect {sweep_attrs} x="0" width="{W}" height="2" fill="url(#sweep-line)"
          filter="url(#soft)"/>
  </g>
</svg>
"""

name = "hero.svg"
if AT is not None:
    name = "hero-frame.svg" if "--frame" in sys.argv else "hero-at.svg"
out = pathlib.Path(__file__).resolve().parent.parent / "assets" / name
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(svg, encoding="utf-8")
print(f"escrito {out} ({len(svg)} bytes, {len(streams)} streams)")
