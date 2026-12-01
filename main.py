import json as J,os,urllib.request as U
E=os.environ["MAKEFUN_ENV_URL"]
def P(p,b):
 r=U.urlopen(E+p,J.dumps(b).encode());return J.load(r)
S=[[] for _ in range(32)];L=[[] for _ in range(32)];A=[];K=[]
for q in range(32):
 r=q//4;f=(q%4)*2+r%2;c=3-abs(f*2-7)//2
 A.append(r*5+c*2);K.append(c*4)
 for a,d in((1,-1),(1,1),(-1,-1),(-1,1)):
  u,v=r+a,f+d
  S[q].append(u*4+v//2 if 0<=u<8 and 0<=v<8 else -1)
  L[q].append((u+a)*4+(v+d)//2 if 0<=u+a<8 and 0<=v+d<8 else -1)
Z=lambda s,t:s==0 and t>=28 or s==1 and t<4
M=10**5;W=99000;TT={};KL=[0]*256;HH=[0]*2048;N=0;Y=0
class X(Exception):pass
def G(b,w,k,sd):
 u=b if sd==0 else w;t=w if sd==0 else b;o=b|w;out=[]
 def jp(sq,cur,oc,th,tk,kg):
  an=False
  for d in range(4 if kg else 2):
   dd=d if kg or sd==0 else d+2
   ln=L[cur][dd]
   if ln<0 or oc>>ln&1:continue
   md=S[cur][dd]
   if not th>>md&1:continue
   an=True;nt=tk|1<<md
   if not kg and Z(sd,ln):out.append(sq|ln<<5|nt<<10)
   else:jp(sq,ln,oc&~(1<<md),th^(1<<md),nt,kg)
  if not an and tk:out.append(sq|cur<<5|tk<<10)
 p=u
 while p:
  l=p&-p;sq=l.bit_length()-1;p^=l
  jp(sq,sq,o&~(1<<sq),t,0,k>>sq&1)
 if out:return out
 p=u
 while p:
  l=p&-p;sq=l.bit_length()-1;p^=l
  kg=k>>sq&1
  for d in range(4 if kg else 2):
   dd=d if kg or sd==0 else d+2
   x=S[sq][dd]
   if x>=0 and not o>>x&1:out.append(sq|x<<5)
 return out
def V(b,w,k,sd):
 mt=0;ps=0
 for m,sn in((b,1),(w,-1)):
  mm=m
  while mm:
   l=mm&-mm;s=l.bit_length()-1;mm^=l
   if k>>s&1:mt+=sn*175;ps+=sn*(K[s] if sn>0 else K[31-s])
   else:mt+=sn*100;ps+=sn*(A[s] if sn>0 else A[31-s])
 pc=(b|w).bit_count()
 s=mt+ps+mt*(24-pc)//96
 return s if sd==0 else -s
def ap(b,w,k,sd,f,t,tk,q):
 x=1<<f|1<<t
 if sd==0:b^=x;w&=~tk
 else:w^=x;b&=~tk
 kk=k&~tk
 if k>>f&1:kk^=x
 elif Z(sd,t):kk|=1<<t
 return b,w,kk,sd^1,0 if tk else q+1
def R(b,w,k,sd,d,a,be,pl,q,gp):
 global N;N+=1
 if N>=Y>0:raise X
 if q>=40:return 0
 mv=G(b,w,k,sd)
 if not mv:return -M+pl
 if gp>=400:return 0
 if pl>=128 or d<=0 and not mv[0]>>10:return V(b,w,k,sd)
 if d<0:d=0
 key=b|w<<32|k<<64|sd<<96|q<<97|(400-gp if gp>=272 else 0)<<104
 e=TT.get(key);tm=-1
 if e and e[0]>=d:
  s=e[1]-pl if e[1]>W else e[1]+pl if e[1]<-W else e[1]
  if e[2]==1 or e[2]==2 and s>=be or e[2]==3 and s<=a:return s
  tm=e[3]
 om=sorted([(-(6000000 if m==tm else 5000000+(m>>10).bit_count()*400 if m>>10 else 3000000 if m==KL[pl*2] or m==KL[pl*2+1] else HH[sd*1024+(m&1023)]),m) for m in mv])
 a0=a;bs=-M-1;bm=0
 for i,(_,m) in enumerate(om):
  f=m&31;t=m>>5&31;tk=m>>10
  nb,nw,nk,ns,nq=ap(b,w,k,sd,f,t,tk,q)
  if i>2 and not tk and d>=3 and not Z(sd,t):
   s=-R(nb,nw,nk,ns,d-2,-be,-a,pl+1,nq,gp+1)
   if s>a:s=-R(nb,nw,nk,ns,d-1,-be,-a,pl+1,nq,gp+1)
  else:s=-R(nb,nw,nk,ns,d-1,-be,-a,pl+1,nq,gp+1)
  if s>bs:bs=s;bm=m
  if s>a:a=s
  if a>=be:
   if not tk and not Z(sd,t):
    if KL[pl*2]!=bm:KL[pl*2+1]=KL[pl*2];KL[pl*2]=bm
    HH[sd*1024+(bm&1023)]+=d*d+1
   break
 st=bs+pl if bs>W else bs-pl if bs<-W else bs
 TT[key]=(d,st,3 if bs<=a0 else 2 if bs>=be else 1,bm)
 return bs
def C(pos,legal,gp):
 t=pos.split();b=w=k=0
 for i,ch in enumerate(pos[:32]):
  if ch!='.':
   if ch in 'bB':b|=1<<i
   else:w|=1<<i
   if ch.isupper():k|=1<<i
 sd=1-(t[1]=='b');q=int(t[2])
 mp={}
 for s in legal:
  sq=[(int(r)-1)*4+(ord(f)-97)//2 for f,r in zip(s[0::2],s[1::2])]
  tk=0
  for x,y in zip(sq,sq[1:]):
   if abs(x//4-y//4)==2:tk|=1<<(x+y)//2
  mp[sq[0]|sq[-1]<<5|tk<<10]=s
 order=[(0,m) for m in G(b,w,k,sd)]
 global N,Y;N=0;best=order[0][1]
 for d in range(1,41):
  Y=(d>1)*12000
  try:
   al=-M-1;sc=[]
   for _,m in order:
    f=m&31;t=m>>5&31;tk=m>>10
    nb,nw,nk,ns,nq=ap(b,w,k,sd,f,t,tk,q)
    s=-R(nb,nw,nk,ns,d-1,-M-1,-al,1,nq,gp+1)
    sc.append((s,m))
    if s>al:al=s
  except X:break
  sc.sort(key=lambda x:-x[0])
  order=sc;best=sc[0][1]
  if sc[0][0]>=M-128:break
 return mp.get(best,legal[0])
g=P("/game",{})
while g["status"]!="done":
 if g["status"]=="your_move":g=P("/move",{"game":g["game"],"move":C(g["position"],g["legal_moves"],g["plies"])})
 else:g=P("/game",{})
