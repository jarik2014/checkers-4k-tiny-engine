import os, random, sys
src = open(os.path.join(os.path.dirname(__file__), '..', 'main3.py')).read().split('g=q("/game"')[0]
ns = {'__name__': 'eng'}; exec(compile(src, 'main3', 'exec'), ns)
pa, mv, pick, ap, nm = ns['pa'], ns['mv'], ns['pick'], ns['ap'], ns['nm']
rnd = random.Random(1)
w = l = d = 0
for g in range(12):
    b = pa("bbbbbbbbbbbb........wwwwwwwwwwww b 0"); s = 'b'; plies = 0; nocap = 0
    while True:
        m = mv(b, s)
        if not m:
            win = ('w' if s == 'b' else 'b')
            break
        if nocap >= 40 or plies >= 400:
            win = None; break
        if s == 'b':
            p = pick(b, s)          # наш движок грає чорними
        else:
            p = rnd.choice(m)       # випадковий гравець — білими
        if abs(p[0]-p[1]) > 9: nocap = 0
        else: nocap += 1
        b = ap(b, p, s); s = 'w' if s == 'b' else 'b'; plies += 1
    if win == 'b': w += 1
    elif win == 'w': l += 1
    else: d += 1
    print("гра", g+1, "->", {None:'нічия','b':'НАШ ВИГРАШ','w':'програш'}[win], "| плі", plies, file=sys.stderr)
print("Разом: виграв %d, програв %d, нічиїх %d" % (w, l, d))
