import json,os;from urllib.request import urlopen
E=os.environ["MAKEFUN_ENV_URL"]
def post(p,b):
 for _ in range(4):
  try:
   with urlopen(E+p,data=json.dumps(b).encode(),timeout=30) as r:return json.load(r)
  except Exception:pass
F=[(i%4)*2+(i//4)%2 for i in range(32)]
R=[i//4 for i in range(32)]
def nb(i,x,y):
 f,r=F[i]+x,R[i]+y
 return r*4+(f-r%2)//2 if 0<=f<8 and 0<=r<8 else -1
ST=[[nb(i,x,y) for x,y in((1,1),(-1,1),(1,-1),(-1,-1))] for i in range(32)];DR=[None,(0,1),(0,1,2,3),(2,3),(0,1,2,3)]
PM=(5,3,3,5,2,3,3,2,3,5,5,3,4,7,7,4,6,9,9,6,9,12,12,9,14,16,16,14,0,0,0,0);KV=150
VT=[[0,100+PM[i],KV+min(F[i],7-F[i])+min(R[i],7-R[i]),-100-PM[31-i],0] for i in range(32)]
for r in VT:r[4]=-r[2]
V=(0,1,3,1,3);TT={};ND=[0];BUD=[0];INF=10**9
class AB(Exception):pass
def cr(p,l):return (p==1 and R[l]==7) or (p==3 and R[l]==0)
def cf(B,i,p,out,path,cv):
 for d in DR[p]:
  m=ST[i][d];j=ST[m][d] if m>=0 else -1
  if j>=0 and not B[j]:
   q=B[m]
   if q and (q<3)!=(p<3):
    B[i]=0;B[m]=0;p2=path+(j,)
    if cr(p,j):
     B[j]=p+1;out.append((p2,cv+V[q]));B[j]=0
    else:
     B[j]=p;k=len(out)
     cf(B,j,p,out,p2,cv+V[q])
     if len(out)==k:out.append((p2,cv+V[q]))
     B[j]=0
    B[i]=p;B[m]=q
def gen(B,side):
 own=(1,2) if side>0 else (3,4);caps=[]
 for i in range(32):
  if B[i] in own:cf(B,i,B[i],caps,(i,),0)
 if caps:return caps,True
 return [((i,t),0) for i in range(32) if B[i] in own for d in DR[B[i]] for t in (ST[i][d],) if t>=0 and not B[t]],False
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
 s=0;mo=0
 for i,p in enumerate(B):
  if p:
   s+=VT[i][p]
   for d in DR[p]:
    t=ST[i][d]
    if t>=0 and not B[t]:mo+=1 if p<3 else -1
 return s+3*mo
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
 mv.sort(key=lambda x:-(x[1]*100+(10**7 if x[0]==tm else 0)))
 a0=a;best=-INF;bp=None
 for idx,(path,cv) in enumerate(mv):
  N,c=ap(B,path);nc=0 if c else ncp+1
  if idx==0 or depth<=0:
   sc=-sr(N,-side,depth-1,-b,-a,ply+1,nc)[0]
  else:
   dd=depth-1
   if not cap and depth>=2 and idx>=3:dd=depth-2-(idx>=7)
   sc=-sr(N,-side,dd,-a-1,-a,ply+1,nc)[0]
   if sc>a and dd<depth-1:sc=-sr(N,-side,depth-1,-a-1,-a,ply+1,nc)[0]
   if a<sc<b:sc=-sr(N,-side,depth-1,-b,-a,ply+1,nc)[0]
  if sc>best:
   best=sc;bp=path
   if sc>a:
    a=sc
    if a>=b:break
 if depth>0:
  if len(TT)>99999:TT.clear()
  TT[key]=(depth,best,2 if best<=a0 else 1 if best>=b else 0,bp)
 return best,bp
def nm(path):return "".join("abcdefgh"[F[i]]+str(R[i]+1) for i in path)
def fb(legal):return max(legal,key=len)
def choose(B,side,ncp,legal,game):
 mv=gen(B,side)[0];L=set(legal)
 cand=[p for p,c in mv if nm(p) in L]
 if not cand:return fb(legal)
 if len(cand)==1:return nm(cand[0])
 BUD[0]=ND[0]+max(2000,min(50000,(17000000-ND[0])//(1100-44*game)))
 best=cand[0];d=1
 while d<=40:
  try:sc,bp=sr(B,side,d,-INF,INF,0,ncp)
  except AB:break
  if bp in cand:best=bp
  d+=1
 return nm(best)
while True:
 g=post("/game",{})
 if not g or g.get("status")=="done":break
 while g and g.get("status")=="your_move":
  pos=g["position"].split()
  B=list(map(".bBwW".index,pos[0]))
  side=1 if pos[1]=="b" else -1
  try:m=choose(B,side,int(pos[2]),g["legal_moves"],g.get("game",1))
  except Exception:m=fb(g["legal_moves"])
  r=post("/move",{"game":g["game"],"move":m})
  if r is None:
   alt=[x for x in g["legal_moves"] if x!=m]
   if alt:r=post("/move",{"game":g["game"],"move":fb(alt)})
   if r is None:
    post("/resign",{"game":g["game"]});g=post("/game",{});continue
  g=r