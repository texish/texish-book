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
def mix(a, b, t):
    """The colour a share `t` of the way from `a` to `b`."""
    v = lambda c: [int(c[k:k + 2], 16) for k in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * min(1, max(0, t))):02x}" for x, y in zip(v(a), v(b)))


def letter(name, ink, red, paper, detail=None):
    """An ampersand that goes from ink to its construction. `detail`, a colour, adds the grid of the font's units, the
    curvature of the outline, and the numbers."""
    f, ch = garamond("Italic"), "&"
    s = 0.555
    x0, y0 = 6, 150
    at = lambda x, y: (x0 + s * x, y0 + s * y)
    shape = f.contours(ch)
    out = []
    adv = f.advance(ch)
    say = lambda u, v, anchor, pt, colour, words: out.append(
        f"\\at anchor:{anchor} {{{u:.2f} {v:.2f}}}{{\\font ebgaramond {pt} italic \\color{{{colour}}}{{{words}}}}}")
    left, low, right, high = f.box(ch)
    edge = 232
    if detail:
        # the grid the letter is drawn on, coming up out of the paper from left to right
        middle, parts = at(0, 330)[1], 18
        def tone(u, v, most):
            across = max(0, (u - edge) / (W - edge)) ** 0.8
            return mix(paper, detail, most * across * max(0, 1 - (abs(v - middle) / 330) ** 3))
        for step, width, most in ((10, 0.2, 0.14), (50, 0.35, 0.34)):
            for g in range(-300, 1000, step):
                if step == 10 and g % 50 == 0:
                    continue
                u, v = at(g, g)
                out.append(f"\\linewidth{{{width}}}")
                for k in range(parts):
                    if edge < u < W:
                        a, b = H * k / parts, H * (k + 1) / parts
                        out.append(f"\\stroke{{{tone(u, (a + b) / 2, most)}}}\\line{{{u:.2f} {a:.2f} {u:.2f} {b:.2f}}}")
                    if 0 < v < H:
                        a, b = edge + (W - edge) * k / parts, edge + (W - edge) * (k + 1) / parts
                        out.append(f"\\stroke{{{tone((a + b) / 2, v, most)}}}\\line{{{a:.2f} {v:.2f} {b:.2f} {v:.2f}}}")
    # the lines the letter stands between, and its own box
    for y, label in ((0, "baseline"), (400, "x-height"), (650, "cap height")):
        _, v = at(0, y)
        out.append(f"\\stroke{{{red}}}\\linewidth{{0.5}}\\line{{0 {v:.2f} {W} {v:.2f}}}")
        say(14, v + 2, "southwest", 9, red, label)
        if detail:
            say(W - 6, v + 2, "southeast", 8, red, y)
    out.append(f"\\stroke{{{red}}}\\linewidth{{0.5}}\\dash{{2 3}}")
    for x in (0, adv):
        u, _ = at(x, 0)
        out.append(f"\\line{{{u:.2f} {y0 - 40} {u:.2f} {y0 + 420}}}")
    out.append("\\linetype{solid}")
    if detail:
        # the width the letter takes in a line, and how far the ink reaches
        for a, b, v, words in ((0, adv, y0 - 34, f"advance {adv}"), (left, right, y0 - 20, f"ink {left} to {right}")):
            (ua, _), (ub, _) = at(a, 0), at(b, 0)
            out.append(f"\\stroke{{{red}}}\\linewidth{{0.5}}\\arrow size:4 heads:both {{{ua:.2f} {v} {ub:.2f} {v}}}")
            half = 4 + 2.1 * len(words)
            mid = (ua + ub) / 2
            out.append(f"\\nostroke\\fill{{{paper}}}\\rect{{{mid - half:.2f} {v - 5} {2 * half:.2f} 10}}")
            say(mid, v, "center", 9, red, words)
        # the curvature: from the outline, a hair as long as the curve is tight there
        # there, on the outer side of the bend; the small ends of the strokes are left out, where it is all hairs
        runs = []
        for c in shape:
            run = []
            for a, q, b in segments(c):
                length = 0 if q is None else math.dist(a, q) + math.dist(q, b)
                if length < 48:
                    runs.append(run); run = []
                    continue
                ax, ay, bx, by = a[0] - 2 * q[0] + b[0], a[1] - 2 * q[1] + b[1], q[0] - a[0], q[1] - a[1]
                m = max(3, round(length / 6))
                for k in range(m):
                    t = (k + 0.5) / m
                    dx, dy = 2 * (bx + ax * t), 2 * (by + ay * t)
                    speed = math.hypot(dx, dy)
                    bend = (dx * 2 * ay - dy * 2 * ax) / speed ** 3
                    run.append((*at(a[0] + 2 * bx * t + ax * t * t, a[1] + 2 * by * t + ay * t * t), dy / speed, -dx / speed, bend))
            runs.append(run)
        out.append("\\nofill")
        for run in runs:
            rim = []
            for k, (u, v, nx, ny, _) in enumerate(run):
                near = [g[4] for g in run[max(0, k - 4):k + 5]]     # evened out over the joins of the curves
                grow = min(1, max(0, (u - edge - 60) / 150))
                reach = 3900 * sum(near) / len(near) * grow
                eu, ev = u + reach * nx, v + reach * ny
                rim.append((eu, ev))
                out.append(f"\\stroke{{{mix(paper, detail, 0.75 * grow)}}}\\linewidth{{0.35}}\\line{{{u:.2f} {v:.2f} {eu:.2f} {ev:.2f}}}")
            for k in range(1, len(rim)):
                grow = min(1, max(0, (run[k][0] - edge - 60) / 150))
                (a, b), (c, d) = rim[k - 1], rim[k]
                out.append(f"\\stroke{{{mix(paper, detail, grow)}}}\\linewidth{{0.6}}\\line{{{a:.2f} {b:.2f} {c:.2f} {d:.2f}}}")
    p = path(shape, at)
    # solid at the left, then in thinner and thinner slats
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
    handles, on, off, outline = [], set(), set(), []
    for c in shape:
        for a, q, b in segments(c):
            m = q or ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
            for k in range(1, 12):
                t = k / 12
                outline.append(at(*((1 - t) ** 2 * a[z] + 2 * t * (1 - t) * m[z] + t * t * b[z] for z in (0, 1))))
            if q is not None and at(*q)[0] > edge + 60:
                off.add(q)
                handles += [(a, q), (q, b)]
            for e in (a, b):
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
    if detail:
        # where the points are, in the font's units, for those with room for it: on the side away from the ink
        taken = []
        for c in shape:
            pieces = segments(c)
            for a, q, b in pieces:
                u, v = at(*a)
                dx, dy = (q or b)[0] - a[0], (q or b)[1] - a[1]
                size = math.hypot(dx, dy)
                if u < 320 or size < 14:
                    continue
                nx, ny = -dy / size, dx / size
                words = f"{a[0]:g}, {a[1]:g}"
                wide = 2.9 * len(words)
                lu, lv = u + 6 * nx, v + 6 * ny
                x = lu if nx > 0.35 else lu - wide if nx < -0.35 else lu - wide / 2
                y = lv - 4 + 3 * ny
                spot = (x - 2, y - 1, x + wide + 2, y + 8)
                clear = all(not (spot[0] - 2 < e < spot[2] + 2 and spot[1] - 2 < g < spot[3] + 2) or (e, g) == (u, v)
                            for e, g in [at(*h) for h in on | off] + outline)
                if spot[2] < W - 4 and clear and all(spot[0] > t[2] or t[0] > spot[2] or spot[1] > t[3] or t[1] > spot[3] for t in taken):
                    taken.append(spot)
                    say(x, y + 3.5, "west", 6.5, mix(paper, ink, 0.85), words)
    write(name, out)


# ---- Two: boxes and glue -------------------------------------------------------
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
letter("front-letter.texish", "#fdf6e3", "#f2784b", "#12263f", "#86b4e0")
boxes("boxes.texish", 468, 10)
boxes("back-paragraph.texish", 590, 12)
case()
