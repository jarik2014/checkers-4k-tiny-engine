"""Перевірка генератора ходів проти рефері: порівнюємо наші легальні ходи з legal_moves енва."""
import json, os, random, sys, urllib.request
sys.path.insert(0, os.path.dirname(__file__))
import engine as E

U = os.environ.get("MAKEFUN_ENV_URL", "http://127.0.0.1:8099")


def post(p, d):
    r = urllib.request.Request(U + p, data=json.dumps(d).encode(),
                               headers={"Content-Type": "application/json"})
    return json.loads(urllib.request.urlopen(r, timeout=30).read())


rnd = random.Random(7)
g = post("/game", {})
checks = bad = moves = 0
while True:
    pos = g["position"]
    side = pos.split()[1]
    b = E.parse(pos)
    mine = sorted(E.tostr(p) for p in E.gen(b, side))
    theirs = sorted(g.get("legal_moves") or [])
    checks += 1
    if mine != theirs:
        bad += 1
        print("РОЗБІЖНІСТЬ  гра", g["game"], "плі", g["plies"], "сторона", side)
        print("  позиція:", pos)
        print("  наші  :", mine[:12])
        print("  рефері:", theirs[:12])
        if bad >= 3:
            break
    if not theirs:
        break
    mv = rnd.choice(theirs)
    g = post("/move", {"game": g["game"], "move": mv})
    moves += 1
    if g["status"] == "over":
        print("гра", g["game"], "завершена:", g["result"], "| ходів:", moves, "| перевірок:", checks, "| розбіжностей:", bad)
        nx = g.get("next_game")
        if not nx:
            break
        g = post("/game", {})
print("РАЗОМ перевірок:", checks, "| розбіжностей:", bad)
