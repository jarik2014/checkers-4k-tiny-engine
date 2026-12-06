import json, os, random, sys, urllib.request
src = open(os.path.join(os.path.dirname(__file__), '..', 'main3.py')).read()
src = src.split('g=q("/game"')[0]
ns = {'__name__': 'eng'}
exec(compile(src, 'main3', 'exec'), ns)
gen2, parse2, nm2 = ns['mv'], ns['pa'], ns['nm']
U = os.environ.get("MAKEFUN_ENV_URL", "http://127.0.0.1:8103")

def post(p, d):
    r = urllib.request.Request(U + p, data=json.dumps(d).encode(), headers={"Content-Type": "application/json"})
    return json.loads(urllib.request.urlopen(r, timeout=30).read())

rnd = random.Random(5)
checks = bad = 0
g = post("/game", {})
while True:
    if g.get("status") == "your_move":
        pos = g["position"]; side = pos.split()[1]
        lg = sorted(g.get("legal_moves") or [])
        mine = sorted("".join(nm2(x) for x in p) for p in gen2(parse2(pos), side))
        checks += 1
        if mine != lg:
            bad += 1
            print("РОЗБІЖНІСТЬ", g["game"], g["plies"], side)
            print("  поз:", pos)
            print("  наші  :", mine[:10])
            print("  рефері:", lg[:10])
            if bad >= 3: break
        if not lg: break
        g = post("/move", {"game": g["game"], "move": rnd.choice(lg)})
    else:
        if not g.get("next_game"): break
        g = post("/game", {})
print("перевірок:", checks, "| розбіжностей:", bad)
