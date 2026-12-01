import time,sys
sys.path.insert(0,'/tmp/s3')
import main as M

def bm(b,pl):
    t=time.perf_counter()
    m=M.best_move(b,pl,0)
    return m,time.perf_counter()-t

def opening():
    b=[0]*32
    for i in range(12):b[i]=1
    for i in range(20,32):b[i]=3
    return b

# (a) opening, black to move
b=opening()
m,t=bm(b,1)
print('(a) opening best_move:',m,round(t,4),'s')

# (d) legal moves on opening
lm=M.legal_moves(b,1,0)
exp=[(8,12),(9,13),(9,12),(10,14),(10,13),(11,15),(11,14)]
print('(d) legal moves:',lm,'match:',sorted(lm)==sorted(exp) and len(lm)==7)

# (e) determinism
m2,t2=bm(b,1)
print('(e) repeat:',m2,'same:',m==m2)

# (b) 4 positions
positions=[]
positions.append((opening(),1))
b2=[0]*32
for i in range(12):b2[i]=3
for i in range(20,32):b2[i]=1
positions.append((b2,3))
b3=[0]*32
b3[8]=1;b3[9]=1;b3[13]=3;b3[14]=3;b3[20]=1;b3[25]=3
positions.append((b3,1))
b4=[0]*32
b4[5]=2;b4[22]=3;b4[27]=1
positions.append((b4,3))

ts=[]
for pos,pl in positions:
    m,t=bm(pos,pl)
    ts.append(t)
    print('   pos',pl,'->',m,round(t,4),'s')
avg=sum(ts)/len(ts)
print('(b) average over',len(ts),'positions:',round(avg,4),'s  UNDER 0.6:',avg<0.6)
print('(c) budget L=',M.L,'avg under 0.6:',avg<0.6)
print('(f) file bytes:',end=' ')
print(open('/tmp/s3/main.py','rb').read().__len__())
