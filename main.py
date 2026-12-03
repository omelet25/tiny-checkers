import json,os
from urllib.request import Request,urlopen
E=os.environ["MAKEFUN_ENV_URL"]
def post(p,b):
 for _ in range(4):
  try:
   with urlopen(Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"}),timeout=30) as r:return json.load(r)
  except Exception:pass
 return None
F=[(i%4)*2+(i//4)%2 for i in range(32)]
R=[i//4 for i in range(32)]
SQ=["abcdefgh"[F[i]]+str(R[i]+1) for i in range(32)]
def nb(i,x,y):
 f,r=F[i]+x,R[i]+y
 return r*4+(f-r%2)//2 if 0<=f<8 and 0<=r<8 else -1
ST=[[nb(i,x,y) for x,y in((1,1),(-1,1),(1,-1),(-1,-1))] for i in range(32)]
PM=(5,3,3,5,2,3,3,2,3,5,5,3,4,7,7,4,6,9,9,6,9,12,12,9,14,16,16,14,0,0,0,0)
KV=150
VT=[[0]*32 for _ in range(5)]
for i in range(32):
 VT[1][i]=100+PM[i];VT[2][i]=KV+min(F[i],7-F[i])+min(R[i],7-R[i]);VT[3][i]=-100-PM[31-i];VT[4][i]=-VT[2][i]
MT=(0,100,KV,-100,-KV)
V=(0,1,3,1,3)
INF=10**9
TT={};ND=[0];BUD=[0]
MCAP=20000;TOT=12000000
class AB(Exception):pass
def dr(p):return (0,1) if p==1 else (2,3) if p==3 else (0,1,2,3)
def cr(p,l):return (p==1 and R[l]==7) or (p==3 and R[l]==0)
def cf(B,i,p,out,path,cv):
 made=False
 for d in dr(p):
  m=ST[i][d];j=ST[m][d] if m>=0 else -1
  if j>=0 and not B[j]:
   q=B[m]
   if q and (q<3)!=(p<3):
    B[i]=0;B[m]=0
    if cr(p,j):
     B[j]=p+1;out.append((path+(j,),cv+V[q]));B[j]=0
    else:
     B[j]=p
     if not cf(B,j,p,out,path+(j,),cv+V[q]):out.append((path+(j,),cv+V[q]))
     B[j]=0
    B[i]=p;B[m]=q;made=True
 return made
def gen(B,side):
 own=(1,2) if side>0 else (3,4);caps=[]
 for i in range(32):
  if B[i] in own:cf(B,i,B[i],caps,(i,),0)
 if caps:return caps,True
 return [((i,t),0) for i in range(32) if B[i] in own for d in dr(B[i]) for t in (ST[i][d],) if t>=0 and not B[t]],False
def ap(B,path):
 N=B[:];p=N[path[0]];N[path[0]]=0;cap=False
 for k in range(len(path)-1):
  a,b=path[k],path[k+1]
  if abs(R[b]-R[a])==2:
   f=(F[a]+F[b])//2;r=(R[a]+R[b])//2;N[r*4+(f-r%2)//2]=0;cap=True
 l=path[-1]
 if cr(p,l):p+=1
 N[l]=p
 return N,cap
def ev(B):
 s=sum(VT[p][i] for i,p in enumerate(B) if p);m=sum(MT[p] for p in B);n=32-B.count(0)
 return s+m*(24-n)//40
def sr(B,side,depth,a,b,ply,ncp):
 ND[0]+=1
 if ND[0]>BUD[0]:raise AB
 if ncp>=40:return 0,None
 mv,cap=gen(B,side)
 if not mv:return -100000+ply,None
 if depth<=0:
  if not cap:return side*ev(B),None
  tm=None
 else:
  key=(bytes(B),side,ncp if ncp>16 else 0)
  ent=TT.get(key);tm=None
  if ent:
   if ent[0]>=depth:
    v=ent[1]
    if ent[2]==0:return v,ent[3]
    if ent[2]==1:a=max(a,v)
    else:b=min(b,v)
    if a>=b:return v,ent[3]
   tm=ent[3]
 mv.sort(key=lambda x:-(x[1]+(10**7 if x[0]==tm else 0)+(400 if not cap and cr(B[x[0][0]],x[0][-1]) else 0)))
 a0=a;best=-INF;bp=None
 for path,cv in mv:
  N,c=ap(B,path)
  sc=-sr(N,-side,depth-1,-b,-a,ply+1,0 if c else ncp+1)[0]
  if sc>best:
   best=sc;bp=path
   if sc>a:
    a=sc
    if a>=b:break
 if depth>0:
  if len(TT)>99999:TT.clear()
  TT[key]=(depth,best,2 if best<=a0 else 1 if best>=b else 0,bp)
 return best,bp
def nm(path):return "".join(SQ[i] for i in path)
def fb(legal):
 return max(legal,key=lambda s:(len(s),abs(int(s[3])-int(s[1]))==2))
def choose(B,side,ncp,legal):
 mv=gen(B,side)[0];L=set(legal)
 cand=[p for p,c in mv if nm(p) in L]
 if not cand:return fb(legal)
 if len(cand)==1:return nm(cand[0])
 BUD[0]=ND[0]+max(1500,min(MCAP,(TOT-ND[0])//60))
 best=cand[0];paths=set(cand);d=1
 while d<=30 and ND[0]<=BUD[0]:
  try:sc,bp=sr(B,side,d,-INF,INF,0,ncp)
  except AB:break
  if bp in paths:best=bp
  d+=1
 return nm(best)
while True:
 g=post("/game",{})
 if not g or g.get("status")=="done":break
 while g and g.get("status")=="your_move":
  pos=g["position"].split()
  B=list(map(".bBwW".index,pos[0]))
  side=1 if pos[1]=="b" else -1
  try:m=choose(B,side,int(pos[2]),g["legal_moves"])
  except Exception:m=fb(g["legal_moves"])
  r=post("/move",{"game":g["game"],"move":m})
  if r is None:
   alt=[x for x in g["legal_moves"] if x!=m]
   if alt:r=post("/move",{"game":g["game"],"move":fb(alt)})
   if r is None:
    post("/resign",{"game":g["game"]});g=post("/game",{});continue
  g=r
