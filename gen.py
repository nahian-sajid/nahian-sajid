"""Draws every graphic on this profile as hand-written SVG. Standard library only.

    python gen.py                     redraw everything
    RUN_TITLE="run 57 x -83" RUN_ACTOR=someone python gen.py run
                                      run the multiplier, log it, redraw the chip
"""
import base64
import json
import math
import os
import re
import sys
from html import escape
from pathlib import Path

import booth

ROOT = Path(__file__).parent
STATE = ROOT / "state.json"

THEMES = {
    "light": dict(bg="#f5f6f1", panel="#ffffff", ink="#1a211c", soft="#56625a", line="#d3d9d0",
                  faint="#e6eae2", accent="#17784a", amber="#9a5f00", tint="#dcefe2", warm="#f7ead0",
                  chip="#1d2620", chipline="#3a473e", chipink="#e8ede6", lit="#5fd296"),
    "dark": dict(bg="#101411", panel="#171c18", ink="#e8ede6", soft="#9ba79e", line="#2c352f",
                 faint="#1f2621", accent="#5fd296", amber="#e2ab4c", tint="#173325", warm="#33290f",
                 chip="#1f2822", chipline="#435147", chipink="#e8ede6", lit="#5fd296"),
}


def font(name, family, weight):
    data = base64.b64encode((ROOT / "fonts" / f"{name}.woff2").read_bytes()).decode()
    return (f"@font-face{{font-family:{family};font-weight:{weight};"
            f"src:url(data:font/woff2;base64,{data}) format('woff2')}}")


FONTS = font("sans-500", "S", 500) + font("sans-600", "S", 600) + font("mono-500", "M", 500)


def svg(w, h, t, title, css, body):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title, True)}">
<title>{escape(title)}</title>
<style>{FONTS}
text{{font-family:S,'Segoe UI',Helvetica,Arial,sans-serif;font-weight:500;fill:{t['ink']}}}
.b{{font-weight:600}}.m{{font-family:M,Consolas,Menlo,monospace}}
.s{{fill:{t['soft']}}}.g{{fill:{t['accent']}}}.a{{fill:{t['amber']}}}
{css}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.move{{display:none}}}}
</style>
{body}
</svg>
"""


def text(x, y, s, size=20, cls="", anchor="start", extra=""):
    return (f'<text x="{x:g}" y="{y:g}" font-size="{size}" class="{cls}" '
            f'text-anchor="{anchor}" {extra}>{escape(str(s))}</text>')


def rect(x, y, w, h, r=0, fill="none", stroke="none", extra=""):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" '
            f'fill="{fill}" stroke="{stroke}" {extra}/>')


def path(d, stroke, w=2, fill="none", extra=""):
    return (f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" '
            f'stroke-linecap="round" stroke-linejoin="round" {extra}/>')


def circle(x, y, r, fill="none", stroke="none", extra=""):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{fill}" stroke="{stroke}" {extra}/>'


def num(n):
    return f"{n:,}".replace("-", "\u2212")


# ---------------------------------------------------------------- hero

CHANNELS = [
    ("Phone call", "Call-back list"),
    ("Hand signs", "English text"),
    ("Speech", "Signed ASL"),
    ("Warning light", "Plain advice"),
]
SECRET = "SAY HI:)"


def hero(t):
    W, H, T = 1200, 610, 12
    css, o = [], [rect(1, 1, W - 2, H - 2, 20, t["bg"], t["line"], 'stroke-width="2"')]
    o += [
        text(48, 152, "Nahian Sajid", 74, "b", extra='letter-spacing="-1.8"'),
        text(50, 214, "Computer engineer. I build software", 28, "s"),
        text(50, 252, "that listens, sees and answers.", 28, "s"),
        text(50, 330, "Founder of Hiantra", 24),
        text(50, 364, "Calgary, Alberta", 24, "s"),
    ]
    cx, cy, cw, ch = 796, 112, 128, 256
    pins = [cy + 38 + i * 60 for i in range(4)]
    ends = [84, 188, 292, 396]
    for i, (label_in, label_out) in enumerate(CHANNELS):
        p, e = pins[i], ends[i]
        d = abs(p - e)
        left = f"M694 {e}H{782 - d - 6}L776 {p}H796"
        right = f"M924 {p}H944L{944 + d} {e}H1026"
        a = i * 25
        o += [path(left, t["line"], 3), path(right, t["line"], 3)]
        for x in (694, 1026):
            o.append(circle(x, e, 5, t["bg"], t["soft"], 'stroke-width="2.5"'))
        o.append(path(left, t["amber"], 4, extra=f'pathLength="100" class="move in{i}"'))
        o.append(path(right, t["accent"], 4, extra=f'pathLength="100" class="move out{i}"'))
        o.append(text(678, e + 7, label_in, 21, f"li{i}", "end"))
        o.append(text(1042, e + 7, label_out, 21, f"lo{i}"))
        css.append(f"""
