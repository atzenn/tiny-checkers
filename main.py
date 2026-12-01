import json,os,sys,urllib.request
U=os.environ["MAKEFUN_ENV_URL"];S="abcdefgh"
MAN,KING=100,175
P=[0,0,0,0,4,4,4,4,8,8,8,8,12,12,12,12,16,16,16,16,20,20,20,20,24,24,24,24,28,28,28,28]
DIRS=[(-1,-1),(-1,1),(1,-1),(1,1)]
N=0;LIM=0;TT={};HIS={}
def post(u,b):
 try:
  r=urllib.request.Request(U+u,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
  return json.load(urllib.request.urlopen(r))
 except urllib.error.HTTPError as e:sys.exit(u)
def rc(i):r=i>>2;return r,(i&3)*2+(r&1)
def cr(r,c):return (r<<2)+(c>>1)
def rd(pos):
 t=pos.split();b=[0]*32
 for i,c in enumerate(t[0]):b[i]={"b":1,"B":2,"w":3,"W":4}.get(c,0)
 return b,0 if t[1]=="b" else 1
def king(p):return p%2==0
def side(p):return 0 if p<3 else 1
def caps(b,i,p,seen):
 r,c=rc(i);o=[]
 for dr,dc in DIRS:
  if not king(p) and (dr>0)!=(side(p)==0):continue
  r2,c2=r+dr*2,c+dc*2
  if not(0<=r2<8 and 0<=c2<8):continue
  j,t=cr(r+dr,c+dc),cr(r2,c2)
  if b[j] and side(b[j])!=side(p) and not b[t] and j not in seen:o.append((t,j))
 return o
def jump(b,i,p,path,seen,out):
 js=caps(b,i,p,seen)
 if not js:
  if seen:out.append((path,list(seen)))
  return
 for t,j in js:
  nb=list(b);nb[i]=0;nb[j]=0;nb[t]=p
  jump(nb,t,p,path+[t],seen+[j],out)
def gen(b,s):
 c=[]
 for i in range(32):
  p=b[i]
  if not p or side(p)!=s:continue
  o=[];jump(b,i,p,[i],[],o);c+=o
 if c:
  c.sort(key=lambda m:-len(m[1]));return c
 z=[]
 for i in range(32):
  p=b[i]
  if not p or side(p)!=s:continue
  r,c=rc(i)
  for dr,dc in DIRS:
   if not king(p) and (dr>0)!=(s==0):continue
   r1,c1=r+dr,c+dc
   if 0<=r1<8 and 0<=c1<8 and not b[cr(r1,c1)]:z.append(([i,cr(r1,c1)],[]))
 return z
def ap(b,mv):
 path,tk=mv;p=b[path[0]];nb=list(b);nb[path[0]]=0
 for t in tk:nb[t]=0
 q=p
 if not king(p):
  rr=path[-1]>>2
  if(p==1 and rr==7)or(p==3 and rr==0):q=p+1
 nb[path[-1]]=q;return nb
def ev0(b):
 s=0;bm=0;wm=0
 for i in range(32):
  p=b[i]
  if not p:continue
  rr=i>>2
  if side(p)==0:
   s+=KING+(P[rr]>>1) if king(p) else MAN+P[rr];bm+=1
   if i<4:s+=8
  else:
   s-=KING+(P[7-rr]>>1) if king(p) else MAN+P[7-rr];wm+=1
   if i>27:s-=8
 if bm+wm<12:s+=(bm-wm)*(12-bm-wm)*4
 return s
def ev(b,s):
 v=ev0(b);return v if s==0 else -v
def ordm(b,s,mv):
 path,tk=mv;k=(path[0],path[-1])
 s2=HIS.get(k,0)*2
 if tk:s2+=900
 else:
  rr=path[-1]>>2
  if not king(b[path[0]]) and ((s==0 and rr==7)or(s==1 and rr==0)):s2+=700
 return -s2
def ab(b,s,d,a,be,pv):
 global N
 N+=1
 if N>LIM:raise StopIteration
 key=(str(b),s,d)
 t=TT.get(key)
 if t:
  v,f,dp=t
  if dp>=d:
   if f==0:return v
   if f==1 and v>=be:return v
   if f==2 and v<=a:return v
 ms=gen(b,s)
 if not ms:return -90000
 if d<=0:
  if ms[0][1]:d=1
  else:return ev(b,s)
 ms.sort(key=lambda m:ordm(b,s,m))
 a0,be0=a,be;best=-90000;first=True
 for mv in ms:
  nb=ap(b,mv)
  if first:
   v=-ab(nb,1-s,d-1,-be,-a,True);first=False
  else:
   v=-ab(nb,1-s,d-1,-a-1,-a,False)
   if a<v<be:v=-ab(nb,1-s,d-1,-be,-v,True)
  if v>best:best=v
  if best>a:a=best
  if a>=be:break
 fl=2 if best<=a0 else 1 if best>=be0 else 0
 TT[key]=(best,fl,d)
 return best
def choose(pos,limit):
 global N,LIM
 b,s=rd(pos);ms=gen(b,s)
 if len(ms)<2:return ms[0]
 LIM=limit;best,bm=-90000,ms[0]
 ms.sort(key=lambda m:ordm(b,s,m))
 for mv in ms:
  try:v=-ab(ap(b,mv),1-s,7,-90000,-best,True)
  except StopIteration:break
  if v>best:best,bm=v,mv;HIS[(mv[0][0],mv[0][-1])]=HIS.get((mv[0][0],mv[0][-1]),0)+1
 return bm
def fm(mv):return "".join(S[rc(i)[1]]+str(rc(i)[0]+1) for i in mv[0])
if __name__=="__main__":
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   N=0;TT={}
   m=fm(choose(g["position"],300000))
   if m not in g["legal_moves"]:m=g["legal_moves"][0]
   g=post("/move",{"game":g["game"],"move":m})
 print("W%s D%s L%s"%(g.get("wins"),g.get("draws"),g.get("losses")),file=sys.stderr)
