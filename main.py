import sys,os,json,urllib.request
def rc(i):
 r=i//4;c=(i%4)*2+(r%2);return r,c
def ir(r,c):return r*4+(c-(r%2))//2
DIRS=[(1,1),(1,-1),(-1,1),(-1,-1)]
STEP=[[None]*4 for _ in range(32)];JUMP=[[None]*4 for _ in range(32)]
for i in range(32):
 r,c=rc(i)
 for d,(dr,dc) in enumerate(DIRS):
  nr,nc=r+dr,c+dc
  if 0<=nr<8 and 0<=nc<8:
   STEP[i][d]=ir(nr,nc)
   nr2,nc2=r+2*dr,c+2*dc
   if 0<=nr2<8 and 0<=nc2<8:JUMP[i][d]=(ir(nr2,nc2),ir(nr,nc))
B=(1,2);W=(3,4);K=(2,4)
def ib(p):return p in B
def iw(p):return p in W
def ik(p):return p in K
def op(p):return W if ib(p) else B
def fd(p):return (0,1,2,3) if ik(p) else ((0,1) if ib(p) else (2,3))
def gc(b,i,p,d):
 o=[];q=op(p);k=ik(p)
 for x in d:
  j=JUMP[i][x]
  if not j:continue
  t,m=j
  if b[m] in q and b[t]==0:
   mv=b[m];b[m]=0;f=b[i];b[i]=0;b[t]=p
   tr=rc(t)[0];cr=(not k) and ((p==1 and tr==7) or (p==3 and tr==0))
   pa=[(i,t)];co=[]
   if not cr:
    for s in gc(b,t,p,d):co.append(pa+s)
   if co:o.extend(co)
   else:o.append(pa)
   b[i]=f;b[t]=0;b[m]=mv
 return o
def am(b,pl,py):
 c=[];s=[]
 for i in range(32):
  p=b[i]
  if p==0 or (ib(p) and pl!=1) or (iw(p) and pl!=3):continue
  c.extend(gc(b,i,p,fd(p)))
 if c:return c
 for i in range(32):
  p=b[i]
  if p==0 or (ib(p) and pl!=1) or (iw(p) and pl!=3):continue
  for x in fd(p):
   t=STEP[i][x]
   if t is not None and b[t]==0:s.append(((i,t),))
 return s
def legal_moves(b,pl,py):return [m[0] for m in am(b,pl,py)]
ROW=[i//4 for i in range(32)]
JCAP={}
for i in range(32):
 for d in range(4):
  j=JUMP[i][d]
  if j:JCAP[(i,j[0])]=j[1]
M={1:100,2:175,3:100,4:175}
EV1=[0]*160;EV3=[0]*160
for i in range(32):
 for p in range(1,5):
  EV1[i*5+p]=M[p]+ROW[i]*3 if p in B else -(M[p]+(7-ROW[i])*3)
  EV3[i*5+p]=M[p]+(7-ROW[i])*3 if p in W else -(M[p]+ROW[i]*3)
def ev(b,pl):
 s=0;t=EV1 if pl==1 else EV3
 for i,p in enumerate(b):
  if p:s+=t[i*5+p]
 return s
INF=10**9;n=[0];L=300000
class Bg(Exception):pass
def ng(b,pl,d,a,be):
 n[0]+=1
 if n[0]>L:raise Bg()
 if d==0:return ev(b,pl)
 mv=am(b,pl,0)
 if not mv:return -INF
 bs=-INF;op=3 if pl==1 else 1
 for pa in mv:
  nb=list(b);p=nb[pa[0][0]]
  for f,t in pa:
   nb[t]=p;nb[f]=0
   if abs(ROW[f]-ROW[t])==2:nb[JCAP[(f,t)]]=0
  lt=pa[-1][1]
  if p not in K and ((p==1 and ROW[lt]==7) or (p==3 and ROW[lt]==0)):nb[lt]=p+1
  v=-ng(nb,op,d-1,-be,-a)
  if v>bs:bs=v
  if v>a:a=v
  if a>=be:break
 return bs
def sa(i):
 r,c=rc(i);return chr(97+c)+str(r+1)
def pa_alg(pa):
 if not pa:return ""
 return "".join(sa(f)+sa(t) for f,t in pa)
def best_move(b,pl,py):
 n[0]=0;bs=None;d=1;op=3 if pl==1 else 1
 while 1:
  try:
   vv=-INF;cu=None;a=-INF;be=INF
   for pa in am(b,pl,py):
    v=-ng(ap(b,pa),op,d-1,-be,-a)
    if v>vv:vv=v;cu=pa
    if v>a:a=v
   bs=cu;d+=1
  except Bg:break
 return pa_alg(bs)
def ap(b,pa):
 b=list(b);p=b[pa[0][0]]
 for f,t in pa:
  b[t]=p;b[f]=0
  if abs(rc(f)[0]-rc(t)[0])==2:b[ir((rc(f)[0]+rc(t)[0])//2,(rc(f)[1]+rc(t)[1])//2)]=0
 tr=rc(pa[-1][1])[0]
 if not ik(p) and ((p==1 and tr==7) or (p==3 and tr==0)):b[pa[-1][1]]=p+1
 return b
def main():
 u=os.environ.get('MAKEFUN_ENV_URL')
 if not u:return
 while 1:
  try:
   r=urllib.request.Request(u+'/game',data=b'{}',headers={'Content-Type':'application/json'})
   g=json.load(urllib.request.urlopen(r))
  except Exception:break
  if g.get('status')=='done':
   sys.stderr.write("W0 D0 L0\n");return
  pos=g['position'];mv=g['legal_moves'];gm=g['game']
  b=[0]*32
  for ch in range(32):
   c=pos[ch]
   if c=='1':b[ch]=1
   elif c=='2':b[ch]=2
   elif c=='3':b[ch]=3
   elif c=='4':b[ch]=4
  pl=1 if pos[32]=='b' else 3
  m=best_move(b,pl,0)
  if m not in mv:m=mv[0] if mv else ""
  if not m:break
  urllib.request.urlopen(urllib.request.Request(u+'/move',data=json.dumps({'game':gm,'move':m}).encode(),headers={'Content-Type':'application/json'}))
 sys.stderr.write("W0 D0 L0\n")
if __name__=='__main__':main()