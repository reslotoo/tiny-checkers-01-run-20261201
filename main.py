import json,os,sys,urllib.request as u
N=14000
R=range
W="abcdefgh"
V={(i%4*2+i//4%2,i//4):i for i in R(32)}
Q=[W[x]+str(y+1)for x,y in V]
T=[]
for k in R(4):
 t=[]
 for x,y in V:
  d=[]
  for v in(1,-1):
   if not k&1 and v!=1-k:continue
   for h in(-1,1):
    if(x+h,y+v)in V:d.append((V[(x+h,y+v)],V.get((x+2*h,y+2*v),-1)))
  t.append(tuple(d))
 T.append(t)
P=[]
for k in R(4):
 P.append(tuple(160+2*(2<=x<6 and 2<=y<6)if k&1 else 100+6*(y if k==0 else 7-y)+4*(y<2 if k==0 else y>5)+3*(2<=x<6)for x,y in V))
J=[[max(abs(x-a),abs(y-b))for a,b in V]for x,y in V]
D={};I={}
def A(b,k,s,t,m=-1):
 a=list(b);a[k]&=~(1<<s)
 if m>=0:
  e=(k^2)&2
  if a[e+1]>>m&1:a[e+1]&=~(1<<m)
  else:a[e]&=~(1<<m)
 a[k|1 if t<4 or t>27 else k]|=1<<t
 return tuple(a)
def G(b,c):
 r=[]
 def j(b,k,s,p,w):
  f=0;o=b[0]|b[1]|b[2]|b[3];e=b[c^2]|b[c^3]
  for m,t in T[k][s]:
   if t<0 or o>>t&1 or not e>>m&1:continue
   f=1;a=A(b,k,s,t,m);x=w+1000+750*(b[c^3]>>m&1)
   if k&1 or 3<t<28:j(a,k,t,p+(t,),x)
   else:r.append((p+(t,),a,x-100))
  if w and not f:r.append((p,b,w-100-75*(k&1)))
 for k in(c,c+1):
  a=b[k]
  while a:
   x=a&-a;s=x.bit_length()-1;a-=x;j(b,k,s,(s,),0)
 if r:return r
 o=b[0]|b[1]|b[2]|b[3];q=[]
 for k in(c,c+1):
  a=b[k]
  while a:
   x=a&-a;s=x.bit_length()-1;a-=x
   for t,_ in T[k][s]:
    if not o>>t&1:q.append(((s,t),A(b,k,s,t),0))
 return q
def E(b,c,n):
 v=m=0;d=[0,0];h=[[],[]];o=b[0]|b[1]|b[2]|b[3]
 for k in R(4):
  a=b[k];z=1-k//2*2;m+=z*(160 if k&1 else 100)*a.bit_count()
  while a:
   l=a&-a;s=l.bit_length()-1;a-=l;v+=z*P[k][s]
   if k&1:h[k//2].append(s);v+=z*2*sum(not(o>>t&1)for t,_ in T[k][s])
   else:d[k//2]+=s//4 if not k else 7-s//4;v-=8*z*all((b[k]|b[k+1])>>t&1 for t,_ in T[k][s])
 v-=(2+o.bit_count()//12)*(d[0]-d[1])
 if not(b[0]|b[2])and m and h[0]and h[1]:v-=2*(1 if m>0 else-1)*sum(min(J[s][t]for t in h[m>0])for s in h[m<0])
 return((v if not c else-v)+4)*min(40,4*max(0,40-n))//40
def S(b,c,d,a,z,p,n):
 global C
 if C>=N:raise TimeoutError
 C+=1
 if n>=40:return 0
 y=(b,c,n);e=D.get(y);f=a;h=e[1]if e else 0
 h+=p if h<-29000 else-p if h>29000 else 0
 if e and e[0]>=d and(e[2]==0 or e[2]==1 and h>=z or e[2]==-1 and h<=a):return h
 l=G(b,c)
 if not p:l=[m for m in l if m[0]in L]
 if not l:return-30000+p
 if d<=0:
  l=[m for m in l if m[2]]
  if not l:return E(b,c,n)
 l.sort(key=lambda m:(bool(e)and m[0]==e[3],m[2],m[0]in K[min(p,63)],I.get((c,m[0]),0)),reverse=True)
 v=-32000;t=l[0][0]
 for i,(q,g,w)in enumerate(l):
  j=0 if w else n+1
  s=-S(g,c^2,d-1,-z if not i else-a-1,-a,p+1,j)
  if i and a<s<z:s=-S(g,c^2,d-1,-z,-a,p+1,j)
  if s>v:v=s;t=q
  a=max(a,s)
  if a>=z:
   if not w:K[min(p,63)]=[q]+[x for x in K[min(p,63)]if x!=q][:1];I[(c,q)]=I.get((c,q),0)+d*d
   break
 D[y]=(d,v+(p if v>29000 else-p if v<-29000 else 0),(v>=z)-(v<=f),t)
 return v
def B(g):
 global C,K,L
 l=g["legal_moves"]
 if len(l)==1:return l[0]
 s,c,n=g["position"].split();c=2*(c=="w");n=int(n)
 b=tuple(sum(1<<i for i in R(32)if s[i]==k)for k in"bBwW")
 if len(D)>60000:D.clear()
 L={tuple(Q.index(m[i:i+2])for i in R(0,len(m),2)):m for m in l};K=[[]for _ in R(64)];C=0;r=max(l,key=len)
 for d in R(1,65):
  try:S(b,c,d,-32000,32000,0,n)
  except TimeoutError:break
  e=D.get((b,c,n))
  if e:r=L.get(e[3],r)
 return r
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL is not set");O=u.build_opener()
def F(p,v):
 for _ in(0,1):
  try:return json.load(O.open(u.Request(U+p,json.dumps(v).encode(),{"Content-Type":"application/json"})))
  except Exception:pass
w=0
while 1:
 g=F("/game",{})
 if not g:
  w+=1
  if w>2:break
  continue
 w=0
 while g and g["status"]=="your_move":
  l=g["legal_moves"]
  try:m=B(g)
  except Exception:m=max(l,key=len)
  g=F("/move",{"game":g["game"],"move":m})or F("/move",{"game":g["game"],"move":l[0]})
 if g and g["status"]=="done":break