.in{i}{{stroke-dasharray:22 300;stroke-dashoffset:24;animation:in{i} {T}s linear infinite}}
@keyframes in{i}{{0%,{a}%{{stroke-dashoffset:24}}{a + 6}%,100%{{stroke-dashoffset:-102}}}}
.out{i}{{stroke-dasharray:22 300;stroke-dashoffset:24;animation:out{i} {T}s linear infinite}}
@keyframes out{i}{{0%,{a + 12}%{{stroke-dashoffset:24}}{a + 18}%,100%{{stroke-dashoffset:-102}}}}
.li{i}{{animation:li{i} {T}s infinite}}@keyframes li{i}{{0%,{a}%{{fill:{t['soft']}}}{a + 1}%,{a + 23}%{{fill:{t['amber']}}}{min(a + 25, 100)}%,100%{{fill:{t['soft']}}}}}
.lo{i}{{animation:lo{i} {T}s infinite}}@keyframes lo{i}{{0%,{a + 17}%{{fill:{t['soft']}}}{a + 18}%,{a + 23}%{{fill:{t['accent']}}}{min(a + 25, 100)}%,100%{{fill:{t['soft']}}}}}""")
    o.append(rect(cx, cy, cw, ch, 10, t["chip"], t["chipline"], 'stroke-width="2"'))
    for p in pins:
        o += [rect(cx - 10, p - 8, 14, 16, 3, t["soft"]), rect(cx + cw - 4, p - 8, 14, 16, 3, t["soft"])]
    o.append(circle(cx + 18, cy + 16, 4, t["chipline"]))
    for i, p in enumerate(pins):
        for r in range(3):
            for c in range(6):
                k = (r * 7 + c * 3 + i) % 5
                o.append(rect(cx + 21 + c * 15, p - 20 + r * 15, 11, 11, 2, t["chipline"],
                              extra=f'class="c{i}" style="animation-delay:{(c * 0.09 + k * 0.05):.2f}s"'))
        a = i * 25
        css.append(f".c{i}{{animation:c{i} {T}s infinite}}@keyframes c{i}{{0%,{a + 5}%{{fill:{t['chipline']}}}"
                   f"{a + 7}%{{fill:{t['lit']}}}{a + 9}%{{fill:{t['chipline']}}}{a + 11}%{{fill:{t['lit']}}}"
                   f"{a + 15}%,100%{{fill:{t['chipline']}}}}}")

    # A real UART frame per character: start bit, eight data bits (lowest first), stop bit.
    o.append(path(f"M2 446H{W - 2}", t["line"], 2))
    o.append(text(50, 484, "UART TX, 115200 baud, 8N1", 20, "m s"))
    o.append(text(W - 48, 484, "Can you read it?", 20, "s", "end"))
    x, hi, lo, bit = 60, 506, 542, 13.5
    d = f"M{x - 12} {hi}H{x}"
    level = hi
    for n, c in enumerate(SECRET):
        frame = [0] + [ord(c) >> b & 1 for b in range(8)] + [1]
        for b in frame:
            y = hi if b else lo
            if y != level:
                d += f"V{y}"
                level = y
            x += bit
            d += f"H{x:g}"
        fx = 60 + n * 10 * bit
        o.insert(1, rect(fx, hi - 6, bit * 10 - 4, lo - hi + 12, 4, t["faint"], extra=f'class="f" style="animation-delay:{n * 1.0:.1f}s"'))
        o.append(text(fx + bit * 5, 578, f"0x{ord(c):02X}", 20, "m s", "middle"))
    d += f"H{W - 48}"
    o.append(path(d, t["accent"], 2.5))
    o.append(rect(60, hi - 12, 2, lo - hi + 24, 0, t["amber"], extra='class="move scan"'))
    css.append(f""".scan{{animation:scan 10s linear infinite}}@keyframes scan{{0%{{transform:none;opacity:1}}80%{{transform:translateX({bit * 80}px);opacity:1}}82%,100%{{transform:translateX({bit * 80}px);opacity:0}}}}
.f{{animation:f 10s infinite}}@keyframes f{{0%{{fill:{t['tint']}}}10%{{fill:{t['tint']}}}16%,100%{{fill:{t['faint']}}}}}""")
    return svg(W, H, t, "Nahian Sajid, computer engineer in Calgary and founder of Hiantra. I build software that listens, sees and answers.",
               "".join(css), "\n".join(o))


# ---------------------------------------------------------------- live chip

def chip(t, state):
    W, H = 1200, 640
    run = state["runs"][0] if state["runs"] else {"a": 57, "b": -83, "who": None}
    r = booth.multiply(run["a"], run["b"])
    err = r["approx"] - r["exact"]
    css = [""".r{animation:r 9s both infinite}@keyframes r{0%{opacity:0}5%,94%{opacity:1}100%{opacity:0}}
