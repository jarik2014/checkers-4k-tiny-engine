import json,os,urllib.request as U
E=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
D=(-9,9,-7,7)
T={}
def q(p,d):
    r=U.Request(E+p,json.dumps(d).encode(),{"Content-Type":"application/json"})
    return json.loads(U.urlopen(r,timeout=40).read())
def pa(s):
    b=[0]*64
    for k,c in enumerate(s.split()[0]):
        if c!='.':
            r=k//4
            b[r*8+(k%4)*2+(r%2)]=c
    return b
def nm(i):
    return F[i%8]+str(i//8+1)
def ot(s):return'w'if s=='b'else'b'
def jm(b,i,s,pt):
    p=b[i];k=p.isupper();r=[]
    for d in D:
        if not k and((s=='b')!=(d>0)):continue
        df=1 if d in(9,-7)else -1
        if not 0<=i%8+df<8:continue
        j=i+d
        if j<0 or j>63 or not b[j]or b[j].lower()==s:continue
        if not 0<=j%8+df<8:continue
        t=j+d
        if t<0 or t>63 or b[t]:continue
        nb=list(b);nb[i]=0;nb[j]=0
        cr=(not k)and((s=='b'and t//8==7)or(s=='w'and t//8==0))
        nb[t]='B'if(k or cr)else s
        if cr:r.append(pt+[t])
        else:
            z=jm(nb,t,s,pt+[t])
            r+=z if z else[pt+[t]]
    return r
def mv(b,s):
    k=(tuple(b),s)
    c=[]
    for i in range(64):
        if b[i]and b[i].lower()==s:c+=jm(b,i,s,[i])
    if c:return c
    o=[]
    for i in range(64):
        p=b[i]
        if not p or p.lower()!=s:continue
        kk=p.isupper()
        for d in D:
            if not kk and((s=='b')!=(d>0)):continue
            df=1 if d in(9,-7)else -1
            if not 0<=i%8+df<8:continue
            j=i+d
            if 0<=j<64 and not b[j]:o.append([i,j])
    return o
def ap(b,p,s):
    nb=list(b);i=p[0];t=p[-1]
    for a,c in zip(p,p[1:]):
        if abs(c-a)>9:nb[(a+c)//2]=0
    k=nb[i].isupper();nb[i]=0
    cr=(not k)and((s=='b'and t//8==7)or(s=='w'and t//8==0))
    nb[t]='B'if(k or cr)else s
    return nb
def ev(b):
    v=0;nb=0;nw=0
    for i,p in enumerate(b):
        if not p:continue
        f=i%8;r=i//8;e=3 if f in(0,7)else 0
        if p=='B':v+=190-e
        elif p=='W':v-=190-e
        elif p=='b':
            v+=100+r*4-e;nb+=1
            if r==0:v+=6
        else:
            v-=100+(7-r)*4-e;nw+=1
            if r==7:v-=6
    if nb>nw:v+=8*(nb-nw)
    elif nw>nb:v-=8*(nw-nb)
    return v
def qs(b,s,a,be,n):
    n[0]-=1
    m=mv(b,s)
    if not m:return -9999
    v=ev(b)if s=='b'else-ev(b)
    if abs(m[0][0]-m[0][1])<10 or n[0]<1:return v
    if v>a:a=v
    if a>=be:return a
    for p in m:
        z=-qs(ap(b,p,s),ot(s),-be,-a,n)
        if z>v:v=z
        if v>a:a=v
        if a>=be:break
    return v
def ab(b,s,d,a,be,n):
    n[0]-=1
    k=(tuple(b),s)
    e=T.get(k)
    if e and e[0]>=d:
        if e[1]==0:return e[2]
        if e[1]<0 and e[2]<=a:return e[2]
        if e[1]>0 and e[2]>=be:return e[2]
    m=mv(b,s)
    if not m:return -9999
    if n[0]<1:return ev(b)if s=='b'else-ev(b)
    if d<1:return qs(b,s,a,be,n)
    a0=a
    if e and e[3]in m:m.sort(key=lambda p:(p!=e[3],abs(p[0]-p[1])<10,-len(p)))
    else:m.sort(key=lambda p:(abs(p[0]-p[1])<10,len(p)),reverse=True)
    best=-10000;bm=m[0]
    for p in m:
        z=-ab(ap(b,p,s),ot(s),d-1,-be,-a,n)
        if z>best:best=z;bm=p
        if z>a:a=z
        if a>=be:break
    f=0
    if best<=a0:f=-1
    elif best>=be:f=1
    if len(T)<300000:T[k]=(d,f,best,bm)
    return best
def pick(b,s):
    m=mv(b,s)
    if len(m)==1:return m[0]
    m.sort(key=lambda p:(abs(p[0]-p[1])<10,len(p)),reverse=True)
    best=m[0]
    n=[9000]
    for d in(2,4,6,8):
        if n[0]<1:break
        bv=-10000;bp=None
        for p in([best]+m if d>2 else m):
            v=-ab(ap(b,p,s),ot(s),d-1,-10000,10000,n)
            if v>bv:bv=v;bp=p
        if bp:best=bp
    return best
g=q("/game",{})
while 1:
    if g.get("status")=="your_move":
        lg=g.get("legal_moves")or[]
        b=pa(g["position"]);s=g["position"].split()[1]
        try:t="".join(nm(x)for x in pick(b,s))
        except Exception:t=None
        if not t or t not in lg:
            if not lg:break
            t=lg[0]
        g=q("/move",{"game":g["game"],"move":t})
    else:
        if not g.get("next_game"):break
        g=q("/game",{})
