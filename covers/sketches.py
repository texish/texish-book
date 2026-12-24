"""Draws the computed parts of the front cover and of the three sketches it was chosen from, each as a file of texish
drawing commands in this directory.

    python3 covers/sketches.py <font tree>
"""
import math, os, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, "..", "tools"))
from letters import Font, path, segments

W, H = 540, 666
garamond = lambda cut: Font(os.path.join(sys.argv[1], "EB_Garamond/static/EBGaramond-" + cut + ".ttf"))


def write(name, lines):
    with open(os.path.join(here, name), "w") as f:
        f.write("\n".join(lines) + "\n")


# ---- One: a letter and its construction ----------------------------------------
def letter(name, ink, red, paper):
    f, ch = garamond("Italic"), "&"
    s = 0.555
    x0, y0 = 6, 150
    at = lambda x, y: (x0 + s * x, y0 + s * y)
    shape = f.contours(ch)
    out = []
    right, adv = 540, f.advance(ch)
    # the lines the letter stands between, and its own box
    out.append(f"\\stroke{{{red}}}\\linewidth{{0.5}}")
    for y, label in ((0, "baseline"), (400, "x-height"), (650, "cap height")):
        _, v = at(0, y)
        out.append(f"\\line{{0 {v:.2f} {W} {v:.2f}}}")
        out.append(f"\\at anchor:southwest {{{14} {v + 2:.2f}}}{{\\font ebgaramond 9 italic \\color{{{red}}}{{{label}}}}}")
    out.append("\\dash{2 3}")
    for x in (0, adv):
        u, _ = at(x, 0)
        out.append(f"\\line{{{u:.2f} {y0 - 40} {u:.2f} {y0 + 420}}}")
    out.append("\\linetype{solid}")
    p = path(shape, at)
    # solid at the left, then in thinner and thinner slats
    edge = 232
    slats = [(0, edge)]
    x, n = edge, 15
    for i in range(n):
        width = 9.0 * (1 - (i + 0.5) / n)
        x += 10.5
        slats.append((x - width, width))
    out.append("\\group{\\clip{" + " ".join(f"\\rect{{{a:.2f} 0 {b:.2f} {H}}}" for a, b in slats) + "}")
    out.append(f"\\nostroke\\fill{{{ink}}}\\path{{{p}}}}}")
    # the outline, and the points that shape it, where the ink is going or gone
    out.append(f"\\group{{\\clip{{\\rect{{{edge} 0 {W} {H}}}}}\\nofill\\stroke{{{ink}}}\\linewidth{{0.9}}\\path{{{p}}}}}")
    handles, on, off = [], set(), set()
    for c in shape:
        for a, q, b in segments(c):
            if q is None:
                ends = (a, b)
            else:
                ends = (a, b)
                if at(*q)[0] > edge + 60:
                    off.add(q)
                    handles += [(a, q), (q, b)]
            for e in ends:
                if at(*e)[0] > edge + 60:
                    on.add(e)
    out.append(f"\\stroke{{{red}}}\\linewidth{{0.4}}")
    for a, b in handles:
        (ax, ay), (bx, by) = at(*a), at(*b)
        out.append(f"\\line{{{ax:.2f} {ay:.2f} {bx:.2f} {by:.2f}}}")
    out.append(f"\\fill{{{paper}}}\\linewidth{{0.6}}")
    for q in sorted(off):
        u, v = at(*q)
        out.append(f"\\circle{{{u:.2f} {v:.2f} 1.7}}")
    out.append(f"\\nostroke\\fill{{{red}}}")
    for q in sorted(on):
        u, v = at(*q)
        out.append(f"\\rect{{{u - 1.6:.2f} {v - 1.6:.2f} 3.2 3.2}}")
    write(name, out)


# ---- Two: boxes and glue -------------------------------------------------------
def boxes():
    f = garamond("Regular")
    text = ("A page of type is made of boxes and glue. Every letter is a box with a width, a height and a "
            "depth, and the letters stand side by side to make a word. Between the words lies the glue, which "
            "can stretch or shrink a little, so that a line comes out exactly as wide as the page asks. "
            "Texish looks at the whole paragraph before it breaks a single line, and it chooses the breaks that "
            "leave the glue most nearly at rest. The lines are boxes too, and glue lies between them, until the "
            "page is full and becomes a box itself.")
    size, x0, width, lead = 27.0, 48, 444, 41
    k = size / f.upem
    adv = lambda w: sum(f.advance(c) for c in w) * k
    words, space = text.split(), f.advance(" ") * k
    n = len(words)
    best = [(0.0, 0)] + [(math.inf, 0)] * n
    for j in range(1, n + 1):
        for i in range(j - 1, -1, -1):
            natural = sum(map(adv, words[i:j])) + space * (j - i - 1)
            if natural > width + space * 0.33 * (j - i - 1):
                break
            r = 0 if j == n else (width - natural) / max(1, j - i - 1) / space
            cost = best[i][0] + (1 + 100 * abs(r) ** 3) ** 2
            if cost < best[j][0]:
                best[j] = (cost, i)
    lines, j = [], n
    while j:
        i = best[j][1]
        lines.insert(0, words[i:j]); j = i
    out, top = [], 468
    lines = lines[:10]
    real = 4
    for row, ws in enumerate(lines):
        y = top - lead * row
        gap = (width - sum(map(adv, ws))) / (len(ws) - 1)
        x = x0
        for w_i, w in enumerate(ws):
            for c in w:
                a = f.advance(c) * k
                _, lo, _, hi = f.box(c)
                if row != real:
                    out.append(f"\\stroke{{#4f7299}}\\linewidth{{0.6}}\\rect{{{x + 0.5:.2f} {y + min(lo, 0) * k:.2f} {a - 1:.2f} {(max(hi, 0) - min(lo, 0)) * k:.2f}}}")
                shade = "#fdf6e3" if row == real else "#b9cde2"
                out.append(f"\\at anchor:baseline {{{x:.2f} {y:.2f}}}{{\\font ebgaramond {size} regular \\color{{{shade}}}{{{c}}}}}")
                x += a
            if w_i < len(ws) - 1:
                if row != real:
                    turns, m = 3, 36
                    lead_in = 1.2
                    pts = [(x + 0.6, y + 5)]
                    for q in range(m + 1):
                        t = q / m
                        pts.append((x + lead_in + (gap - 2 * lead_in) * t, y + 5 + 3.6 * math.sin(2 * math.pi * turns * t)))
                    pts.append((x + gap - 0.6, y + 5))
                    out.append("\\stroke{#f2784b}\\linewidth{1}\\polyline{" + " ".join(f"{u:.2f} {v:.2f}" for u, v in pts) + "}")
                x += gap
    write("boxes.texish", out)
    print(len(lines), "lines;", " / ".join(" ".join(l) for l in lines))


