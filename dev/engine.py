"""Розробницька версія движка (перевірка правил). Стиснемо до 4096 пізніше."""
import json, os, sys, urllib.request

# ---- геометрія: 64-масив, index = file*8+rank (a1 = 0) ----
FL = "abcdefgh"


def name(i):
    return FL[i % 8] + str(i // 8 + 1)


def sq(s):
    return (int(s[1]) - 1) * 8 + FL.index(s[0])


def parse(pos):
    b = [None] * 64
    for k, ch in enumerate(pos.split()[0]):
        if ch == '.':
            continue
        # 32-квадратний порядок: ранг за рангом від боку чорних
        r = k // 4
        f = (k % 4) * 2 + (r % 2)
        b[r * 8 + f] = ch
    return b


DIRS = ((-9, -1), (-7, 1), (7, -1), (9, 1))  # (delta, df) df для перевірки країв


def ok(i, d):
    f = i % 8
    nf = f + d[1]
    j = i + d[0]
    return 0 <= nf < 8 and 0 <= j < 64


def jumps(b, i, side, path, caps):
    """Повертає всі ланцюги взяттів з поля i (обов'язкові)."""
    p = b[i]
    king = p.isupper()
    out = []
    moved = False
    for d in DIRS:
        if not king:
            # чорні (b) ходять вгору (+), білі (w) вниз (-)
            if side == 'b' and d[0] < 0:
                continue
            if side == 'w' and d[0] > 0:
                continue
        if not ok(i, d):
            continue
        j = i + d[0]
        if j not in range(64) or b[j] is None or b[j].lower() == side:
            continue
        if not ok(j, d):
            continue
        k = j + d[0]
        if k < 0 or k > 63 or b[k] is not None:
            continue
        # взяття i->k через j
        nb = list(b)
        nb[i] = None
        nb[j] = None
        crown = (not king) and ((side == 'b' and k // 8 == 7) or (side == 'w' and k // 8 == 0))
        nb[k] = 'B' if (king or crown) else ('b' if side == 'b' else 'w')
        if crown:
            out.append(path + [k])
            moved = True
            continue
        sub = jumps(nb, k, side, path + [k], caps)
        if sub:
            out += sub
        else:
            out.append(path + [k])
        moved = True
    return out


def steps(b, i, side):
    p = b[i]
    king = p.isupper()
    out = []
    for d in DIRS:
        if not king:
            if side == 'b' and d[0] < 0:
                continue
            if side == 'w' and d[0] > 0:
                continue
        if not ok(i, d):
            continue
        j = i + d[0]
        if b[j] is None:
            out.append([i, j])
    return out


def gen(b, side):
    caps = []
    for i in range(64):
        if b[i] and b[i].lower() == side:
            caps += jumps(b, i, side, [i], [])
    if caps:
        return caps
    mv = []
    for i in range(64):
        if b[i] and b[i].lower() == side:
            mv += steps(b, i, side)
    return mv


def tostr(path):
    return "".join(name(x) for x in path)


def apply(b, path, side):
    nb = list(b)
    p = nb[path[0]]
    king = p.isupper()
    nb[path[0]] = None
    frm, to = path[0], path[-1]
    # зняти з'їдені
    for a, c in zip(path, path[1:]):
        d = c - a
        # через одну клітинку назад
        nb[a + d // 2] = None
    crown = (not king) and ((side == 'b' and to // 8 == 7) or (side == 'w' and to // 8 == 0))
    nb[to] = 'B' if (king or crown) else ('b' if side == 'b' else 'w')
    return nb
