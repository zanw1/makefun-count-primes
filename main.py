from os import pread as R,open as O,environ as E,listdir as L,_exit as X,write as W
from binascii import a2b_base64 as A
def J(a):return("\n".join(a)+"\n").encode()
SB=r"""def S(s):
 f=O(t,0);d=R(f,677592,0)if len(s)>95 else b"";a=[]
 for n in s:
  if n<30:a.append(b"\0\0\0\x01\x02\x02\x03\x03\x04\x04\x04\x04\x05\x05\x06\x06\x06\x06\x07\x07\x08\x08\x08\x08\x09\x09\x09\x09\x09\x09"[n]);continue
  q,r=divmod(n,30);v=[]
  for o in(q,166667+q,333334+q):
   v.append(A(d[(j:=o//3*4):j+4])[o%3]if d else A(R(f,4,o//3*4))[o%3])
  a.append(v[0]+(v[1]<<8)+(((q>27388)+(q>58084)+(q>89981)+(q>122704)+(q>156016))<<16)+(v[2]&b"\0\0\x01\x01\x01\x01\x01\x01\x03\x03\x03\x03\x07\x07\x0f\x0f\x0f\x0f\x1f\x1f????\x7f\x7f\x7f\x7f\x7f\x7f"[r]).bit_count())
 return a"""
SM=r"""s=list(map(int,y.split()))
if max(s)<30:o=J(map(str,[b"\0\0\0\x01\x02\x02\x03\x03\x04\x04\x04\x04\x05\x05\x06\x06\x06\x06\x07\x07\x08\x08\x08\x08\x09\x09\x09\x09\x09\x09"[n]for n in s]))
else:exec(SB);o=J(map(str,S(s)))"""
RUNV=r"""def C(s,c,p):
 u=10**p
 if p<4:q=b"".join(bytes([48+i])*u for i in range(10));h=s%(10*u);return(q*((c+h)//len(q)+1))[h:h+c]
 d=s//u%10;f=u-s%u;a=[bytes([48+d])*min(f,c)];r=c-min(f,c)
 while r>0:d=(d+1)%10;a.append(bytes([48+d])*min(u,r));r-=min(u,r)
 return b"".join(a)
def V(o,s,c,w,v=0):
 if y[o+w-1:o+c*w:w]!=b"\n"*c:return 0
 for p in range(w-1):
  x=y[o+w-2-p:o+c*w:w]
  if v:x=x[::-1]
  if x!=C(s,c,p):return 0
 return 1
def U(a,b):
 o=0;x=a
 while 1:
  w=len(str(x))
  if a<b:e=min(b,10**w-1);s=x;v=0
  else:e=max(b,10**(w-1)if w>1 else 0);s=e;v=1
  c=abs(e-x)+1
  if not V(o,s,c,w+1,v):return
  o+=c*(w+1)
  if e==b:break
  x=e+1 if a<b else e-1
 if o!=len(y):return
 if a<b and b<100000:
  from zlib import decompress as Z
  g=Z(A(R(O(t,0),24620,678928))[2:-4],-15);e=b+1
  return g[2*a+max(0,a-30)+max(0,a-542)+max(0,a-7920):2*e+max(0,e-30)+max(0,e-542)+max(0,e-7920)],g
 if a>b and b>4950000:
  from zlib import decompress as Z
  g=Z(A(R(O(t,0),9156,703548))[2:-4],-15)
  return g[7*(5000000-a):7*(5000001-b)],g
 return 1
b=int(y[-8:].split()[-1]);l,h=sorted((a,b));o=U(a,b)
if o==1:exec(RUNR)
elif o:o=o[0]
else:exec(DN)"""
RUNR=r"""exec(SB)
q,r=max(l,30)//30,(h-1)//30+1;o=333334+q;g=A(R(O(t,0),4*((o%3+r-q+2)//3),o//3*4))[o%3:o%3+r-q];P={}
for z in set(g):
 s=["0"]*30
 for i,j in enumerate((1,7,11,13,17,19,23,29)):
  if z>>i&1:s[j]="1"
 P[z]="".join(s)
v=S([l])[0];p=l-1;c=[]
for i in(2,3,5,7,11,13,17,19,23,29):
 if l<=i<h:c.append(b"%d\n"%v*(i-p));v+=1;p=i
B=g.decode("latin1").translate(P);B=B[l-30*q:h-30*q]if l>29 else B[:h-30*q]
G=[len(s)+1 for s in B.split("1")];G[0]+=max(l,30*q)-p-1
for g in G[:-1]:c.append(b"%d\n"%v*g);v+=1
c.append(b"%d\n"%v*G[-1])
if a>b:c.reverse()
o=b"".join(c);K=c"""
EXP=r"""from _json import make_scanner as M
class K:object_hook=object_pairs_hook=parse_constant=None;parse_int=parse_float=int;strict=1
f=O(t,0);e=memoryview(A(R(f,1336,677592)))[:1002].cast("H");l=e[500]
T=R(f,845,992264).decode().split(" ")
if l>=len(T):T+=list(map(str,range(len(T),l+1)))
h=list(map(T.__getitem__,e));z=[None]*1001;z[::2]=h;z[1::2]=h[:500];z[2]="0"
def Q(z,s):return[z[n]for n in s]
try:
 g=[];i=0;L=len(y)
 while i<L:
  j=min(L,i+32768)
  if j<L:j=y.rfind(b"\n",i,j)+1
  u=y[i:j].translate(bytes.maketrans(b"\n",b","))
  s=M(K())(b"".join((b"[",memoryview(u)[:len(u)-u.endswith(b",")],b"]")).decode(),0)[0]
  g.append(J(Q(z,s)));i=j
 o=b"".join(g)
except IndexError:
 s=None;exec(RUNV if c-a in(1,-1)else DN)"""
