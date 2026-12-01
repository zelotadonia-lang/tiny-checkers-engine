import json,os,sys,urllib.request as u,urllib.error as r
M=100000;I=M+1;D=((1,-1),(1,1),(-1,-1),(-1,1))
def t(q,k):
 a=q//4;b=(q%4)*2+a%2
 return tuple(x*4+(y-x%2)//2 if 0<=x<8 and 0<=y<8 else-1 for x,y in((a+k*c,b+k*d)for c,d in D))
E=[t(q,1)for q in range(32)];F=[t(q,2)for q in range(32)]
C=(0xF0000000,15);A=(0,0,2,4,7,11,16,0);P=[];R=[]
for q in range(32):
 a=q//4;b=(q%4)*2+a%2
 P.append(A[a]+(3 if 2<=a<=5 and 2<=b<=5 else 0)-(b in(0,7))+(8 if a==0 and b in(2,6)else 4 if a==0 and b==4 else 0))
 R.append(3*(min(b,7-b)+min(a,7-a))-6)
B=W=G=S=N=0;O=0;V=0;T=0;U=0;TT={};KL=[[0,0]for _ in range(128)];UN=[]
def a(q,k,l,h,o,t,n,z,cr):
 f=0
 for d in range(l,h+1):
  w=F[q][d]
  if w<0 or(o>>w)&1:continue
  v=E[q][d]
  if not(t>>v)&1:continue
  f=1;e=n|(1<<v)
  if not k and(cr>>w)&1:z.append((w,e))
  else:a(w,k,l,h,o&~(1<<v),t&~(1<<v),e,z,cr)
 if not f and n:z.append((q,n))
def n():
 s=B if S==0 else W;t=W if S==0 else B;o=B|W;cr=C[S];z=[];y=[];v=s
 while v:
  b=v&-v;q=b.bit_length()-1;v^=b;k=(G>>q)&1;l=0 if k or S==0 else 2;h=3 if k or S==1 else 1;f=0
  for d in range(l,h+1):
   w=E[q][d]
   if w<0:continue
   if not(o>>w)&1:y.append((q|(w<<5)|1024*(not k and(cr>>w)&1),0));continue
   if(t>>w)&1:
    w2=F[q][d]
    if w2>=0 and not(o>>w2)&1:f=1;break
  if f:
   p=[];e2=[]
   a(q,k,l,h,o&~b,t,0,p,cr)
   for w2,n2 in p:
    if(w2,n2)in e2:continue
    e2.append((w2,n2));z.append((q|(w2<<5)|1024*(not k and(cr>>w2)&1),n2))
 return z if z else y
def v():
 a1=0;p=0;w=B
 while w:
  b=w&-w;q=b.bit_length()-1;w^=b
  if(G>>q)&1:a1+=130;p+=R[q]
  else:a1+=100;p+=P[q]
 w=W
 while w:
  b=w&-w;q=b.bit_length()-1;w^=b
  if(G>>q)&1:a1-=130;p-=R[31-q]
  else:a1-=100;p-=P[31-q]
 c=(B|W).bit_count();s=a1+p+int(a1*(24-c)/96)
 return s if S==0 else-s
def k(w,c):
 global B,W,G,S,N
 UN.append((B,W,G,S,N));f=w&31;t=(w>>5)&31;d=(G>>f)&1;e=d or((w>>10)&1)
 if S==0:B=(B^(1<<f))|(1<<t);W&=~c
 else:W=(W^(1<<f))|(1<<t);B&=~c
 G&=~c
 if d:G^=(1<<f)|(1<<t)
 elif e:G|=1<<t
 N=0 if c else N+1;S^=1
def j():
 global B,W,G,S,N
 B,W,G,S,N=UN.pop()
def s(d,a,b,p):
 global V,T
 V+=1
 if V>=U:T=1;return 0
 if N>=40:return 0
 z=n()
 if not z:return-M
 if O+p>=400:return 0
 if d<=0 and not z[0][1]:return v()
 if d<0:d=0
 e=(B,W,G,S,N);m2=-1;c2=0;g=TT.get(e)
 if g is not None:
  m2,c2=g[3],g[4]
  if g[1]>=d:
   q=g[0]
   if g[2]==1:return q
   if g[2]==2 and q>=b:return q
   if g[2]==3 and q<=a:return q
 z.sort(key=lambda mc:-(mc[1].bit_count()*1024+(mc[1]&G).bit_count()*64+(64 if(mc[0]>>10)&1 else 0)+(128 if mc[0]==KL[p][0] else 64 if mc[0]==KL[p][1] else 0)+(1<<20 if mc[0]==m2 and mc[1]==c2 else 0)))
 a0=a;f=-M-1;bm,bc=z[0]
 for w,c in z:
  k(w,c);q=-s(d-1,-b,-a,p+1);j()
  if T:return 0
  if q>f:f,bm,bc=q,w,c
  if q>a:a=q
  if a>=b:
   if c==0 and not(w>>10)&1:
    if KL[p][0]!=w:KL[p][1]=KL[p][0];KL[p][0]=w
   break
 TT[e]=(f,d,3 if f<=a0 else 2 if f>=b else 1,bm,bc)
 return f
def p(z):
 global B,W,G,S,N
 B=W=G=0
 for i,ch in enumerate(z[:32]):
  if ch=='.':continue
  if ch in'bB':B|=1<<i
  else:W|=1<<i
  if ch in'BW':G|=1<<i
 S=0 if z[33]=='b'else 1;N=int(z[35:])
def c(z,legal):
 global O,V,T,U
 p(z);z2=n()
 if len(z2)==1:return legal[0]
 pc=(B|W).bit_count();U2=3000 if pc>=20 else 5000 if pc>=12 else 16000
 sc=[(0,w,cc)for w,cc in z2];be=sc[0]
 for d in range(1,13):
  V=0;T=0;U=U2;al=-I;cu=[]
  for _,w,cc in sc:
   k(w,cc);q=-s(d-1,-I,-al,1);j()
   if T:break
   cu.append((q,w,cc))
   if q>al:al=q
  if T or len(cu)!=len(sc):break
  cu.sort(key=lambda x:-x[0]);sc=cu;be=sc[0]
  if be[0]>=M-200:break
 return legal[z2.index((be[1],be[2]))]
Z=os.environ["MAKEFUN_ENV_URL"]
def q(pa,bo):
 w=u.Request(Z+pa,data=json.dumps(bo).encode())
 try:
  with u.urlopen(w)as y2:return json.load(y2)
 except r.HTTPError as ex:sys.exit(ex.code)
while True:
 g2=q("/game",{})
 if g2["status"]=="done":break
 while g2["status"]=="your_move":
  O=g2.get("plies",0);g2=q("/move",{"game":g2["game"],"move":c(g2["position"],g2["legal_moves"])})
 print(g2['game'],g2['outcome'],g2['reason'],file=sys.stderr)
print(g2.get('wins'),g2.get('draws'),g2.get('losses'),file=sys.stderr)
