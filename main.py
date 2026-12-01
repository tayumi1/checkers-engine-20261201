import os,json,urllib.request as u
R=[i>>2 for i in range(32)]
F=[(i&3)*2+(i>>2&1) for i in range(32)]
N=[chr(97+F[i])+str(R[i]+1) for i in range(32)]
NB=[[] for _ in range(32)];JP=[[] for _ in range(32)]
for i in range(32):
 for dr,df in((-1,-1),(-1,1),(1,-1),(1,1)):
  r,f=R[i]+dr,F[i]+df
  if 0<=r<8 and 0<=f<8:
   j=r*4+f//2;NB[i].append((j,dr))
   r2,f2=r+dr,f+df
   if 0<=r2<8 and 0<=f2<8:JP[i].append((j,r2*4+f2//2,dr))
MID=[[0]*32 for _ in range(32)]
for i in range(32):
 for m,l,d in JP[i]:MID[i][l]=m
PM=[R[i]*7+(5 if 2<=F[i]<=5 else 0) for i in range(32)]
PK=[12-abs(2*R[i]-7)-abs(2*F[i]-7) for i in range(32)]
OW=[(1,2),(3,4)];FO=[(3,4),(1,2)]
class E(Exception):pass
TT={};NN=[0];BG=[30000]
def jf(b,foe,fwd,i,pc,path,out):
 a=0
 for m,l,dr in JP[i]:
  if b[m] in foe and not b[l] and(pc%2==0 or dr==fwd):
   a=1;c=b[m];b[m]=0;b[i]=0;b[l]=pc
   if pc%2 and((pc==1 and R[l]==7)or(pc==3 and R[l]==0)):out.append(path+(l,))
   else:jf(b,foe,fwd,l,pc,path+(l,),out)
   b[m]=c;b[i]=pc;b[l]=0
 if not a and len(path)>1:out.append(path)
def gen(b,s):
 foe=FO[s];fwd=1-s*2;c=[]
 for i,pc in enumerate(b):
  if pc in OW[s]:jf(b,foe,fwd,i,pc,(i,),c)
 if c:return c
 o=[]
 for i,pc in enumerate(b):
  if pc in OW[s]:
   for l,dr in NB[i]:
    if not b[l] and(pc%2==0 or dr==fwd):o.append((i,l))
 return o
def ev(b):
 t=0;n=0
 for i,pc in enumerate(b):
  if pc==1:t+=100+PM[i];n+=1
  elif pc==2:t+=230+PK[i];n+=1
  elif pc==3:t-=100+PM[31-i];n+=1
  elif pc==4:t-=230+PK[31-i];n+=1
 return t+t*(24-n)//64
def do(b,mv):
 pc=b[mv[0]];cp=[]
 for x,y in zip(mv,mv[1:]):
  m=MID[x][y]
  if m:cp.append((m,b[m]));b[m]=0
 b[mv[0]]=0
 cr=pc%2==1 and((pc==1 and R[mv[-1]]==7)or(pc==3 and R[mv[-1]]==0))
 b[mv[-1]]=pc+1 if cr else pc
 return(mv[0],mv[-1],pc,cp)
def ud(b,un):
 s,e,pc,cp=un;b[e]=0;b[s]=pc
 for m,v in cp:b[m]=v
def qs(b,s,a,be,pl):
 NN[0]+=1
 if NN[0]>=BG[0]:raise E
 v=ev(b)
 if s:v=-v
 if v>=be:return v
 if v>a:a=v
 if pl>40:return a
 for mv in gen(b,s):
  if abs(R[mv[0]]-R[mv[1]])<2:continue
  un=do(b,mv);w=-qs(b,1-s,-be,-a,pl+1);ud(b,un)
  if w>=be:return w
  if w>a:a=w
 return a
def sr(b,s,d,a,be,pl):
 NN[0]+=1
 if NN[0]>=BG[0]:raise E
 if d<=0:return qs(b,s,a,be,0)
 k=bytes(b+[s]);t=TT.get(k);bm=None
 if t:
  if t[0]>=d:
   if t[1]==0:return t[2]
   if t[1]==1:a=max(a,t[2])
   else:be=min(be,t[2])
   if a>=be:return t[2]
  bm=t[3]
 ms=gen(b,s)
 if not ms:return-9999+pl
 ms.sort(key=lambda mv:(-(10000 if mv==bm else 0)-sum(b[MID[x][y]]*10 for x,y in zip(mv,mv[1:]))-(50 if(b[mv[0]]%2 and((b[mv[0]]==1 and R[mv[-1]]==7)or(b[mv[0]]==3 and R[mv[-1]]==0)))else 0)))
 a0=a;bs=-10**9;bb=None
 for mv in ms:
  un=do(b,mv);w=-sr(b,1-s,d-1,-be,-a,pl+1);ud(b,un)
  if w>bs:bs=w;bb=mv
  if bs>a:a=bs
  if a>=be:break
 TT[k]=(d,2 if bs<=a0 else(1 if bs>=be else 0),bs,bb)
 return bs
def best(b,s):
 ms=gen(b,s)
 if len(ms)==1:return ms[0]
 NN[0]=0;bm=ms[0];sc=[0]*len(ms)
 for d in range(1,13):
  try:
   od=sorted(range(len(ms)),key=lambda i:-sc[i]);bs=-10**9;bb=bm;a=-10**9
   for ix in od:
    mv=ms[ix];un=do(b,mv);w=-sr(b,1-s,d-1,-10**9,-a,1);ud(b,un);sc[ix]=w
    if w>bs:bs=w;bb=mv
    if w>a:a=w
   bm=bb
  except E:break
 return bm
U=os.environ.get('MAKEFUN_ENV_URL','')
M={'b':1,'B':2,'w':3,'W':4,'.':0}
def post(p,o):
 r=u.Request(U+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 return json.load(u.urlopen(r,timeout=9))
st=None
while 1:
 if not st or st.get('status')=='over':
  try:st=post('/game',{})
  except Exception:break
  if st.get('status')=='done':break
  continue
 if st.get('status')!='your_move':break
 try:
  p=st['position'].split();b=[M[c] for c in p[0]];s=0 if p[1]=='b' else 1;pl=int(p[2])
  BG[0]=30000 if pl<80 else(20000 if pl<160 else 12000)
  mv=best(b,s)
 except Exception:mv=None
 lm=st.get('legal_moves')or[]
 mvstr=''.join(N[i] for i in mv)if mv else''
 if not mvstr or(lm and mvstr not in lm):mvstr=lm[0]if lm else''
 if not mvstr:break
 try:st=post('/move',{'game':st['game'],'move':mvstr})
 except Exception:
  try:st=post('/move',{'game':st['game'],'move':lm[0]})
  except Exception:break
