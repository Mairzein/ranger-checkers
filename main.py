# E2 bitboard 64-petak (YANG BERUBAH dari E1)
import json,os,sys,urllib.request,urllib.error
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
M=(1<<64)-1;FA=0x0101010101010101;FH=0x8080808080808080;CE=0x00003C3C3C3C0000
RK=[255<<8*i for i in range(8)]
F="abcdefgh"
def nm(s):return F[s&7]+str((s>>3)+1)
def sq(n):return (ord(n[1])-49)*8+(ord(n[0])-97)
def post(p,b):
 q=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q) as r:return json.load(r)
 except urllib.error.HTTPError as e:sys.exit(f"{p}: HTTP {e.code}")
def parse(t):
 p=t.split();bm=bk=wm=wk=0
 for i,c in enumerate(p[0]):
  if c!='.':
   r=i>>2;f=(i&3)*2+(r&1);s=r*8+f;b=1<<s
   if c=='b':bm|=b
   elif c=='B':bk|=b
   elif c=='w':wm|=b
   else:wk|=b
 return bm,bk,wm,wk,0 if p[1]=='b' else 1
def jp(s,us,th,kg,cap,path,sd):
 r=s>>3;f=s&7;ds=((1,-1),(1,1),(-1,-1),(-1,1)) if kg else (((1,-1),(1,1)) if sd==0 else ((-1,-1),(-1,1)));out=[];an=False
 for dr,df in ds:
  m=r+dr;n=f+df;l=r+2*dr;o=f+2*df
  if 0<=l<8 and 0<=o<8 and (th>>(m*8+n))&1 and not (us|th)>>(l*8+o)&1:
   an=True;a=1<<(m*8+n);z=l*8+o;cr=(not kg) and (l==7 if sd==0 else l==0)
   if cr:out.append((path+(z,),cap|a,True))
   else:out+=jp(z,us^(1<<s)|(1<<z),th^a,kg,cap|a,path+(z,),sd)
 if not an and cap:out.append((path,cap,False))
 return out
def gen(bm,bk,wm,wk,sd):
 if sd==0:um,uk,tm,tk=bm,bk,wm,wk
 else:um,uk,tm,tk=wm,wk,bm,bk
 us=um|uk;th=tm|tk;oc=us|th;cp=[]
 x=us
 while x:
  l=x&-x;s=l.bit_length()-1;x^=l
  cp+=jp(s,us,th,(uk>>s)&1,0,(s,),sd)
 if cp:
  cp.sort(key=lambda m:(-m[1].bit_count(),-m[2]));return cp
 mv=[]
 def qm(bb,d,mask):
  y=(bb<<d&M if d>0 else bb>>-d)&~oc&M&mask
  while y:
   l=y&-y;z=l.bit_length()-1;y^=l;t=z-d
   mv.append(((t,z),0,(z>>3)==(7 if sd==0 else 0)))
 if sd==0:
  qm(um,7,~FH);qm(um,9,~FA);qm(uk,7,~FH);qm(uk,9,~FA);qm(uk,-9,~FH);qm(uk,-7,~FA)
 else:
  qm(um,-9,~FH);qm(um,-7,~FA);qm(uk,7,~FH);qm(uk,9,~FA);qm(uk,-9,~FH);qm(uk,-7,~FA)
 mv.sort(key=lambda m:(-m[2],-(m[0][-1]>>3) if sd==0 else (m[0][-1]>>3)))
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
 s=300*bk.bit_count()+8*(bk&CE).bit_count()-300*wk.bit_count()-8*(wk&CE).bit_count()
 for r in range(8):
  s+=(bm&RK[r]).bit_count()*(100+6*r)-(wm&RK[r]).bit_count()*(100+6*(7-r))
 s+=(bm&255).bit_count()*4-(wm>>56).bit_count()*4
 return (s if sd==0 else -s)+2*mob
N=0;LIM=18000;BM=None;T={}
def sr(bm,bk,wm,wk,sd,d,a,b,ply):
 global N,BM;N+=1
 if N>LIM:raise TimeoutError
 k=(bm,bk,wm,wk,sd);e=T.get(k);a0=a
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:a=max(a,e[1])
  else:b=min(b,e[1])
  if a>=b:return e[1]
 mv=gen(bm,bk,wm,wk,sd)
 if not mv:return -10000+ply
 if e and len(e)>3 and e[3] in mv:mv.remove(e[3]);mv.insert(0,e[3])
 if d<=0 and not mv[0][1]:return ev(bm,bk,wm,wk,sd,len(mv))
 best=-10001;bv=None
 for m in mv:
  sc=-sr(*apply(bm,bk,wm,wk,sd,m),d-1,-b,-a,ply+1)
  if sc>best:
   best=sc;bv=m
   if ply==0:BM=m
  if best>a:a=best
  if a>=b:break
 if abs(best)<9000:T[k]=(d,best,0 if best>a0 and best<b else 1 if best>=b else 2,bv)
 return best
def choose(pos,legal):
 bm,bk,wm,wk,sd=parse(pos)
 if len(legal)==1:return legal[0]
 global N,BM,T;CB=None;N=0;T={}
 try:
  for d in range(1,17):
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
 print(f"{g['game']} {g['outcome']} {g['reason']}",file=sys.stderr)
print(g.get('wins'),g.get('draws'),g.get('losses'),file=sys.stderr)
