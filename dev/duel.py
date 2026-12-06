import os, sys
src = open(os.path.join(os.path.dirname(__file__), '..', 'main4.py')).read().split('g=q("/game"')[0]
ns = {'__name__': 'eng'}; exec(compile(src, 'main4', 'exec'), ns)
pa, mv, pick, ap, ev = ns['pa'], ns['mv'], ns['pick'], ns['ap'], ns['ev']

def greedy(bb, s):
    m = mv(bb, s); best = m[0]; bv = -9999
    for p in m:
        v = ev(ap(bb, p, s))
        if s == 'w': v = -v
        if v > bv: bv = v; best = p
    return best

def game(our_colour, seed):
    b = pa("bbbbbbbbbbbb........wwwwwwwwwwww b 0"); s = 'b'; plies = nocap = 0
    while True:
        m = mv(b, s)
        if not m: return 'w' if s == 'b' else 'b', plies
        if nocap >= 40 or plies >= 400: return None, plies
        p = (pick(b, s) if s == our_colour else greedy(b, s))
        nocap = 0 if abs(p[0]-p[1]) > 9 else nocap + 1
        b = ap(b, p, s); s = 'w' if s == 'b' else 'b'; plies += 1

for col in ('b', 'w'):
    win, plies = game(col, 0)
    print("ми", "чорні" if col == 'b' else "білі", "->", "ВИГРАШ" if win == col else ("нічия" if win is None else "програш"), "| плі", plies)
