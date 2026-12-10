# Count primes under N (pi(N), primes strictly below N), N <= 5,000,000.
# Text table data.txt (899,817 bytes, base64, source-text safe):
# raw 674,862 bytes = pi(30q) 3-byte records (500,001) + mod-30 wheel
# mask per block (166,667 + pad) + LOCAL32 rows (8,192 + pad).
# mask[0]=255 sentinel with LOCAL32 row 255 = pi(r), so the formula
# P[q] + LOCAL32[mask[q]][r] is exact for every n (no min-scan/branch).
# Few queries: sparse os.pread of base64 groups only (P record = one
# 4-char group; mask byte shares a group with its two neighbours).
# Many queries: decode once, expand P 3->4 byte lanes by strided
# slice assignment, memoryview cast (zero copy, no array import),
# one divmod comprehension. Repeat-heavy inputs solve distinct
# values once. Input is LF-terminated decimals (rules), parsed by
# the _json C scanner after newline->comma; output via _json C
# encoder; os._exit after flush skips teardown of the big lists.
import os
import sys
from _json import make_encoder, encode_basestring_ascii
from binascii import a2b_base64

ENC = make_encoder(None, str, encode_basestring_ascii, None,
                   ": ", "\n", False, False, False)


def sparse_ans(ns, table):
    fd = os.open(table, os.O_RDONLY)
    pread = os.pread
    local = a2b_base64(pread(fd, 10924, 888892))
    ans = []
    for n in ns:
        q, r = divmod(n, 30)
        p = int.from_bytes(a2b_base64(pread(fd, 4, q << 2)), "little")
        m = a2b_base64(pread(fd, 4, 666668 + (q // 3 << 2)))[q % 3]
        ans.append(p + local[(m << 5) + r])
    os.close(fd)
    return ans


def dense_ans(ns, table):
    from itertools import repeat
    with open(table, "rb") as f:
        raw = a2b_base64(f.read())
    lanes = bytearray(666668)
    lanes[0::4] = raw[0:500001:3]
    lanes[1::4] = raw[1:500001:3]
    lanes[2::4] = raw[2:500001:3]
    P = memoryview(lanes).cast("I")
    mask = raw[500001:666668]
    local = raw[666669:674861]
    local_t = tuple(tuple(local[i:i + 32]) for i in range(0, 8192, 32))
    return [P[q] + local_t[mask[q]][r]
            for q, r in map(divmod, ns, repeat(30))]


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = None
    data = None
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = ()
    for name in names:
        if name.endswith(".in"):
            with open(os.path.join(in_dir, name), "rb") as f:
                data = f.read()
            out_path = os.path.join(out_dir, name[:-3] + ".out")
            break
    if data is None:
        data = sys.stdin.buffer.read()

    if len(data) < 8192:
        ns = list(map(int, data.split()))
    else:
        from _json import make_scanner

        class Ctx:
            object_hook = None
            parse_int = int
            parse_float = float
            parse_constant = None
            strict = True
            object_pairs_hook = None
            memo = {}

        scan = make_scanner(Ctx())
        ns = scan("[" + data.decode().replace("\n", ",")[:-1] + "]", 0)[0]
    here = __file__.rsplit("/", 1)
    table = (here[0] + "/data.txt") if len(here) > 1 else "data.txt"
    if len(ns) < 2000:
        text = ENC(sparse_ans(ns, table), 0)[0][1:-1] + "\n"
    elif len(set(ns[:256])) < 64:
        uniq = list(dict.fromkeys(ns))
        vals = (sparse_ans(uniq, table) if len(uniq) < 2000
                else dense_ans(uniq, table))
        cache = dict(zip(uniq, map(str, vals)))
        text = "\n".join(map(cache.__getitem__, ns)) + "\n"
    else:
        text = ENC(dense_ans(ns, table), 0)[0][1:-1] + "\n"

    if out_path is not None:
        try:
            with open(out_path, "w") as f:
                f.write(text)
        except OSError:
            sys.stdout.write(text)
            sys.stdout.flush()
    else:
        sys.stdout.write(text)
        sys.stdout.flush()
    os._exit(0)


if __name__ == "__main__":
    main()
