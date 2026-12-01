import json,os,sys,urllib.request
U=os.environ["MAKEFUN_ENV_URL"];F="abcdefgh"
MAN,KING=100,175
P=[0,0,0,0,4,4,4,4,8,8,8,8,12,12,12,12,16,16,16,16,20,20,20,20,24,24,24,24,28,28,28,28]
NE=((-1,-1),(-1,1),(1,-1),(1,1))
N=0;BD=0;TT={};HIST={}
def post(p,b):
 try:
  r=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
  return json.load(urllib.request.urlopen(r))
 except urllib.error.HTTPError as e:sys.exit(p)
def rf(i):r=i>>2;return r,(i&3)*2+(r&1)
def ix(r,f):return (r<<2)+(f>>1)
def parse(pos):
 a=pos.split();b=[0]*32
 for i,c in enumerate(a[0]):b[i]={"b":1,"B":2,"w":3,"W":4}.get(c,0)
 return b,(0 if a[1]=="b" else 1)
def kg(p):return p%2==0
def cl(p):return 0 if p<3 else 1
def caps(b,i,p,seen):
 r,f=rf(i);o=[]
 for dr,df in NE:
  if not kg(p) and (dr>0)!=(cl(p)==0):continue
  r2,f2=r+dr*2,f+df*2
  if not(0<=r2<8 and 0<=f2<8):continue
  j,l=ix(r+dr,f+df),ix(r2,f2)
  if b[j] and cl(b[j])!=cl(p) and not b[l] and j not in seen:o.append((l,j))
 return o
def seq(b,i,p,path,seen,out):
 js=caps(b,i,p,seen)
 if not js:
  if seen:out.append((path,list(seen)))
  return
 for lnd,ov in js:
  nb=list(b);nb[i]=0;nb[ov]=0;nb[lnd]=p
  seq(nb,lnd,p,path+[lnd],seen+[ov],out)
def moves(b,side):
 c=[]
 for i in range(32):
  p=b[i]
  if not p or cl(p)!=side:continue
  o=[];seq(b,i,p,[i],[],o);c+=o
 if c:
  c.sort(key=lambda m:-len(m[1]))
  return c
 s=[]
 for i in range(32):
  p=b[i]
  if not p or cl(p)!=side:continue
  r,f=rf(i)
  for dr,df in NE:
   if not kg(p) and (dr>0)!=(side==0):continue
   r1,f1=r+dr,f+df
   if 0<=r1<8 and 0<=f1<8 and not b[ix(r1,f1)]:s.append(([i,ix(r1,f1)],[]))
 return s
def ap(b,mv):
 path,seen=mv;p=b[path[0]];nb=list(b);nb[path[0]]=0
 for t in seen:nb[t]=0
 q=p
 if not kg(p):
  rr=path[-1]>>2
  if(p==1 and rr==7)or(p==3 and rr==0):q=p+1
 nb[path[-1]]=q;return nb
def ev0(b):
 s=0;bm=0;wm=0
 for i in range(32):
  p=b[i]
  if not p:continue
  rr=i>>2
  if cl(p)==0:
   s+=KING+(P[rr]>>1) if kg(p) else MAN+P[rr];bm+=1
   if i<4:s+=8
  else:
   s-=KING+(P[7-rr]>>1) if kg(p) else MAN+P[7-rr];wm+=1
   if i>27:s-=8
 if bm+wm<12:s+=(bm-wm)*(12-bm-wm)*4
 return s
def ev(b,side):
 v=ev0(b)
 return v if side==0 else -v
def ordk(b,side,mv):
 path,seen=mv
 k=(path[0],path[-1])
 s=HIST.get(k,0)*2
 if seen:s+=900
 else:
  rr=path[-1]>>2
  if not kg(b[path[0]]) and ((side==0 and rr==7)or(side==1 and rr==0)):s+=700
 return -s
def ab(b,side,d,a,be,pv):
 global N
 N+=1
 if N>BD:raise StopIteration
 key=(str(b),side,d)
 t=TT.get(key)
 if t:
  v,f,dep=t
  if dep>=d:
   if f==0:return v
   if f==1 and v>=be:return v
   if f==2 and v<=a:return v
 ms=moves(b,side)
 if not ms:return -90000
 if d<=0:
  if ms[0][1]:d=1
  else:return ev(b,side)
 ms.sort(key=lambda m:ordk(b,side,m))
 a0,be0=a,be;best=-90000
 first=True
 for mv in ms:
  nb=ap(b,mv)
  if first:
   v=-ab(nb,1-side,d-1,-be,-a,True)
   first=False
  else:
   v=-ab(nb,1-side,d-1,-a-1,-a,False)
   if a<v<be:v=-ab(nb,1-side,d-1,-be,-v,True)
  if v>best:best=v
  if best>a:a=best
  if a>=be:break
 flag=2 if best<=a0 else 1 if best>=be0 else 0
 TT[key]=(best,flag,d)
 return best
def choose(pos,limit):
 global N,TT,BD
 b,side=parse(pos);ms=moves(b,side)
 if len(ms)<2:return ms[0]
 BD=limit;best,bm=-90000,ms[0]
 ms.sort(key=lambda m:ordk(b,side,m))
 for mv in ms:
  try:v=-ab(ap(b,mv),1-side,7,-90000,-best,True)
  except StopIteration:break
  if v>best:
   best,bm=v,mv
   HIST[(mv[0][0],mv[0][-1])]=HIST.get((mv[0][0],mv[0][-1]),0)+1
 return bm
def fmt(mv):return "".join(F[rf(i)[1]]+str(rf(i)[0]+1) for i in mv[0])
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  N=0;TT={}
  m=fmt(choose(g["position"],300000))
  if m not in g["legal_moves"]:m=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":m})
print("W%s D%s L%s"%(g.get("wins"),g.get("draws"),g.get("losses")),file=sys.stderr)
