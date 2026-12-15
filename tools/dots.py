"""The Dots game, written from the definitions in dots-game/01-board.md and 02-moves.md.

A dot is (color, tau, o, kappa) with color 'B' (black) or 'W' (white).
A page is a dict with keys dots, eq, prec, q, pin (pin is None for ⊥).
eq and prec are the saturated relations, as sets of pairs.
A position is (bookmarks, page), bookmarks a tuple of pages.
"""
from math import isqrt


def sat(m, G, A):
    """Definition 3 (saturation) of chapter 1."""
    parent = list(range(m))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for (i, j) in G:
        if i < m and j < m:
            parent[find(i)] = find(j)
    eq = {(i, j) for i in range(m) for j in range(m) if find(i) == find(j)}
    step = {(i, j) for i in range(m) for j in range(m)
            for (x, y) in A if x < m and y < m and find(i) == find(x) and find(y) == find(j)}
    prec = set(step)
    while True:
        new = {(i, k) for (i, j) in prec for (j2, k) in step if j == j2} - prec
        if not new:
            break
        prec |= new
    return eq, prec


def page(dots, eq, prec, q, pin):
    return {'dots': tuple(dots), 'eq': frozenset(eq), 'prec': frozenset(prec), 'q': q, 'pin': pin}


def seed(n):
    return ((), page((), (), (), n, None))


def unpair(v):
    """Inverse of definition 8 of chapter 2."""
    s = isqrt(v)
    if v - s * s < s:
        return v - s * s, s
    return s, v - s * s - s


def pair(x, k):
    return k * k + x if x < k else x * x + x + k


def new_arrows(p, x):
    """Definition 2 of chapter 2."""
    m = len(p['dots'])
    if x is None:
        return {(i, m) for i in range(m)}
    return {(x, m)} | {(m, i) for i in range(m) if p['dots'][i][0] == 'B' and (x, i) in p['prec']}


def birth(n, a, x):
    """Definition 3 of chapter 2."""
    B, p = a
    m = len(p['dots'])
    z = ('B' if x is None else 'W', len(B), 0, n)
    eq, prec = sat(m + 1, p['eq'], set(p['prec']) | new_arrows(p, x))
    return (B + (p,), page(p['dots'] + (z,), eq, prec, p['q'], p['pin']))


def paste(r, p, o, d, j, c):
    """Definition 6 of chapter 2. Returns the page and the three edge sets S, I, Br."""
    mm = len(r['dots'])
    dots = r['dots'] + tuple((z[0], z[1], mm + z[2], min(c, z[3])) for z in p['dots'])
    S = {(i, mm + o + i) for i in range(j)}
    I = {(i, mm + d + i) for i in range(mm) if (i, j) in r['prec']}
    k = o + j + 1
    if k < len(p['dots']) and p['dots'][k][0] == 'B' and p['dots'][k][2] == o:
        Br = {(i, mm + k) for i in range(mm)}
    else:
        Br = set()
    sh = lambda E: {(mm + i, mm + j2) for (i, j2) in E}
    eq, prec = sat(mm + len(p['dots']), set(r['eq']) | sh(p['eq']) | S | I,
                   set(r['prec']) | sh(p['prec']) | Br)
    return page(dots, eq, prec, r['q'], r['pin']), (S, I, Br)


def move(n, a, c, info=None):
    """Definition 9 of chapter 2: the move with number c, or None if it is not legal."""
    B, p = a
    m = len(p['dots'])
    v = c // 3
    x, k = unpair(v)
    if c % 3 == 0:  # descend to v
        if v < m and (p['pin'] is None or (v, p['pin']) in p['prec']):
            return (B, page(p['dots'], p['eq'], p['prec'], n, v))
        return None
    if c % 3 == 1:  # write k+1 dots with parent
        par = None if x == 0 else x - 1
        if p['q'] > 0 and (par is None or par < m):
            b = (B, page(p['dots'], p['eq'], p['prec'], p['q'] - 1, p['pin']))
            b = birth(n, b, par)
            for _ in range(k):
                par2 = None if par is None else len(b[1]['dots']) - 1
                b = birth(n, b, par2)
            return b
        return None
    # fold with key i = x and mark t = k
    i, t = x, k
    if not (i < m and t < m):
        return None
    y, mu = p['dots'][i], p['dots'][t]
    if not mu[1] < len(B):
        return None
    r = B[mu[1]]
    if not y[2] <= i:
        return None
    j = i - y[2]
    if not j < len(r['dots']):
        return None
    if r['dots'][j][2] != 0:
        return None
    if (i, mu[2] + j) not in p['eq']:
        return None
    cc = min(p['q'], y[3], r['q'])
    if cc <= 0:
        return None
    res, edges = paste(r, p, y[2], mu[2], j, cc - 1)
    if info is not None:
        info.update(dict(y=i, mu=t, r=r, j=j, c=cc, o=y[2], d=mu[2], edges=edges, before=p))
    return (B, res)


def run(n, hist):
    a = seed(n)
    for c in hist:
        a = move(n, a, c)
        if a is None:
            return None
    return a


def cover(prec):
    """Covering pairs (transitive reduction) of a strict order given as a set of pairs."""
    return {(i, j) for (i, j) in prec
            if not any((i, k) in prec and (k, j) in prec for k in {b for (_, b) in prec})}


def show(a):
    B, p = a
    lines = [f"q={p['q']} pin={p['pin']} bookmarks={len(B)}"]
    for i, z in enumerate(p['dots']):
        lines.append(f"  {i}: {z}")
    lines.append(f"  prec={sorted(p['prec'])}")
    lines.append(f"  eq={sorted((i, j) for (i, j) in p['eq'] if i < j)}")
    return "\n".join(lines)


if __name__ == '__main__':
    for n, h in [(3, (4,)), (3, (4, 19)), (3, (4, 3, 10)), (1, (4, 3, 7, 6, 0)),
                 (2, (4, 5)), (3, (13, 17)), (3, (4, 19, 17))]:
        print(n, h)
        a = run(n, h)
        print(show(a) if a else "  illegal")
    for n, h in [(0, (1,)), (1, (1, 1)), (1, (4, 0, 3)), (1, (4, 5))]:
        print(n, h, 'legal' if run(n, h) else 'illegal')
