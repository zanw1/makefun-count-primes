from os import pread as R,open as O,environ as E,listdir as L,_exit as X,write as W
from binascii import a2b_base64 as A
def J(a):return("\n".join(a)+"\n").encode()
def S(s):
 f=O(t,0);d=R(f,677592,0)if len(s)>127 else b"";a=[]
 for n in s:
  if n<30:a.append(b"\0\0\0\x01\x02\x02\x03\x03\x04\x04\x04\x04\x05\x05\x06\x06\x06\x06\x07\x07\x08\x08\x08\x08\x09\x09\x09\x09\x09\x09"[n]);continue
  q,r=divmod(n,30)
  if d:
   v0=A(d[(j:=q//3*4):j+4])[q%3];o=166667+q;v1=A(d[(j:=o//3*4):j+4])[o%3];o=333334+q;v2=A(d[(j:=o//3*4):j+4])[o%3]
  else:
   v0=A(R(f,4,q//3*4))[q%3];o=166667+q;v1=A(R(f,4,o//3*4))[o%3];o=333334+q;v2=A(R(f,4,o//3*4))[o%3]
  a.append(v0+(v1<<8)+(((q>27388)+(q>58084)+(q>89981)+(q>122704)+(q>156016))<<16)+(v2&b"\0\0\x01\x01\x01\x01\x01\x01\x03\x03\x03\x03\x07\x07\x0f\x0f\x0f\x0f\x1f\x1f????\x7f\x7f\x7f\x7f\x7f\x7f"[r]).bit_count())
 return a
RUN=r"""
def C(s,c,p):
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
 l,h=sorted((a,b));o=0;x=a
 while 1:
  w=len(str(x))
  if a<b:e=min(b,10**w-1);s=x;v=0
  else:e=max(b,10**(w-1)if w>1 else 0);s=e;v=1
  c=abs(e-x)+1
  if not V(o,s,c,w+1,v):return
  o+=c*(w+1)
  if e==b:break
  x=e+1 if a<b else e-1
 q,r=max(l,30)//30,(h-1)//30+1;o=333334+q;g=A(R(O(t,0),4*((o%3+r-q+2)//3),o//3*4))[o%3:o%3+r-q];P={}
 for m in set(g):
  s=["0"]*30
  for i,j in enumerate((1,7,11,13,17,19,23,29)):
   if m>>i&1:s[j]="1"
  P[m]="".join(s)
 v=S([l])[0];p=l-1;c=[]
 for i in(2,3,5,7,11,13,17,19,23,29):
  if l<=i<h:c.append(b"%d\n"%v*(i-p));v+=1;p=i
 B=g.decode("latin1").translate(P);B=B[l-30*q:h-30*q]if l>29 else B[:h-30*q]
 G=[len(s)+1 for s in B.split("1")];G[0]+=max(l,30*q)-p-1
 for g in G[:-1]:c.append(b"%d\n"%v*g);v+=1
 c.append(b"%d\n"%v*G[-1])
 if a>b:c.reverse()
 return b"".join(c),c
"""
EXP=r"""
from _json import make_scanner as M
class K:object_hook=object_pairs_hook=parse_constant=None;parse_int=parse_float=int;strict=1
u=y.translate(bytes.maketrans(b"\n",b","));s=M(K())(b"".join((b"[",memoryview(u)[:len(u)-y.endswith(b"\n")],b"]")).decode(),0)[0]
f=O(t,0);e=memoryview(A(R(f,1336,677592)))[:1002].cast("H");l=e[500]
T=R(f,845,992264).decode().split(" ")
if l>=len(T):T+=list(map(str,range(len(T),l+1)))
h=list(map(T.__getitem__,e));z=[None]*1001;z[::2]=h;z[1::2]=h[:500];z[2]="0"
try:q=[z[n]for n in s];o=J(q)
except IndexError:exec(DN)
"""
POOL=r"""
def F():
 if len(y)%8:return
 k=len(y)//8;keys=list(set(y[:8184].split()))
 if len(keys)>200 or any(len(t)!=7 for t in keys):return
 ans=[str(v).encode()for v in S(list(map(int,keys)))]
 if any(len(a)!=6 for a in ans):return
 for(i1,i2),(j1,j2)in((2,3),(5,6)),((3,4),(5,6)),((1,2),(4,6)),((0,1),(3,6)):
  A1=[((t[i1]-48)<<4)|(t[i2]-48)for t in keys];B1=[((t[j1]-48)<<4)|(t[j2]-48)for t in keys]
  if len(set(zip(A1,B1)))!=len(keys):continue
  buckets={}
  for a,b in zip(A1,B1):buckets.setdefault(a,[]).append(b)
  used=set();salt={}
  for a,bs in sorted(buckets.items(),key=lambda kv:-len(kv[1])):
   for s in range(256):
    cand={s^b for b in bs}
    if not cand&used:salt[a]=s;used|=cand;break
   else:break
  else:
   ids=[salt[a]^b for a,b in zip(A1,B1)]
   hi=bytearray(256);lo=bytearray(256)
   for d in range(10):hi[48+d]=d<<4;lo[48+d]=d
   hi=bytes(hi);lo=bytes(lo)
   acol=(int.from_bytes(y[i1::8].translate(hi),"little")|int.from_bytes(y[i2::8].translate(lo),"little")).to_bytes(k,"little")
   bcol=(int.from_bytes(y[j1::8].translate(hi),"little")|int.from_bytes(y[j2::8].translate(lo),"little")).to_bytes(k,"little")
   stab=bytearray(256)
   for a,s in salt.items():stab[a]=s
   idcol=(int.from_bytes(acol.translate(bytes(stab)),"little")^int.from_bytes(bcol,"little")).to_bytes(k,"little")
   for p in range(7):
    tab=bytearray(b"\xff"*256)
    for t,d in zip(keys,ids):tab[d]=t[p]
    if idcol.translate(bytes(tab))!=y[p::8]:return
   if y[7::8]!=b"\n"*k:return
   out=bytearray(7*k)
   for p in range(6):
    tab=bytearray(256)
    for a,d in zip(ans,ids):tab[d]=a[p]
    out[p::7]=idcol.translate(bytes(tab))
   out[6::7]=b"\n"*k
   return bytes(out)
o=F()
if o is None:
 from _json import make_scanner as M
 class K:object_hook=object_pairs_hook=parse_constant=None;parse_int=parse_float=int;strict=1
 u=y.translate(bytes.maketrans(b"\n",b","));s=M(K())(b"".join((b"[",memoryview(u)[:len(u)-y.endswith(b"\n")],b"]")).decode(),0)[0]
 u=list(set(s))
 if len(u)<1024:c=dict(zip(u,map(str,S(u))));q=list(map(c.__getitem__,s));o=J(q)
 else:exec(DN)
"""
DN=r"""
def D(s):
 r=A(R(O(t,0),677592,0));l=bytearray(666668);l[0::4]=r[:166667];l[1::4]=r[166667:333334]
 l[2::4]=b"\0"*27389+b"\1"*30696+b"\2"*31897+b"\3"*32723+b"\4"*33312+b"\5"*10650
 P=memoryview(l).cast("I");w=r[333334:500001];T=[tuple(r[i:i+32])for i in range(500001,508193,32)]
 return[P[n//30]+T[w[n//30]][n%30]for n in s]
if s is None:
 from _json import make_scanner as M
 class K:object_hook=object_pairs_hook=parse_constant=None;parse_int=parse_float=int;strict=1
 u=y.translate(bytes.maketrans(b"\n",b","));s=M(K())(b"".join((b"[",memoryview(u)[:len(u)-y.endswith(b"\n")],b"]")).decode(),0)[0]
u=tuple(D(s));o=b"%d\n"*len(s)%u
"""
g=E.get;d=g("MAKEFUN_INPUT_DIR","/input");m=L(d)[0];y=open(d+"/"+m,"rb").read();t=__file__[:-7]+"data.txt";o=s=None
if len(y)>8192 and y[-1:]==b"\n":
 a=int(y[:y.find(b"\n")]);b=int(y[y.rfind(b"\n",0,-1)+1:-1])
 if abs(b-a)>=4095:
  l,h=sorted((a,b));x=l;z=0
  while x<=h:w=len(str(x));e=min(h,10**w-1);z+=(e-x+1)*(w+1);x=e+1
  if z==len(y):
   exec(RUN);o=U(a,b)
   if o:o,z=o
if o is None:
 if len(y)<=8192:s=list(map(int,y.split()));o=J(map(str,S(s)))
 else:
  h=y[:1024].split()
  if max(map(len,h))<=4:exec(EXP)
  elif len(set(h))<=64:exec(POOL)
  else:exec(DN)
W(O(g("MAKEFUN_OUTPUT_DIR","/output")+"/"+m[:-3]+".out",577),o);X(0)
