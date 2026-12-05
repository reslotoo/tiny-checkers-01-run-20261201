import json,os,sys,urllib.request as u
N=14000
R=range
F="abcdefgh"
V={(i%4*2+i//4%2,i//4):i for i in R(32)}
Q=[F[x]+str(y+1)for x,y in V]
T=[[tuple((V[x+h,y+v],V.get((x+2*h,y+2*v),-1))for v in(1,-1)if k&1 or v==1-k for h in(-1,1)if(x+h,y+v)in V)for x,y in V]for k in R(4)]
P=[tuple(175+2*(min(x,7-x)+min(y,7-y))if k&1 else 100+2*(y if k==0 else 7-y)+3*(2<=x<6)+3*(y==0 if k==0 else y==7)for x,y in V)for k in R(4)]
J=[[sum(1<<t for t,_ in a)for a in t]for t in T]
W=[[max(abs(x-a),abs(y-b))for a,b in V]for x,y in V]
D={};I={}
def A(b,k,s,t,m=-1):
 a=list(b);a[k]^=1<<s
 if m>=0:
  h=(k^2)&2;a[h+(a[h+1]>>m&1)]^=1<<m
 a[k|int(t<4 or t>27)]|=1<<t
 return tuple(a)
def G(b,c):
 r=[];q=[];O=sum(b);Y=b[c^2]|b[c^3]
 def j(b,k,s,p,v,o,e):
  f=0
  for m,t in T[k][s]:
   if t<0 or o>>t&1 or not e>>m&1:continue
   f=1;a=A(b,k,s,t,m);w=v+100+75*(b[c^3]>>m&1);h=p+(t,)
   if k&1 or 3<t<28:j(a,k,t,h,w,o^(1<<s)^(1<<t)^(1<<m),e^(1<<m))
   else:r.append((h,a,w+20))
  if v and not f:r.append((p,b,v))
 for k in(c,c+1):
  a=b[k]
  while a:
   x=a&-a;s=x.bit_length()-1;a-=x;q.append((k,s));j(b,k,s,(s,),0,O,Y)
 if r:return r
 return [((s,t),A(b,k,s,t),0)for k,s in q for t,_ in T[k][s]if not O>>t&1]
def E(b,c,n):
 v=m=0;q=[[],[]];f=sum(a.bit_count()for a in b);o=sum(b)
 for k in R(4):
  a=b[k];z=1-k//2*2;m+=z*(175 if k&1 else 100)*a.bit_count()
  while a:
   l=a&-a;s=l.bit_length()-1;a-=l
   if f<=8:q[k//2].append(s)
   h=(J[k][s]&~o).bit_count()
   v+=z*(P[k][s]+2*h-6*(not h)+((24-f)*(s//4 if k==0 else 7-s//4)//24 if not k&1 else 0))
 if m and f<=8 and q[0]and q[1]:
  a,h=q if m>0 else q[::-1]
  v-=(1 if m>0 else-1)*4*sum(min(W[s][t]for t in h)for s in a if(b[1]|b[3])>>s&1)
 return((v if not c else-v)+3)*(40-n)//40
def S(b,c,d,a,z,p,n):
 global C
 if C>=N:raise TimeoutError
 C+=1
 h=b,c,n;e=D.get(h);f=a
 if p and e and e[0]>=d:
  v=e[1];v-=p if v>29000 else-p if v<-29000 else 0
  if not e[2]or e[2]==1 and v>=z or e[2]==-1 and v<=a:return v
 l=G(b,c)
 if not p:l=[m for m in l if m[0]in L]
 if n>=40:return 0
 if not l:return-30000+p
 if d<=0:
  l=[m for m in l if m[2]]
  if not l or d<=-5:return E(b,c,n)
 l.sort(key=lambda m:(bool(e)and m[0]==e[3],m[2],m[0]in K[min(p,63)],I.get((c,m[0]),0)),reverse=True)
 v=-32000;t=l[0][0]
 for i,(q,g,w)in enumerate(l):
  j=0 if w else n+1
  s=-S(g,c^2,d-1,-z if not i else-a-1,-a,p+1,j)
  if i and a<s<z:s=-S(g,c^2,d-1,-z,-a,p+1,j)
  if s>v:v=s;t=q
  a=max(a,s)
  if a>=z:
   if not w:K[min(p,63)]=[q]+[x for x in K[min(p,63)]if x!=q][:1];I[c,q]=I.get((c,q),0)+d*d
   break
 if not p or not e or d>=e[0]:D[h]=d,v+(p if v>29000 else-p if v<-29000 else 0),(v>=z)-(v<=f),t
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
  except Exception as e:print(e,file=sys.stderr);m=max(l,key=len)
  g=F("/move",{"game":g["game"],"move":m})or F("/move",{"game":g["game"],"move":l[0]})
 if g and g["status"]=="done":break