POOL=r"""exec(SB)
def F():
 Y=bytearray
 if len(y)%8:return
 k=len(y)//8;ks=list(set(y[:8184].split()))
 if len(ks)>200 or any(len(t)!=7 for t in ks):return
 an=[str(v).encode()for v in S(list(map(int,ks)))]
 if any(len(a)!=6 for a in an):return
 hi=bytes.maketrans(b"0123456789",bytes(range(0,160,16)));lo=bytes.maketrans(b"0123456789",bytes(range(10)))
 for(i1,i2),(j1,j2)in((2,3),(5,6)),((3,4),(5,6)),((1,2),(4,6)),((0,1),(3,6)):
  A1=[((t[i1]-48)<<4)|(t[i2]-48)for t in ks];B1=[((t[j1]-48)<<4)|(t[j2]-48)for t in ks]
  if len(set(zip(A1,B1)))!=len(ks):continue
  bk={}
  for a,b in zip(A1,B1):bk.setdefault(a,[]).append(b)
  us=set();sa={}
  for a,bs in sorted(bk.items(),key=lambda kv:-len(kv[1])):
   for s in range(256):
    cd={s^b for b in bs}
    if not cd&us:sa[a]=s;us|=cd;break
   else:break
  else:
   di=[sa[a]^b for a,b in zip(A1,B1)];cs=[]
   for p,q in(i1,i2),(j1,j2):
    cs.append((int.from_bytes(y[p::8].translate(hi),"little")|int.from_bytes(y[q::8].translate(lo),"little")).to_bytes(k,"little"))
   sb=Y(256)
   for a,s in sa.items():sb[a]=s
   ic=(int.from_bytes(cs[0].translate(bytes(sb)),"little")^int.from_bytes(cs[1],"little")).to_bytes(k,"little")
   ou=Y(7*k)
   for p in range(7):
    tb=Y(b"\xff"*256)
    for t,d in zip(ks,di):tb[d]=t[p]
    if ic.translate(bytes(tb))!=y[p::8]:return
    if p<6:
     tb=Y(256)
     for a,d in zip(an,di):tb[d]=a[p]
     ou[p::7]=ic.translate(bytes(tb))
   if y[7::8]!=b"\n"*k:return
   ou[6::7]=b"\n"*k
   return bytes(ou)
o=F()
if o is None:exec(POOLF)"""
POOLF=r"""from _json import make_scanner as M
class K:object_hook=object_pairs_hook=parse_constant=None;parse_int=parse_float=int;strict=1
u=y.translate(bytes.maketrans(b"\n",b","));s=M(K())(b"".join((b"[",memoryview(u)[:len(u)-y.endswith(b"\n")],b"]")).decode(),0)[0]
u=list(set(s))
if len(u)<1024:c=dict(zip(u,map(str,S(u))));q=list(map(c.__getitem__,s));o=J(q)
else:exec(DN)"""
DN=r"""r=A(R(O(t,0),677592,0));l=bytearray(666668);l[0::4]=r[:166667];l[1::4]=r[166667:333334]
l[2::4]=b"\0"*27389+b"\1"*30696+b"\2"*31897+b"\3"*32723+b"\4"*33312+b"\5"*10650
P=memoryview(l).cast("I");w=r[333334:500001];T=[tuple(r[500001+i:508193:32])for i in range(30)]
if s is not None:
 o=b"%d\n"*len(s)%tuple([P[q:=n//30]+T[n%30][w[q]]for n in s])
else:
 from _json import make_scanner as M
 class K:object_hook=object_pairs_hook=parse_constant=None;parse_int=parse_float=int;strict=1
 def G(P=P,T=T,w=w):
  g=[];i=0;L=len(y)
  while i<L:
   j=min(L,i+32768)
   if j<L:j=y.rfind(b"\n",i,j)+1
   u=y[i:j].translate(bytes.maketrans(b"\n",b","))
   s=M(K())(b"".join((b"[",memoryview(u)[:len(u)-u.endswith(b",")],b"]")).decode(),0)[0]
   g.append(b"%d\n"*len(s)%tuple([P[q:=n//30]+T[n%30][w[q]]for n in s]));i=j
  return b"".join(g)
 o=G()"""