.w{animation:w 2.6s ease-in-out infinite}@keyframes w{50%{opacity:.45}}"""]
    o = [rect(1, 1, W - 2, H - 2, 20, t["bg"], t["line"], 'stroke-width="2"'),
         text(48, 66, "This multiplier runs", 34, "b", extra='letter-spacing="-.4"'),
         text(48, 100, "Give it two numbers and it redraws itself with your result.", 22, "s")]
    x0, pitch, y0, row = 150, 39, 196, 50

    def X(bit):
        return x0 + (15 - bit) * pitch

    o.append(rect(X(4) - 19, 128, pitch * 5, 356, 10, t["warm"]))
    o.append(text(X(2), 154, "fixed 10000", 20, "m a", "middle"))
    for b in (15, 10, 5):
        o.append(text(X(b), 160, b, 20, "m s", "middle"))
    for i, (d, v) in enumerate(zip(r["digits"], r["rows"])):
        y = y0 + i * row
        sign = "+" if d > 0 else "\u2212" if d < 0 else " "
        g = [text(48, y + 7, f"{sign}{abs(d)}M", 22, "m"),]
        for b in range(15, -1, -1):
            on = v >> b & 1
            if b < booth.CUT:
                g.append(path(f"M{X(b) - 5} {y - 5}l10 10m0 -10l-10 10", t["amber"], 2, extra='opacity=".55"'))
            elif on:
                g.append(circle(X(b), y, 11, t["accent"]))
            else:
                g.append(circle(X(b), y, 10, "none", t["line"], 'stroke-width="2.5"'))
        o.append(f'<g class="r" style="animation-delay:{i * .45:.2f}s">{"".join(g)}</g>')
    ys = y0 + 4 * row
    o.append(path(f"M48 {ys - 24}H{X(0) + 19}", t["soft"], 2))
    for name, val, y, dl in (("chip", r["approx"], ys + 14, 2.1), ("exact", r["exact"], ys + 60, 2.7)):
        g = [text(48, y + 7, name, 22, "m" if name == "chip" else "m s")]
        for b in range(15, -1, -1):
            bit = val >> b & 1
            differs = (r["approx"] ^ r["exact"]) >> b & 1
            cls = "m " + ("a" if differs and name == "chip" else "" if name == "chip" else "s")
            g.append(text(X(b), y + 8, bit, 24, cls, "middle"))
        o.append(f'<g class="r" style="animation-delay:{dl}s">{"".join(g)}</g>')

    # Right side: the answer and who ran it
    px = 830
    o.append(path(f"M{px - 28} 48V484", t["line"], 2))
    o.append(text(px, 78, f"{num(run['a'])} \u00d7 {num(run['b'])}", 40, "b"))
    for i, (k, v, c) in enumerate((("Chip says", num(r["approx"]), "b g"), ("Exact answer", num(r["exact"]), "b"),
                                   ("Off by", num(abs(err)), "b a"))):
        y = 134 + i * 40
        o += [text(px, y, k, 22, "s"), text(W - 48, y, v, 26, c, "end")]
    o.append(path(f"M{px} 246H{W - 48}", t["line"], 2))
    o.append(text(px, 286, "Last runs", 22, "b"))
    if state["runs"]:
        for i, q in enumerate(state["runs"][:4]):
            y = 326 + i * 42
            who = q["who"] if len(q["who"]) <= 14 else q["who"][:13] + "."
            o += [text(px, y, who, 21), text(W - 48, y, f"{num(q['a'])} \u00d7 {num(q['b'])}", 20, "m s", "end")]
        o.append(text(W - 48, 286, f"{state['total']:,} total", 20, "s", "end"))
    else:
        o += [text(px, 326, "Nobody has run it yet.", 21, "s"), text(px, 356, "The first name here is yours.", 21, "s")]
        o.append(circle(W - 56, 279, 6, t["accent"], extra='class="w"'))

    o.append(path(f"M2 520H{W - 2}", t["line"], 2))
    facts = [("12% less area", "473.0 vs 537.5 \u00b5m\u00b2"), ("11% less power", "73.3 vs 82.5 \u00b5W"),
             ("95% accuracy", "last layer, exact is 96%"), ("Error under 60", "on all 65,536 inputs")]
    for i, (a, b) in enumerate(facts):
        x = 48 + i * 284
        o += [text(x, 568, a, 26, "b"), text(x, 602, b, 20, "s")]
    return svg(W, H, t, f"Approximate radix-4 Booth multiplier. Latest run: {run['a']} times {run['b']} gave {r['approx']}, exact answer {r['exact']}.",
               "".join(css), "\n".join(o))


def button(t):
    W, H = 420, 76
    o = [rect(2, 2, W - 4, H - 4, 12, t["accent"]),
         text(W / 2, 47, "Run your own numbers", 26, "b", "middle", f'style="fill:{t["bg"]}"')]
    return svg(W, H, t, "Run your own numbers", "", "\n".join(o))


# ---------------------------------------------------------------- project cards

def card(t, title, lines, tech, art, css=""):
    W, H = 600, 452
    o = [rect(7, 7, W - 14, H - 14, 18, t["bg"], t["line"], 'stroke-width="2"'),
         f'<clipPath id="k"><path d="M8 236V25A17 17 0 0 1 25 8H575A17 17 0 0 1 592 25V236Z"/></clipPath>',
         f'<g clip-path="url(#k)">{rect(8, 8, 584, 228, 0, t["panel"])}{art}</g>',
         path("M8 236H592", t["line"], 2),
         text(34, 284, title, 29, "b", extra='letter-spacing="-.3"')]
    o += [text(34, 322 + i * 30, s, 21, "s") for i, s in enumerate(lines)]
    o.append(text(34, 416, tech, 19, "m g"))
    return svg(W, H, t, f"{title}. {' '.join(lines)}", css, "\n".join(o))


def card_hiantra(t):
    css, o = [], []
    for i in range(46):
        h = 12 + (i * 37 % 23) * 2.1 * (0.35 + 0.65 * abs(((i * 5) % 46) / 23 - 1))
        o.append(rect(36 + i * 11.6, 62 - h / 2, 5, h, 2.5, t["accent"],
                      extra=f'class="v" style="animation-delay:-{(i * 13 % 17) / 10:.1f}s"'))
    css.append(".v{transform-box:fill-box;transform-origin:center;animation:v .9s ease-in-out infinite alternate}@keyframes v{from{transform:scaleY(.3)}}")
    steps = [("Caller", "My water heater is leaking"), ("Agent", "Marked urgent. Best number?"),
             ("Owner", "Call Mike back, 7:00 AM")]
    for i, (a, b) in enumerate(steps):
        y = 130 + i * 38
        last = i == 2
        o.append(f'<g class="q q{i}">' + (rect(24, y - 25, 552, 36, 8, t["tint"]) if last else "")
                 + text(36, y, a, 20, "m g" if last else "m s") + text(140, y, b, 21, "b" if last else "") + "</g>")
        a0 = 6 + i * 20
        css.append(f".q{i}{{animation:q{i} 10s both infinite}}@keyframes q{i}{{0%,{a0}%{{opacity:0;transform:translateY(8px)}}{a0 + 5}%,95%{{opacity:1;transform:none}}100%{{opacity:0}}}}")
    return card(t, "Hiantra Receptionist", ["Answers the phone when a business can't, takes", "the message and builds the call-back list."],
                "Voice agent \u00b7 Node.js \u00b7 RAG", "".join(o), "".join(css))


def card_asl(t):
    # 21 hand landmarks in MediaPipe order, posed as the W handshape used in WATER
    P = [(150, 214), (124, 192), (112, 166), (128, 146), (152, 142),
         (122, 128), (108, 92), (100, 66), (94, 42),
         (146, 122), (144, 82), (143, 54), (142, 28),
         (170, 126), (180, 90), (187, 64), (193, 40),
         (190, 140), (198, 124), (184, 134), (168, 146)]
    B = [(0, 1), (1, 2), (2, 3), (3, 4), (0, 5), (5, 6), (6, 7), (7, 8), (5, 9), (9, 10), (10, 11), (11, 12),
         (9, 13), (13, 14), (14, 15), (15, 16), (13, 17), (0, 17), (17, 18), (18, 19), (19, 20)]
    o = [path("M52 48V26H74M236 26H258V48M52 200V222H74M236 222H258V200", t["soft"], 2.5)]
    g = [path(f"M{P[a][0]} {P[a][1]}L{P[b][0]} {P[b][1]}", t["accent"], 4) for a, b in B]
    g += [circle(x, y, 6, t["panel"], t["amber"], f'stroke-width="3" class="j" style="animation-delay:{i * .06:.2f}s"') for i, (x, y) in enumerate(P)]
    o.append(f'<g class="hand">{"".join(g)}</g>')
    o.append(rect(52, 26, 206, 2, 0, t["amber"], extra='class="move sc"'))
    o += [text(300, 66, "21 landmarks", 21, "m s"), path("M306 82V108M299 101L306 109L313 101", t["soft"], 2.5),
          text(300, 140, "classifier", 21, "m s"), path("M306 156V178M299 171L306 179L313 171", t["soft"], 2.5),
          text(300, 216, "WATER", 34, "b g", extra='class="b g"').replace('class="b g" text', 'class="b g wd" text', 1).replace(' class="b g">', ">")]
    css = """.hand{transform-box:fill-box;transform-origin:50% 100%;animation:h 3s ease-in-out infinite alternate}@keyframes h{from{transform:rotate(-4deg)}to{transform:rotate(4deg)}}
