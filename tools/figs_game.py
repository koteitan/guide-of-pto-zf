"""Figures of the dots-game part. Run: python3 tools/figs_game.py (writes dots-game/*.svg)."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from dots import run, move, cover, unpair, pair  # noqa: E402
from svg import Svg, draw_page, heights, it, subx, R  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), '..', 'dots-game')
GRAY = '#888'


def out(name):
    return os.path.join(OUT, name)


def node(svg, x, y, k):
    svg.dot(x, y, None)
    svg.text(x, y + 5, str(k), size=13, anchor='middle')


def layout(n, prec, x0, ybase, dx, dy, order=None):
    h = heights(n, prec)
    order = order or list(range(n))
    return {k: (x0 + dx * order.index(k), ybase - dy * h[k]) for k in range(n)}


def page_info(svg, x, y, p, size=13, anchor='start'):
    pin = '⊥' if p['pin'] is None else str(p['pin'])
    svg.text(x, y, f'{it("q")} = {p["q"]},  {it("π")} = {pin}', size=size, anchor=anchor, raw=False)


def mini_page(svg, p, x0, ybase, dx=38, dy=30, labels=True):
    dots = p['dots']
    n = len(dots)
    pos = layout(n, p['prec'], x0, ybase, dx, dy)
    draw_page(svg, dots, pos, sorted(cover(p['prec'])),
              [(i, j) for (i, j) in p['eq'] if i < j], labels=labels)
    return pos


# ---------------------------------------------------------------- chapter 1

def fig_saturation():
    s = Svg()
    W, H = 600, 230
    for (x0, title) in [(20, '入力 ' + it('G') + ', ' + it('A')), (360, '結果 ' + it('sat') + subx('3') + '(' + it('G') + ', ' + it('A') + ')')]:
        s.rect(x0, 15, 220, 200, fill='#f4f4f4', stroke='#bbb', rx=6)
        s.text(x0 + 110, 40, title, anchor='middle', raw=False)
    # left: positions 0, 2 at the bottom, 1 on top
    P = {0: (70, 165), 1: (130, 80), 2: (190, 165)}
    s.arrow(P[0], P[2], dash='5 4', tip=False, r1=14, r2=14)
    s.text(130, 190, it('G') + ' の辺 (0, 2)', size=12, anchor='middle', raw=False)
    s.arrow(P[0], P[1], r1=14, r2=14)
    s.text(108, 140, it('A') + ' の矢 (0, 1)', size=12, raw=False)
    for k, (x, y) in P.items():
        node(s, x, y, k)
    # middle arrow
    s.arrow((262, 110), (338, 110), r1=0, r2=0, stroke='#555')
    s.text(300, 100, '飽和', size=12, anchor='middle', fill='#555')
    # right
    Q = {k: (x + 340, y) for k, (x, y) in P.items()}
    s.rect(Q[0][0] - 22, Q[0][1] - 20, Q[2][0] - Q[0][0] + 44, 40, fill='none', stroke='#555', rx=18, dash='3 3')
    s.text(Q[1][0], 205, '≡ の同値類 {0, 2}', size=12, anchor='middle')
    s.arrow(Q[0], Q[1], r1=14, r2=14)
    s.arrow(Q[2], Q[1], r1=14, r2=14)
    s.text(Q[1][0] - 32, 118, '0 ≺ 1', size=12, anchor='end')
    s.text(Q[1][0] + 32, 118, '2 ≺ 1', size=12)
    for k, (x, y) in Q.items():
        node(s, x, y, k)
    s.write(out('01-saturation.svg'), W, H)


EX3 = (3, (4, 3, 10))


def fig_page():
    n, h = EX3
    B, p = run(n, h)
    s = Svg()
    W, H = 640, 385
    dots = p['dots']
    dx, dy, x0, yb = 95, 50, 150, 230
    pos = layout(len(dots), p['prec'], x0, yb, dx, dy)
    # pin ring
    pi = p['pin']
    s.add(f'<circle cx="{pos[pi][0]}" cy="{pos[pi][1]}" r="15" fill="none" stroke="#555" stroke-width="1.5" stroke-dasharray="3 2"/>')
    s.text(pos[pi][0] + 24, pos[pi][1] - 10, 'ピン ' + it('π') + subx('p') + ' = 1', size=13, raw=False)
    draw_page(s, dots, pos, sorted(cover(p['prec'])))
    s.text(20, 30, '水準 3 の履歴 (4, 3, 10) のあとの現在のページ ' + it('p'), size=14, raw=False)
    s.text(20, 52, '矢 ' + it('i') + ' → ' + it('j') + ' は ' + it('i') + ' ≺' + subx('p') + ' ' + it('j') + '（間に点を挟まない対だけを描く）', size=12, raw=False, fill='#555')
    s.text(470, 230, '残高 ' + it('q') + subx('p') + ' = 2', size=13, raw=False)
    s.text(470, 250, '別名の辺は無い', size=12, fill='#555')
    # table
    ty = 280
    rows = [('位置', lambda k, z: str(k)), ('色', lambda k, z: '黒' if z[0] == 'B' else '白'),
            (it('τ'), lambda k, z: str(z[1])), (it('o'), lambda k, z: str(z[2])), (it('κ'), lambda k, z: str(z[3]))]
    for r_, (name, f) in enumerate(rows):
        y = ty + 20 * r_
        s.text(60, y, name, size=13, anchor='middle', raw=False)
        for k, z in enumerate(dots):
            s.text(x0 + dx * k, y, f(k, z), size=13, anchor='middle')
    s.line(30, ty + 6, 30 + 90 + dx * len(dots) + 40, ty + 6, stroke='#bbb', sw=1)
    s.line(90, ty - 15, 90, ty + 85, stroke='#bbb', sw=1)
    s.write(out('01-page.svg'), W, H)


def fig_position():
    n, h = EX3
    B, p = run(n, h)
    s = Svg()
    boxes = list(B) + [p]
    names = [it('B') + subx(str(k)) for k in range(len(B))] + ['現在のページ ' + it('p')]
    widths = [90, 90, 120, 160, 200]
    x = 15
    H = 190
    for k, (pg, nm, w) in enumerate(zip(boxes, names, widths)):
        cur = k == len(boxes) - 1
        s.rect(x, 15, w, H - 30, fill='#f4f4f4' if not cur else '#fff', stroke='#000' if cur else '#888', sw=2 if cur else 1, rx=6)
        s.text(x + w / 2, 37, nm, anchor='middle', raw=False)
        if pg['dots']:
            mini_page(s, pg, x + 22, 135, dx=(w - 50) / max(1, len(pg['dots']) - 1) if len(pg['dots']) > 1 else 0, dy=24)
        else:
            s.text(x + w / 2, 110, '点なし', size=12, anchor='middle', fill='#555')
        page_info(s, x + w / 2, H - 25, pg, size=12, anchor='middle')
        x += w + 12
    s.write(out('01-position.svg'), x + 3, H)


# ---------------------------------------------------------------- chapter 2

from dots import birth, seed  # noqa: E402


def panel(s, x, y, w, h, title, strong=False):
    s.rect(x, y, w, h, fill='#fff' if strong else '#f4f4f4', stroke='#000' if strong else '#bbb', sw=1.5 if strong else 1, rx=6)
    s.text(x + 12, y + 22, title, size=13)


def pin_ring(s, pos, p):
    if p['pin'] is not None:
        x, y = pos[p['pin']]
        s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="15" fill="none" stroke="#555" stroke-width="1.5" stroke-dasharray="3 2"/>')


def fig_birth():
    s = Svg()
    W, H = 700, 270
    cases = [
        ((3, (4,)), None, '⊥ を親とする誕生：黒い点', 'A⊥(p) = {(0, 2), (1, 2)}'),
        ((3, (4, 3, 10)), 2, '2 を親とする誕生：白い点', 'A₂(p) = {(2, 3), (3, 1)}'),
    ]
    x = 15
    for (n, h), par, title, lab in cases:
        a = run(n, h)
        if par is not None:  # the page just before the last birth of the history is B_3
            a = (a[0][:3], a[0][3])
        B, p = a
        b = birth(n, a, par)
        q = b[1]
        m = len(p['dots'])
        new = sorted({(i, j) for (i, j) in q['prec'] if m in (i, j)} & ({(par, m)} | {(m, i) for i in range(m)} | {(i, m) for i in range(m)}))
        from dots import new_arrows
        new = sorted(new_arrows(p, par))
        panel(s, x, 15, 330, 240, title)
        pos = layout(m + 1, q['prec'], x + 60, 205, 75, 48)
        old = sorted(cover(p['prec']))
        st = {e: dict(stroke='#999', sw=1.2) for e in old}
        for e in new:
            st[e] = dict(stroke='#000', sw=2.5)
        draw_page(s, q['dots'], pos, old + [e for e in new if e not in old], arrow_style=st)
        xm, ym = pos[m]
        s.text(xm, ym - 18, '新しい点 ' + str(m), size=12, anchor='middle')
        if par is not None:
            s.text(pos[par][0] - 14, pos[par][1] + 5, '親 x', size=12, anchor='end')
        s.text(x + 165, 245, lab, size=13, anchor='middle')
        x += 345
    s.text(W - 15, H - 2, '太い矢：新しい矢　灰色の矢：もとの ≺ₚ', size=11, anchor='end', fill='#555')
    s.write(out('02-birth.svg'), W, H + 8)


def fig_descend():
    s = Svg()
    n = 1
    hs = [(4, 3), (4, 3, 7, 6), (4, 3, 7, 6, 0)]
    W, H = 720, 250
    x = 15
    for h in hs:
        B, p = run(n, h)
        panel(s, x, 15, 220, 215, '(' + ', '.join(map(str, h)) + ') のあと', strong=(h == hs[-1]))
        pos = layout(len(p['dots']), p['prec'], x + 50, 180, 60, 50)
        for i in range(len(p['dots'])):
            if p['pin'] is not None and (i, p['pin']) in p['prec']:
                xx, yy = pos[i]
                s.add(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="15" fill="#ddd" stroke="none"/>')
        pin_ring(s, pos, p)
        draw_page(s, p['dots'], pos, sorted(cover(p['prec'])))
        page_info(s, x + 110, 218, p, size=13, anchor='middle')
        x += 235
    s.text(15, H - 2, '点線の輪：ピン　灰色の円：次に降りられる点（ピンの下にある点）', size=11, fill='#555')
    s.write(out('02-descend.svg'), W, H + 8)


def fold_figure(n, hist, fname, title):
    a = run(n, hist[:-1])
    info = {}
    b = move(n, a, hist[-1], info)
    B, p = a
    r = info['r']
    res = b[1]
    i, t, j = info['y'], info['mu'], info['j']
    S, I, Br = info['edges']
    mm = len(r['dots'])
    s = Svg()
    dx = 62
    # top-left: p
    hp = max(heights(len(p['dots']), p['prec']) + [0])
    hr = max(heights(len(r['dots']), r['prec']) + [0])
    top_h = 34 * max(hp, hr) + 120
    wp = dx * (len(p['dots']) - 1) + 120
    wr = max(dx * max(1, len(r['dots']) - 1) + 120, 200)
    panel(s, 15, 15, wp, top_h, '畳む直前のページ p', strong=False)
    pos = layout(len(p['dots']), p['prec'], 15 + 50, 15 + top_h - 45, dx, 34)
    draw_page(s, p['dots'], pos, sorted(cover(p['prec'])), [(u, v) for (u, v) in p['eq'] if u < v])
    s.text(pos[i][0], pos[i][1] + 26, '鍵 y', size=12, anchor='middle')
    s.text(pos[t][0], pos[t][1] + 26 if t != i else pos[t][1] + 40, '印 μ', size=12, anchor='middle')
    page_info(s, 15 + wp - 12, 15 + top_h - 10, p, size=12, anchor='end')
    x2 = 15 + wp + 15
    panel(s, x2, 15, wr, top_h, 'r = B' + subx(str(p['dots'][t][1])))
    s.text(x2 + 12, 15 + 40, '印が生まれる直前のページ', size=11, fill='#555')
    posr = layout(len(r['dots']), r['prec'], x2 + 50, 15 + top_h - 45, dx, 34)
    draw_page(s, r['dots'], posr, sorted(cover(r['prec'])), [(u, v) for (u, v) in r['eq'] if u < v])
    s.add(f'<rect x="{posr[j][0]-14:.1f}" y="{posr[j][1]-14:.1f}" width="28" height="28" fill="none" stroke="#555" stroke-width="1.5"/>')
    s.text(posr[j][0], posr[j][1] + 30, '軸 r[' + str(j) + ']', size=12, anchor='middle')
    page_info(s, x2 + wr - 12, 15 + top_h - 10, r, size=12, anchor='end')
    # bottom: result
    hres = heights(len(res['dots']), res['prec'])
    y0 = 15 + top_h + 15
    gap = 40
    xs = {k: 15 + 50 + dx * k + (gap if k >= mm else 0) for k in range(len(res['dots']))}
    bot_h = 40 * max(hres + [0]) + 150
    W = max(x2 + wr + 15, xs[len(res['dots']) - 1] + 120)
    panel(s, 15, y0, W - 30, bot_h, '結果：paste(r, p, ' + ', '.join(map(str, (info['o'], info['d'], j, info['c'] - 1))) + ')', strong=True)
    ybase = y0 + bot_h - 75
    posb = {k: (xs[k], ybase - 40 * hres[k]) for k in xs}
    # groups
    s.line(xs[0] - 15, ybase + 52, xs[mm - 1] + 15, ybase + 52, stroke='#555', sw=1)
    s.text((xs[0] + xs[mm - 1]) / 2, ybase + 67, 'r の点', size=12, anchor='middle', fill='#555')
    s.line(xs[mm] - 15, ybase + 52, xs[len(xs) - 1] + 15, ybase + 52, stroke='#555', sw=1)
    s.text((xs[mm] + xs[len(xs) - 1]) / 2, ybase + 67, 'p のコピー（位置 ' + str(mm) + ' から）', size=12, anchor='middle', fill='#555')
    arrows = sorted(cover(r['prec'])) + [(mm + u, mm + v) for (u, v) in sorted(cover(p['prec']))]
    st = {}
    for e in sorted(Br):
        if e not in arrows:
            arrows.append(e)
        st[e] = dict(stroke='#000', sw=2.5)
    aliases = sorted(S | I)
    draw_page(s, res['dots'], posb, arrows, aliases, arrow_style=st,
              alias_style={e: dict(sw=2) for e in aliases})
    # alias labels
    placed = []
    for e in aliases:
        u, v = e
        name = '支え・イデアル' if e in S and e in I else ('支え' if e in S else 'イデアル')
        lab = name + ' (' + str(u) + ', ' + str(v) + ')'
        wl = 7 * len(lab) + 10
        (x1, y1), (x2_, y2) = posb[u], posb[v]
        best = None
        segs = [(posb[a_], posb[b_]) for (a_, b_) in arrows + aliases]

        def hits(cx, cy):
            x_lo, x_hi, y_lo, y_hi = cx - wl / 2, cx + wl / 2, cy - 13, cy + 3
            for (pa, pb) in segs:
                for k_ in range(21):
                    px, py = pa[0] + (pb[0] - pa[0]) * k_ / 20, pa[1] + (pb[1] - pa[1]) * k_ / 20
                    if x_lo <= px <= x_hi and y_lo <= py <= y_hi:
                        return True
            return False
        for t_ in (0.5, 0.4, 0.6, 0.3, 0.7):
            for dy_ in (-12, 40, 54):
                cx, cy = x1 + (x2_ - x1) * t_, y1 + (y2 - y1) * t_ + dy_
                clash = any(abs(px - cx) < wl / 2 + 10 and abs(py - (cy - 4)) < 16 for (px, py) in posb.values())
                clash = clash or any(abs(qx - cx) < (wl + qw) / 2 and abs(qy - cy) < 14 for (qx, qy, qw) in placed)
                clash = clash or hits(cx, cy)
                if not clash:
                    best = (cx, cy)
                    break
            if best:
                break
        best = best or ((x1 + x2_) / 2, max(y1, y2) + 26)
        placed.append((best[0], best[1], wl))
        s.text(best[0], best[1], lab, size=11, anchor='middle')
    if Br:
        k = next(iter(Br))[1]
        s.text(posb[k][0] + 16, posb[k][1] - 12, '橋の点 ' + str(k), size=12)
    page_info(s, W - 27, y0 + 22, res, size=12, anchor='end')
    legend = '太い矢：橋　太い破線：支えとイデアル　細い矢と破線：r と p から来た辺'
    s.text(15, y0 + bot_h + 18, legend, size=11, fill='#555')
    s.text(15, y0 + bot_h + 34, title, size=11, fill='#555')
    s.write(out(fname), W, y0 + bot_h + 42)


def fig_pairing():
    s = Svg()
    N = 6
    c = 44
    x0, y0 = 70, 60
    s.text(x0 + c * N / 2, 25, 'x →', size=14, anchor='middle')
    s.text(30, y0 + c * N / 2, 'k ↓', size=14, anchor='middle')
    for x in range(N):
        s.text(x0 + c * x + c / 2, 48, str(x), size=12, anchor='middle', fill='#555')
    for k in range(N):
        s.text(x0 - 10, y0 + c * k + c / 2 + 5, str(k), size=12, anchor='end', fill='#555')
        for x in range(N):
            sh = max(x, k)
            s.rect(x0 + c * x, y0 + c * k, c, c, fill='#eee' if sh % 2 else '#fff', stroke='#bbb')
            s.text(x0 + c * x + c / 2, y0 + c * k + c / 2 + 5, str(pair(x, k)), size=13, anchor='middle')
    s.text(x0 + c * N + 20, y0 + 20, '⟨x, k⟩ の値', size=13)
    s.text(x0 + c * N + 20, y0 + 44, '殻 max(x, k) = s の中に', size=12, fill='#555')
    s.text(x0 + c * N + 20, y0 + 62, 's² から s² + 2s までが並ぶ', size=12, fill='#555')
    s.text(x0 + c * N + 20, y0 + 86, '灰色と白は殻の区別', size=12, fill='#555')
    s.write(out('02-pairing.svg'), x0 + c * N + 210, y0 + c * N + 15)


# ---------------------------------------------------------------- chapter 3

def fig_ex3_steps():
    s = Svg()
    n, h = EX3
    W = 15
    x = 15
    for L in range(len(h) + 1):
        a = run(n, h[:L])
        B, p = a
        w = 110 if L < 2 else 170
        panel(s, x, 15, w, 230, '(' + ', '.join(map(str, h[:L])) + ')' + (' 種' if L == 0 else ''), strong=(L == len(h)))
        if p['dots']:
            m = len(p['dots'])
            pos = layout(m, p['prec'], x + 35, 185, (w - 70) / max(1, m - 1), 42)
            pin_ring(s, pos, p)
            draw_page(s, p['dots'], pos, sorted(cover(p['prec'])))
        else:
            s.text(x + w / 2, 130, '点なし', size=12, anchor='middle', fill='#555')
        page_info(s, x + w / 2, 230, p, size=12, anchor='middle')
        x += w + 12
    s.write(out('03-example3.svg'), x + 3, 255)


# ---------------------------------------------------------------- chapter 4

def fig_pagemap():
    n, h = 3, (13, 17)
    a = run(n, h[:-1])
    info = {}
    b = move(n, a, h[-1], info)
    r, p, res = info['r'], a[1], b[1]
    mm = len(r['dots'])
    s = Svg()
    dx = 80
    xs = lambda k: 90 + dx * k
    W = xs(len(res['dots']) - 1) + 90
    # top row: r and p
    hr, hp = heights(mm, r['prec']), heights(len(p['dots']), p['prec'])
    yt = 170
    posr = {k: (xs(k), yt - 40 * hr[k]) for k in range(mm)}
    posp = {k: (xs(mm + k), yt - 40 * hp[k]) for k in range(len(p['dots']))}
    s.text(xs(0) - 40, 30, '左のページ r', size=13)
    s.text(xs(mm) - 30, 30, '右のページ p', size=13)
    draw_page(s, r['dots'], posr, sorted(cover(r['prec'])))
    draw_page(s, p['dots'], posp, sorted(cover(p['prec'])))
    # bottom: result
    hres = heights(len(res['dots']), res['prec'])
    yb = 400
    posb = {k: (xs(k), yb - 40 * hres[k]) for k in range(len(res['dots']))}
    for k in range(mm):
        s.arrow(posr[k], posb[k], stroke='#999', sw=1, dash='2 3')
    for k in range(len(p['dots'])):
        s.arrow(posp[k], posb[mm + k], stroke='#999', sw=1, dash='2 3')
    s.text(xs(0) - 12, 245, '0 ずらし', size=12, anchor='end', fill='#555')
    s.text(xs(mm) - 12, 245, '|r| = ' + str(mm) + ' ずらし', size=12, anchor='end', fill='#555')
    draw_page(s, res['dots'], posb, sorted(cover(res['prec'])), [(u, v) for (u, v) in res['eq'] if u < v])
    s.text(xs(0) - 40, yb + 40, '結果のページ（第 3 章の例 7）', size=13)
    s.write(out('04-pagemap.svg'), W, yb + 55)


def fig_range():
    n, h = 3, (13, 17)
    B, p = run(n, h)
    z = 4
    tau, o = p['dots'][z][1], p['dots'][z][2]
    r = B[tau]
    s = Svg()
    dx = 80
    xs = lambda k: 70 + dx * k
    hp = heights(len(p['dots']), p['prec'])
    yb = 300
    pos = {k: (xs(k), yb - 45 * hp[k]) for k in range(len(p['dots']))}
    hr = heights(len(r['dots']), r['prec'])
    posr = {k: (xs(o + k), 95 - 40 * hr[k]) for k in range(len(r['dots']))}
    s.text(xs(o) - 60, 30, 'しおり B' + subx(str(tau)) + '（点 4 が生まれる直前のページ）', size=13)
    draw_page(s, r['dots'], posr, sorted(cover(r['prec'])))
    for k in range(len(r['dots'])):
        s.text(posr[k][0], posr[k][1] + 26, 'τ = ' + str(r['dots'][k][1]), size=11, anchor='middle', fill='#555')
        s.arrow(posr[k], pos[o + k], stroke='#999', sw=1, dash='2 3')
    s.add(f'<rect x="{xs(o)-25}" y="{yb+30}" width="{xs(z-1)-xs(o)+50}" height="22" fill="#eee" stroke="#555"/>')
    s.text((xs(o) + xs(z - 1)) / 2, yb + 46, '点 4 の範囲：位置 ' + str(o) + '〜' + str(z - 1), size=12, anchor='middle')
    draw_page(s, p['dots'], pos, sorted(cover(p['prec'])), [(u, v) for (u, v) in p['eq'] if u < v])
    for k in range(len(p['dots'])):
        s.text(pos[k][0], yb + 72, 'τ=' + str(p['dots'][k][1]) + ' o=' + str(p['dots'][k][2]), size=11, anchor='middle', fill='#555')
    s.add(f'<circle cx="{pos[z][0]}" cy="{pos[z][1]}" r="15" fill="none" stroke="#000" stroke-width="1.5"/>')
    s.write(out('04-range.svg'), xs(len(p['dots']) - 1) + 70, yb + 85)


def fig_birth_path():
    s = Svg()
    P = {'x': (70, 170), 'm': (200, 110), 'b': (330, 50)}
    s.arrow(P['x'], P['b'], stroke='#888', sw=1.5, dash='5 3', bend=-0.25)
    s.arrow(P['x'], P['m'], sw=2.2)
    s.arrow(P['m'], P['b'], sw=2.2)
    s.dot(*P['x'], None)
    s.text(P['x'][0], P['x'][1] + 5, 'x', size=13, anchor='middle')
    s.dot(*P['m'], 'W')
    s.dot(*P['b'], 'B')
    s.text(P['m'][0] + 16, P['m'][1] + 18, '新しい白い点 m', size=12)
    s.text(P['b'][0] + 16, P['b'][1] + 5, '黒い点 b', size=12)
    s.text(P['x'][0] + 16, P['x'][1] + 22, '古い点 x', size=12)
    s.text(150, 60, 'p の中で x ≺ₚ b', size=12, anchor='middle', fill='#555')
    s.text(330, 150, '新しい矢 (x, m) と (m, b)', size=12, fill='#000')
    s.write(out('04-birth-path.svg'), 500, 205)


# ---------------------------------------------------------------- chapter 5

def kb_less(s_, t_):
    for i in range(len(s_)):
        if s_[:i] == t_[:i] and (len(t_) == i or s_[i] < t_[i]):
            return True
    return False


def fig_kb_rank():
    from functools import cmp_to_key
    T = [(), (0,), (1,), (0, 2), (0, 5), (1, 3)]
    order = sorted(T, key=cmp_to_key(lambda a, b: -1 if kb_less(a, b) else (1 if kb_less(b, a) else 0)))
    kids = {u: [v for v in T if len(v) == len(u) + 1 and v[:len(u)] == u] for u in T}
    rk = {}
    for u in sorted(T, key=len, reverse=True):
        rk[u] = max([rk[v] + 1 for v in kids[u]], default=0)
    otp = {u: sum(1 for v in T if kb_less(v, u)) for u in T}
    P = {(): (320, 60), (0,): (180, 150), (1,): (460, 150), (0, 2): (110, 240), (0, 5): (250, 240), (1, 3): (460, 240)}
    s = Svg()
    for u in T:
        for v in kids[u]:
            s.line(P[u][0], P[u][1] + 14, P[v][0], P[v][1] - 14, stroke='#555', sw=1.3)
    for u in T:
        x, y = P[u]
        name = '(' + ', '.join(map(str, u)) + ')'
        s.rect(x - 34, y - 14, 68, 28, fill='#fff', stroke='#000', rx=5)
        s.text(x, y + 5, name, size=13, anchor='middle')
        s.text(x + 42, y - 2, 'rk = ' + str(rk[u]), size=11)
        s.text(x + 42, y + 13, 'otp = ' + str(otp[u]), size=11, fill='#555')
    y = 310
    s.text(20, y, 'KB 順序（左ほど小さい）', size=12, fill='#555')
    xs = 40
    for k, u in enumerate(order):
        name = '(' + ', '.join(map(str, u)) + ')'
        s.text(xs + 85 * k, y + 28, name, size=13, anchor='middle')
        if k + 1 < len(order):
            s.text(xs + 85 * k + 42, y + 28, '<', size=13, anchor='middle')
    s.text(20, y + 58, 'rk：子を 1 手先とみなした順位　otp：その節点より KB 順序で小さい節点の数', size=11, fill='#555')
    s.write(out('05-kb-rank.svg'), 580, y + 70)


def fig_sum():
    s = Svg()
    blocks = [('T₀', 50), ('T₁', 150), ('T₂', 210), ('T₃', 240)]
    x = 30
    y = 70
    for k, (name, w) in enumerate(blocks):
        s.rect(x, y, w, 30, fill='#eee' if k % 2 else '#fff', stroke='#000')
        s.text(x + w / 2, y + 20, name if k == 0 else '(' + name + ', <KB)', size=12, anchor='middle')
        if k > 0:
            tx = x + w * 0.72
            s.line(tx, y - 8, tx, y + 38, stroke='#000', sw=1.5)
            s.text(tx, y - 13, 'ρ' + subx(str(k)), size=13, anchor='middle')
        x += w
    s.text(x + 20, y + 20, '…', size=16)
    s.text(30, y - 13, 'ρ₀ = 0', size=13)
    s.line(30, y + 50, x + 40, y + 50, stroke='#555', sw=1)
    s.line(30, y + 44, 30, y + 56, stroke='#555', sw=1)
    s.text((30 + x + 40) / 2, y + 72, '‖Dots‖ = Σₙ otp(Tₙ, <KB)：水準の小さい順に並べた順序和', size=13, anchor='middle')
    s.text(30, y + 100, '各区間の中で、ρₙ は区間の長さ otp(Tₙ, <KB) より小さい（系 3）。T₀ は空の列だけからなる。', size=12, fill='#555')
    s.text(30, y + 120, '区間の長さと ρₙ の位置は模式的に描いた。', size=12, fill='#555')
    s.write(out('05-sum.svg'), max(x + 70, 640), y + 132)


if __name__ == '__main__':
    fig_saturation()
    fig_page()
    fig_position()
    fig_birth()
    fig_descend()
    fold_figure(3, (13, 10, 53), '02-fold.svg', '水準 3 の履歴 (13, 10, 53) の最後の手：鍵 1 と印 4 で畳む（計算機で計算した）')
    fig_pairing()
    fig_ex3_steps()
    fold_figure(2, (4, 5), '03-example6.svg', '例 6：水準 2 の履歴 (4, 5)（計算機で計算した）')
    fold_figure(3, (13, 17), '03-example7.svg', '例 7：水準 3 の履歴 (13, 17)（計算機で計算した）')
    fig_pagemap()
    fig_range()
    fig_birth_path()
    fig_kb_rank()
    fig_sum()
