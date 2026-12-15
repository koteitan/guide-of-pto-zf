"""A small SVG writer for the figures of the guide.

Only basic elements are written (rect, circle, line, path, polygon, text),
with a white background, so that GitHub shows the figures in both themes.
"""
import math

FONT = "'BIZ UDPGothic','Yu Gothic UI','Hiragino Sans','Noto Sans CJK JP','Noto Sans JP',sans-serif"
R = 9  # radius of a dot


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


SUB = str.maketrans('0123456789npkmstlaeox+-', '₀₁₂₃₄₅₆₇₈₉ₙₚₖₘₛₜₗₐₑₒₓ₊₋')


def it(s):
    """A math letter. Kept plain: the figures use no <tspan>."""
    return s


def subx(s):
    """Subscript, written with Unicode subscript characters."""
    return s.translate(SUB)


class Svg:
    def __init__(self):
        self.el = []

    def add(self, s):
        self.el.append(s)

    def rect(self, x, y, w, h, fill='none', stroke='#000', sw=1, rx=0, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" '
                 f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def dot(self, x, y, color):
        if color == 'B':
            self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{R}" fill="#000"/>')
        elif color == 'W':
            self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{R}" fill="#fff" stroke="#000" stroke-width="2"/>')
        else:  # a plain numbered node
            self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{R + 3}" fill="#fff" stroke="#555" stroke-width="1.5"/>')

    def text(self, x, y, s, size=14, anchor='start', fill='#000', weight=None, raw=False):
        w = f' font-weight="{weight}"' if weight else ''
        body = s if raw else esc(s)
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"{w}>{body}</text>')

    def line(self, x1, y1, x2, y2, stroke='#000', sw=1.5, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def head(self, x, y, ux, uy, color='#000', size=9):
        """Arrowhead with its tip at (x, y), pointing in direction (ux, uy)."""
        px, py = -uy, ux
        a = (x - ux * size + px * size * 0.45, y - uy * size + py * size * 0.45)
        b = (x - ux * size - px * size * 0.45, y - uy * size - py * size * 0.45)
        self.add(f'<polygon points="{x:.1f},{y:.1f} {a[0]:.1f},{a[1]:.1f} {b[0]:.1f},{b[1]:.1f}" fill="{color}"/>')

    def arrow(self, p, q, bend=0.0, stroke='#000', sw=1.5, dash=None, r1=R + 2, r2=R + 2, tip=True):
        """Arrow from point p to point q; bend > 0 curves it to the left of the direction."""
        (x1, y1), (x2, y2) = p, q
        dx, dy = x2 - x1, y2 - y1
        L = math.hypot(dx, dy) or 1
        ux, uy = dx / L, dy / L
        d = f' stroke-dasharray="{dash}"' if dash else ''
        if bend == 0:
            sx, sy = x1 + ux * r1, y1 + uy * r1
            ex, ey = x2 - ux * r2, y2 - uy * r2
            self.add(f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
            if tip:
                self.head(ex, ey, ux, uy, stroke)
            return
        mx, my = (x1 + x2) / 2 - uy * bend * L, (y1 + y2) / 2 + ux * bend * L
        # start and end points moved off the dots along the curve's tangents
        t1x, t1y = mx - x1, my - y1
        l1 = math.hypot(t1x, t1y) or 1
        t2x, t2y = x2 - mx, y2 - my
        l2 = math.hypot(t2x, t2y) or 1
        sx, sy = x1 + t1x / l1 * r1, y1 + t1y / l1 * r1
        ex, ey = x2 - t2x / l2 * r2, y2 - t2y / l2 * r2
        self.add(f'<path d="M {sx:.1f} {sy:.1f} Q {mx:.1f} {my:.1f} {ex:.1f} {ey:.1f}" fill="none" '
                 f'stroke="{stroke}" stroke-width="{sw}"{d}/>')
        if tip:
            self.head(ex, ey, t2x / l2, t2y / l2, stroke)

    def write(self, path, W, H):
        with open(path, 'w', encoding='utf-8') as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
                    f'font-family="{FONT}" font-size="14">\n')
            f.write(f'  <rect x="0" y="0" width="{W}" height="{H}" fill="#ffffff"/>\n')
            for e in self.el:
                f.write('  ' + e + '\n')
            f.write('</svg>\n')


def heights(n, prec):
    """Height of each position: the length of the longest ≺-chain below it."""
    h = [0] * n
    changed = True
    while changed:
        changed = False
        for (i, j) in prec:
            if i < n and j < n and h[j] < h[i] + 1:
                h[j] = h[i] + 1
                changed = True
    return h


def near_segment(p, a, b, tol=13):
    (px, py), (ax, ay), (bx, by) = p, a, b
    dx, dy = bx - ax, by - ay
    L2 = dx * dx + dy * dy
    if L2 == 0:
        return False
    t = ((px - ax) * dx + (py - ay) * dy) / L2
    if t <= 0.05 or t >= 0.95:
        return False
    cx, cy = ax + t * dx, ay + t * dy
    return math.hypot(px - cx, py - cy) < tol


def draw_page(svg, dots, pos, arrows, aliases=(), labels=True, label_dy=24,
              arrow_style=None, alias_style=None, bend_for=None):
    """Draw dots at the given positions, the arrows (pairs) and alias lines (pairs).

    pos maps index -> (x, y). arrow_style maps a pair to a dict of Svg.arrow options.
    """
    arrow_style = arrow_style or {}
    alias_style = alias_style or {}
    for (i, j) in aliases:
        st = dict(stroke='#000', sw=1.5, dash='5 4', tip=False)
        st.update(alias_style.get((i, j), {}))
        bend = 0
        if abs(pos[i][1] - pos[j][1]) < 1:
            bend = 0.12 if pos[i][0] < pos[j][0] else -0.12
        elif any(near_segment(pos[k], pos[i], pos[j]) for k in pos if k not in (i, j)):
            bend = -0.18 if pos[i][0] < pos[j][0] else 0.18
        svg.arrow(pos[i], pos[j], bend=bend, **st)
    for (i, j) in arrows:
        st = dict()
        st.update(arrow_style.get((i, j), {}))
        bend = st.pop('bend', None)
        if bend is None:
            bend = 0
            if any(near_segment(pos[k], pos[i], pos[j]) for k in pos if k not in (i, j)):
                bend = 0.22 if pos[i][0] <= pos[j][0] else -0.22
        svg.arrow(pos[i], pos[j], bend=bend, **st)
    for k, (x, y) in pos.items():
        svg.dot(x, y, dots[k][0] if dots is not None else None)
        if labels:
            svg.text(x + 13, y + 5, str(k), size=12, fill='#555')