.j{animation:j 2.4s infinite}@keyframes j{0%,30%,100%{r:6px}12%{r:9px}}
.sc{animation:sc 2.4s linear infinite}@keyframes sc{to{transform:translateY(194px)}}
.wd{animation:wd 4.8s both infinite}@keyframes wd{0%,35%{opacity:.15}45%,95%{opacity:1}100%{opacity:.15}}"""
    return card(t, "Two-way ASL translator", ["Signs to English and speech to signs, fully", "offline and battery powered. Team capstone."],
                "Raspberry Pi 5 \u00b7 MediaPipe \u00b7 Vosk", "".join(o), css)


def card_carcare(t):
    icons = [
        "M-34 -10H-22V-22H10L22 -10H34V20H20L10 30H-16L-24 20H-34ZM-10 -22V-32H-20M-10 -32H4",
        "M-36 -18H36V26H-36ZM-24 -18V-28H-10V-18M10 -18V-28H24V-18M-22 4H-8M8 4H22M15 -3V11",
        "M0 -32C16 -10 24 0 24 12A24 24 0 0 1 -24 12C-24 0 -16 -10 0 -32ZM-10 14A11 11 0 0 0 2 24",
    ]
    names = [("Check engine", "Book a diagnostic"), ("Battery", "Check the charging system"), ("Oil pressure", "Stop and check the oil")]
    css, o = [], []
    for i, (d, (a, b)) in enumerate(zip(icons, names)):
        x = 120 + i * 180
        o.append(f'<g transform="translate({x} 92)">{path(d, t["soft"], 4, extra=f"""class="i{i}" """)}</g>')
        s, e = i * 33.3, (i + 1) * 33.3
        css.append(f".i{i}{{animation:i{i} 9s infinite}}@keyframes i{i}{{0%,{s:.1f}%{{stroke:{t['soft']}}}{s + 5:.1f}%,{e - 3:.1f}%{{stroke:{t['amber']}}}{min(e, 100):.1f}%,100%{{stroke:{t['soft']}}}}}")
        base = "" if i == 0 else ' opacity="0"'
        o.append(f'<g class="n{i}"{base}>{text(300, 180, a, 24, "b", "middle")}{text(300, 210, b, 21, "s", "middle")}</g>')
        css.append(f".n{i}{{animation:n{i} 9s infinite}}@keyframes n{i}{{0%,{s:.1f}%{{opacity:0}}{s + 5:.1f}%,{e - 3:.1f}%{{opacity:1}}{min(e, 100):.1f}%,100%{{opacity:0}}}}")
    o.append(f'<g class="br">{path("M66 60V38H88M152 38H174V60M66 124V146H88M152 146H174V124", t["accent"], 3.5)}</g>')
    css.append(".br{animation:br 9s cubic-bezier(.6,0,.2,1) infinite}@keyframes br{0%,30%{transform:none}35%,63%{transform:translateX(180px)}68%,96%{transform:translateX(360px)}100%{transform:none}}")
    return card(t, "CarCare", ["Explains the light on your dashboard, finds your", "parked car and knows when service is due."],
                "React Native \u00b7 Expo \u00b7 TypeScript", "".join(o), "".join(css))


def card_ckd(t):
    css = ".g1{transform-origin:178px 0;animation:g1 6s cubic-bezier(.2,.7,.2,1) infinite}@keyframes g1{0%{transform:scaleX(0)}25%,100%{transform:none}}"
    o = [text(36, 52, "Same neural network, two machines", 21, "s")]
    for i, (n, v, c) in enumerate((("PC", 87, t["soft"]), ("Pi", 89, t["accent"]))):
        y = 78 + i * 70
        o += [text(36, y + 33, n, 24, "m"), rect(178 - 90, y, 400, 46, 6, t["faint"]),
              rect(88, y, 4 * v, 46, 6, c, extra='class="g1" style="transform-origin:88px 0"'),
              text(564, y + 33, f"{v}%", 26, "b" + (" g" if i else ""), "end")]
        for k in range(1, 10):
            o.append(path(f"M{88 + k * 40} {y}V{y + 46}", t["panel"], 2))
    return card(t, "Kidney disease prediction", ["Can a medical model run on a tiny computer?", "Compared accuracy, runtime and memory."],
                "Python \u00b7 scikit-learn \u00b7 TensorFlow", "".join(o), css)


def card_vug(t):
    o = [rect(40, 34, 236, 168, 14, t["tint"])]
    shapes = [
        (96, 84, "M0 -26L7.6 -8.5L26 -8L11.5 4L16.5 22L0 11.6L-16.5 22L-11.5 4L-26 -8L-7.6 -8.5Z", t["amber"], -12),
        (214, 78, "M0 22C-34 -2 -22 -26 -4 -18Q0 -16 0 -10Q0 -16 4 -18C22 -26 34 -2 0 22Z", t["accent"], 10),
        (118, 158, "M-24 -18H24Q30 -18 30 -12V8Q30 14 24 14H-4L-16 26V14H-24Q-30 14 -30 8V-12Q-30 -18 -24 -18Z", t["ink"], 6),
        (216, 152, "M0 -24A24 24 0 1 1 -.1 -24ZM-9 -6V-2M9 -6V-2M-11 7Q0 17 11 7", t["amber"], -8),
    ]
    css = []
    for i, (x, y, d, c, r) in enumerate(shapes):
        face = i == 3
        o.append(f'<g transform="translate({x} {y}) rotate({r})"><g class="k k{i}">'
                 + path(d, c if face else t["bg"], 3 if face else 4, t["bg"] if face else c) + "</g></g>")
        a = 5 + i * 14
        css.append(f".k{i}{{animation:k{i} 9s infinite}}@keyframes k{i}{{0%,{a}%{{opacity:0;transform:scale(1.5)}}{a + 4}%,96%{{opacity:1;transform:none}}100%{{opacity:0}}}}")
        code = ["#1", "61", "03", "50"][i]
        o.append(f'<g class="h{i}">{text(312 + i * 56, 124, code, 34, "m g")}</g>')
        css.append(f".h{i}{{animation:h{i} 9s infinite}}@keyframes h{i}{{0%,{a + 3}%{{opacity:.12}}{a + 6}%,96%{{opacity:1}}100%{{opacity:.12}}}}")
    o += [text(312, 78, "Link so far", 21, "s"), text(312, 170, "No server, no account.", 21, "s"), text(312, 198, "The link is the data.", 21, "s")]
    return card(t, "VUG Social website", ["Make a sticker card and send it as a link. The", "whole card is packed into the web address."],
                "Astro \u00b7 TypeScript", "".join(o), "".join(css))


def card_iot(t):
    o = [rect(30, 30, 270, 180, 10, t["faint"])]
    o += [circle(98, 88, 16, t["soft"]), path("M70 196V146Q70 114 98 114Q126 114 126 146V196Z", t["soft"], 2, t["soft"]),
          path("M196 118V160H250M196 160V196M250 160V196", t["soft"], 8)]
    o.append(f'<g class="d0">{rect(58, 60, 80, 140, 4, "none", t["accent"], """stroke-width="3" """)}{text(60, 52, "person", 19, "m g")}</g>')
    o.append(f'<g class="d1">{rect(182, 104, 84, 98, 4, "none", t["amber"], """stroke-width="3" """)}{text(184, 96, "chair", 19, "m a")}</g>')
    o.append(path("M316 120H470", t["line"], 3))
    o += [circle(320, 120, 7, t["accent"], extra=f'class="move p" style="animation-delay:{-i * .8}s"') for i in range(3)]
    o += [text(393, 100, "MQTT", 20, "m s", "middle"), rect(478, 76, 86, 64, 8, "none", t["ink"], 'stroke-width="3"'),
          path("M508 158H534M521 142V158", t["ink"], 3), path("M494 118L508 104L520 114L546 92", t["accent"], 3),
          text(521, 192, "host", 20, "m s", "middle")]
    css = """.p{animation:p 2.4s linear infinite}@keyframes p{to{transform:translateX(146px)}}
