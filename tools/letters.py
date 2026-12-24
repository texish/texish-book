"""Read the outlines and measures of letters out of a TrueType font, with nothing but the standard library."""
import struct


class Font:
    def __init__(self, file):
        self.d = d = open(file, "rb").read()
        n = struct.unpack_from(">H", d, 4)[0]
        self.t = {}
        for i in range(n):
            tag, _, off, length = struct.unpack_from(">4sIII", d, 12 + 16 * i)
            self.t[tag.decode()] = off
        self.upem = struct.unpack_from(">H", d, self.t["head"] + 18)[0]
        self.long = struct.unpack_from(">h", d, self.t["head"] + 50)[0]
        self.nh = struct.unpack_from(">H", d, self.t["hhea"] + 34)[0]
        self.cmap = self._cmap()

    def _cmap(self):
        d, o = self.d, self.t["cmap"]
        out = {}
        for i in range(struct.unpack_from(">H", d, o + 2)[0]):
            s = o + struct.unpack_from(">HHI", d, o + 4 + 8 * i)[2]
            if struct.unpack_from(">H", d, s)[0] == 4:
                c = struct.unpack_from(">H", d, s + 6)[0] // 2
                ends, starts = s + 14, s + 16 + 2 * c
                deltas, ranges = starts + 2 * c, starts + 4 * c
                for k in range(c):
                    e, b, dl, r = (struct.unpack_from(">H", d, x + 2 * k)[0] for x in (ends, starts, deltas, ranges))
                    for ch in range(b, min(e, 0xFFFE) + 1):
                        g = (ch + dl) & 0xFFFF
                        if r:
                            g = struct.unpack_from(">H", d, ranges + 2 * k + r + 2 * (ch - b))[0]
                            g = (g + dl) & 0xFFFF if g else 0
                        if g:
                            out[ch] = g
        return out

    def advance(self, ch):
        g = min(self.cmap[ord(ch)], self.nh - 1)
        return struct.unpack_from(">H", self.d, self.t["hmtx"] + 4 * g)[0]

    def _at(self, g):
        o = self.t["loca"]
        f = (lambda i: struct.unpack_from(">I", self.d, o + 4 * i)[0]) if self.long else (
            lambda i: 2 * struct.unpack_from(">H", self.d, o + 2 * i)[0])
        return self.t["glyf"] + f(g), f(g + 1) - f(g)

    def box(self, ch):
        o, n = self._at(self.cmap[ord(ch)])
        return struct.unpack_from(">hhhh", self.d, o + 2) if n else (0, 0, 0, 0)

    def contours(self, ch):
        """Lists of (x, y, on the curve) in font units."""
        return self._contours(self.cmap[ord(ch)])

    def _contours(self, g):
        d = self.d
        o, n = self._at(g)
        if not n:
            return []
        nc = struct.unpack_from(">h", d, o)[0]
        p = o + 10
        if nc < 0:
            out = []
            while True:
                fl, sub = struct.unpack_from(">HH", d, p)
                p += 4
                if fl & 1:
                    dx, dy = struct.unpack_from(">hh", d, p); p += 4
                else:
                    dx, dy = struct.unpack_from(">bb", d, p); p += 2
                assert not fl & 0xC8, "a scaled component"
                out += [[(x + dx, y + dy, c) for x, y, c in k] for k in self._contours(sub)]
                if not fl & 0x20:
                    return out
        ends = struct.unpack_from(f">{nc}H", d, p)
        p += 2 * nc
        p += 2 + struct.unpack_from(">H", d, p)[0]
        count, flags = ends[-1] + 1, []
        while len(flags) < count:
            f = d[p]; p += 1
            flags.append(f)
            if f & 8:
                flags += [f] * d[p]; p += 1
        axes = []
        for short, same in ((2, 16), (4, 32)):
            v, vs = 0, []
            for f in flags:
                if f & short:
                    v += d[p] if f & same else -d[p]; p += 1
                elif not f & same:
                    v += struct.unpack_from(">h", d, p)[0]; p += 2
                vs.append(v)
            axes.append(vs)
        pts = [(x, y, bool(f & 1)) for x, y, f in zip(*axes, flags)]
        out, start = [], 0
        for e in ends:
            out.append(pts[start:e + 1]); start = e + 1
        return out


def segments(contour):
    """The quadratic pieces of a contour: (from, control or None, to), with the points between two controls put in."""
    pts = []
    for i, (x, y, on) in enumerate(contour):
        px, py, pon = contour[i - 1]
        if not on and not pon:
            pts.append(((px + x) / 2, (py + y) / 2, True))
        pts.append((x, y, on))
    k = next(i for i, q in enumerate(pts) if q[2])
    pts = pts[k:] + pts[:k + 1]
    out, i = [], 0
    while i < len(pts) - 1:
        if pts[i + 1][2]:
            out.append((pts[i][:2], None, pts[i + 1][:2])); i += 1
        else:
            out.append((pts[i][:2], pts[i + 1][:2], pts[i + 2][:2])); i += 2
    return out


def path(contours, place):
    """The outline as the segment commands of a texish \\path; `place` takes font units to the drawing."""
    n = lambda q: f"{q[0]:.2f} {q[1]:.2f}"
    out = []
    for c in contours:
        for i, (a, q, b) in enumerate(segments(c)):
            if i == 0:
                out.append(f"\\moveto{{{n(place(*a))}}}")
            if q is None:
                out.append(f"\\lineto{{{n(place(*b))}}}")
            else:
                c1 = [a[j] + 2 * (q[j] - a[j]) / 3 for j in (0, 1)]
                c2 = [b[j] + 2 * (q[j] - b[j]) / 3 for j in (0, 1)]
                out.append(f"\\curveto{{{n(place(*c1))} {n(place(*c2))} {n(place(*b))}}}")
        out.append("\\close")
    return "\n".join(out)