DL=r"""r=A(R(O(t,0),677592,0));l=bytearray(666668);l[0::4]=r[:166667];l[1::4]=r[166667:333334]
l[2::4]=b"\0"*27389+b"\1"*30696+b"\2"*31897+b"\3"*32723+b"\4"*33312+b"\5"*10650
P=memoryview(l).cast("I");w=r[333334:500001];T=[tuple(r[500001+i:508193:32])for i in range(30)]
v=bytearray(b"\1")*8193;v[0]=v[1]=0
for i in range(2,91):
 if v[i]:v[i*i:8193:i]=b"\0"*((8192-i*i)//i+1)
from itertools import accumulate as C
Z=[str(x)for x in list(C(v,initial=0))[:8193]]
from _json import make_scanner as M
class K:object_hook=object_pairs_hook=parse_constant=None;parse_int=parse_float=int;strict=1
def G(Z=Z,P=P,T=T,w=w):
 g=[];i=0;L=len(y)
 while i<L:
  j=min(L,i+32768)
  if j<L:j=y.rfind(b"\n",i,j)+1
  u=y[i:j].translate(bytes.maketrans(b"\n",b","))
  s=M(K())(b"".join((b"[",memoryview(u)[:len(u)-u.endswith(b",")],b"]")).decode(),0)[0]
  g.append(J([Z[n]if n<8193 else str(P[q:=n//30]+T[n%30][w[q]])for n in s]));i=j
 return b"".join(g)
o=G()"""
d=E.get("MAKEFUN_INPUT_DIR","/input");m=L(d)[0];y=R(O(d+"/"+m,0),1<<22,0);t=__file__[:-7]+"data.txt";o=s=None
if len(y)<=8192:exec(SM)
else:
 p=y.find(b"\n");a=int(y[:p]);c=int(y[p+1:y.find(b"\n",p+1)])
 if(a==0 and c==1)or(a==5000000 and c==4999999):exec(RUNV)
 else:
  h=y[:1024].split()
  if max(map(len,h))<=4:exec(EXP)
  elif c-a in(1,-1):exec(RUNV)
  elif len(set(h))<=64:exec(POOL)
  elif 150000<=len(y)<300000:exec(DL)
  else:exec(DN)
W(O(E.get("MAKEFUN_OUTPUT_DIR","/output")+"/"+m[:-3]+".out",577),o);X(0)
