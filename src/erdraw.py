"""Tiny ER/EER diagram drawer (Elmasri/Navathe notation, as in the course slides) that outputs SVG.

Shapes: entity (rectangle, double for weak), relationship (diamond, double for identifying),
attribute (ellipse; key = underlined, partial key = dashed underline, multivalued = double ellipse,
derived = dashed ellipse), specialization circle (d / o) with the subset mark on subclass lines.
Lines are drawn centre to centre first, then the shapes are painted over them in white.
"""
import math
from html import escape

FONT = 13


def tw(text, bold=False):
    w = 0
    for ch in text:
        if ch.isupper() or ch in "MW_": w += 8.6 if bold else 8.4
        elif ch in "il.,'()| ": w += 3.8
        else: w += 6.7
    return w


class ER:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.n = {}
        self.links = []
        self._auto = 0

    # ---- nodes ----
    def E(self, id, x, y, name, weak=False):
        self.n[id] = dict(k="E", x=x, y=y, w=max(104, tw(name, True) + 30), h=42, name=name, weak=weak)
        return id

    def R(self, id, x, y, name, ident=False):
        self.n[id] = dict(k="R", x=x, y=y, w=max(100, tw(name, True) + 50), h=58, name=name, ident=ident)
        return id

    def A(self, owner, x, y, name, kind=""):
        """kind: '' | key | partial | multi | derived"""
        self._auto += 1
        id = f"a{self._auto}"
        self.n[id] = dict(k="A", x=x, y=y, rx=max(34, tw(name) / 2 + 15), ry=18, name=name, kind=kind)
        self.links.append(dict(a=owner, b=id))
        return id

    def SPEC(self, sup, x, y, letter, subs, total=False):
        """Specialization circle under/near `sup` with lines to each subclass (subset mark on them)."""
        self._auto += 1
        id = f"c{self._auto}"
        self.n[id] = dict(k="C", x=x, y=y, r=15, name=letter)
        self.links.append(dict(a=sup, b=id, total=total))
        for s in subs:
            self.links.append(dict(a=id, b=s, subset=True))
        return id

    def L(self, a, b, label=None, total=False):
        """Line from entity `a` to relationship `b`; label = (min,max) or ratio for `a`'s side."""
        self.links.append(dict(a=a, b=b, label=label, total=total))

    # ---- geometry ----
    def _edge(self, node, ux, uy):
        """Distance from node centre to its border along unit vector (ux, uy)."""
        k = node["k"]
        if k == "E":
            return min((node["w"] / 2) / (abs(ux) or 1e-9), (node["h"] / 2) / (abs(uy) or 1e-9))
        if k == "R":
            return 1 / (abs(ux) / (node["w"] / 2) + abs(uy) / (node["h"] / 2))
        if k == "A":
            return 1 / math.sqrt((ux / node["rx"]) ** 2 + (uy / node["ry"]) ** 2)
        return node["r"]

    def svg(self, title=""):
        out = []
        P = out.append
        for l in self.links:
            a, b = self.n[l["a"]], self.n[l["b"]]
            dx, dy = b["x"] - a["x"], b["y"] - a["y"]
            d = math.hypot(dx, dy) or 1
            ux, uy = dx / d, dy / d
            px, py = -uy, ux
            if l.get("total"):
                for s in (-2.4, 2.4):
                    P(f'<line x1="{a["x"]+px*s:.1f}" y1="{a["y"]+py*s:.1f}" x2="{b["x"]+px*s:.1f}" y2="{b["y"]+py*s:.1f}"/>')
            else:
                P(f'<line x1="{a["x"]}" y1="{a["y"]}" x2="{b["x"]}" y2="{b["y"]}"/>')
            ta, tb = self._edge(a, ux, uy), d - self._edge(b, -ux, -uy)
            mx, my = a["x"] + ux * (ta + tb) / 2, a["y"] + uy * (ta + tb) / 2
            if l.get("subset"):
                r = 10
                mx, my = mx - ux * 6, my - uy * 6
                p1 = (mx + px * r, my + py * r); p2 = (mx - px * r, my - py * r)
                c1 = (p1[0] + ux * 16, p1[1] + uy * 16); c2 = (p2[0] + ux * 16, p2[1] + uy * 16)
                P(f'<path class="sub" d="M{p1[0]:.1f},{p1[1]:.1f} C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="none"/>')
            if l.get("label"):
                lab = l["label"]
                off = 12 + (len(lab) > 2) * 4
                # keep labels on the upper / left side of the line
                sx, sy = (px, py) if (py < 0 or (abs(py) < 1e-6 and px < 0)) else (-px, -py)
                lx, ly = mx + sx * off, my + sy * off
                w = tw(lab) + 6
                P(f'<rect class="lb" x="{lx-w/2:.1f}" y="{ly-9:.1f}" width="{w:.1f}" height="17" rx="3"/>')
                P(f'<text class="lab" x="{lx:.1f}" y="{ly+4.5:.1f}">{escape(lab)}</text>')
        for id, s in self.n.items():
            x, y = s["x"], s["y"]
            if s["k"] == "E":
                w, h = s["w"], s["h"]
                P(f'<rect class="sh" x="{x-w/2:.1f}" y="{y-h/2}" width="{w:.1f}" height="{h}"/>')
                if s["weak"]:
                    P(f'<rect class="sh" x="{x-w/2+4:.1f}" y="{y-h/2+4}" width="{w-8:.1f}" height="{h-8}"/>')
                P(f'<text class="en" x="{x}" y="{y+4.5}">{escape(s["name"])}</text>')
            elif s["k"] == "R":
                w, h = s["w"] / 2, s["h"] / 2
                P(f'<polygon class="sh" points="{x-w:.1f},{y} {x},{y-h} {x+w:.1f},{y} {x},{y+h}"/>')
                if s["ident"]:
                    w2, h2 = w - 9, h - 5.5
                    P(f'<polygon class="sh" points="{x-w2:.1f},{y} {x},{y-h2} {x+w2:.1f},{y} {x},{y+h2}"/>')
                P(f'<text class="en" x="{x}" y="{y+4.5}">{escape(s["name"])}</text>')
            elif s["k"] == "A":
                rx, ry, kind = s["rx"], s["ry"], s["kind"]
                dash = ' stroke-dasharray="5 3"' if kind == "derived" else ""
                P(f'<ellipse class="sh" cx="{x}" cy="{y}" rx="{rx:.1f}" ry="{ry}"{dash}/>')
                if kind == "multi":
                    P(f'<ellipse class="sh" cx="{x}" cy="{y}" rx="{rx-4:.1f}" ry="{ry-4}"/>')
                P(f'<text x="{x}" y="{y+4.5}">{escape(s["name"])}</text>')
                if kind in ("key", "partial"):
                    hw = tw(s["name"]) / 2
                    dash = ' stroke-dasharray="4 3"' if kind == "partial" else ""
                    P(f'<line x1="{x-hw:.1f}" y1="{y+7}" x2="{x+hw:.1f}" y2="{y+7}"{dash}/>')
            else:
                P(f'<circle class="sh" cx="{x}" cy="{y}" r="{s["r"]}"/>')
                P(f'<text class="en" x="{x}" y="{y+4.5}">{escape(s["name"])}</text>')
        # selectors are scoped to .erd because inline SVG styles apply to the whole page
        style = ("<style>.erd line,.erd path{stroke:#000;stroke-width:1.3}.erd .sh{fill:#fff;stroke:#000;stroke-width:1.4}"
                 ".erd .lb{fill:#fff}.erd .sub{stroke-width:1.6}.erd text{font:%dpx Arial,Helvetica,sans-serif;text-anchor:middle;fill:#000}"
                 ".erd .en{font-weight:700}.erd .lab{font-size:12px;font-weight:700}</style>" % FONT)
        xs, ys = [], []
        for s in self.n.values():
            hw = s.get("w", 2 * s.get("rx", s.get("r", 0))) / 2
            hh = s.get("h", 2 * s.get("ry", s.get("r", 0))) / 2
            xs += [s["x"] - hw, s["x"] + hw]; ys += [s["y"] - hh, s["y"] + hh]
        m = 14
        x0, y0 = int(min(xs) - m), int(min(ys) - m)
        W, H = int(max(xs) + m) - x0, int(max(ys) + m) - y0
        return (f'<svg class="erd" xmlns="http://www.w3.org/2000/svg" viewBox="{x0} {y0} {W} {H}" width="{W}" height="{H}" role="img" aria-label="{escape(title)}">'
                f'<rect x="{x0}" y="{y0}" width="{W}" height="{H}" fill="#fff"/>{style}' + "".join(out) + "</svg>")
