# Count primes under N (pi(N), primes strictly below N), N <= 5,000,000.
# Compact mod-30 uint32 lookup table file (data.bin, 841,527 bytes):
#   [0:666668]        uint32 pi(30q) for q in 0..166666
#   [666668:833335]   wheel mask byte per block (residues 1,7,11,13,17,19,23,29)
#   [833335:841527]   LOCAL32[(mask<<5)|r] = wheel primes in block below r
# Few queries: sparse os.pread of only the needed records, no table scan,
# no array import. Many queries: read table once, memoryview cast prefix
# (zero copy, no array import), one list comprehension. Repeat-heavy
# inputs (sampled) solve distinct values once via sparse pread.
# Output via _json C encoder with newline item separator; os._exit after
# flush skips interpreter teardown of the big lists.
import os
import sys
from _json import make_encoder, encode_basestring_ascii

PSIZE = 666668
MSIZE = 166667
SMALL30 = (0, 0, 0, 1, 2, 2, 3, 3, 4, 4, 4, 4, 5, 5, 6, 6,
           6, 6, 7, 7, 8, 8, 8, 8, 9, 9, 9, 9, 9, 9)
ENC = make_encoder(None, str, encode_basestring_ascii, None,
                   ": ", "\n", False, False, False)


def sparse_ans(ns, table):
    fd = os.open(table, os.O_RDONLY)
    pread = os.pread
    local = pread(fd, 8192, PSIZE + MSIZE)
    ans = []
    for n in ns:
        if n < 30:
            ans.append(SMALL30[n])
            continue
        q, r = divmod(n, 30)
        p = int.from_bytes(pread(fd, 4, q << 2), "little")
        m = pread(fd, 1, PSIZE + q)[0]
        ans.append(p + local[(m << 5) + r])
    os.close(fd)
    return ans


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = None
    if os.path.isdir(in_dir):
        names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
        if names:
            name = names[0]
            with open(os.path.join(in_dir, name), "rb") as f:
                data = f.read()
            if os.path.isdir(out_dir):
                out_path = os.path.join(out_dir, name[:-3] + ".out")
        else:
            data = sys.stdin.buffer.read()
    else:
        data = sys.stdin.buffer.read()

    ns = list(map(int, data.split()))
    table = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.bin")
    if len(ns) < 2000:
        text = ENC(sparse_ans(ns, table), 0)[0][1:-1] + "\n"
    elif len(set(ns[:256])) < 64:
        uniq = list(dict.fromkeys(ns))
        cache = dict(zip(uniq, map(str, sparse_ans(uniq, table))))
        text = "\n".join(map(cache.__getitem__, ns)) + "\n"
    else:
        with open(table, "rb") as f:
            raw = f.read()
        P = memoryview(raw)[:PSIZE].cast('I')
        mask = raw[PSIZE:PSIZE + MSIZE]
        local = raw[PSIZE + MSIZE:]
        if min(ns) < 30:
            ans = [SMALL30[n] if n < 30 else
                   P[n // 30] + local[(mask[n // 30] << 5) + n % 30]
                   for n in ns]
        else:
            ans = [P[n // 30] + local[(mask[n // 30] << 5) + n % 30]
                   for n in ns]
        text = ENC(ans, 0)[0][1:-1] + "\n"

    if out_path is not None:
        with open(out_path, "w") as f:
            f.write(text)
    else:
        sys.stdout.write(text)
        sys.stdout.flush()
    os._exit(0)


if __name__ == "__main__":
    main()
