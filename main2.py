import json,os,sys,urllib.request as U
E=os.environ.get("MAKEFUN_ENV_URL")
F="abcdefgh"
D=(-9,9,-7,7)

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

def jm(b,i,s,pt):
    p=b[i];k=p.isupper();r=[]
    for d in D:
        if not k and ((s=='b')!=(d>0)):continue
        df=1 if d in(9,7) else -1
        if not 0<=i%8+df<8:continue
        j=i+d
        if j<0 or j>63 or not b[j] or b[j].lower()==s:continue
        if not 0<=j%8+df<8:continue
        t=j+d
        if t<0 or t>63 or b[t]:continue
        nb=list(b);nb[i]=0;nb[j]=0
        cr=(not k)and((s=='b'and t//8==7)or(s=='w'and t//8==0))
        nb[t]='B'if(k or cr)else s
        if cr:r.append(pt+[t])
        else:
            z=jm(nb,t,s,pt+[t])
            r+=z if z else [pt+[t]]
    return r

def mv(b,s):
    c=[]
    for i in range(64):
        if b[i]and b[i].lower()==s:c+=jm(b,i,s,[i])
    if c:return c
    o=[]
    for i in range(64):
        p=b[i]
        if not p or p.lower()!=s:continue
        k=p.isupper()
        for d in D:
            if not k and ((s=='b')!=(d>0)):continue
            df=1 if d in(9,7) else -1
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
    v=0
    for i,p in enumerate(b):
        if not p:continue
        if p=='b':v+=100+(i//8)*4
        elif p=='B':v+=165
        elif p=='w':v-=100+(7-i//8)*4
        else:v-=165
    return v

def ab(b,s,d,a,be,n):
    n[0]-=1
    m=mv(b,s)
    if not m:return -9999
    cap=abs(m[0][0]-m[0][1])>9
    if (d<1 and not cap) or n[0]<1:
        return ev(b) if s=='b' else -ev(b)
    m.sort(key=lambda p:(abs(p[0]-p[1])<10,len(p)),reverse=True)
    best=-10000
    for p in m:
        v=-ab(ap(b,p,s),'w'if s=='b'else'b',d-1,-be,-a,n)
        if v>best:best=v
        if v>a:a=v
        if a>=be:break
    return best

def pick(b,s):
    m=mv(b,s)
    if len(m)==1:return m[0]
    m.sort(key=lambda p:(abs(p[0]-p[1])<10,len(p)),reverse=True)
    best=m[0];bv=-10000;n=[8000]
    for p in m:
        v=-ab(ap(b,p,s),'w'if s=='b'else'b',6,-10000,10000,n)
        if v>bv:bv=v;best=p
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