# ---- Three: the compositor's case ----------------------------------------------
def case():
    # column, row (from the top), columns wide, rows high, typeface, size, character, red
    cells = [
        (0, 0, 2, 2, "ebgaramond", 96, "g", 0), (2, 0, 1, 1, "chess", 40, "♞", 0), (3, 0, 1, 1, "lmmath", 34, "∫", 0),
        (4, 0, 2, 1, "amiri", 44, "ع", 1), (2, 1, 1, 1, "ebgaramond", 40, "fi", 0), (3, 1, 1, 1, "hebrew", 40, "א", 0),
        (4, 1, 1, 1, "cjkjp", 38, "字", 0), (5, 1, 1, 1, "ebgaramond", 40, "?", 0),
        (0, 2, 1, 1, "devanagari", 38, "क", 0), (1, 2, 1, 1, "ebgaramond", 42, "§", 1),
        (0, 3, 1, 1, "ebgaramond", 44, "&", 0), (1, 3, 1, 1, "ethiopic", 36, "ሀ", 0),
        (4, 2, 0, 0, "", 0, "", 0),
        (0, 5, 1, 1, "lmmath", 36, "∑", 0), (1, 5, 1, 1, "tamil", 32, "அ", 0), (2, 5, 1, 1, "RESISTOR", 0, "", 0),
        (3, 5, 1, 1, "ebgaramond", 42, "¶", 0), (4, 5, 2, 2, "bravura", 64, "\U0001D11E", 0),
        (0, 6, 1, 1, "greek", 40, "Ω", 0), (1, 6, 1, 1, "RING", 0, "", 0), (2, 6, 1, 1, "bengali", 34, "ক", 1),
        (3, 6, 1, 1, "ebgaramond", 42, "ß", 0),
    ]
    cw, rh, x0, top, g = 78, 78, 36, 606, 3
    out = []
    def cell(c, r, w, h, fill="#f3e9d2"):
        x, y = x0 + c * cw, top - (r + h) * rh
        out.append(f"\\nostroke\\fill{{#1f140c}}\\rect{{{x + g} {y + g} {w * cw - 2 * g} {h * rh - 2 * g}}}")
        out.append(f"\\fill{{{fill}}}\\rect{{{x + g + 2.5} {y + g} {w * cw - 2 * g - 2.5} {h * rh - 2 * g - 2.5}}}")
        return x + g + 1.25 + (w * cw - 2 * g) / 2, y + g - 1.25 + (h * rh - 2 * g) / 2
    faces = {"chess": "chess", "bravura": "bravura", "greek": "newcm", "lmmath": "newcm"}
    for c, r, w, h, face, size, ch, red in cells:
        if not w:
            continue
        x, y = cell(c, r, w, h)
        ink = "#b3261e" if red else "#1d1a16"
        if face == "RESISTOR":
            z = [(-26, 0), (-16, 0)] + [(-13.5 + 5.4 * i, 7 if i % 2 == 0 else -7) for i in range(6)] + [(16, 0), (26, 0)]
            out.append(f"\\nofill\\stroke{{{ink}}}\\linewidth{{1.8}}\\linejoin{{round}}\\polyline{{" + " ".join(f"{x + a:.1f} {y + b:.1f}" for a, b in z) + "}")
        elif face == "RING":
            z = [(x + 20 * math.cos(math.radians(90 + 60 * i)), y + 20 * math.sin(math.radians(90 + 60 * i))) for i in range(6)]
            out.append(f"\\nofill\\stroke{{{ink}}}\\linewidth{{1.8}}\\linejoin{{round}}\\polygon{{" + " ".join(f"{a:.1f} {b:.1f}" for a, b in z) + f"}}\\circle{{{x:.1f} {y:.1f} 11.5}}")
        else:
            out.append(f"\\at anchor:center {{{x:.2f} {y:.2f}}}{{\\font {faces.get(face, face)} {size} regular \\color{{{ink}}}{{{ch}}}}}")
    x, y = cell(2, 2, 4, 3, "#fbf6ea")
    out.append(f"\\coordinate{{casetitle}}{{{x:.2f} {y:.2f}}}")
    x, y = cell(0, 4, 2, 1)
    out.append(f"\\at anchor:center {{{x:.2f} {y:.2f}}}{{\\font ebgaramond 25 regular \\color{{#1d1a16}}{{“ ” — … ’}}}}")
    write("case.texish", out)


letter("letter.texish", "#14213d", "#d1402f", "#f6f1e6")
letter("front-letter.texish", "#fdf6e3", "#f2784b", "#12263f")
boxes()
case()
