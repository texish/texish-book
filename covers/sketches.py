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
def mix(a, b, t):
    """The colour a share `t` of the way from `a` to `b`."""
    v = lambda c: [int(c[k:k + 2], 16) for k in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * min(1, max(0, t))):02x}" for x, y in zip(v(a), v(b)))


def boxes(name, top, count):
    """A paragraph that begins as text and ends as what texish makes of it. Every measure in it is the true one."""
    f = garamond("Regular")
    text = ("A page of type is made of boxes and glue. Every letter is a box with a width, a height and a "
            "depth, and the letters stand side by side to make a word. Between the words lies the glue, which "
            "can stretch or shrink a little, so that a line comes out exactly as wide as the page asks. "
            "Texish looks at a whole paragraph before it breaks a single line, and chooses the breaks that "
            "leave the glue most nearly at rest. The lines are boxes too, stacked one below another with glue "
            "between them, until the page is full and becomes a box itself.")
    size, x0, width, lead = 27.0, 42, 444, 40
    paper, cream, blue, orange = "#12263f", "#fdf6e3", "#86b4e0", "#f2784b"
    k = size / f.upem
    adv = lambda w: sum(f.advance(c) for c in w) * k
    words, space = text.split(), f.advance(" ") * k
    n = len(words)

    # the breaks of least cost, the glue of a space giving half its width and a third
    def ratio(ws, last):
        gaps = max(1, len(ws) - 1)
        change = width - sum(map(adv, ws)) - space * (len(ws) - 1)
        if last and change >= 0:
            return 0
        return change / gaps / (space / 2 if change > 0 else space / 3)
    best = [(0.0, 0)] + [(math.inf, 0)] * n
    for j in range(1, n + 1):
        for i in range(j - 1, -1, -1):
            r = ratio(words[i:j], j == n)
            if r < -1:
                break
            cost = best[i][0] + (10 + 100 * abs(r) ** 3) ** 2
            if cost < best[j][0]:
                best[j] = (cost, i)
    lines, j = [], n
    while j:
        i = best[j][1]
        lines.insert(0, words[i:j]); j = i
    print(len(lines), "lines;", " / ".join(" ".join(l) for l in lines))
    whole = count >= len(lines)     # whether the last line drawn is that of the paragraph
    lines = lines[:count]

    out = []
    say = lambda x, y, anchor, t, words, pt=6.5: out.append(
        f"\\at anchor:{anchor} {{{x:.2f} {y:.2f}}}{{\\font ebgaramond {pt} italic \\color{{{mix(paper, orange, t)}}}{{{words}}}}}")
    for row, ws in enumerate(lines):
        t = row / (count - 1)           # from text to construction
        late = (t - 0.5) / 0.5          # what comes only in the lower half
        y = top - lead * row
        ending = whole and row == count - 1
        gap = space if ending else (width - sum(map(adv, ws))) / (len(ws) - 1)
        letter, box, glue = mix(cream, paper, 0.74 * t ** 1.3), mix(paper, blue, t ** 1.2), mix(paper, orange, t ** 1.1)
        if late > 0:
            out.append(f"\\stroke{{{mix(paper, orange, 0.75 * late)}}}\\linewidth{{0.4}}\\line{{{x0 - 12} {y:.2f} {x0 + width + 12} {y:.2f}}}")
            r = ratio(ws, ending)
            say(x0 + width + 15, y, "west", late, f"b = {round(100 * abs(r) ** 3)}", 8)
        x = x0
        for w_i, w in enumerate(ws):
            for c in w:
                a = f.advance(c) * k
                _, lo, _, hi = f.box(c)
                if row:
                    out.append(f"\\stroke{{{box}}}\\linewidth{{0.7}}\\rect{{{x + 0.4:.2f} {y + min(lo, 0) * k:.2f} {a - 0.8:.2f} {(max(hi, 0) - min(lo, 0)) * k:.2f}}}")
                out.append(f"\\at anchor:baseline {{{x:.2f} {y:.2f}}}{{\\font ebgaramond {size} regular \\color{{{letter}}}{{{c}}}}}")
                x += a
            if w_i < len(ws) - 1:
                if row:
                    m = 36
                    pts = [(x + 0.6, y + 5)]
                    for q in range(m + 1):
                        u = q / m
                        pts.append((x + 1.2 + (gap - 2.4) * u, y + 5 + 3.4 * math.sin(6 * math.pi * u)))
                    pts.append((x + gap - 0.6, y + 5))
                    out.append(f"\\stroke{{{glue}}}\\linewidth{{0.9}}\\polyline{{" + " ".join(f"{u:.2f} {v:.2f}" for u, v in pts) + "}")
                    if late > 0.3:
                        say(x + gap / 2, y - 6.5, "center", (late - 0.3) / 0.7, f"{gap:.1f}", 6)
                x += gap
        if ending:                      # the endless glue that fills the line
            m, room = 160, x0 + width - x
            pts = [(x + 2 + (room - 3) * q / m, y + 5 + 3.4 * math.sin(20 * math.pi * q / m)) for q in range(m + 1)]
            out.append(f"\\stroke{{{orange}}}\\linewidth{{0.9}}\\polyline{{" + " ".join(f"{u:.2f} {v:.2f}" for u, v in pts) + "}")
            say(x + room / 2, y - 6.5, "center", 1, "0pt plus 1fil", 7)
    # the last line is measured as a box of its own, and its distance from the line above
    y = top - lead * (count - 1)
    low, high = y - 0.29 * size, y + 0.72 * size
    out.append(f"\\stroke{{{orange}}}\\linewidth{{0.6}}\\dash{{2 2}}\\rect{{{x0 - 3} {low - 3:.2f} {width + 6} {high - low + 6:.2f}}}\\linetype{{solid}}")
    out.append(f"\\arrow size:4 heads:both {{{x0} {low - 13:.2f} {x0 + width} {low - 13:.2f}}}")
    out.append(f"\\nostroke\\fill{{{paper}}}\\rect{{{x0 + width / 2 - 36} {low - 18:.2f} 72 10}}")
    say(x0 + width / 2, low - 13, "center", 1, f"hsize = {width}pt", 8.5)
    out.append(f"\\stroke{{{orange}}}\\linewidth{{0.6}}\\arrow size:4 heads:both {{{x0 - 17} {y:.2f} {x0 - 17} {y + lead:.2f}}}")
    say(x0 - 21, y + lead / 2, "east", 1, f"{lead}", 8.5)
    write(name, out)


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
boxes("boxes.texish", 468, 10)
boxes("back-paragraph.texish", 590, 12)
case()
