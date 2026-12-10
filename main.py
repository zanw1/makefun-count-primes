# pi(N), N<=5,000,000. Reads /input/<id>.in, writes /output/<id>.out
# (env dirs override). data.txt beside this file: base64 text of
# P byte0 plane + P byte1 plane + mod-30 mask/block + LOCAL32 rows
# (166667 each + 8192; mask[0]=255 sentinel, row 255 = pi(r)).
# pi(30q) high byte f(q) is piecewise constant, thresholds below.
# round19 routeS: routeW table/query, but _json encoder output and
# LT tuple rows (reverts the two platform-suspect W deltas), slim.
import os

def sp(ns, t):
    from binascii import a2b_base64 as A
    d = open(t, "rb").read() if len(ns) > 127 else None
    fd = None if d else os.open(t, os.O_RDONLY)
    L = (0, 0, 1, 1, 1, 1, 1, 1, 3, 3, 3, 3, 7, 7, 15, 15, 15, 15,
         31, 31, 63, 63, 63, 63, 127, 127, 127, 127, 127, 127)
    S = (0, 0, 0, 1, 2, 2, 3, 3, 4, 4, 4, 4, 5, 5, 6, 6, 6, 6, 7, 7,
         8, 8, 8, 8, 9, 9, 9, 9, 9, 9)
    a = []
    for n in ns:
        if n < 30:
            a.append(S[n])
            continue
        q, r = divmod(n, 30)
        o = 333334 + q
        if d:
            b0 = A(d[(q // 3) << 2:((q // 3) << 2) + 4])[q % 3]
            u = 166667 + q
            b1 = A(d[(u // 3) << 2:((u // 3) << 2) + 4])[u % 3]
            m = A(d[(o // 3) << 2:((o // 3) << 2) + 4])[o % 3]
        else:
            b0 = A(os.pread(fd, 4, (q // 3) << 2))[q % 3]
            u = 166667 + q
            b1 = A(os.pread(fd, 4, (u // 3) << 2))[u % 3]
            m = A(os.pread(fd, 4, (o // 3) << 2))[o % 3]
        f = ((q >= 27389) + (q >= 58085) + (q >= 89982)
             + (q >= 122705) + (q >= 156017))
        a.append(b0 + (b1 << 8) + (f << 16) + (m & L[r]).bit_count())
    return a

def dn(ns, t):
    from binascii import a2b_base64
    raw = a2b_base64(open(t, "rb").read())
    lanes = bytearray(666668)
    lanes[0::4] = raw[:166667]
    lanes[1::4] = raw[166667:333334]
    for lo, hi, v in ((27389, 58085, 1), (58085, 89982, 2),
                      (89982, 122705, 3), (122705, 156017, 4),
                      (156017, 166667, 5)):
        lanes[2 + lo * 4:2 + hi * 4:4] = bytes([v]) * (hi - lo)
    P = memoryview(lanes).cast("I")
    mask = raw[333334:500001]
    local = raw[500001:508193]
    LT = [tuple(local[i:i + 32]) for i in range(0, 8192, 32)]
    return [P[q := n // 30] + LT[mask[q]][n % 30] for n in ns]

g = os.environ.get
in_dir = g("MAKEFUN_INPUT_DIR", "/input")
name = os.listdir(in_dir)[0]
data = open(in_dir + "/" + name, "rb").read()
if len(data) < 8192:
    ns = list(map(int, data.split()))
else:
    from _json import make_scanner
    class C:
        object_hook = object_pairs_hook = parse_constant = None
        parse_int = int
        parse_float = float
        strict = True
    ns = make_scanner(C())("[" + data.decode().replace("\n", ",")[:-1] + "]", 0)[0]
t = __file__.rsplit("/", 1)
table = (t[0] + "/" if len(t) > 1 else "") + "data.txt"
k = len(ns)
if k < 1024:
    out = ("\n".join(map(str, sp(ns, table))) + "\n").encode()
elif len(set(ns[:256])) < 64:
    uniq = list(dict.fromkeys(ns))
    vals = sp(uniq, table) if len(uniq) < 1024 else dn(uniq, table)
    cache = dict(zip(uniq, map(str, vals)))
    out = ("\n".join(map(cache.__getitem__, ns)) + "\n").encode()
else:
    from _json import make_encoder, encode_basestring_ascii
    ENC = make_encoder(None, str, encode_basestring_ascii, None,
                       ": ", "\n", False, False, False)
    if k >= 20000 and max(ns[:256]) <= 200000 and 2 <= (mx := max(ns)) <= 200000:
        from itertools import accumulate
        half = (mx + 1) // 2
        s = bytearray(b"\x01") * half
        s[0] = 0
        i = 3
        while i * i <= mx:
            if s[i // 2]:
                a = i * i // 2
                s[a::i] = b"\x00" * ((half - 1 - a) // i + 1)
            i += 2
        full = bytearray(mx + 1)
        full[1::2] = s[:(mx + 1) // 2]
        full[2] = 1
        pi_list = list(accumulate(full, initial=0))
        ans = list(map(pi_list.__getitem__, ns))
    else:
        ans = dn(ns, table)
    out = (ENC(ans, 0)[0][1:-1] + "\n").encode()
fd = os.open(g("MAKEFUN_OUTPUT_DIR", "/output") + "/" + name[:-3] + ".out",
             os.O_WRONLY | os.O_CREAT | os.O_TRUNC)
os.write(fd, out)
os._exit(0)
