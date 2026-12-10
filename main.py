import os

# Bidirectional level-by-level BFS on a flat grid padded with walls.
# mark: 0 = unseen open, 1 = reached from S, 2 = reached from E, 3 = wall.
# Rounds alternate: S expands one level, then E expands one level. When a
# side expands a level and meets the other side, the best meeting found in
# that whole level is the answer (see proof in README: any not-yet-seen
# shortest path would need strictly more than the candidate's length).
# If either frontier empties, E is unreachable.


def solve_maze(rows, R, C):
    W = C + 2
    n = (R + 2) * W
    mark = bytearray([3]) * n
    ds = [-1] * n
    de = [-1] * n
    s = -1
    e = -1
    # translate: '.' -> 0, '#' -> 3, 'S' -> 0, 'E' -> 0
    tr = bytes([3 if i == 35 else 0 for i in range(256)])
    for r in range(R):
        row = rows[r]
        base = (r + 1) * W + 1
        mark[base:base + C] = row.translate(tr)
        si = row.find(b'S')
        if si >= 0:
            s = base + si
        ei = row.find(b'E')
        if ei >= 0:
            e = base + ei
    mark[s] = 1
    ds[s] = 0
    mark[e] = 2
    de[e] = 0
    fs = [s]
    fe = [e]
    while fs and fe:
        # expand S side one level (neighbours inlined, no tuple)
        L = ds[fs[0]]
        L1 = L + 1
        nxt = []
        app = nxt.append
        best = -1
        for u in fs:
            v = u - 1
            mv = mark[v]
            if mv == 0:
                mark[v] = 1
                ds[v] = L1
                app(v)
            elif mv == 2:
                c = L1 + de[v]
                if best < 0 or c < best:
                    best = c
            v = u + 1
            mv = mark[v]
            if mv == 0:
                mark[v] = 1
                ds[v] = L1
                app(v)
            elif mv == 2:
                c = L1 + de[v]
                if best < 0 or c < best:
                    best = c
            v = u - W
            mv = mark[v]
            if mv == 0:
                mark[v] = 1
                ds[v] = L1
                app(v)
            elif mv == 2:
                c = L1 + de[v]
                if best < 0 or c < best:
                    best = c
            v = u + W
            mv = mark[v]
            if mv == 0:
                mark[v] = 1
                ds[v] = L1
                app(v)
            elif mv == 2:
                c = L1 + de[v]
                if best < 0 or c < best:
                    best = c
        if best >= 0:
            return best
        fs = nxt
        if not fs:
            return -1
        # expand E side one level
        L = de[fe[0]]
        L1 = L + 1
        nxt = []
        app = nxt.append
        best = -1
        for u in fe:
            v = u - 1
            mv = mark[v]
            if mv == 0:
                mark[v] = 2
                de[v] = L1
                app(v)
            elif mv == 1:
                c = L1 + ds[v]
                if best < 0 or c < best:
                    best = c
            v = u + 1
            mv = mark[v]
            if mv == 0:
                mark[v] = 2
                de[v] = L1
                app(v)
            elif mv == 1:
                c = L1 + ds[v]
                if best < 0 or c < best:
                    best = c
            v = u - W
            mv = mark[v]
            if mv == 0:
                mark[v] = 2
                de[v] = L1
                app(v)
            elif mv == 1:
                c = L1 + ds[v]
                if best < 0 or c < best:
                    best = c
            v = u + W
            mv = mark[v]
            if mv == 0:
                mark[v] = 2
                de[v] = L1
                app(v)
            elif mv == 1:
                c = L1 + ds[v]
                if best < 0 or c < best:
                    best = c
        if best >= 0:
            return best
        fe = nxt
        if not fe:
            return -1
    return -1


def main():
    inp = os.environ.get('MAKEFUN_INPUT_DIR', '/input') + '/'
    out = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output') + '/'
    name = os.listdir(inp)[0]
    data = open(inp + name, 'rb').read().split()
    t = int(data[0])
    k = 1
    res = []
    for _ in range(t):
        R = int(data[k])
        C = int(data[k + 1])
        k += 2
        rows = data[k:k + R]
        k += R
        res.append(str(solve_maze(rows, R, C)))
    os.makedirs(out, exist_ok=True)
    oname = name[:-2] + 'out' if name.endswith('.in') else name + '.out'
    with open(out + oname, 'w') as f:
        f.write('\n'.join(res) + '\n')


if __name__ == '__main__':
    main()