.d0{animation:d 4s infinite}.d1{animation:d 4s .5s infinite}@keyframes d{0%{opacity:0}8%,92%{opacity:1}100%{opacity:0}}"""
    return card(t, "Camera that reports in", ["Finds objects on the device in real time and", "sends only the results over the network."],
                "Raspberry Pi 4 \u00b7 YOLO \u00b7 MQTT", "".join(o), css)


def card_app(t):
    """Two phones. A hug leaves one, lands on the other, and karma goes up."""
    o, css = [], []
    heart = "M0 22C-34 -2 -22 -26 -4 -18Q0 -16 0 -10Q0 -16 4 -18C22 -26 34 -2 0 22Z"
    for i, x in enumerate((62, 420)):
        o += [rect(x, 22, 118, 240, 18, t["bg"], t["ink"], 'stroke-width="3.5"'),
              rect(x + 42, 32, 34, 6, 3, t["ink"]),
              text(x + 59, 68, ("You", "Friend")[i], 20, "b", "middle")]
    for j, w in enumerate((66, 48)):
        o.append(rect(76, 168 + j * 28, w, 20, 10, t["faint"]))
    o += [rect(434, 168, 90, 20, 10, t["faint"]),
          f'<g class="ty">{rect(434, 196, 58, 26, 13, t["tint"])}'
          + "".join(circle(450 + k * 13, 209, 3.5, t["accent"], extra=f'class="dt" style="animation-delay:{k * .2}s"') for k in range(3)) + "</g>",
          path("M196 122C250 62 350 62 404 122", t["line"], 3, extra='stroke-dasharray="2 10"'),
          text(300, 168, "Karma", 21, "s", "middle"), rect(230, 184, 140, 14, 7, t["faint"]),
          rect(230, 184, 140, 14, 7, t["accent"], extra='class="ka"'),
          f'<g transform="translate(121 118)"><g class="hg">{path(heart, t["bg"], 5, t["accent"])}</g></g>']
    css = """.hg{animation:hg 6s infinite}@keyframes hg{0%{opacity:0;transform:scale(.4)}8%,20%{opacity:1;transform:none}30%{transform:translate(90px,-42px) rotate(-10deg)}38%{transform:translate(179px,-58px)}46%{transform:translate(268px,-42px) rotate(10deg)}56%,94%{opacity:1;transform:translate(358px,0)}100%{opacity:0;transform:translate(358px,0)}}
.ka{transform-origin:230px 0;transform:scaleX(.7);animation:ka 6s infinite}@keyframes ka{0%,54%{transform:scaleX(.45)}64%,96%{transform:scaleX(.7)}100%{transform:scaleX(.45)}}
.ty{animation:ty 6s infinite}@keyframes ty{0%,58%{opacity:0}64%,94%{opacity:1}100%{opacity:0}}
.dt{animation:dt 1s infinite}@keyframes dt{0%,60%,100%{opacity:.35}30%{opacity:1}}"""
    return card(t, "VUG Social app", ["Send virtual hugs to friends or a total stranger,", "on iPhone and Android. Working on it now."],
                "React Native \u00b7 Expo \u00b7 TypeScript", "".join(o), css)


def card_verify(t):
    """A waveform viewer: random inputs go in, the scoreboard checks each result."""
    x0, step, n = 96, 58, 6
    pairs = [(7, -3), (-128, 2), (55, 11), (127, 127), (-9, -14), (0, 86)]
    o = []
    d = f"M{x0} 56"
    for i in range(n * 2):
        x = x0 + i * step / 2
        d += f"V{34 if i % 2 == 0 else 56}H{x + step / 2:g}"
    o += [text(28, 52, "clk", 20, "m s"), path(d, t["soft"], 2.5)]
    for r, (name, vals) in enumerate((("a", [p[0] for p in pairs]), ("b", [p[1] for p in pairs]))):
        y = 92 + r * 44
        o.append(text(28, y + 6, name, 20, "m s"))
        for i, v in enumerate(vals):
            x = x0 + i * step
            o += [path(f"M{x} {y}L{x + 6} {y - 16}H{x + step - 6}L{x + step} {y}L{x + step - 6} {y + 16}H{x + 6}Z", t["accent"], 2, t["tint"]),
                  text(x + step / 2, y + 6, num(v), 18, "m", "middle")]
    o.append(text(28, 194, "check", 20, "m s"))
    css = [".cur{animation:cur 7s linear infinite}@keyframes cur{0%{transform:none}86%,100%{transform:translateX(348px)}}"]
    for i in range(n):
        x = x0 + i * step + step / 2
        a = (i + 1) * 14.3
        o.append(f'<g class="ok{i}">{circle(x + 6, 188, 14, t["accent"])}{path(f"M{x} 188l5 5l8 -10", t["panel"], 3)}</g>')
        css.append(f".ok{i}{{animation:ok{i} 7s infinite}}@keyframes ok{i}{{0%,{a - 1:.1f}%{{opacity:.12}}{a + 1:.1f}%,97%{{opacity:1}}100%{{opacity:.12}}}}")
    o.append(rect(x0, 24, 2, 190, 0, t["amber"], extra='class="move cur"'))
    for i, s in enumerate(("generator", "driver", "monitor", "scoreboard")):
        o.append(text(574, (52, 98, 142, 194)[i], s, 18, "m " + ("g" if i == 3 else "s"), "end"))
    return card(t, "Chip test bench", ["Fires random inputs at a chip design and checks", "every answer itself, corner cases included."],
                "SystemVerilog \u00b7 QuestaSim \u00b7 Shell", "".join(o), "".join(css))


def card_bottling(t):
    """Five bottles pass the camera. The fourth has no cap and drops off the line."""
    o = [rect(0, 184, 600, 22, 0, t["faint"])] + [circle(16 + i * 30, 195, 6, t["line"]) for i in range(20)]
    o += [rect(270, 20, 60, 26, 5, t["ink"]), rect(292, 46, 16, 10, 2, t["ink"]),
          path("M300 58L262 184H338Z", "none", 0, t["tint"], 'class="beam"')]
    css = [".beam{animation:beam 2s infinite}@keyframes beam{0%,55%{opacity:.35}65%,85%{opacity:1}100%{opacity:.35}}"]
    for i in range(5):
        bad = i == 3
        b = [rect(-21, 100, 42, 84, 4, t["panel"], t["ink"], 'stroke-width="3"'), rect(-17, 118, 34, 63, 2, t["amber"], extra='opacity=".7"'),
             rect(-10, 86, 20, 14, 1, t["panel"], t["ink"], 'stroke-width="3"'), rect(-14, 134, 28, 26, 2, t["panel"], t["ink"], 'stroke-width="1.5"')]
        if not bad:
            b.append(rect(-13, 78, 26, 11, 2, t["accent"]))
        mark = path("M-7 -1l5 5l9 -10" if not bad else "M-6 -6L6 6M6 -6L-6 6", t["panel"], 3)
        b.append(f'<g class="mk"><g transform="translate(0 56)">{circle(0, 0, 14, t["amber"] if bad else t["accent"])}{mark}</g></g>')
        o.append(f'<g class="{"bt out" if bad else "bt"}" style="animation-delay:-{i * 2}s">{"".join(b)}</g>')
    css.append(""".bt{transform:translateX(-60px);animation:bt 10s linear infinite}@keyframes bt{0%{transform:translateX(-60px)}100%{transform:translateX(660px)}}
