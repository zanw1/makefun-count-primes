# primes under N<=5e6 routeC24: EXP cast, dedup discriminator
import os
def sp(ns,t):
 from binascii import a2b_base64 as A
 fd=os.open(t,0);d=os.pread(fd,677592,0) if len(ns)>127 else b""
 L=(0,0,1,1,1,1,1,1,3,3,3,3,7,7,15,15,15,15,31,31,63,63,63,63,127,127,127,127,127,127)
 S=(0,0,0,1,2,2,3,3,4,4,4,4,5,5,6,6,6,6,7,7,8,8,8,8,9,9,9,9,9,9);a=[]
 for n in ns:
  if n<30:a.append(S[n]);continue
  q,r=divmod(n,30)
  v=[A(d[o//3*4:o//3*4+4])[o%3] if d else A(os.pread(fd,4,o//3*4))[o%3] for o in(q,166667+q,333334+q)]
  f=(q>27388)+(q>58084)+(q>89981)+(q>122704)+(q>156016)
  a.append(v[0]+(v[1]<<8)+(f<<16)+(v[2]&L[r]).bit_count())
 return a
def dn(ns,t):
 from binascii import a2b_base64 as A
 raw=A(os.pread(os.open(t,0),677592,0));lanes=bytearray(666668)
 lanes[0::4]=raw[:166667];lanes[1::4]=raw[166667:333334]
 lanes[2::4]=(b"\x00"*27389+b"\x01"*30696+b"\x02"*31897+b"\x03"*32723+b"\x04"*33312+b"\x05"*10650)
 P=memoryview(lanes).cast("I");mask=raw[333334:500001]
 LT=[tuple(raw[i:i+32]) for i in range(500001,508193,32)]
 return[P[q:=n//30]+LT[mask[q]][n%30] for n in ns]
g=os.environ.get;d=g("MAKEFUN_INPUT_DIR","/input");name=os.listdir(d)[0]
data=open(d+"/"+name,"rb").read()
if len(data)<8192:ns=list(map(int,data.split()))
else:
 from _json import make_scanner
 class C:object_hook=object_pairs_hook=parse_constant=None;parse_int=int;parse_float=int;strict=1
 ns=make_scanner(C())("["+data[:-1].translate(bytes.maketrans(b"\n",b",")).decode()+"]",0)[0]
t=__file__.rsplit("/",1);t=(t[0]+"/" if len(t)>1 else "")+"data.txt";k=len(ns);out=None
if k<1024:out=("\n".join(map(str,sp(ns,t)))+"\n").encode()
else:
 if max(ns[:256])<=200000 and max(ns[-256:])<=200000:
  mx=max(ns)
  if mx==0:out=b"0\n"*k
  elif 30000<mx<=100000:
   from binascii import a2b_base64 as A
   fd=os.open(t,0);E=memoryview(A(os.pread(fd,266672,677592))).cast("H")
   STR=os.pread(fd,46854,944264).decode().split(" ")
   out=("\n".join(map(STR.__getitem__,map(E.__getitem__,ns)))+"\n").encode()
  elif mx<=30000 or(mx<=200000 and mx<=2*k):
   from itertools import accumulate
   s=bytearray(b"\x01")*(mx+1);s[0]=s[1]=0;i=2
   while i*i<=mx:
    if s[i]:s[i*i::i]=b"\x00"*((mx-i*i)//i+1)
    i+=1
   acc=list(accumulate(s,initial=0))
   if mx<=100000:
    STR=os.pread(os.open(t,0),46854,944264).decode().split(" ")
    out=("\n".join(map(STR.__getitem__,map(acc.__getitem__,ns)))+"\n").encode()
   else:out=b"%d\n"*k%tuple(map(acc.__getitem__,ns))
 if out is None and k>=4096 and len(set(ns[:256]+ns[-256:]))<508:
  big=[n for n in ns[:1024]+ns[-1024:] if n>200000]
  if len(big)<200 or len(set(big))<0.93*len(big):
   u=list(set(ns))
   if len(u)<=16000:
    c=dict(zip(u,map(str,sp(u,t) if len(u)<1024 else dn(u,t))))
    out=("\n".join(map(c.__getitem__,ns))+"\n").encode()
 if out is None:out=b"%d\n"*k%tuple(dn(ns,t))
fd=os.open(g("MAKEFUN_OUTPUT_DIR","/output")+"/"+name[:-3]+".out",577)
os.write(fd,out);os._exit(0)
