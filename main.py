# pi(N), N<=5,000,000. data.txt: base64 of P byte0 plane +
# P byte1 plane + mod-30 mask + LOCAL32 rows (166667 each + 8192).
# mask[0]=255 sentinel, row 255 = pi(r). pi(30q)>>16 thresholds below.
# routeH21 = routeG20 + LT tuple-of-tuples + full-sieve small-max.
import os
def sp(ns, t):
    from binascii import a2b_base64 as A
    d = open(t, "rb").read() if len(ns) > 127 else b""
    fd = os.open(t, 0)
    L = (0,0,1,1,1,1,1,1,3,3,3,3,7,7,15,15,15,15,31,31,63,63,63,63,127,127,127,127,127,127)
    S = (0,0,0,1,2,2,3,3,4,4,4,4,5,5,6,6,6,6,7,7,8,8,8,8,9,9,9,9,9,9)
    a = []
    for n in ns:
        if n < 30:
            a.append(S[n]); continue
        q, r = divmod(n, 30); v = []
        for o in (q, 166667+q, 333334+q):
            v.append(A(d[o//3*4:o//3*4+4])[o % 3] if d
                     else A(os.pread(fd, 4, o//3*4))[o % 3])
        f = (q>27388)+(q>58084)+(q>89981)+(q>122704)+(q>156016)
        a.append(v[0] + (v[1]<<8) + (f<<16) + (v[2] & L[r]).bit_count())
    return a
def dn(ns, t):
    from binascii import a2b_base64
    raw = a2b_base64(open(t, "rb").read()); lanes = bytearray(666668)
    lanes[0::4] = raw[:166667]; lanes[1::4] = raw[166667:333334]
    for lo, hi, v in ((27389,58085,1),(58085,89982,2),(89982,122705,3),(122705,156017,4),(156017,166667,5)):
        lanes[2+lo*4:2+hi*4:4] = bytes([v]) * (hi-lo)
    P = memoryview(lanes).cast("I"); mask = raw[333334:500001]; local = raw[500001:]
    LT = tuple(tuple(local[i:i+32]) for i in range(0, 8192, 32))
    return [P[q := n//30] + LT[mask[q]][n % 30] for n in ns]
g = os.environ.get
d = g("MAKEFUN_INPUT_DIR", "/input"); name = os.listdir(d)[0]
data = open(d + "/" + name, "rb").read()
if len(data) < 8192:
    ns = list(map(int, data.split()))
else:
    from _json import make_scanner
    class C:
        object_hook = object_pairs_hook = parse_constant = None
        parse_int = int; parse_float = float; strict = True
    ns = make_scanner(C())("[" + data.decode().replace("\n", ",")[:-1] + "]", 0)[0]
t = __file__.rsplit("/", 1)
t = (t[0] + "/" if len(t) > 1 else "") + "data.txt"
k = len(ns)
if k < 1024:
    out = ("\n".join(map(str, sp(ns, t))) + "\n").encode()
elif len(set(ns[:256])) < 64:
    u = list(dict.fromkeys(ns))
    v = sp(u, t) if len(u) < 1024 else dn(u, t)
    c = dict(zip(u, map(str, v)))
    out = ("\n".join(map(c.__getitem__, ns)) + "\n").encode()
else:
    if k >= 20000 and max(ns[:256]) <= 200000 and 2 <= (mx := max(ns)) <= 200000:
        from itertools import accumulate
        s = bytearray(b"\x01") * (mx+1); s[0] = s[1] = 0; i = 2
        while i*i <= mx:
            if s[i]:
                s[i*i::i] = b"\x00" * ((mx-i*i)//i + 1)
            i += 1
        ans = list(map(list(accumulate(s, initial=0)).__getitem__, ns))
    else:
        ans = dn(ns, t)
    out = b"%d\n" * k % tuple(ans)
fd = os.open(g("MAKEFUN_OUTPUT_DIR", "/output") + "/" + name[:-3] + ".out", 577)
os.write(fd, out); os._exit(0)
