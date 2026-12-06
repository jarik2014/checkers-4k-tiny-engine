import os, time, sys
src = open(os.path.join(os.path.dirname(__file__), '..', 'main4.py')).read().split('g=q("/game"')[0]
ns = {'__name__': 'eng'}; exec(compile(src, 'main4', 'exec'), ns)
pa, mv, pick, ap, ev, nm = ns['pa'], ns['mv'], ns['pick'], ns['ap'], ns['ev'], ns['nm']
b = pa("bbbbbbbbbbbb........wwwwwwwwwwww b 0")
print("стартові ходи:", len(mv(b, 'b')))
t = time.time(); p = pick(b, 'b'); dt = time.time() - t
print("вибір:", "".join(nm(x) for x in p), "| час: %.0f мс" % (dt * 1000))
# глибина: скільки вузлів встигає
n = [0]
def cnt(bb, s, d):
    n[0] += 1
    m = mv(bb, s)
    if not m or d < 1: return
    for q in m: cnt(ap(bb, q, s), 'w' if s == 'b' else 'b', d - 1)
t = time.time(); cnt(b, 'b', 6); print("вузлів на глибині 6: %d за %.0f мс" % (n[0], (time.time()-t)*1000))
print("eval старт:", ev(b))
