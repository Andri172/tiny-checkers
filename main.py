import json,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
S=[[-1]*4 for _ in range(32)]
J=[[-1]*4 for _ in range(32)]
for q in range(32):
 r=q//4;f=(q%4)*2+r%2
 for d in range(4):
  a=1 if d<2 else-1;b=-1 if d%2==0 else 1
  x=r+a;y=f+b
  if 0<=x<8 and 0<=y<8:S[q][d]=x*4+(y>>1)
  x=r+2*a;y=f+2*b
  if 0<=x<8 and 0<=y<8:J[q][d]=x*4+(y>>1)
A=[0,0,2,4,7,11,16,0]
PM=[0]*32;PK=[0]*32;MI=[0]*32
for q in range(32):
 r=q//4;f=(q%4)*2+r%2
 m=A[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f in(0,7))
 if not r:m+=8 if f in(2,6) else 4 if f==4 else 0
 PM[q]=m
 c=min(f,7-f)+min(r,7-r);PK[q]=3*c-6
 MI[q]=(7-r)*4+((7-f)>>1)
W=[0,100,175,100,175];Q=[0,PM,PK,PM,PK]
N=[0];BG=20000;T={};H=[[0]*32 for _ in range(32)]
class X(Exception):pass
def cp(b,s,q,p,c,o):
 k=b[q] in(2,4);a=0
 for d in range(4):
  if not k and (d<2)!=(s>0):continue
  m=S[q][d];l=J[q][d]
  if l<0 or b[l] or not b[m] or (b[m]<3)==(s>0):continue
  a=1;v=b[m];w=b[q];b[m]=0;b[q]=0;b[l]=w
  if not k and (l>27 if s>0 else l<4):o.append((p+(l,),c+(m,)))
  else:cp(b,s,l,p+(l,),c+(m,),o)
  b[m]=v;b[l]=0;b[q]=w
 if not a and c:o.append((p,c))
def gn(b,s):
 o=[]
 for q,v in enumerate(b):
  if v and (v<3)==(s>0):cp(b,s,q,(q,),(),o)
 if o:return o
 for q,v in enumerate(b):
  if v and (v<3)==(s>0):
   k=v in(2,4)
   for d in range(4):
    if not k and (d<2)!=(s>0):continue
    t=S[q][d]
    if t>=0 and not b[t]:o.append(((q,t),()))
 return o
def ev(b,s):
 t=0
 for q,v in enumerate(b):
  if v:t+=(W[v]+Q[v][q if v<3 else MI[q]])*(1 if v<3 else-1)
 return t*s
def ap(b,m):
 p,c=m;v=b[p[0]];n=b[:];n[p[0]]=0
 for x in c:n[x]=0
 n[p[-1]]=v+1 if v in(1,3) and (p[-1]>27 if v==1 else p[-1]<4) else v
 return n
def ky(m,b):
 p,c=m;v=0
 for x in c:v+=100 if b[x] in(1,3) else 175
 if b[p[0]] in(1,3) and (p[-1]>27 if b[p[0]]==1 else p[-1]<4):v+=60
 return(-v,-H[p[0]][p[-1]])
def qs(b,s,a,be,pl,q):
 N[0]+=1
 if N[0]>BG:raise X
 m=gn(b,s)
 if not m:return-99999+pl
 if not m[0][1] or q>10:return ev(b,s)
 bs=-99999
 for mv in sorted(m,key=lambda z:ky(z,b)):
  v=-qs(ap(b,mv),-s,-be,-a,pl+1,q+1)
  if v>bs:bs=v
  if v>a:a=v
  if a>=be:break
 return bs
def sr(b,s,d,a,be,pl):
 N[0]+=1
 if N[0]>BG:raise X
 m=gn(b,s)
 if not m:return-99999+pl
 if d<=0:
  if m[0][1]:return qs(b,s,a,be,pl,0)
  return ev(b,s)
 k=(bytes(b),s);e=T.get(k);ao=a
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1:a=max(a,e[2])
  else:be=min(be,e[2])
  if a>=be:return e[2]
 m=sorted(m,key=lambda z:ky(z,b))
 if e and e[3] in m:m.remove(e[3]);m.insert(0,e[3])
 bs=-99999;bb=m[0]
 for mv in m:
  v=-sr(ap(b,mv),-s,d-1,-be,-a,pl+1)
  if v>bs:bs=v;bb=mv
  if v>a:a=v
  if a>=be:
   if not mv[1]:H[mv[0][0]][mv[0][-1]]+=d*d
   break
 T[k]=(d,0 if bs>ao and bs<be else 1 if bs>=be else 2,bs,bb)
 return bs
def sq(n):return(int(n[1])-1)*4+((ord(n[0])-97)>>1)
def nm(q):return F[(q%4)*2+q//4%2]+str(q//4+1)
def ch(pos,legal):
 p=pos.split();b=[0]*32
 for i,c in enumerate(p[0]):b[i]=".bBwW".index(c)
 s=1 if p[1]=="b" else-1
 rm=[]
 for m in legal:
  q=[sq(m[i:i+2]) for i in range(0,len(m),2)];c=[]
  for i in range(len(q)-1):
   a,z=q[i],q[i+1]
   if abs(z//4-a//4)==2:
    r=(a//4+z//4)//2;f=((a%4)*2+a//4%2+(z%4)*2+z//4%2)//2;c.append(r*4+(f>>1))
  rm.append((tuple(q),tuple(c)))
 if len(rm)==1:return legal[0]
 N[0]=0;best=rm[0]
 for d in range(1,13):
  try:
   a=-99999;be=99999;bs=-99999;bb=best
   for mv in sorted(rm,key=lambda z:ky(z,b)):
    v=-sr(ap(b,mv),-s,d-1,-be,-a,1)
    if v>bs:bs=v;bb=mv
    if v>a:a=v
   best=bb
  except X:break
  if N[0]>BG:break
 return "".join(nm(q) for q in best[0])
def post(p,y):
 r=u.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 with u.urlopen(r) as z:return json.load(z)
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  try:m=ch(g["position"],g["legal_moves"])
  except Exception:m=g["legal_moves"][0]
  try:g=post("/move",{"game":g["game"],"move":m})
  except Exception:
   try:g=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
   except Exception:raise SystemExit("move failed")