.out{animation-name:out}@keyframes out{0%{transform:translateX(-60px)}66%{transform:translateX(415px)}76%,100%{transform:translate(487px,190px)}}
.mk{animation:mk 10s infinite;animation-delay:inherit}@keyframes mk{0%,51%{opacity:0}53%,100%{opacity:1}}""")
    return card(t, "FPGA bottling line", ["A chip runs the line, a neural network checks", "each bottle. Safety rules proved, not just tested."],
                "SystemVerilog \u00b7 PyTorch \u00b7 OpenCV", "".join(o), "".join(css))


def card_pump(t):
    """Expected and measured flow part ways, and the alarm lights up."""
    exp = [100 + 16 * math.sin(i / 5.2) for i in range(47)]
    gap = [max(0, i - 24) ** 1.55 * 0.75 for i in range(47)]
    line = lambda ys: "M" + "L".join(f"{30 + i * 11.7:.1f} {y:.1f}" for i, y in enumerate(ys))
    mea = [min(212, e + g + (i * 7 % 5 - 2) * 1.3) for i, (e, g) in enumerate(zip(exp, gap))]
    pts = [f"{30 + i * 11.7:.1f} {exp[i]:.1f}" for i in range(24, 47)] + [f"{30 + i * 11.7:.1f} {mea[i]:.1f}" for i in range(46, 23, -1)]
    o = [path("M" + "L".join(pts) + "Z", "none", 0, t["warm"], 'class="ga"'),
         path(line(exp), t["accent"], 3, extra='stroke-dasharray="3 9"'), path(line(mea), t["ink"], 3, extra='pathLength="1" class="me"'),
         text(30, 44, "expected", 20, "m g"), text(30, 178, "measured", 20, "m"),
         f'<g class="al">{rect(356, 22, 214, 40, 20, t["warm"])}{circle(380, 42, 6, t["amber"])}{text(396, 49, "Flow blocked", 21, "b")}</g>']
    css = """.me{stroke-dasharray:1;animation:me 7s linear infinite}@keyframes me{0%{stroke-dashoffset:1}70%,100%{stroke-dashoffset:0}}
.ga{animation:ga 7s infinite}@keyframes ga{0%,58%{opacity:0}74%,100%{opacity:1}}.al{animation:al 7s infinite}@keyframes al{0%,46%{opacity:0}50%,100%{opacity:1}}"""
    return card(t, "Pump digital twin", ["Knows what a healthy pump should read, spots", "faults early and says which one it is."],
                "TensorFlow \u00b7 MQTT \u00b7 Docker", "".join(o), css)


def card_rover(t):
    """A robot crosses three rooms, and each room shows up on its map as it gets there."""
    route = "M70 150L150 96L206 96L300 168L394 168L450 84L536 84"
    rooms = [(24, 182), (206, 188), (394, 182)]
    o = [f'<g class="rm r{i}">{rect(x, 30, w, 184, 0, t["faint"])}</g>' for i, (x, w) in enumerate(rooms)]
    o += [f'<g class="rm r0">{path("M206 30H24V214H206", t["ink"], 5)}{rect(80, 60, 40, 24, 0, t["ink"])}</g>',
          f'<g class="rm r1">{path("M206 30V68M206 124V214M206 30H394M206 214H394", t["ink"], 5)}{rect(286, 74, 44, 44, 0, t["ink"])}</g>',
          f'<g class="rm r2">{path("M394 30V140M394 196V214M394 30H576V214H394", t["ink"], 5)}{rect(480, 136, 50, 28, 0, t["ink"])}</g>',
          path(route, t["accent"], 4, extra='pathLength="1" class="rt"'),
          f'<g class="bot">{circle(0, 0, 15, t["accent"])}{path("M9 0L-6 -7L-3 0L-6 7Z", "none", 0, t["bg"])}</g>']
    css = f""".bot{{offset-path:path("{route}");offset-distance:100%;animation:bot 9s ease-in-out infinite}}@keyframes bot{{0%{{offset-distance:0%}}80%,100%{{offset-distance:100%}}}}
