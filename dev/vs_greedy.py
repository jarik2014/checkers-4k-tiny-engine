import os, sys
src = open(os.path.join(os.path.dirname(__file__), '..', 'main3.py')).read().split('g=q("/game"')[0]
ns = {'__name__': 'eng'}; exec(compile(src, 'main3', 'exec'), ns)
pa, mv, pick, ap, ev, ab = ns['pa'], ns['mv'], ns['pick'], ns['ap'], ns['ev'], ns['ab']

def greedy(bb, s):
    m = mv(bb, s); best = m[0]; bv = -9999
    o = 'w' if s == 'b' else 'b'
    for p in m:
        v = ev(ap(bb, p, s))
        if s == 'w': v = -v
        if v > bv: bv = v; best = p
    return best

w = l = d = 0
for g in range(8):
    b = pa("bbbbbbbbbbbb........wwwwwwwwwwww b 0"); s = 'b'; plies = nocap = 0
    while True:
        m = mv(b, s)
        if not m: win = ('w' if s == 'b' else 'b'); break
        if nocap >= 40 or plies >= 400: win = None; break
        p = pick(b, s) if s == 'b' else greedy(b, s)
        nocap = 0 if abs(p[0]-p[1]) > 9 else nocap + 1
        b = ap(b, p, s); s = 'w' if s == 'b' else 'b'; plies += 1
    if win == 'b': w += 1
    elif win == 'w': l += 1
    else: d += 1
    print("гра", g+1, {None:'нічия','b':'НАШ','w':'жадібний'}[win], "плі", plies, file=sys.stderr)
print("проти жадібного (як depth-1): виграв %d, програв %d, нічиїх %d" % (w, l, d))
