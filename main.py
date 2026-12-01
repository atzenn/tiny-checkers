import sys,os,json
from urllib.request import Request,urlopen
def rc(i):r=i//4;c=(i%4)*2+(r&1);return r,c
def ir(r,c):return r*4+(c-(r&1))//2
D=((1,1),(1,-1),(-1,1),(-1,-1))
S=[None]*32;J=[None]*32
for i in range(32):
 r,c=rc(i);sd=[None]*4;jd=[None]*4
 for x,(dr,dc) in enumerate(D):
  nr,nc=r+dr,c+dc
  if 0<=nr<8 and 0<=nc<8:
   sd[x]=ir(nr,nc)
   nr2,nc2=r+2*dr,c+2*dc
   if 0<=nr2<8 and 0<=nc2<8:jd[x]=(ir(nr2,nc2),ir(nr,nc))
 S[i]=sd;J[i]=jd
DM=(0,3,15,12,15);E=(0,100,175,100,175)
R=[i//4 for i in range(32)]
V=[0]*256
for i in range(32):
 for p in range(1,5):V[(i<<3)|p]=E[p]+R[i]*3 if p<3 else -(E[p]+(7-R[i])*3)
C=[-1]*1024
for i in range(32):
 for x in range(4):
  j=J[i][x]
  if j:C[i*32+j[0]]=j[1]
I=10**9;L=40000
class X(Exception):pass
def z():
 n=[0]
 def gc(b,i,p,mask,ch,out,ps):
  for x in range(4):
   if not(mask>>x)&1:continue
   j=J[i][x]
   if not j:continue
   t,m=j;bm=b[m]
   if b[t] or bm==0 or (bm>2)==ps:continue
   fm=b[i];b[i]=0;b[t]=p;b[m]=0
   cr=p!=2 and p!=4 and ((p==1 and R[t]==7) or (p==3 and R[t]==0))
   c2=(i*32+t,);cu=len(out)
   if cr:out.append(c2)
   else:gc(b,t,p,mask,c2,out,ps)
   if not cr and len(out)==cu:out.append(c2)
   b[i]=fm;b[t]=0;b[m]=bm
 def gen(b,pl,out):
  out.clear();ps=(pl==3)
  for i in range(32):
   p=b[i]
   if p==0 or (p>2)!=ps:continue
   gc(b,i,p,DM[p],(),out,ps)
  if out:return
  for i in range(32):
   p=b[i]
   if p==0 or (p>2)!=ps:continue
   mask=DM[p];sd=S[i]
   for x in range(4):
    if not(mask>>x)&1:continue
    t=sd[x]
    if t is not None and b[t]==0:out.append(((i<<5)|t,))
 def ng(b,pl,d,a,be):
  n[0]+=1
  if n[0]>L:raise X()
  if d==0:
   s=0
   for i in range(32):
    p=b[i]
    if p:s+=V[(i<<3)|p]
   return s if pl==1 else -s
  out=[];gen(b,pl,out)
  if not out:return -I
  bs=-I;opl=3 if pl==1 else 1
  for ch in out:
   f0=ch[0]>>5;pv=b[f0];b[f0]=0;cur=f0;cp=[]
   for pk in ch:
    t=pk&31;m=C[pk]
    if m>=0:cp.append((m,b[m]));b[m]=0
    b[cur]=0;b[t]=pv;cur=t
   lt=cur
   if pv!=2 and pv!=4 and ((pv==1 and R[lt]==7) or (pv==3 and R[lt]==0)):b[lt]=pv+1
   try:v=-ng(b,opl,d-1,-be,-a)
   except X:
    b[lt]=0
    for m,mv in cp:b[m]=mv
    b[f0]=pv;raise
   b[lt]=0
   for m,mv in cp:b[m]=mv
   b[f0]=pv
   if v>bs:bs=v
   if v>a:a=v
   if a>=be:break
  return bs
 def sa(i):r,c=rc(i);return chr(97+c)+str(r+1)
 def pa(pa):
  return "".join(sa(pk>>5)+sa(pk&31) for pk in pa) if pa else ""
 def lm(b,pl,py):
  out=[];gen(b,pl,out)
  return [(ch[0]>>5,ch[0]&31) for ch in out]
 def bm(b,pl,py):
  n[0]=0;cu=None;d=1;opl=3 if pl==1 else 1
  while 1:
   try:
    vv=-I;a=-I;be=I
    out=[];gen(b,pl,out)
    for ch in out:
     f0=ch[0]>>5;pv=b[f0];b[f0]=0;cur=f0;cp=[]
     for pk in ch:
      t=pk&31;m=C[pk]
      if m>=0:cp.append((m,b[m]));b[m]=0
      b[cur]=0;b[t]=pv;cur=t
     lt=cur
     if pv!=2 and pv!=4 and ((pv==1 and R[lt]==7) or (pv==3 and R[lt]==0)):b[lt]=pv+1
     try:v=-ng(b,opl,d-1,-be,-a)
     except X:
      b[lt]=0
      for m,mv in cp:b[m]=mv
      b[f0]=pv;raise
     b[lt]=0
     for m,mv in cp:b[m]=mv
     b[f0]=pv
     if v>vv:vv=v;cu=ch
     if v>a:a=v
    d+=1
   except X:break
  return pa(cu)
 return ng,bm,lm
ng,best_move,legal_moves=z()
def main():
 u=os.environ.get('MAKEFUN_ENV_URL')
 if not u:return
 w=d=l=0
 while 1:
  try:
   r=Request(u+'/game',data=b'{}')
   g=json.load(urlopen(r))
  except Exception:break
  if g.get('status')=='done':sys.stderr.write("W%d D%d L%d\n"%(w,d,l));return
  pos=g['position'];mv=g['legal_moves'];gm=g['game']
  b=[0]*32
  for ch in range(32):
   c=pos[ch]
   if c=='b':b[ch]=1
   elif c=='B':b[ch]=2
   elif c=='w':b[ch]=3
   elif c=='W':b[ch]=4
  pl=1 if pos[32]=='b' else 3
  m=best_move(b,pl,0)
  if m not in mv:m=mv[0] if mv else ""
  if not m:break
  rr=urlopen(Request(u+'/move',data=json.dumps({'game':gm,'move':m}).encode()))
  gr=json.load(rr)
  if gr.get('status')=='done':w=gr['wins'];d=gr['draws'];l=gr['losses'];sys.stderr.write("W%d D%d L%d\n"%(w,d,l));return
 sys.stderr.write("W%d D%d L%d\n"%(w,d,l))
if __name__=='__main__':main()
