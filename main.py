import json as j,sys,urllib.request as u,os
E=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
S=[[]for _ in range(32)];P=[[]for _ in range(32)];N=[0]*32
for s in range(32):
 r=s//4;f=(s%4)*2+r%2;N[s]=3*(min(f,7-f)+min(r,7-r))-6
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:
   t=x*4+y//2;S[s].append((a,t));x+=a;y+=b
   if 0<=x<8 and 0<=y<8:P[s].append((a,t,x*4+y//2))
M=(-1,8,4,8,1,1,1,0,2,6,6,3,6,9,9,5,9,13,13,10,15,18,18,14,21,22,22,22,0,0,0,-1)
TT={};KL=[0]*256;ND=[0];AB=[0];LM=[20000]
def D(k,v):return(1,-1)if k else(1,)if v==0 else(-1,)
def T(p,b):
 try:
  with u.urlopen(u.Request(E+p,j.dumps(b).encode()))as r:return j.load(r)
 except:sys.exit()
def Z(t):
 b,v,q=t.split();B=C=K=0
 for i,c in enumerate(b):
  if c!='.':
   d=1<<i
   if c in'bB':B|=d
   else:C|=d
   if c in'BW':K|=d
 return B,C,K,v!='b',int(q)
def H(a,b,k,d,o,t,n,r,v):
 e=0
 for g,m,l in P[b]:
  if g not in d or o>>l&1 or not t>>m&1:continue
  e=1;w=n|1<<m
  if not k and(l>=28 if v==0 else l<4):r.append((a,l,w,1))
  else:H(a,l,k,d,o&~(1<<m),t&~(1<<m),w,r,v)
 if not e and n:r.append((a,b,n,0))
def G(B,C,K,v):
 u=C if v else B;t=B if v else C;o=B|C;r=[];r2=[];m=u
 while m:
  z=m&-m;s=z.bit_length()-1;m^=z;k=K>>s&1;d=D(k,v)
  H(s,s,k,d,o^1<<s,t,0,r,v)
  if not r:
   for e,t2 in S[s]:
    if e not in d or o>>t2&1:continue
    r2.append((s,t2,0,not k and(t2>=28 if v==0 else t2<4)))
 return r or r2
def O(B,C,K):
 a=b=n=0;m=B
 while m:
  z=m&-m;s=z.bit_length()-1;m^=z;n+=1
  a+=165 if K>>s&1 else 100;b+=N[s]if K>>s&1 else M[s]
 m=C
 while m:
  z=m&-m;s=z.bit_length()-1;m^=z;n+=1;h=31-s
  a-=165 if K>>s&1 else 100;b-=N[h]if K>>s&1 else M[h]
 return a,b,n
def A(B,C,K,v,m,a,b,n):
 f,t,p,w=m;k=K>>f&1;e=g=0;sg=1 if v==0 else-1
 if v==0:B2=B^1<<f|1<<t;C2=C&~p
 else:C2=C^1<<f|1<<t;B2=B&~p
 F2=f if v==0 else 31-f;T2=t if v==0 else 31-t
 if k:e=sg*(N[T2]-N[F2])
 elif w:e=sg*(N[T2]-M[F2]);g=65*sg
 else:e=sg*(M[T2]-M[F2])
 K2=K&~p
 if k:K2=K2^1<<f|1<<t
 elif w:K2|=1<<t
 else:K2&=~(1<<f)
 c=p
 while c:
  z=c&-c;s=z.bit_length()-1;c^=z;h=31-s if v==0 else s
  if K>>s&1:g+=165*sg;e+=sg*N[h]
  else:g+=100*sg;e+=sg*M[h]
 return B2,C2,K2,a+g,b+e,n-p.bit_count()
def L(B,C,K,v,o,y,t):
 r=[]
 for m in o:
  f,t2,p,w=m;s=0
  if p:s=50000+p.bit_count()*100+(p&K).bit_count()*65
  if w:s+=8000
  q=f*32+t2
  if t is not None and m==t:s+=100000
  elif KL[y*2]==q:s+=4000
  elif KL[y*2+1]==q:s+=3000
  r.append((s,m))
 r.sort(reverse=True);return[m for _,m in r]
def W(B,C,K,v,q,a,b,n,d,al,be,y):
 ND[0]+=1
 if ND[0]>=LM[0]:AB[0]=1;return 0
 if q>=40:return 0
 o=G(B,C,K,v)
 if not o:return -100000+y
 if d<=0 and not o[0][2]:return(a+b+a*(24-n)//96)*(1-2*v)
 k=B|C<<32|K<<64|v<<96|q<<97;e=TT.get(k);t=None
 if e and e[0]>=d:
  s=e[2]
  if e[1]==0 or(e[1]==1 and s>=be)or(e[1]==2 and s<=al):return s
  t=e[3]
 o=L(B,C,K,v,o,y,t);bs=-1e9;bm=o[0];a0=al
 for i,m in enumerate(o):
  f,t2,p,w=m;B2,C2,K2,a2,b2,n2=A(B,C,K,v,m,a,b,n);q2=0 if p else q+1
  if i==0:sc=-W(B2,C2,K2,1-v,q2,a2,b2,n2,d-1,-be,-al,y+1)
  else:
   rd=1 if(d>=3 and i>=3 and not p and not w)else 0
   sc=-W(B2,C2,K2,1-v,q2,a2,b2,n2,d-1-rd,-al-1,-al,y+1)
   if not AB[0] and al<sc<be:sc=-W(B2,C2,K2,1-v,q2,a2,b2,n2,d-1,-be,-al,y+1)
  if AB[0]:return 0
  if sc>bs:bs=sc;bm=m
  if sc>al:al=sc
  if al>=be:
   z=f*32+t2;KL[y*2+1]=KL[y*2];KL[y*2]=z
   break
 if not AB[0]:
  TT[k]=(d,2 if bs<=a0 else 1 if bs>=be else 0,bs,bm)
 return bs
def CH(B,C,K,v,q,a,b,n):
 o=G(B,C,K,v)
 if len(o)==1:return o[0]
 ND[0]=0;AB[0]=0;LM[0]=20000
 k=B|C<<32|K<<64|v<<96|q<<97
 for d in range(1,12):
  W(B,C,K,v,q,a,b,n,d,-1e9,1e9,0)
  if AB[0]:break
 e=TT.get(k)
 return e[3]if e else o[0]
while 1:
 g=T("/game",{})
 if g["status"][0]=="d":break
 TT={};KL=[0]*256
 while g["status"][0]=="y":
  B,C,K,v,q=Z(g["position"])
  a,b,n=O(B,C,K);m=CH(B,C,K,v,q,a,b,n)
  f,t,p2,w=m;Lg=g["legal_moves"]
  a1=F[(f%4)*2+f//4%2]+str(f//4+1);a2=F[(t%4)*2+t//4%2]+str(t//4+1)
  x=next((z for z in Lg if z[:2]==a1 and z[-2:]==a2 and len(z)==2*max(2,p2.bit_count()+1)),Lg[0])
  g=T("/move",{"game":g["game"],"move":x})
