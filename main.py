import json,os,sys,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
for s in range(32):
 r=s//4;f=(s%4)*2+r%2
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:S[s][d]=x*4+y//2
  x,y=r+2*a,f+2*b
  if 0<=x<8 and 0<=y<8:J[s][d]=x*4+y//2
A=[0,0,2,4,7,11,16,0];PM=[0]*32;PK=[0]*32
for s in range(32):
 r=s//4;f=(s%4)*2+r%2;m=A[r]
 if 2<=r<=5 and 2<=f<=5:m+=3
 if f in(0,7):m-=1
 if r==0:m+=8 if f in(2,6) else 4 if f==4 else 0
 PM[s]=m;PK[s]=3*(min(f,7-f)+min(r,7-r))-6
def ev(B,W,K,sd):
 m=p=n=0;x=B
 while x:
  b=x&-x;s=b.bit_length()-1;x^=b;n+=1
  if K>>s&1:m+=130;p+=PK[s]
  else:m+=100;p+=PM[s]
 x=W
 while x:
  b=x&-x;s=b.bit_length()-1;x^=b;n+=1;t=31-s
  if K>>s&1:m-=130;p-=PK[t]
  else:m-=100;p-=PM[t]
 v=m+p+int(m*(24-n)/96)
 return v if sd==0 else -v
def gen(B,W,K,sd):
 us=B if sd==0 else W;th=W if sd==0 else B;oc=us|th;mv=[];st=[]
 def jp(a,cur,kg,ds,o2,t2,tk):
  an=0
  for d in ds:
   l=J[cur][d]
   if l<0 or o2>>l&1:continue
   mi=S[cur][d]
   if not t2>>mi&1:continue
   an=1;c=tk|1<<mi
   if not kg and (l>27 if sd==0 else l<4):mv.append((a,l,c,1))
   else:jp(a,l,kg,ds,o2&~(1<<mi),t2&~(1<<mi),c)
  if not an and tk:mv.append((a,cur,tk,0))
 x=us
 while x:
  b=x&-x;s=b.bit_length()-1;x^=b;kg=K>>s&1;ds=(0,1,2,3) if kg else (0,1) if sd==0 else (2,3)
  jp(s,s,kg,ds,oc&~(1<<s),th,0)
  for d in ds:
   t=S[s][d]
   if t>=0 and not oc>>t&1:st.append((s,t,0,1 if not kg and (t>27 if sd==0 else t<4) else 0))
 return mv or st
def ap(T,m):
 B,W,K,sd=T;f,t,c,cr=m
 if sd==0:B=B&~(1<<f)|1<<t;W&=~c
 else:W=W&~(1<<f)|1<<t;B&=~c
 k=K&~c
 if K>>f&1:k=k&~(1<<f)|1<<t
 elif cr:k|=1<<t
 return B,W,k,1-sd
ND=[0];LM=[0];AB=[0];TT={};HS=[0]*2048;KL=[0]*256
def sr(T,d,a,b,pl,q):
 ND[0]+=1
 if ND[0]>LM[0]:AB[0]=1;return 0
 if q>=40:return 0
 B,W,K,sd=T;mv=gen(B,W,K,sd)
 if not mv:return -99900+pl
 if d<=0 and not mv[0][2]:return ev(B,W,K,sd)
 ky=(B,W,K,sd,q);e=TT.get(ky)
 if e and e[1]>=d:
  s=e[0]
  if e[2]==1 or e[2]==2 and s>=b or e[2]==3 and s<=a:return s
 tm=e[3] if e else None
 def ok(m):
  f,t,c,cr=m;v=0
  if tm and m==tm:v+=99999
  if c:v+=c.bit_count()*100
  if cr:v+=30
  if m==KL[pl*2]or m==KL[pl*2+1]:v+=90
  return v+HS[sd*1024+f*32+t]
 mv.sort(key=ok,reverse=True);a0=a;bs=-999999;bm=mv[0]
 for m in mv:
  T2=ap(T,m);sc=-sr(T2,d-1,-b,-a,pl+1,0 if m[2] else q+1)
  if AB[0]:return 0
  if sc>bs:bs=sc;bm=m
  if sc>a:a=sc
  if a>=b:
   if not m[2]:HS[sd*1024+m[0]*32+m[1]]+=d*d;KL[pl*2+1]=KL[pl*2];KL[pl*2]=m
   break
 TT[ky]=(bs,d,3 if bs<=a0 else 2 if bs>=b else 1,bm)
 return bs
def ix(sq):return (int(sq[1])-1)*4+(ord(sq[0])-97)//2
def choose(pos,legal):
 p=pos.split();B=W=K=0
 for i,ch in enumerate(p[0]):
  if ch!='.':
   if ch in 'bB':B|=1<<i
   else:W|=1<<i
   if ch.isupper():K|=1<<i
 sd=0 if p[1]=='b' else 1;q=int(p[2]);T=(B,W,K,sd)
 if len(legal)==1:return legal[0]
 rm=[]
 for s in legal:
  sq=[s[i:i+2] for i in range(0,len(s),2)];f=ix(sq[0]);t=ix(sq[-1]);c=0
  for x,y in zip(sq,sq[1:]):
   if abs(int(y[1])-int(x[1]))==2:c|=1<<ix(chr((ord(x[0])+ord(y[0]))//2)+str((int(x[1])+int(y[1]))//2))
  rm.append((s,(f,t,c,1 if not K>>f&1 and (t>27 if sd==0 else t<4) else 0)))
 ND[0]=0;TT.clear();HS[:]=[0]*2048;best=rm[0][0]
 for d in range(1,13):
  LM[0]=20000*(d>1)or 10**9;AB[0]=0;sc=[]
  for s,m in rm:
   v=-sr(ap(T,m),d-1,-999999,999999,1,0 if m[2] else q+1);sc.append((v,s))
   if AB[0]:break
  if AB[0]:break
  o={s:v for v,s in sc};rm.sort(key=lambda x:-o[x[0]]);best=rm[0][0]
  if o[best]>99880:break
 return best
def post(p,b):
 r=u.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as x:return json.load(x)
 except Exception as e:sys.exit(f"{p}: {e}")
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
 print(g['game'],g['outcome'],g['reason'],file=sys.stderr)
print(g.get('wins'),g.get('draws'),g.get('losses'),file=sys.stderr)