.rt{{stroke-dasharray:1;animation:rt 9s ease-in-out infinite}}@keyframes rt{{0%{{stroke-dashoffset:1}}80%,100%{{stroke-dashoffset:0}}}}
.r1{{animation:r1 9s infinite}}@keyframes r1{{0%,20%{{opacity:0}}28%,100%{{opacity:1}}}}.r2{{animation:r2 9s infinite}}@keyframes r2{{0%,46%{{opacity:0}}54%,100%{{opacity:1}}}}"""
    return card(t, "Robot navigation", ["Maps a building it has never seen, then finds its", "way around. 250 of 250 goals in simulation."],
                "C++20 \u00b7 SLAM \u00b7 WebAssembly", "".join(o), css)


def card_mult(t):
    """The exact columns fade out until half the multiplier is gone. The accuracy stays."""
    o, css = [], []
    for row in range(4):
        for col in range(13 - row * 2 if row else 13):
            place = 12 - col
            if place < row * 2:
                continue
            gone = place < 7
            o.append(rect(34 + col * 26, 40 + row * 40, 19, 28, 4, t["accent"] if not gone else t["line"], extra=f'class="g{6 - place}"' if gone else ""))
    for i in range(7):
        a = 12 + (6 - i) * 6
        css.append(f".g{i}{{animation:g{i} 8s infinite}}@keyframes g{i}{{0%,{a}%{{fill:{t['accent']};opacity:1}}{a + 5}%,92%{{fill:{t['line']};opacity:.55}}100%{{fill:{t['accent']};opacity:1}}}}")
    o += [text(400, 84, "48%", 50, "b"), text(400, 114, "less hardware", 21, "s"), text(400, 172, "97%", 50, "b"), text(400, 202, "digits still right", 21, "s")]
    return card(t, "Approximate multiplier", ["Leaves out the hardware a neural network can do", "without. Checked on every possible input."],
                "SystemVerilog \u00b7 Python \u00b7 Yosys", "".join(o), "".join(css))


def card_computer(t):
    """Wide card. Instructions move through the five stages, one step at a time."""
    W, H = 1200, 400
    names = ["Fetch", "Decode", "Execute", "Memory", "Write back"]
    code = ["lw a0, 0(s1)", "addi s1, s1, 4", "mul a0, a0, a2", "add a1, a1, a0", "bne s1, s2", "sw a1, 0(sp)"]
    o = [rect(7, 7, W - 14, H - 14, 18, t["bg"], t["line"], 'stroke-width="2"'),
         f'<clipPath id="k"><path d="M8 212V25A17 17 0 0 1 25 8H1175A17 17 0 0 1 1192 25V212Z"/></clipPath>',
         f'<g clip-path="url(#k)">{rect(8, 8, 1184, 204, 0, t["panel"])}']
    for i, n in enumerate(names):
        x = 34 + i * 229
        o += [text(x + 4, 52, n, 21, "s"), rect(x, 70, 215, 108, 12, t["faint"], t["line"], 'stroke-width="2"')]
    css = []
    n = len(code)
    for i, c in enumerate(code):
        o.append(f'<g class="ins" style="animation-delay:{-i * 2}s">{rect(48, 98, 187, 52, 8, t["tint"], t["accent"], """stroke-width="2" """)}{text(141, 131, c, 19, "m", "middle")}</g>')
    stops = "".join(f"{k * 100 / n:.2f}%,{(k + .72) * 100 / n:.2f}%{{transform:translateX({229 * k}px);opacity:1}}" for k in range(5))
    css.append(f".ins{{animation:ins {2 * n}s cubic-bezier(.5,0,.2,1) infinite}}@keyframes ins{{{stops}{5 * 100 / n:.2f}%{{transform:translateX(1145px);opacity:0}}{5.1 * 100 / n:.2f}%,99.9%{{transform:translateX(-229px);opacity:0}}}}")
    o += ["</g>", path("M8 212H1192", t["line"], 2), text(34, 264, "A computer from scratch", 32, "b", extra='letter-spacing="-.3"'),
          text(34, 304, "My own RISC-V processor, running an operating system I wrote for it. Five programs at once, live in", 21, "s"),
          text(34, 334, "your browser. Passes all 62 official tests, and 25 million random instructions with no mistakes.", 21, "s"),
          text(34, 372, "SystemVerilog \u00b7 C \u00b7 RISC-V assembly \u00b7 Verilator \u00b7 WebAssembly", 19, "m g")]
    return svg(W, H, t, "A computer from scratch. A RISC-V processor and an operating system, running in your browser.", "".join(css), "\n".join(o))


def card_npu(t):
    """Wide card. The picture is read four pixels at a time while sixteen sums grow together."""
    W, H = 1200, 400
    seven = [(r, c) for r in (2, 3) for c in range(3, 11)] + [(4 + i, 10 - i // 2) for i in range(9)] + [(4 + i, 9 - i // 2) for i in range(9)]
    o = [rect(7, 7, W - 14, H - 14, 18, t["bg"], t["line"], 'stroke-width="2"'),
         '<clipPath id="k"><path d="M8 212V25A17 17 0 0 1 25 8H1175A17 17 0 0 1 1192 25V212Z"/></clipPath>',
         f'<g clip-path="url(#k)">{rect(8, 8, 1184, 204, 0, t["panel"])}', rect(34, 26, 168, 168, 8, t["faint"])]
    o += [rect(34 + c * 12, 26 + r * 12, 11, 11, 1.5, t["ink"]) for r, c in sorted(set(seven))]
    o.append(rect(34, 26, 48, 12, 2, t["amber"], extra='class="scan"'))
    css = [".scan{animation:scan 7s steps(1) infinite}@keyframes scan{" + "".join(f"{i * 80 / 42:.2f}%{{transform:translate({i % 3 * 60}px,{i // 3 * 12}px)}}" for i in range(42)) + "80%,100%{transform:translate(120px,156px)}}",
           ".sum{transform-box:fill-box;transform-origin:bottom;animation:sum 7s cubic-bezier(.3,.6,.4,1) infinite}@keyframes sum{0%,8%{transform:scaleY(.04)}80%,96%{transform:scaleY(1)}100%{transform:scaleY(.04)}}"]
    for i in range(16):
        h = 26 + (i * 53 % 17) / 16 * 132
        o.append(rect(244 + i * 36, 194 - h, 25, h, 3, t["accent"], extra=f'class="sum" style="animation-delay:{(i * 7 % 5) * .05:.2f}s"'))
    o += [text(880, 116, "18x", 84, "b", extra='letter-spacing="-3"'), text(882, 154, "faster than my processor alone", 21, "s"), "</g>",
          path("M8 212H1192", t["line"], 2), text(34, 264, "AI accelerator", 32, "b", extra='letter-spacing="-.3"'),
          text(34, 304, "A small AI chip that plugs into the computer above and reads handwritten digits. Sixteen multipliers work at", 21, "s"),
          text(34, 334, "once and skip every zero. Draw a digit and watch it race the processor.", 21, "s"),
          text(34, 372, "SystemVerilog \u00b7 C \u00b7 PyTorch \u00b7 Verilator", 19, "m g")]
    return svg(W, H, t, "AI accelerator. A small AI chip that reads handwritten digits 18 times faster than the processor it plugs into.", "".join(css), "\n".join(o))


# ---------------------------------------------------------------- stack

LAYERS = [
    ("AI agents", "Voice agents, RAG, workflow automation"),
    ("Apps and web", "TypeScript, Next.js, React Native, Astro"),
    ("Backend and data", "Node.js, PostgreSQL, Firebase, Docker"),
    ("Machine learning", "Python, TensorFlow, MediaPipe, YOLO"),
    ("Embedded", "Raspberry Pi, C, C++, MQTT, Linux"),
    ("Silicon", "Verilog, SystemVerilog, QuestaSim, Quartus"),
]


def stack(t):
    W, H, T = 1200, 716, 9
    CX, HW, HH = 290, 220, 74
    css, o = [], [rect(1, 1, W - 2, H - 2, 20, t["bg"], t["line"], 'stroke-width="2"'),
                  text(560, 76, "From gates to phone calls", 34, "b", extra='letter-spacing="-.4"'),
                  text(560, 110, "I work the whole way up.", 22, "s")]
    n = len(LAYERS)

    def iso(cy, u, v):
        return CX + (u - v) * HW, cy + (u + v - 1) * HH

    def line(cy, pts, close=False):
        return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in (iso(cy, *p) for p in pts)) + ("Z" if close else "")

    def quad(cy, u, v, w, h):
        return line(cy, [(u, v), (u + w, v), (u + w, v + h), (u, v + h)], True)

    for k in range(n - 1, -1, -1):
        cy = 146 + k * 88
        order = n - 1 - k
        a = 4 + order * 13
        plate = line(cy, [(0, 0), (1, 0), (1, 1), (0, 1)], True)
        side = (f"M{CX - HW} {cy}L{CX} {cy + HH}L{CX + HW} {cy}V{cy + 10}L{CX} {cy + HH + 10}L{CX - HW} {cy + 10}Z")
        m = []
        c = f'class="z{k}"'
        if k == 5:
            for i in range(7):
                for j in range(7):
                    if (i * 3 + j * 5) % 4:
                        m.append(path(quad(cy, .12 + i * .11, .12 + j * .11, .08, .08), t["soft"], 1.5, extra=c))
        elif k == 4:
            m.append(path(quad(cy, .36, .36, .28, .28), t["soft"], 2.5, extra=c))
            for i in range(4):
                p = .4 + i * .067
                m.append(path(line(cy, [(.36, p), (.12, p)]) + line(cy, [(.64, p), (.88, p)])
                              + line(cy, [(p, .36), (p, .12)]) + line(cy, [(p, .64), (p, .88)]), t["soft"], 2, extra=c))
        elif k == 3:
            cols = [[.3, .5, .7], [.2, .4, .6, .8], [.35, .65]]
            for q in range(2):
                for p1 in cols[q]:
                    for p2 in cols[q + 1]:
                        m.append(path(line(cy, [(.2 + q * .3, p1), (.5 + q * .3, p2)]), t["soft"], 1.2, extra=c))
            for q, col in enumerate(cols):
                for p1 in col:
                    x, y = iso(cy, .2 + q * .3, p1)
                    m.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="8" ry="5" fill="{t["panel"]}" stroke="{t["soft"]}" stroke-width="2" {c}/>')
        elif k == 2:
            for i in range(5):
                for j, w in enumerate((.16, .3, .2)):
                    m.append(path(quad(cy, .14 + (0, .2, .54)[j], .14 + i * .15, w, .1), t["soft"], 1.5, extra=c))
        elif k == 1:
            m.append(path(quad(cy, .12, .14, .46, .7) + line(cy, [(.12, .26), (.58, .26)]), t["soft"], 2, extra=c))
            m.append(path(quad(cy, .68, .3, .2, .5) + line(cy, [(.74, .74), (.82, .74)]), t["soft"], 2, extra=c))
        else:
            for i in range(15):
                h = .06 + (i * 7 % 11) / 11 * .28
                m.append(path(line(cy, [(.13 + i * .053, .5 - h), (.13 + i * .053, .5 + h)]), t["soft"], 4, extra=c))
        o.append(path(side, t["line"], 1.5, t["line"]))
        o.append(path(plate, t["line"], 2, t["panel"], c.replace("z", "pl")))
        o += m
        hot = f"{a}%,{a + 9}%"
        css.append(f".z{k}{{animation:z{k} {T}s infinite}}@keyframes z{k}{{0%,{a - 3}%{{stroke:{t['soft']}}}{hot}{{stroke:{t['accent']}}}{a + 16}%,100%{{stroke:{t['soft']}}}}}"
                   f".pl{k}{{animation:pl{k} {T}s infinite}}@keyframes pl{k}{{0%,{a - 3}%{{stroke:{t['line']}}}{hot}{{stroke:{t['accent']}}}{a + 16}%,100%{{stroke:{t['line']}}}}}"
                   f".t{k}{{animation:t{k} {T}s infinite}}@keyframes t{k}{{0%,{a - 3}%{{fill:{t['ink']}}}{hot}{{fill:{t['accent']}}}{a + 16}%,100%{{fill:{t['ink']}}}}}")
    for k, (name, items) in enumerate(LAYERS):
        cy = 146 + k * 88
        ly = 176 + k * 88
        o += [path(f"M{CX + HW + 4} {cy}H526L{526 + 18} {ly - 8}H550", t["line"], 2),
              text(562, ly, name, 26, f"b t{k}"), text(562, ly + 30, items, 21, "s")]
    return svg(W, H, t, "Stack, from the bottom up: " + "; ".join(f"{a}: {b}" for a, b in reversed(LAYERS)), "".join(css), "\n".join(o))


# ---------------------------------------------------------------- run

def parse(title):
    m = re.fullmatch(r"run\s+([+-]?\d{1,3})\s*[x*]\s*([+-]?\d{1,3})", title.strip().lower().replace("\u00d7", "x").replace("\u2212", "-"), re.ASCII)
    if not m:
        return None
    a, b = int(m[1]), int(m[2])
    return (a, b) if -128 <= a <= 127 and -128 <= b <= 127 else None


def main():
    state = json.loads(STATE.read_text())
    only_chip = sys.argv[1:] == ["run"]
    if only_chip:
        pair = parse(os.environ["RUN_TITLE"])
        if not pair:
            print("I need two whole numbers from -128 to 127, with a title like `run 57 x -83`.")
            return 2
        who = re.sub(r"[^A-Za-z0-9-]", "", os.environ["RUN_ACTOR"])[:39] or "someone"
        state["total"] += 1
        state["runs"] = [{"who": who, "a": pair[0], "b": pair[1]}, *state["runs"]][:4]
        STATE.write_text(json.dumps(state, indent=2) + "\n")
        r = booth.multiply(*pair)
        print(f"**{pair[0]} x {pair[1]}**\n\n| | |\n|---|---|\n| Chip says | {r['approx']:,} |\n| Exact answer | {r['exact']:,} |\n"
              f"| Off by | {abs(r['approx'] - r['exact'])} |\n| Booth digits, low to high | {', '.join(map(str, r['digits']))} |\n\n"
              "Your run is on the profile now. GitHub can take a few minutes to show the new picture.")
    pages = {"chip": lambda t: chip(t, state)}
    if not only_chip:
        pages |= {"hero": hero, "button": button, "stack": stack, "card-hiantra": card_hiantra, "card-asl": card_asl,
                  "card-carcare": card_carcare, "card-ckd": card_ckd, "card-vug": card_vug, "card-iot": card_iot,
                  "card-app": card_app, "card-verify": card_verify,
                  "card-bottling": card_bottling, "card-pump": card_pump, "card-rover": card_rover, "card-mult": card_mult, "card-computer": card_computer, "card-npu": card_npu}
    for theme, t in THEMES.items():
        for name, draw in pages.items():
            out = ROOT / "assets" / theme / f"{name}.svg"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(draw(t), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
