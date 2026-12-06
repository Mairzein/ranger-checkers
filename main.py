import json,os,sys,urllib.request,urllib.error
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
F="abcdefgh"
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d,(dr,df) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  a=r+dr;c=f+df
  if 0<=a<8 and 0<=c<8:S[q][d]=a*4+(c>>1)
  a+=dr;c+=df
  if 0<=a<8 and 0<=c<8:J[q][d]=a*4+(c>>1)
def nm(s):return F[(s&3)*2+((s>>2)&1)]+str((s>>2)+1)
def sq(n):return (ord(n[1])-49)*4+((ord(n[0])-97)>>1)
def post(p,b):
 q=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q) as r:return json.load(r)
 except urllib.error.HTTPError as e:sys.exit(f"{p}: HTTP {e.code}")
def parse(t):
 p=t.split();b=[0,0,0,0]
 for i,c in enumerate(p[0]):
  if c!='.':b['bBwW'.index(c)]|=1<<i
 return b[0],b[1],b[2],b[3],0 if p[1]=='b' else 1
def gen(bm,bk,wm,wk,sd):
 us=bm|bk if sd==0 else wm|wk;th=wm|wk if sd==0 else bm|bk;ku=bk if sd==0 else wk;oc=us|th;cp=[]
 def jp(ps,us2,th2,ku2,cap,path):
  kg=(ku2>>ps)&1;ds=range(4) if kg else (range(2) if sd==0 else range(2,4));an=False
  for d in ds:
   m=S[ps][d];l=J[ps][d]
   if m>=0 and l>=0 and (th2>>m)&1 and not (us2|th2)>>l&1:
    an=True
    if not kg and (l>=28 if sd==0 else l<4):cp.append((path+[l],cap|(1<<m),True))
    else:jp(l,us2^(1<<ps)|(1<<l),th2^(1<<m),ku2^(1<<ps)|(1<<l) if kg else ku2,cap|(1<<m),path+[l])
  if not an and cap:cp.append((tuple(path),cap,False))
 x=us
 while x:
  l=x&-x;q=l.bit_length()-1;x^=l;jp(q,us,th,ku,0,[q])
 if cp:return cp
 mv=[];x=us
 while x:
  l=x&-x;q=l.bit_length()-1;x^=l;kg=(ku>>q)&1;ds=range(4) if kg else (range(2) if sd==0 else range(2,4))
  for d in ds:
   t=S[q][d]
   if t>=0 and not oc>>t&1:mv.append(((q,t),0,not kg and (t>=28 if sd==0 else t<4)))
 return mv
def apply(bm,bk,wm,wk,sd,mv):
 path,cap,cr=mv;a=path[0];z=path[-1]
 if sd==0:
  kg=(bk>>a)&1;bm&=~(1<<a);bk&=~(1<<a)
  if cr or kg:bk|=1<<z
  else:bm|=1<<z
  wm&=~cap;wk&=~cap
 else:
  kg=(wk>>a)&1;wm&=~(1<<a);wk&=~(1<<a)
  if cr or kg:wk|=1<<z
  else:wm|=1<<z
  bm&=~cap;bk&=~cap
 return bm,bk,wm,wk,1-sd
def ev(bm,bk,wm,wk,sd,mob):
 s=0
 for bb,sg,kgv in ((bm,1,0),(bk,1,1),(wm,-1,0),(wk,-1,1)):
  x=bb
  while x:
   l=x&-x;q=l.bit_length()-1;x^=l;r=q>>2;f=(q&3)*2+(r&1)
   if kgv:s+=sg*(280+(8 if 2<=f<=5 and 2<=r<=5 else 0))
   else:
    a=r if sg>0 else 7-r;s+=sg*(100+6*a+(6 if 2<=f<=5 and 3<=r<=4 else 0)+(4 if a==0 else 0))
 return (s if sd==0 else -s)+2*mob
N=0;LIM=9000;BM=None;T={}
def sr(bm,bk,wm,wk,sd,d,a,b,ply):
 global N,BM;N+=1
 if N>LIM:raise TimeoutError
 k=(bm,bk,wm,wk,sd);e=T.get(k);a0=a
 if e and e[0]>=d and (e[2]==0 or e[2]==1 and e[1]>=b or e[2]==2 and e[1]<=a):return e[1]
 mv=gen(bm,bk,wm,wk,sd)
 if not mv:return -10000+ply
 if d<=0:
  if not mv[0][1]:return ev(bm,bk,wm,wk,sd,len(mv))
  d=0
 best=-10001
 mv.sort(key=lambda m:(-m[1].bit_count(),-m[2],-(m[0][-1]>>2) if sd==0 else (m[0][-1]>>2)-7))
 for m in mv:
  sc=-sr(*apply(bm,bk,wm,wk,sd,m),d-1,-b,-a,ply+1)
  if sc>best:
   best=sc
   if ply==0:BM=m
  if best>a:a=best
  if a>=b:break
 if abs(best)<9000:T[k]=(d,best,2 if best<=a0 else 1 if best>=b else 0)
 return best
def choose(pos,legal):
 bm,bk,wm,wk,sd=parse(pos)
 if len(legal)==1:return legal[0]
 global N,BM,T;CB=None;N=0;T={}
 try:
  for d in range(1,13):
   BM=None;sr(bm,bk,wm,wk,sd,d,-10**9,10**9,0)
   if BM is not None:CB=BM
 except TimeoutError:pass
 if CB is None:return legal[0]
 t="".join(nm(q) for q in CB[0])
 return t if t in legal else legal[0]
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
