import json,os,sys,urllib.request as R
E=os.environ["MAKEFUN_ENV_URL"]
S=[];J=[]
for s in range(32):
 r,f=s>>2,((s&3)<<1)|((s>>2)&1);a=[];c=[]
 for u,v in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=r+u,f+v
  if 0<=x<8 and 0<=y<8:
   a.append(x*4+(y>>1));x+=u;y+=v;c.append(x*4+(y>>1) if 0<=x<8 and 0<=y<8 else -1)
  else:a.append(-1);c.append(-1)
 S.append(a);J.append(c)
D=((),(0,1),(0,1,2,3),(2,3),(0,1,2,3))
M=[];N=[];PM=[];PK=[]
for s in range(32):
 r,f=s>>2,((s&3)<<1)|((s>>2)&1);x,y=7-r,7-f
 M.append(x*4+((y-(x&1))>>1));N.append(chr(97+f)+str(r+1))
 PM.append((0,5,9,13,18,24,31,0)[r]+(4 if 2<=f<=5 else 0)+(6 if r<1 else 0)+(4 if r==6 and 2<=f<=5 else 0))
 PK.append(6-abs(2*r-7)//2-abs(2*f-7)//2+(4 if 2<=f<=5 and 2<=r<=5 else 0))
K=160
def cp(b,s,p,pa,h,o):
 e=0
 for d in D[p]:
  m=S[s][d];l=J[s][d]
  if l>=0 and not b[l]:
   q=b[m]
   if q and (q<3)!=(p<3):
    e=1;b[m]=0;b[s]=0;b[l]=p
    if p==1 and l>27 or p==3 and l<4:o.append((pa+[l],h+[m]))
    else:cp(b,l,p,pa+[l],h+[m],o)
    b[m]=q;b[s]=p;b[l]=0
 if not e and h:o.append((pa,h))
def gn(b,t):
 o=[];me=(1,2) if t<1 else (3,4)
 for s in range(32):
  if b[s] in me:cp(b,s,b[s],[s],[],o)
 if o:return o
 for s in range(32):
  p=b[s]
  if p in me:
   for d in D[p]:
    l=S[s][d]
    if l>=0 and not b[l]:o.append(([s,l],[]))
 return o
def do(b,m):
 pa,h=m;p=b[pa[0]];t=[(x,b[x]) for x in h]
 for x in h:b[x]=0
 b[pa[0]]=0;q=p
 if p==1 and pa[-1]>27:q=2
 elif p==3 and pa[-1]<4:q=4
 b[pa[-1]]=q
 return p,t
def un(b,m,u):
 pa,h=m;p,t=u;b[pa[-1]]=0;b[pa[0]]=p
 for x,q in t:b[x]=q
def ev(b):
 s=0
 for i,p in enumerate(b):
  if p==1:s+=100+PM[i]
  elif p==2:s+=K+PK[i]
  elif p==3:s-=100+PM[M[i]]
  elif p==4:s-=K+PK[M[i]]
 return s
MA=100000;nd=0;TN=0;TT={}
class AB(Exception):pass
def ng(b,t,dp,a,be,pl,nc):
 global nd;nd+=1
 if nd>BD:raise AB
 if nc>39:return 0
 mv=gn(b,t)
 if not mv:return -MA+pl
 ic=bool(mv[0][1])
 if dp<=0 and not ic:
  e=ev(b)
  return e if t<1 else -e
 ky=None
 if dp>2:
  a0,b0=a,be;ky=(bytes(b),t);ht=TT.get(ky)
  if ht and ht[0]>=dp:
   v,fl=ht[1],ht[2]
   if fl<1:return v
   if fl==1:a=max(a,v)
   else:be=min(be,v)
   if a>=be:return v
 def sk(m):
  pa,h=m;z=sum((K if b[x]>1 and b[x]%2==0 else 100) for x in h)*4
  if b[pa[0]]==1 and pa[-1]>27 or b[pa[0]]==3 and pa[-1]<4:z+=60
  return -z
 mv.sort(key=sk)
 bs=-MA-1
 for m in mv:
  u=do(b,m)
  v=-ng(b,1-t,dp-1 if dp>0 else 0,-be,-a,pl+1,0 if m[1] else nc+1)
  un(b,m,u)
  if v>bs:bs=v
  if v>a:a=v
  if a>=be:break
 if ky:
  TT[ky]=(dp,bs,2 if bs<=a0 else 1 if bs>=b0 else 0)
 return bs
def ch(b,t,nc):
 global nd,BD,TN
 mv=gn(b,t)
 if len(mv)==1:return mv[0]
 BD=16000 if TN<8000000 else 8000 if TN<12000000 else 1200
 if len(TT)>400000:TT.clear()
 bs=mv[0];dp=1;nd=0
 while dp<41:
  sn=b[:]
  try:
   al=-MA-1;sc=[]
   for m in mv:
    u=do(b,m)
    v=-ng(b,1-t,dp-1,-MA-1,-al if sc else MA+1,1,0 if m[1] else nc+1)
    un(b,m,u);sc.append((v,m))
    if v>al:al=v
   sc.sort(key=lambda z:-z[0]);bs=sc[0][1];mv=[m for _,m in sc]
  except AB:
   b[:]=sn;break
  dp+=1
 TN+=nd
 return bs
def post(p,y):
 q=R.Request(E+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:return json.loads(R.urlopen(q).read()),0
 except Exception as x:return None,getattr(x,"code",1)
while True:
 g,_=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  z=g["position"].split();b=[{"b":1,"B":2,"w":3,"W":4}.get(c,0) for c in z[0]]
  m=ch(b,0 if z[1]=="b" else 1,int(z[2]))
  g2,e=post("/move",{"game":g["game"],"move":"".join(N[x] for x in m[0])})
  if e:g2,e=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
  g=g2
 print("game",g["game"],g["outcome"],g["reason"],file=sys.stderr)
print("done",g.get("wins"),"W",g.get("draws"),"D",g.get("losses"),"L",file=sys.stderr)
