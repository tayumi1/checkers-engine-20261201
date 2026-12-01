import os,json,urllib.request as R
U=os.environ['MAKEFUN_ENV_URL']
D=((-1,-1),(-1,1),(1,-1),(1,1))
Q=((0,1),(2,3),(0,1,2,3))
S=[];J=[]
for s in range(32):
 r=s//4;f=s%4*2+(r&1);S.append([])
 for dr,df in D:
  a=r+dr;b=f+df
  S[s].append(a*4+(b-(a&1))//2 if 0<=a<8 and 0<=b<8 and (b&1)==(a&1) else -1)
for s in range(32):
 J.append([])
 for d in range(4):
  m=S[s][d];J[s].append((m,S[m][d]) if m>=0 else (-1,-1))
class E(Exception):pass
def cap(b,s,sd,pa,ca,out):
 p=b[s];k=abs(p)==2;f=0
 for d in Q[2 if k else 1 if sd>0 else 0]:
  m,l=J[s][d]
  if m>=0 and b[m]*sd<0 and l>=0 and b[l]==0:
   f=1;v=b[m];b[m]=0;b[s]=0;b[l]=p;pa.append(l);ca.append((m,v))
   if not k and((sd>0 and l>27)or(sd<0 and l<4)):out.append((tuple(pa),tuple(ca),1))
   else:cap(b,l,sd,pa,ca,out)
   pa.pop();ca.pop();b[l]=0;b[m]=v;b[s]=p
 if not f and len(pa)>1:out.append((tuple(pa),tuple(ca),0))
def gen(b,sd):
 c=[]
 for s,p in enumerate(b):
  if p*sd>0:cap(b,s,sd,[s],[],c)
 if c:return c
 m=[]
 for s,p in enumerate(b):
  if p*sd>0:
   k=abs(p)==2
   for d in Q[2 if k else 1 if sd>0 else 0]:
    t=S[s][d]
    if t>=0 and b[t]==0:m.append(((s,t),(),1 if not k and((sd>0 and t>27)or(sd<0 and t<4)) else 0))
 return m
def app(b,mv,sd):
 pa,ca,cr=mv;p=b[pa[0]]
 for c,_ in ca:b[c]=0
 b[pa[0]]=0;b[pa[-1]]=2*sd if cr else p
def und(b,mv,sd):
 pa,ca,cr=mv;e=b[pa[-1]];b[pa[-1]]=0;b[pa[0]]=sd if cr else e
 for c,v in ca:b[c]=v
def ev(b,sd):
 t=0;m=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1;r=i//4;f=i%4*2+(r&1)
   if p>0:
    if p==1:v=100+5*r+(2 if 1<f<6 else 0);m+=100
    else:v=220+3*(6-abs(f-3)-abs(r-3));m+=220
   elif p==-1:v=-100-5*(7-r)-(2 if 1<f<6 else 0);m-=100
   else:v=-220-3*(6-abs(f-3)-abs(r-3));m-=220
   t+=v
 return sd*(t+m*(24-n)//32)
T={};N=0;B=30000
def qs(b,sd,a,be,pl):
 global N
 N+=1
 if N>B:raise E
 st=ev(b,sd)
 if st>=be:return be
 if st>a:a=st
 ms=[]
 for s,p in enumerate(b):
  if p*sd>0:cap(b,s,sd,[s],[],ms)
 if not ms:
  if not gen(b,sd):return -99999+pl
  return a
 ms.sort(key=lambda m:-len(m[1]))
 for mv in ms:
  app(b,mv,sd);v=-qs(b,-sd,-be,-a,pl+1);und(b,mv,sd)
  if v>a:a=v
  if a>=be:return be
 return a
def sr(b,sd,d,a,be,pl):
 global N
 N+=1
 if N>B:raise E
 if d<=0:return qs(b,sd,a,be,pl)
 k=(tuple(b),sd);e=T.get(k);bm=None
 if e:
  if e[0]>=d:
   if e[2]==0:return e[1]
   if e[2]==1:a=max(a,e[1])
   else:be=min(be,e[1])
   if a>=be:return e[1]
  bm=e[3]
 ms=gen(b,sd)
 if not ms:return -99999+pl
 ms.sort(key=lambda m:(m!=bm,-len(m[1]),-m[2]))
 ao=a;bs=-999999
 for mv in ms:
  app(b,mv,sd);v=-sr(b,-sd,d-1,-be,-a,pl+1);und(b,mv,sd)
  if v>bs:bs=v;bm=mv
  if v>a:a=v
  if a>=be:break
 T[k]=(d,bs,0 if ao<bs<be else 1 if bs>=be else 2,bm)
 if len(T)>400000:T.clear()
 return bs
def think(b,sd,pl):
 global B,N
 B=16000 if pl<80 else 10000 if pl<160 else 6000
 ms=gen(b,sd)
 if len(ms)==1:return ms[0]
 best=ms[0];d=1
 while d<=40:
  try:
   N=0;a=-999999
   if best in ms:ms.remove(best);ms.insert(0,best)
   for mv in ms:
    app(b,mv,sd);v=-sr(b,-sd,d-1,-999999,-a,1);und(b,mv,sd)
    if v>a:a=v;best=mv
   d+=1
  except E:break
 return best
def post(p,o):
 q=R.Request(U+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 with R.urlopen(q) as r:return json.load(r)
def parse(s):
 w=s.split();b=[0]*32
 for i,ch in enumerate(w[0]):b[i]={'b':1,'B':2,'w':-1,'W':-2}.get(ch,0)
 return b,1 if w[1]=='b' else -1
def nm(i):
 r=i//4;return chr(97+i%4*2+(r&1))+str(r+1)
def main():
 while True:
  try:g=post('/game',{})
  except Exception:return
  if g.get('status')=='done':return
  if g.get('status')!='your_move':continue
  b,sd=parse(g['position'])
  try:mv=think(b,sd,g['plies'])
  except Exception:mv=None
  if mv is None:
   try:mv=gen(b,sd)[0]
   except Exception:continue
  ms=''.join(nm(s) for s in mv[0])
  try:post('/move',{'game':g['game'],'move':ms})
  except Exception:
   try:post('/move',{'game':g['game'],'move':g['legal_moves'][0]})
   except Exception:pass
if __name__=='__main__':main()
